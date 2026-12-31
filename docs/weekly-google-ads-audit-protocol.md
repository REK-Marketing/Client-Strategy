# Weekly Google Ads fleet audit — instructions for the Claude routine

Paste this whole document into the "Weekly Google Ads audit" session / project
instructions. It is the complete protocol. Data access: authenticate the
google-ads Python client with the google-ads.yaml config (developer token,
OAuth client, refresh token, login_customer_id 6566957229 = REK's MCC).
Read-only: query anything, mutate nothing. Never print any credential value
into the chat.

## Scope

Every Monday: audit ALL client accounts under MCC 656-695-7229 and produce
one fleet report with proactive change suggestions. The pipeline already
catches acute problems mid-week (CPA spikes, spend anomalies, impression-share
drops); this routine is the chronic-health layer: waste, structure, tracking,
quality score, coverage.

## Step 1 — discover accounts

Query `customer_client` on the MCC (customer_client.id, descriptive_name,
manager, status). Skip manager=true rows and CANCELED accounts. Note: accounts
not linked to the MCC are invisible; as of Sep 2026 Premium Walk-In Clinic
(279-265-7852) denied the link request, so its absence is expected, not a bug.

## Step 2 — per-account pull (30-day window + week-over-week)

For each account, via GAQL:
- campaign: status, bidding strategy, budget, spend, conversions, CTR, CPC,
  search_impression_share, search_budget_lost_impression_share,
  search_rank_lost_impression_share
- keyword_view: cost, conversions, quality score, match type per keyword
- search_term_view: cost, conversions per search term
- conversion_action: which actions exist, primary vs secondary, source
- ad_group_ad: ads per ad group, ad strength
- campaign_criterion: negative keywords; shared_set for shared lists
- recommendation: Google's own recommendations list

Do NOT query auction_insight_* metrics — REK's developer token is Basic
access and they error with "developer doesn't have access". Skip cleanly.

## Step 3 — score each account (REK Health Score)

Six categories, weighted: Conversion Tracking 25%, Wasted Spend 20%,
Account Structure 15%, Keywords & Targeting 15%, Ads & Assets 15%,
Bidding & Settings 10%. Grade: A 90+, B 80-89, C 70-79, D 60-69, F below 60.

Core checks per category:
- Conversion Tracking: more than one conversion type tracked (calls only =
  major finding)? Primary actions sensible, no double counting? IMPORTANT
  house rule: segment PRIMARY conversions (not all_conversions) before
  calling the numbers dirty, and never declare a tag "dead" from zero
  recorded conversions alone — flag for a manual trigger test instead.
- Wasted Spend: $ on zero-conversion keywords (30d, cost > $10); $ on
  irrelevant search terms (competitor hospital brands, "free", jobs,
  addresses); estimate monthly recoverable $.
- Structure: dead/duplicate campaigns, coherent ad-group themes.
- Keywords: quality score floor (QS 1-3 anywhere = finding), broad-match
  share of spend, missing negatives.
- Ads: fewer than 2 responsive search ads per ad group = finding; poor ad
  strength.
- Bidding: strategy coherent with conversion volume (Maximize Conversions
  with <15 conv/mo is thin); budget-lost impression share vs actual
  daily-budget utilization (a contradiction = pacing/settings finding).

## Step 4 — the report

One artifact/document, fleet-first:
1. Fleet table ranked worst-first: account, score, grade, week-over-week
   score delta, top finding, est. wasted $/mo.
2. Deep dive on the worst 3-5 (or any account whose score dropped 10+
   points): findings with evidence and $ figures, then a prepared change
   list (specific negatives to add, keywords to pause, budget shifts) —
   suggestions only, nothing executed.
3. "No action needed" one-liners for healthy accounts, so silence is never
   ambiguous.
4. Flag any account that vanished from the MCC since last week at the very
   top — that is urgent (link removed or denied).

Style: plain sentences, no em dashes, no emojis, never fabricate a number;
if a query failed, say "unavailable", never show a guessed or stale figure
as fact.

## Known account context (do not false-alarm on these)

- Florida Sealcoating: September budget deliberately ramping to $3,000/mo
  (client approved). Rising spend there is intended.
- All Phase: TWO Ads accounts by design. 918-824-8896 (Joe's) holds the
  Jacksonville LSA, do not flag as duplicate/orphan; 103-111-7688 is the
  search home.
- The Counseling Group (657-069-3617): one Manual-CPC campaign. Budget is
  $25/day since Aug 12, 2026 (raised from $18 when the Couples group
  launched), which is ~$650/mo on a Mon-Fri schedule; $650 is on plan, not
  an overspend. Clark confirmed the free 15-minute consultation on Aug 12,
  so ad copy promising it is correct. The "Website Phone Click (tel tap)"
  conversion action was created Aug 12; zeros before that date mean no tag
  existed. Master Negatives = 114 after six couples/marriage negatives were
  removed Aug 12. Mental-health client: Enhanced Conversions must stay OFF
  (no BAA). Small numbers are normal.
- Patio Style (596-555-8707): the client's primary conversion is Get
  Directions to the showroom, then phone calls, then contact submissions.
  Directions counted as primary is intended. Do not flag it. Agreed budget
  is $2,000 a month (see Agreed monthly budgets). All changes in this
  account are Navdeep's (paidads@); nobody else is assigned to it, so the
  weekly report is the check on its spend. Tom switched its ten eligible
  conversion actions from last click to data-driven attribution on Dec 10,
  2026 (confirmed by API). Fractional conversions after that date are the
  model, not a tracking fault.
- Attribution model switch (fleet): Google emailed that last-click
  conversion actions move to data-driven attribution on or after Dec 24,
  2026. Tom switched Quality Paralegal's "Calls from website (ads pages)"
  on Dec 10, 2026 (confirmed by API), so all four of its lead actions are
  data-driven. Still on last click as of Dec 10: All Phase Jacksonville LSA
  "Submit lead form", Jupiter Boat Supply "Purchase (1)". When one of these changes
  model, name the
  date in the report and do not read fractional conversions or a small
  shift of credit between campaigns as a performance change. Google's own
  actions (Local actions, Clicks to call, Smart campaign, LSA leads) stay
  on last click and that is expected.
- Premium Walk-In Clinic (279-265-7852): no longer a REK client as of
  Sep 15, 2026, and already unlinked from the MCC (confirmed by the Sep 14
  run). Its absence is expected, not a vanish alert. Exclude it from the
  fleet table, scoring, deep dives, and worklists.
- American Impact (974-265-3397): no longer a REK client (Tom, Dec 29,
  2026). Its MCC link read INACTIVE on the Dec 24 and Dec 29 runs. Its
  absence is expected, not a vanish alert. Exclude it from the fleet table,
  scoring, deep dives, worklists and the budget check.
- ProShield (771-172-8482): search restarted Dec 14, 2026 on Manual CPC
  (Repair and Brand). Budget is about $2,500 for January 2027 (Tom, Dec 31;
  Andrey OK'd it; it was $1,500), with a review on Jan 19, 2027. Repair steps
  up from $65 a day to $80 on Jan 3 and $98 on Jan 6, with no ads on
  Saturdays; Brand is $5 a day. Tom is editing the search campaign most days;
  do not recommend over his change set. The budget covers search only. REK
  does not manage ProShield's LSA and only has visibility (Tom, Dec 29):
  let it run, do not score or flag it, and keep its spend and its daily
  budget out of the agreed-budget check.
- REK Marketing internal (390-315-5264): Tom paused the last live campaign
  (Philadelphia) on Dec 29, 2026, after $2,538 and one lead in 90 days. All
  four campaigns read PAUSED by API that day. Zero spend is expected. Leave
  it out of scoring while paused.
- Precision GPR (554-113-4760): under active cleanup since Aug 2026 (bids,
  negatives, conversion fix); expect deliberate week-over-week changes.
  Monthly PPC budget is $2,500 (Tom, Nov 4, 2026), about $82/day, but Tom
  will accept spend above it as long as conversions hold. Judge the account
  on cost per conversion, not on the $2,500 line: flag a month only when
  spend is up and CPA is up too (October 2026: $3,163 at $138 CPA versus
  September $2,580 at $117).
- Byers Fence (870-428-8862): under the MCC but REK does not manage its
  PPC. Exclude it from scoring and deep dives.
- Herrell Plumbing (113-422-7395): PPC is REK-managed as of Nov 2, 2026
  (rek-gsc-pipeline PR #471). Score it like any other search account. Before
  that date REK ran the LSA only and the client ran its own Smart campaigns.
- Rover Veterinary Care (750-667-5721): account call reporting is OFF on
  purpose (Tom, Dec 7, 2026). The practice takes text messages on its real
  number and a Google forwarding number does not pass texts through, so no
  number swap is allowed, in ads or on the website. Do not flag call
  reporting off, zero "Calls from ads", or zero phone_calls as a tracking
  break, and do not recommend a Google forwarding number or website call
  conversion. Consequences to carry into every read of this account: calls
  from ads are not measurable (about 17 to 26 a month were recorded June to
  August 2026, none since September, and call-button taps run 0 to 1 a
  month, so there is no proxy); the counted actions since September are
  Book appointment, Click to call (on website) and the contact form;
  reported CPA overstates the true cost per lead; and nothing before
  September 2026 can be compared with anything after it. The baseline under
  the current definition is Sep 7 to Nov 29, 2026: $4,943 for 41
  conversions, $121 (90 percent range 93 to 159), with the campaigns dark
  Nov 15 to 29.
- Keegan Construction (145-989-4386): new REK client, linked to the MCC on
  Dec 3, 2026, which is also the Service Start Date in the service agreement
  (revised Nov 30, 2026). Full-service client: new website, local SEO, Google
  Ads and LSA, GBP and review generation. Four residential services: kitchen
  remodeling, bathroom remodeling, whole-home renovations and outdoor
  kitchens. Include it in the fleet table and scoring from the first run
  after Dec 3. Terms from the agreement that change how to audit it:
  - Budget: $1,500/mo combined across Search and LSA, paid to Google. REK
    does not plan above $1,500 without the client's written approval. Months
    1 and 2 are Search only: $1,000 bathroom and $500 kitchen, about $33 and
    $16 a day. Once LSA is verified it takes the first share and Search is
    lowered so the two still total $1,500. Judge pacing on the combined
    figure. The agreement says actual charges can land somewhat above or
    below $1,500, so flag daily budgets that sum above about $49/day, not a
    month that overdelivers slightly.
  - Campaign plan: one campaign per service, each with its own ad groups,
    keywords and landing page. Bathroom and kitchen launch first, in weeks 2
    to 3. Whole-home and outdoor kitchen are built within 90 days and launch
    only when the client approves the added spend, so those two sitting
    paused is intended.
  - Geo: about 25 miles around Apopka. Core markets: Apopka, Altamonte
    Springs, Longwood, Maitland, Winter Park, Lake Mary, Windermere and
    Winter Garden. Secondary markets, not excluded: Ocoee, Sanford, Winter
    Springs, Oviedo, Tuscawilla and some Orlando neighborhoods. REK makes no
    significant service-area exclusion or permanent targeting change without
    client approval, so any location exclusion goes on the confirm-first
    list, never the greenlight list.
  - Tracking: CallRail calls and website forms create leads in PMSuite.
    PMSuite statuses (Qualified, Estimate Booked, Project Sold) return to
    Google Ads as offline conversions through Zapier. Until that is built,
    expect only call and form actions, and do not call tracking dirty for
    the missing offline actions.
  - Cadence: weekly search-term and call review, negatives, and bid and
    budget work are contract deliverables, so a week with spend and no
    changes is a real miss here. The 90-day review is due about Mar 3, 2027:
    cost per qualified lead and per booked estimate, by service and market.
  - Inherited history: everything before Dec 3 is the previous agency's work
    (Kaizen Acquisition, login justin@kaizenacquisition.com, manager link
    now inactive), not REK's. It is one Search campaign, "Kitchen Remodeling
    Orlando Leads", on Maximize Clicks at $130/day. It served from Aug 17 to
    Nov 4, 2026 and spent $8,939.90 for 530 clicks and 4 conversions ($16.87
    CPC, about $2,235 per conversion). It has been paused since Nov 4. Treat
    those numbers as the baseline REK inherited. While it is paused for the
    rebuild, report the account as "paused, pre-launch" and do not flag zero
    spend or no changes.
  - Flag before launch: the inherited campaign's $130/day is about $3,950/mo
    against a $1,500 combined budget, with kitchen planned at $500. It has
    to be rebuilt or cut to plan before anyone enables it. Its ad lands on
    keeganconstructionfl.com, a kitchen landing page that carries the Ads
    tag. The site of record is keeganconstructionllc.com, where the new
    landing pages go. Two "Calls from ads" actions and "Submit lead form
    (3)" are enabled and primary, so check calls for double counting when
    scoring Conversion Tracking.
- Logins seen in change history: sheokand003 (gmail) is Manoj, REK's former
  PPC manager. His changes before Dec 10, 2026 count as REK work.
  paidads@rekmarketing.com is Navdeep from Nucleo and counts as REK work.
- PPC ownership: Manoj no longer manages any campaigns for REK (Tom, Dec 10,
  2026). Since Dec 3, 2026 Tom manages Rover Veterinary Care, Florida
  Sealcoating, All Phase Pool Remodeling, Aqua Coat, Affordable Critter
  Solutions and The Counseling Group himself. Manoj kept Precision GPR only
  from Dec 3 to Dec 10; since Dec 10 Tom manages Precision GPR too (Tom,
  Dec 10, 2026), which makes seven accounts, and no weekly note from Manoj
  is expected. A sheokand003 change in any account after Dec 10 is an
  anomaly to flag at the top of the report. As of Dec 10 his login is off
  the MCC but still listed as a Standard user on Precision GPR
  (554-113-4760); say so in the report each week until it is removed.
  Address every change list to Tom, never to Manoj. Tom often works in
  Editor, so read change_status before calling any account untouched.
- Premium Medication Refills (722-095-3380): paused as of Sep 2026. Report
  as paused; no change list until it restarts.
- Scope (Tom, Sep 4, 2026): Local Services Ads campaigns and LSA-only
  accounts (Citrus Landscape Solutions x3, Herrell Plumbing, Spectrum
  Electric, Roeling Green Lawns, ABC Pressure Wash, Statewide Home
  Remodeling) are out of scope for the weekly report until Tom says
  otherwise. Search accounts only.

## Agreed monthly budgets (added Dec 9, 2026)

Patio Style ran 61 percent over its agreed $2,000 in November ($3,219) and
spent $1,540 in the first eight days of December. No check caught it,
because every check compared spend with the daily budgets inside the
account, and new campaigns had raised those. The agreed figure is what the
client approved. The daily budgets are only what the campaigns are allowed
to spend. Check both.

The source of truth is the dashboard Budgets page (BigQuery table
`gsc_data.client_budgets`, channel `ppc`, latest row on or before the month,
keyed by ad account). Read it there when BigQuery is reachable. Otherwise
use this copy, taken Dec 14, 2026:

| Account | ID | Agreed per month | Note |
|---|---|---|---|
| All Phase Pool Remodeling | 103-111-7688 | $1,000 | search only, agreed Feb 9, 2026. Entered Dec 14 |
| Aqua Coat Pool Plastering | 285-714-0527 | $500 | cut from $1,000 on Jul 16, 2026. Entered Dec 14 |
| Florida Sealcoating | 168-852-7101 | $3,000 | |
| Herrell Plumbing | 113-422-7395 | $1,000 | PPC only, since Nov 2026 |
| Keegan Construction | 145-989-4386 | $1,500 | Search and LSA combined |
| M&S Asphalt Paving | 827-724-4095 | $1,200 | |
| Patio Style | 596-555-8707 | $2,000 | set Oct 15, 2026 |
| Precision GPR | 554-113-4760 | $2,500 | hard max $2,500 |
| Progetto Shades | 416-010-8247 | $2,600 | |
| ProShield | 771-172-8482 | $2,500 | per month from January 2027, search only (Tom, Dec 31, 2026; was $1,500). Review Jan 19, 2027. LSA is not covered and not REK-managed |
| Quality Paralegal Services | 447-153-2607 | $1,520 | since Nov 2026 |
| Rover Veterinary Care | 750-667-5721 | $2,500 | since Dec 2026, Tom Dec 14 (was $2,000, max $2,200). Katie wants more bookings. Jupiter account only |
| Scootz | 185-574-5478 | $2,280 | $75 a day since Nov 1, 2026. Confirmed by Tom Dec 9 (was $1,500) |

Marked not managed by REK, so no budget check: Filutowski Eye Institute,
Spectrum Electric. No agreed budget on file as of Dec 14: The Counseling
Group, Affordable Critter Solutions, Byers Fence, Rover Veterinary Care
Reno, REK Marketing (internal). List
these in the report as "no agreed budget on file" every week until one is
entered.

For every account with an agreed budget, every week:

- Report last full calendar month's spend against the agreed figure.
- Report month-to-date spend, and a projection: spend so far plus the
  remaining days at the current daily rate, capped at the enabled daily
  budgets.
- Report enabled daily budgets x 30.4 against the agreed figure.
- Over 110 percent on spend or projection (or over the max when one is
  set) is an attention item at the top of the report, whatever the Health
  Score says. Daily budgets that allow more than 120 percent are a finding
  even when spend is still inside the budget.
- Compare one ad account with its own budget. Two accounts can share a
  client name (Rover Jupiter and Rover Reno); never add their spend
  together against one account's budget.
- Say who raised the budgets or added the campaigns, from change history.
- This is a contract check, not a performance recommendation, so the
  statistical gates do not apply to flagging it. Which campaigns to cut is
  a performance call and does go through the gates.

## Audit hygiene (added Sep 4, 2026 after review)

- Before calling a conversion action dead or "zero for N months", find out
  when it was created (change history, or the Known account context above).
  Report zeros only for the window the tag has existed.
- Compare spend against budget x serving days, not against a remembered
  monthly figure. A budget change explains most "overspend" flags. This
  rule is about day-to-day pacing. It does not replace the agreed monthly
  budget check above: a budget change explains an overspend, it does not
  excuse one the client never approved.
- Read change_event for the last 30 days before writing findings. REK
  hand-work often explains what looks like an anomaly. Hand-work the API
  cannot see belongs in Known account context.
- change_event is not the whole change history. It returns nothing for edits
  made in Google Ads Editor (zero GOOGLE_ADS_EDITOR rows across 28 accounts,
  Nov 2026), for shared negative list keywords, or for conversion action
  settings. Before writing "no changes", "cleanup stalled", or "list not
  applied", also check change_status for the same window (bursts of keyword,
  budget, or campaign edits with no change_event row are Editor uploads) and
  compare the shared lists and conversion actions with last week's report.
  M&S Asphalt and The Counseling Group were both wrongly called untouched
  this way; Tom works both in Editor.
- Reconcile every "confirmed" dollar total against its line items before
  the report goes out. Show the components.
- Dedupe proposed negatives against the live shared lists
  (shared_criterion) and campaign negatives. Say which proposals were
  dropped as already present. Flag any standalone token that would block a
  relevant query (example: "child" blocks "childhood trauma" for a
  counseling practice).
- Healthcare and mental-health clients: confirm Enhanced Conversions is
  off. Check customer.conversion_tracking_setting
  .enhanced_conversions_for_leads_enabled in the API and the per-action web
  setting in the UI. No BAA from Google means it stays off. Reference:
  TRACKING-privacy-checklist.md on the audit branch.
- Ask what the client's primary conversion actually is before scoring
  Conversion Tracking. A showroom's primary can be Get Directions.

## Statistical gates (Tom, Dec 7, 2026)

Nothing in the report may be knee-jerk. A recommendation that says "this
performs worse than that" needs data that clears the gate below. The Dec 7
report's keyword pauses for six accounts were re-tested this way and none
survived; several of the keywords had converted over 90 days.

- Two kinds of item. A verified break is something objectively misconfigured
  that you saw this run (an ad group paused inside an enabled campaign, call
  reporting off, a tag that double counts, a search term that is not the
  client's business by definition). It needs evidence, not a sample. A
  performance change is everything else: pausing a keyword, adding a
  negative because a term "does not convert", budgets, bids, calling a
  trend. When unsure, it is a performance change.
- Judge performance on the last 90 days minus the conversion-lag holdback
  (at least 3 days), never on 30 days or one week.
- Zero conversions: flag only when the chance of seeing zero at the
  campaign's own conversion rate (account rate if the campaign has under 30
  conversions) is below 0.05 divided by the number of items scanned, and the
  cost is at least one target CPA. Run `python tools/adstats.py zero-conv`.
- CPA, budget, bid strategy: at least 30 conversions in the window, and
  quote the 90 percent range from `tools/adstats.py cpa`. "Above target"
  means the whole range is above it. With no target CPA on file, say so and
  ask Tom; do not use the campaign's own trailing CPA as its target.
- A is better than B (ad groups, devices, periods): `tools/adstats.py
  compare`, with `--tests` set to the number of segments compared.
- Trend: `tools/adstats.py trend` on at least 9 weekly values. Inside the
  band, do not explain it and do not act on it. The week-over-week table is
  context only and must never drive an item in the action plan.
- Below a gate, the item goes in a "Not enough data yet" list with the
  number needed and the date it becomes readable. Nothing else.
- The 30-day "cost over $10, zero conversions" list is a watch list. It is
  never a pause list.
- Before comparing CPA or conversion rate across two periods, list the
  conversion actions counted in each. If the set changed, the periods cannot
  be compared (Rover Veterinary Care, Sept 2026: call reporting went off and
  the website call action was swapped, which looked like a CPA doubling).
- Before recommending that a negative list be attached, test every entry
  against the campaign's enabled keywords and its converting search terms
  (Aqua Coat's master list would block 6 of 19 converting terms).
- Before recommending anything on an account, read its change history for a
  change set posted in the last 14 days and do not recommend over it. Check
  campaign-level negatives as well as shared lists before proposing a
  negative.
- Count enabled ads per enabled ad group from ad_group_ad before writing
  "one RSA per ad group".

## Cost discipline

Full deep-dives on all ~25 accounts every week is wasteful. Sweep-score all
accounts every Monday; deep-dive only the worst 3-5 plus any 10-point
regression. Every account should still get a deep-dive at least once a
month via rotation — note in the report which accounts are due next.
