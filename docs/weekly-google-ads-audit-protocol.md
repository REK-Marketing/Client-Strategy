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
  Directions counted as primary is intended. Do not flag it.
- Premium Walk-In Clinic (279-265-7852): no longer a REK client as of
  Sep 15, 2026, and already unlinked from the MCC (confirmed by the Sep 14
  run). Its absence is expected, not a vanish alert. Exclude it from the
  fleet table, scoring, deep dives, and worklists.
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
- Keegan Construction (145-989-4386): new REK client, linked to the MCC on
  Dec 3, 2026. Kitchen, bathroom and whole-home remodeling in the Orlando
  area. Include it in the fleet table and scoring from the first run after
  that date. Everything before Dec 3 is the previous agency's work (Kaizen
  Acquisition, login justin@kaizenacquisition.com, manager link now
  inactive), not REK's. That history is one Search campaign, "Kitchen
  Remodeling Orlando Leads", on Maximize Clicks at $130/day. It served from
  Aug 17 to Nov 4, 2026 and spent $8,939.90 for 530 clicks and 4 conversions
  ($16.87 CPC, about $2,235 per conversion). It has been paused since Nov 4.
  Treat those numbers as the baseline REK inherited. While the campaign is
  paused for the REK rebuild, report the account as "paused, pre-launch"
  and do not flag zero spend or no changes. Flag this before launch: $130/day
  is about $3,950/mo, and the proposal discussed a $1,500/mo ad budget across
  Search and LSA (Nov 24, 2026 email; the split was not confirmed as of
  Dec 3), so the daily budget has to come down before anyone enables the
  campaign. The ad lands on keeganconstructionfl.com, a kitchen landing page
  that carries the Ads tag. The main site is keeganconstructionllc.com. Two
  "Calls from ads" actions and "Submit lead form (3)" are enabled and
  primary, so check calls for double counting when scoring Conversion
  Tracking.
- Logins seen in change history: sheokand003 (gmail) is Manoj, REK's PPC
  manager. paidads@rekmarketing.com is Navdeep from Nucleo. Both count as
  REK work.
- Premium Medication Refills (722-095-3380): paused as of Sep 2026. Report
  as paused; no change list until it restarts.
- Scope (Tom, Sep 4, 2026): Local Services Ads campaigns and LSA-only
  accounts (Citrus Landscape Solutions x3, Herrell Plumbing, Spectrum
  Electric, Roeling Green Lawns, ABC Pressure Wash, Statewide Home
  Remodeling) are out of scope for the weekly report until Tom says
  otherwise. Search accounts only.

## Audit hygiene (added Sep 4, 2026 after review)

- Before calling a conversion action dead or "zero for N months", find out
  when it was created (change history, or the Known account context above).
  Report zeros only for the window the tag has existed.
- Compare spend against budget x serving days, not against a remembered
  monthly figure. A budget change explains most "overspend" flags.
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

## Cost discipline

Full deep-dives on all ~25 accounts every week is wasteful. Sweep-score all
accounts every Monday; deep-dive only the worst 3-5 plus any 10-point
regression. Every account should still get a deep-dive at least once a
month via rotation — note in the report which accounts are due next.
