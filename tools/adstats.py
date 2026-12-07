#!/usr/bin/env python3
"""Statistics for the REK Google Ads audit. Standard library only.

Every number that gates a recommendation comes from this script, not from
mental arithmetic. Each subcommand prints one JSON object (or a list for the
CSV batch mode). Bad input exits with a message instead of a guess.

  zero-conv   Is "0 conversions in N clicks" evidence of a problem? (gate 1)
      adstats.py zero-conv --clicks 42 --cost 310 --cvr 0.06 --target-cpa 120 [--tests 40]
      adstats.py zero-conv --csv rows.csv --cvr 0.06 --target-cpa 120
          rows.csv columns: name,clicks,cost  (Bonferroni over all rows is automatic)

  compare     Is rate A really different from rate B? (gate 2)
      adstats.py compare --a-succ 9 --a-n 140 --b-succ 21 --b-n 150 [--tests 7]

  cpa         CPA with a confidence range (gate 3)
      adstats.py cpa --cost 4200 --conversions 31.5 [--target-cpa 150]

  min-sample  How much data before each gate can be answered, and when
      adstats.py min-sample --cvr 0.05 [--clicks-per-week 18]

  trend       Is the latest week a real change or normal noise? (gate 6)
      adstats.py trend --series 12,9,14,11,10,13,8,12,11,10,9,4 --counts

  forecast    Range forecast for the next k weeks from a weekly series
      adstats.py forecast --series <weekly values, oldest first> --weeks 4 --counts
"""
import argparse
import csv
import json
import math
import sys

ALPHA = 0.05
MIN_LIFT = 0.20          # smallest relative difference worth acting on (gate 2)
MIN_CONVERSIONS = 30     # readable CPA (gate 3)
Z90, Z95, Z80 = 1.6449, 1.96, 1.2816


def out(obj):
    print(json.dumps(obj, indent=2, default=float))


def die(msg):
    sys.exit("adstats: " + msg)


# ---------- distributions (stdlib only) ----------

def _norm_cdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _log_comb(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def fisher_exact_two_sided(a, b, c, d):
    """2x2 table [[a, b], [c, d]]. Two-sided p by summing tables at least as
    extreme (probability <= observed)."""
    r1, r2, c1 = a + b, c + d, a + c
    n = r1 + r2
    lo, hi = max(0, c1 - r2), min(c1, r1)

    def p(x):
        return math.exp(_log_comb(r1, x) + _log_comb(r2, c1 - x) - _log_comb(n, c1))

    p_obs = p(a)
    return min(1.0, sum(p(x) for x in range(lo, hi + 1) if p(x) <= p_obs * (1 + 1e-7)))


def _gammainc_lower_reg(s, x):
    """Regularized lower incomplete gamma P(s, x)."""
    if x <= 0:
        return 0.0
    if x < s + 1:
        term = total = 1.0 / s
        k = s
        for _ in range(1000):
            k += 1
            term *= x / k
            total += term
            if abs(term) < abs(total) * 1e-13:
                break
        return total * math.exp(-x + s * math.log(x) - math.lgamma(s))
    b = x + 1 - s
    c = 1e300
    d = 1 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - s)
        b += 2
        d = an * d + b
        d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-13:
            break
    return 1 - math.exp(-x + s * math.log(x) - math.lgamma(s)) * h


def _chi2_ppf(p, k):
    """Inverse CDF of chi-square with k dof (k may be fractional), by bisection."""
    s = k / 2.0
    lo, hi = 0.0, max(10.0, k * 10.0)
    while _gammainc_lower_reg(s, hi / 2.0) < p:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if _gammainc_lower_reg(s, mid / 2.0) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def poisson_ci(k, conf=0.90):
    """Exact (Garwood) interval for a Poisson count. k may be fractional
    (data-driven attribution); the chi-square form handles that."""
    a = 1 - conf
    lower = 0.0 if k <= 0 else _chi2_ppf(a / 2, 2 * k) / 2
    upper = _chi2_ppf(1 - a / 2, 2 * (k + 1)) / 2
    return lower, upper


def poisson_sf(x, mean):
    """P(X >= x) for X ~ Poisson(mean), integer x >= 0."""
    if x <= 0:
        return 1.0
    if mean <= 0:
        return 0.0
    return _gammainc_lower_reg(x, mean)  # P(X >= x) = P(x, mean)


def poisson_cdf(x, mean):
    """P(X <= x)."""
    if x < 0:
        return 0.0
    return 1.0 - poisson_sf(x + 1, mean)


def wilson(succ, n, z=Z95):
    p = succ / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(max(0.0, p * (1 - p) / n + z * z / (4 * n * n))) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


# ---------- gate 1: zero conversions ----------

def _zero_conv_row(clicks, cost, p, target_cpa, alpha):
    p_zero = (1 - p) ** clicks
    n_needed = math.ceil(math.log(alpha) / math.log(1 - p))
    stat_ok = p_zero < alpha
    cost_ok = cost >= target_cpa
    res = {
        "clicks": clicks,
        "cost": cost,
        "p_zero_if_normal": p_zero,
        "alpha_used": alpha,
        "clicks_needed": n_needed,
        "cvr_ruled_out_at_or_above": (1 - alpha ** (1 / clicks)) if clicks > 0 else 1.0,
        "break_even_cvr": (cost / clicks / target_cpa) if clicks > 0 else None,
        "statistically_underperforming": stat_ok,
        "cost_at_least_one_target_cpa": cost_ok,
        "verdict": ("PASSES GATE 1: evidence of underperformance" if (stat_ok and cost_ok)
                    else "BELOW GATE 1: not enough data, no recommendation"),
    }
    return res


def cmd_zero_conv(a):
    p = a.cvr
    if not 0 < p < 1:
        die("--cvr must be a fraction between 0 and 1 (6% = 0.06)")
    if a.target_cpa is None or a.target_cpa <= 0:
        die("--target-cpa is required (client target or break-even CPA; see statistics.md gate 3 note)")
    if a.csv:
        rows = []
        with open(a.csv, newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    rows.append((r["name"], int(float(r["clicks"])), float(r["cost"])))
                except (KeyError, ValueError):
                    die("CSV needs columns name,clicks,cost with numbers in clicks and cost")
        if not rows:
            die("CSV has no rows")
        alpha = ALPHA / len(rows)
        results = []
        for name, clicks, cost in rows:
            if clicks < 0 or cost < 0:
                die(f"negative clicks or cost for {name}")
            r = _zero_conv_row(clicks, cost, p, a.target_cpa, alpha)
            r["name"] = name
            results.append(r)
        out({"tests": len(rows), "alpha_per_test": alpha, "comparison_cvr": p,
             "passing": [r["name"] for r in results if r["verdict"].startswith("PASSES")],
             "rows": results})
        return
    if a.clicks is None or a.cost is None:
        die("give --clicks and --cost (or --csv)")
    if a.clicks < 0 or a.cost < 0:
        die("clicks and cost must be >= 0")
    if a.tests < 1:
        die("--tests must be >= 1")
    r = _zero_conv_row(a.clicks, a.cost, p, a.target_cpa, ALPHA / a.tests)
    r["comparison_cvr"] = p
    out(r)


# ---------- gate 2: compare two rates ----------

def cmd_compare(a):
    a_s, a_n, b_s, b_n = a.a_succ, a.a_n, a.b_succ, a.b_n
    if min(a_n, b_n) <= 0:
        die("both groups need at least 1 trial (click or impression)")
    if not (0 <= a_s <= a_n and 0 <= b_s <= b_n):
        die("successes must be between 0 and the trial count")
    if a.tests < 1:
        die("--tests must be >= 1")
    alpha = ALPHA / a.tests
    pa, pb = a_s / a_n, b_s / b_n
    tot_s, tot_n = a_s + b_s, a_n + b_n
    exp_min = min(tot_s * a_n / tot_n, tot_s * b_n / tot_n,
                  (tot_n - tot_s) * a_n / tot_n, (tot_n - tot_s) * b_n / tot_n)
    if exp_min < 5:
        method = "fisher_exact"
        pval = fisher_exact_two_sided(a_s, a_n - a_s, b_s, b_n - b_s)
    else:
        method = "two_proportion_z"
        pooled = tot_s / tot_n
        se = math.sqrt(pooled * (1 - pooled) * (1 / a_n + 1 / b_n))
        pval = 2 * (1 - _norm_cdf(abs((pa - pb) / se))) if se > 0 else 1.0
    rel = (pa - pb) / pb if pb > 0 else None
    sig = pval < alpha
    # with B at zero, require A's lower bound above zero instead of a relative lift
    practical = (abs(rel) >= MIN_LIFT) if rel is not None else (wilson(a_s, a_n)[0] > 0)
    out({
        "a_rate": pa, "a_ci95": wilson(a_s, a_n),
        "b_rate": pb, "b_ci95": wilson(b_s, b_n),
        "relative_difference_a_vs_b": rel,
        "method": method, "p_value": pval,
        "tests_in_this_scan": a.tests, "alpha_used": alpha,
        "significant": sig,
        "difference_at_least_20pct": practical,
        "verdict": ("PASSES GATE 2: real difference" if (sig and practical)
                    else "BELOW GATE 2: treat A and B as the same, no recommendation"),
    })


# ---------- gate 3: CPA range ----------

def cmd_cpa(a):
    k, cost = a.conversions, a.cost
    if k < 0 or cost < 0:
        die("cost and conversions must be >= 0")
    lo, hi = poisson_ci(k, 0.90)
    readable = k >= MIN_CONVERSIONS
    res = {
        "conversions": k,
        "cpa": (cost / k) if k > 0 else None,
        "conversions_90pct_range": [lo, hi],
        "cpa_90pct_range": [cost / hi if hi > 0 else None, (cost / lo) if lo > 0 else None],
        "readable": readable,
        "verdict": ("CPA READABLE (gate 3)" if readable
                    else f"BELOW GATE 3: fewer than {MIN_CONVERSIONS} conversions, no bid/budget/target recommendation"),
    }
    if a.target_cpa:
        lo_cpa, hi_cpa = res["cpa_90pct_range"]
        res["target_cpa"] = a.target_cpa
        # flags are only meaningful above the gate
        res["below_target_with_confidence"] = bool(readable and hi_cpa is not None and hi_cpa <= a.target_cpa)
        res["above_target_with_confidence"] = bool(readable and lo_cpa is not None and lo_cpa > a.target_cpa)
    out(res)


# ---------- sample planning ----------

def cmd_min_sample(a):
    p = a.cvr
    if not 0 < p <= 0.5:
        die("--cvr must be a fraction above 0 and at most 0.5")
    if a.clicks_per_week is not None and a.clicks_per_week <= 0:
        die("--clicks-per-week must be > 0 (if there is no traffic, the question cannot be answered)")
    gate1 = math.ceil(math.log(ALPHA) / math.log(1 - p))
    gate3 = math.ceil(MIN_CONVERSIONS / p)
    p2 = p * (1 + MIN_LIFT)
    pbar = (p + p2) / 2
    gate2 = math.ceil(((Z95 * math.sqrt(2 * pbar * (1 - pbar))
                        + 0.8416 * math.sqrt(p * (1 - p) + p2 * (1 - p2))) ** 2) / (p2 - p) ** 2)
    res = {
        "cvr": p,
        "gate1_clicks_to_judge_zero_conversions": gate1,
        "gate2_clicks_per_arm_to_detect_20pct_difference": gate2,
        "gate3_clicks_for_30_conversions": gate3,
    }
    if a.clicks_per_week:
        w = a.clicks_per_week
        res["weeks_until"] = {"gate1": round(gate1 / w, 1),
                              "gate2_per_arm": round(gate2 / w, 1),
                              "gate3": round(gate3 / w, 1)}
    out(res)


# ---------- gate 6: trend ----------

def _parse_series(s, minimum):
    try:
        vals = [float(x) for x in s.replace(" ", "").split(",") if x != ""]
    except ValueError:
        die("--series must be comma-separated numbers, oldest first")
    if len(vals) < minimum:
        die(f"need at least {minimum} weekly values (oldest first)")
    if any(v < 0 for v in vals):
        die("series values must be >= 0")
    return vals


def cmd_trend(a):
    vals = _parse_series(a.series, 9)
    latest, base = vals[-1], vals[:-1][-a.window:]
    mean = sum(base) / len(base)
    sd = math.sqrt(sum((x - mean) ** 2 for x in base) / (len(base) - 1))
    lo, hi = mean - 2 * sd, mean + 2 * sd
    outside_band = latest < lo or latest > hi
    res = {"latest": latest, "baseline_mean": mean, "baseline_sd": sd,
           "baseline_weeks": len(base), "normal_band_2sd": [lo, hi]}
    if a.counts:
        if mean < 3:
            res["verdict"] = "BELOW GATE 6: baseline averages under 3 a week, too few to call a trend"
            out(res)
            return
        x = round(latest)
        tail = min(poisson_sf(x, mean), poisson_cdf(x, mean))
        res["poisson_tail_p"] = tail
        real = outside_band and tail < 0.025
    else:
        real = outside_band
    res["verdict"] = "REAL CHANGE (gate 6)" if real else "NORMAL VARIATION: do not explain it, do not act on it"
    out(res)


# ---------- forecast ----------

def cmd_forecast(a):
    vals = _parse_series(a.series, 9)
    k = a.weeks
    if not 1 <= k <= 26:
        die("--weeks must be between 1 and 26")
    method = None
    if len(vals) >= 69:
        # seasonal: same weeks last year x YoY ratio from the last 8 weeks.
        # Residuals are out of sample: weeks -16..-9 predicted with a ratio fit on -24..-17.
        ly_recent = sum(vals[-60:-52])
        if ly_recent > 0:
            ratio = sum(vals[-8:]) / ly_recent
            point = [x * ratio for x in vals[-52:-52 + k]]
            method = "seasonal (same weeks last year x recent year-over-year ratio)"
            fit_ly = sum(vals[-76:-68]) if len(vals) >= 76 else 0
            r_oos = (sum(vals[-24:-16]) / fit_ly) if fit_ly > 0 else ratio
            resid = [vals[-i] - vals[-52 - i] * r_oos for i in range(9, 17)]
            n_base = 8
    if method is None:
        recent = vals[-8:]
        m = sum(recent) / len(recent)
        point = [m] * k
        method = ("trailing 8-week mean (no seasonality: under ~16 months of history, "
                  "or last year's matching weeks were zero)")
        resid = [x - m for x in recent]
        n_base = len(recent)
    sd = math.sqrt(sum(r * r for r in resid) / max(1, len(resid) - 1))
    mean_point = sum(point) / len(point)
    if a.counts:
        sd = max(sd, math.sqrt(max(mean_point, 0.5)))
    total = sum(point)
    # week-to-week noise plus uncertainty in the estimated level
    total_sd = sd * math.sqrt(k + k * k / n_base)
    out({
        "method": method,
        "weekly_point": point,
        "weeks": k,
        "total_point": total,
        "total_80pct_range": [max(0.0, total - Z80 * total_sd), total + Z80 * total_sd],
        "note": "Report the range, not the point. Exclude the conversion-lag holdback weeks from --series.",
    })


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    z = sp.add_parser("zero-conv")
    z.add_argument("--clicks", type=int)
    z.add_argument("--cost", type=float)
    z.add_argument("--csv")
    z.add_argument("--cvr", type=float, required=True, help="comparison CVR as a fraction")
    z.add_argument("--target-cpa", type=float, required=True)
    z.add_argument("--tests", type=int, default=1, help="how many items were scanned (Bonferroni)")
    z.set_defaults(f=cmd_zero_conv)

    c = sp.add_parser("compare")
    for n in ("a-succ", "a-n", "b-succ", "b-n"):
        c.add_argument("--" + n, type=int, required=True)
    c.add_argument("--tests", type=int, default=1, help="segments compared in this scan (Bonferroni)")
    c.set_defaults(f=cmd_compare)

    p = sp.add_parser("cpa")
    p.add_argument("--cost", type=float, required=True)
    p.add_argument("--conversions", type=float, required=True)
    p.add_argument("--target-cpa", type=float)
    p.set_defaults(f=cmd_cpa)

    m = sp.add_parser("min-sample")
    m.add_argument("--cvr", type=float, required=True)
    m.add_argument("--clicks-per-week", type=float)
    m.set_defaults(f=cmd_min_sample)

    t = sp.add_parser("trend")
    t.add_argument("--series", required=True)
    t.add_argument("--window", type=int, default=12)
    t.add_argument("--counts", action="store_true", help="series is a count (conversions, calls, clicks)")
    t.set_defaults(f=cmd_trend)

    f = sp.add_parser("forecast")
    f.add_argument("--series", required=True)
    f.add_argument("--weeks", type=int, default=4)
    f.add_argument("--counts", action="store_true")
    f.set_defaults(f=cmd_forecast)

    args = ap.parse_args()
    args.f(args)


if __name__ == "__main__":
    main()
