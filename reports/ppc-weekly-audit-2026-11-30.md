# PPC Weekly Audit - 2026-11-30 (Google Ads fleet)

Run: Monday Nov 30, 2026, scheduled cloud session through tools/gaql.py (Google Ads API v26) against MCC 656-695-7229. Windows: 30 days Oct 31 to Nov 29; this week Nov 23 to Nov 29; last week Nov 16 to Nov 22; prior month Oct 1 to Oct 30. Score deltas are against the Sep 14 report, the last run on file; there is no report between Sep 14 and today, so "delta" covers eleven weeks. Auction insight metrics skipped (Basic access token). Nothing in any account was changed.

Protocol followed: docs/weekly-google-ads-audit-protocol.md. Every REK-managed search account was sweep-scored. Deep dives: American Impact (new under the MCC, largest spender, worst score), Patio Style (17-point drop), Progetto Shades (second-worst score), Precision GPR (CPA doubled month over month). One-liners for the rest.

The google-ads.yaml in the Drive folder dave-ads-setup authenticated on the first try. It was copied with mode 600, read only by the client library, and deleted before this report was written. No value from it appears anywhere in the session.

## Attention items (read first)

1. **Nothing vanished from the MCC.** 34 client accounts today against 26 on Sep 14. Eight are new under the MCC since then: American Impact, American Impact Windows & Doors LSA, Color Masters, Color Masters LSA, ProShield, Quality Paralegal Services, Rover Reno PPC, All Phase Pool Remodeling (Orlando LSA). Premium Walk-In Clinic and Premium Medication Refills remain gone, as expected.
2. **American Impact (974-265-3397) spent $21,860 in 30 days for 32 primary conversions, $683 each, against $25,028 for 114 conversions at $220 in October.** The Impact Windows search campaign alone took $12,795 for 10 conversions at $47 a click. Tom, paidads and Robbie have been cutting it hard since Nov 9 (budget $1,200 to $200 a day, CPC ceiling $60, hour-of-day schedule, 179 negatives) and the Performance Max campaign that produced 82 conversions at $109 in October was paused Nov 28. A third party (contact@57clicks.com) and the client (americanimpactandenergy@gmail.com) also edited the account Nov 3 to 8, including pausing and re-enabling the main campaigns and raising the search budget to $1,200. See deep dive 1.
3. **Patio Style (596-555-8707): directions are no longer counted as conversions.** Both directions actions ("Get directions (GTM) 11 Sep" and the GA4 get_directions import) are secondary and excluded, and have been since at least Oct 1 (the earliest day in the data). The protocol says Get Directions is the client's primary conversion by design. Counted conversions fell from 166 in the Sep 14 window to 12 now, and the Brand campaign on Maximize Conversions is now optimizing to 6 conversions. Either the context is out of date or the demotion was a mistake. Conversion action edits do not appear in change history, so the API cannot say who or when. See deep dive 2.
4. **Progetto Shades (416-010-8247): $3,542 for 4 conversions at $885 each.** Eleven weeks after the relaunch, five of six campaigns have 0 to 2 conversions. The single phrase keyword "window coverings" spent $757 with none. See deep dive 3.
5. **Rover Veterinary Care (750-667-5721) has been fully paused since Nov 15** (Dave, sheokand003@gmail.com, paused all four search campaigns at once). It spent $1,550 for 10 conversions in the first half of the window. Rover Reno PPC (961-477-3743) is the live Rover account now. Confirm the Jupiter pause is intended; if so, add it to the Known account context so it is not re-flagged.
6. **Scope questions for Tom, three accounts.** Herrell Plumbing: the context says LSA only, client-run Smart campaigns, exclude. In November tom@rekmarketing.com made 106 changes there, enabled a Search campaign, paused the Smart campaign and runs a Pay-per-lead PMax ($1,959, 25 conversions at $78) plus Search ($927, 6 at $154). Citrus Landscape Solutions Sanford and St. Pete: both LSA campaigns are paused and the client (mferreira@citruslandscapesolutions.com) runs Pay-per-lead PMax campaigns, $6,130 and $3,143 in 30 days at $109 and $116 per conversion. Filutowski Eye Institute: still no REK user in change history, still 42 F, still the Sep 14 scope question. All three are reported but not scored; say which ones REK owns.
7. **American Impact lead-form conversions were not counted for part of November.** "Submit lead form" is primary and included today, but 14 submissions between Nov 11 and Nov 17 (13 on Performance Max) recorded in all_conversions only. If they had counted, PMax November CPA would be $215 rather than $363. Conversion action edits are invisible to change history, so this is a flag for whoever toggled it.

## Coverage

| Platform | Accounts visible | Scored | Notes |
|---|---|---|---|
| Google Ads | 34 client accounts, 1 manager | 13 | Excluded: Byers Fence x2 (not REK PPC), 11 LSA-only accounts, Filutowski and Herrell and Citrus x2 (scope open), REK Marketing (own account). Paused or zero spend: Rover Veterinary Care, Color Masters, Jupiter Boat Supply, All Phase Jacksonville (search). |

Search, Performance Max and Display spend in the 30-day window across the 13 scored accounts: $41,045 for 224 primary conversions. Filutowski adds $9,494 (109 conversions), Herrell $2,886 (31), Citrus PMax $9,273 (83), Rover Veterinary Care $1,550 (10, paused mid-window), REK Marketing's own account $1,786 (1). Local Services campaigns are excluded from every figure.

## Fleet table (worst first)

REK Health Score (A 90+, B 80 to 89, C 70 to 79, D 60 to 69, F below 60). Delta is against Sep 14. Waste is confirmed irrelevant or zero-conversion spend from visible terms and keywords in 30 days, a floor. Status reflects performance and trend; grade reflects account health.

| Rank | Account | ID | 30d spend | Primary conv | CPA | Score | Grade | Delta | Status | Top finding | Waste/mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | American Impact | 974-265-3397 | $21,860 | 32 | $683 | 49 | F | new | Critical | Impact Windows search $12,795 for 10 conversions at $47 CPC; PMax (82 conv at $109 in Oct) paused Nov 28; lead-form action uncounted Nov 11 to 17 | $4,961 |
| 2 | Patio Style | 596-555-8707 | $3,049 | 12 | $254 | 49 | F | -17 | Critical | Directions actions demoted to secondary against the client's stated primary; two new grill campaigns $451 with 0 conversions; 11 of 12 ad groups still one RSA | $1,510 |
| 3 | Progetto Shades | 416-010-8247 | $3,542 | 4 | $885 | 51 | F | new score | Critical | 41 zero-conversion keywords carry $2,782; 44 keywords at QS 1 to 3, every one with a BELOW_AVERAGE landing page | $2,015 |
| 4 | Precision GPR | 554-113-4760 | $2,385 | 10 | $239 | 54 | F | +4 | Critical | Conversions 24 to 10 month over month, CPA $128 to $239; "gprs" navigational terms $271 again, still no negative | $893 |
| 5 | M&S Asphalt Paving | 827-724-4095 | $1,055 | 5 | $211 | 57 | F | reactivated | Needs attention | Orlando Metro $284 with 0 conversions; two "Calls from ads" actions both primary; 7 of 8 ad groups one RSA | $313 |
| 6 | Rover Reno PPC | 961-477-3743 | $976 | 19 | $51 | 63 | D | new | Needs attention | Every ad group one RSA, Competitors RSA POOR; 79 to 88 percent lost to budget on $2 to $19 a day | $130 |
| 7 | Quality Paralegal Services | 447-153-2607 | $1,301 | 42 | $31 | 63 | D | new | On target | $31 CPA holds; POOR RSA in the top ad group, 4 of 5 groups one RSA; 76 percent broad; attorney and lawyer keywords for a non-lawyer service | $109 |
| 8 | Florida Sealcoating | 168-852-7101 | $2,490 | 18 | $138 | 64 | D | +1 | Needs attention | Sep 14 competitor negatives (gem seal, ppg, martin paving) still missing; 18 conversions at $138 against 31 at $108 in October | $350 |
| 9 | The Counseling Group | 657-069-3617 | $581 | 2 | $291 | 65 | D | -1 | Needs attention | "Calls from ads" recorded nothing since Oct 7 while tel taps still fire; manual call-asset test due | $90 |
| 10 | Aqua Coat Pool Plastering | 285-714-0527 | $430 | 12 | $36 | 69 | D | +5 | Needs attention | Master negative list still attached only to the paused campaign (open since Sep 4); Pool Equipment group live, $72 with 0 conversions | $90 |
| 11 | All Phase Pool Remodeling | 103-111-7688 | $841 | 14 | $60 | 70 | C | -2 | On target | "Call ((888) 714-7665)" 4 in October, 0 in November; "pinch a penny" is an exact negative and still matches 5 variants ($39) | $60 |
| 12 | Scootz | 185-574-5478 | $2,226 | 35 | $64 | 71 | C | +13 | On target | Tom's Nov 3 restructure landed; Maximize Conversions with tCPA $45 since Nov 28; GA4 form_submit still secondary and silent | $60 |
| 13 | Affordable Critter Solutions | 227-108-4521 | $309 | 19 | $16 | 78 | C | +2 | On target | Clean; $10 a day still losing 28 percent to budget at a $16 CPA | none confirmed |
| scope | Filutowski Eye Institute | 192-870-7876 | $9,494 | 109 | $87 | 42 | F | 0 | Critical (scope) | Spend halved (Brand Awareness budget now $211 a day), every campaign BUDGET_CONSTRAINED, Branded loses 87 percent of impressions at a $28 CPA; no REK edits in 30 days | $3,115 |
| scope | Herrell Plumbing | 113-422-7395 | $2,886 | 31 | $93 | n/a | not scored | n/a | Scope | Tom made 106 changes in November; Search + Pay-per-lead PMax now live, Smart campaigns paused. Context says exclude. Decide | n/a |
| scope | Citrus Landscape Solutions Sanford, St. Pete | 661-421-1700, 776-474-8949 | $9,273 | 83 | $112 | n/a | not scored | n/a | Scope | Client-run Pay-per-lead PMax since Nov 1; LSA campaigns paused. Out of scope under the Sep 4 rule, but it is now PMax | n/a |
| paused | Rover Veterinary Care | 750-667-5721 | $1,550 | 10 | $155 | n/a | paused Nov 15 | was 61 | Confirm | All four campaigns paused by Dave on Nov 15. See attention item 5 | n/a |
| paused | Color Masters | 426-092-9847 | $0 | 0 | n/a | n/a | paused | new | Paused | Three REK-built search campaigns spent $1,019 in October, paused before Nov 1 | n/a |
| none | All Phase Pool Remodeling - Jacksonville | 918-824-8896 | $0 search | 0 | n/a | n/a | no search spend | | Paused (search) | "Orlando" campaign still ENABLED and NOT_ELIGIBLE, worklist item 6 still open | n/a |
| own | REK Marketing | 390-315-5264 | $1,786 | 1 | n/a | n/a | not scored | | Note | Philadelphia and San Diego lead campaigns, $1,413 for 0 primary conversions since Nov 1; 19 keywords at QS 1 to 3 | n/a |
| none | Jupiter Boat Supply, Straightline Fence (search removed, LSA only now), Spectrum Electric | | $0 | 0 | n/a | n/a | | | Paused or out of scope | | n/a |

## Week over week (Nov 23 to 29 against Nov 16 to 22; search, PMax and display)

| Account | Spend | Clicks | CTR | CPC | Conv | CPA | Read |
|---|---|---|---|---|---|---|---|
| American Impact | $4,065 to $2,868 (-29%) | 667 to 361 | 3.1% to 4.2% | $6.09 to $7.95 | 12 to 8 | $339 to $359 | Budget cuts biting; PMax paused Nov 28 so next week is search-only |
| Filutowski Eye Institute | $2,181 to $2,092 (-4%) | 137 to 139 | 5.3% to 5.5% | $15.92 to $15.05 | 31 to 15 | $70 to $139 | Branded 15 to 5, Eye Surgery 5.5 to 3; no changes made |
| Progetto Shades | $874 to $757 (-13%) | 210 to 174 | 4.3% to 4.4% | $4.16 to $4.35 | 2 to 2 | $437 to $379 | Flat and off target |
| Patio Style | $636 to $932 (+47%) | 165 to 169 | 6.7% to 5.8% | $3.85 to $5.52 | 2 to 3 | $318 to $311 | The $296 increase is the two Nov 18 grill campaigns ($412 this week, 0 conversions) |
| Precision GPR | $557 to $544 (-2%) | 33 to 39 | 7.2% to 7.2% | $16.87 to $13.96 | 2 to 2 | $278 to $272 | Flat at double the October CPA |
| Florida Sealcoating | $615 to $601 (-2%) | 94 to 95 | 6.2% to 7.1% | $6.55 to $6.33 | 5 to 4 | $123 to $150 | Dave's pothole restructure Nov 23 to 26, too early to read |
| M&S Asphalt Paving | $274 to $244 (-11%) | 22 to 21 | 7.5% to 10.9% | $12.44 to $11.63 | 1 to 1 | $274 to $244 | Flat |
| The Counseling Group | $141 to $135 (-4%) | 32 to 33 | 4.8% to 4.9% | $4.40 to $4.08 | 1 to 0 | $141 to n/a | Small numbers, normal |
| Aqua Coat | $89 to $89 (0%) | 15 to 15 | 3.3% to 2.0% | $5.96 to $5.93 | 4 to 1 | $22 to $89 | Noise at 15 clicks |
| All Phase Pool Remodeling | $236 to $176 (-25%) | 31 to 27 | 7.3% to 3.8% | $7.61 to $6.51 | 4 to 2 | $59 to $88 | Holiday week |
| Rover Reno PPC | $245 to $232 (-5%) | 94 to 91 | 16.8% to 15.1% | $2.61 to $2.55 | 2 to 3 | $123 to $77 | On target |
| Quality Paralegal Services | $344 to $287 (-17%) | 98 to 83 | 5.8% to 6.1% | $3.51 to $3.45 | 9 to 10 | $38 to $29 | On target |
| Scootz | $505 to $642 (+27%) | 329 to 120 | 7.8% to 8.2% | $1.53 to $5.35 | 9 to 7 | $56 to $92 | CPC tripled the week tCPA $75 was set (Nov 20); Tom lowered it to $45 on Nov 28 |
| Affordable Critter Solutions | $69 to $69 (0%) | 15 to 21 | 7.1% to 7.6% | $4.58 to $3.28 | 6 to 4 | $11 to $17 | Flat |
| Herrell Plumbing (scope) | $1,071 to $699 (-35%) | 137 to 97 | 4.2% to 3.6% | $7.82 to $7.21 | 13 to 8 | $82 to $87 | PMax plus Search |
| REK Marketing (own) | $270 to $303 (+12%) | 25 to 27 | 2.6% to 3.1% | $10.81 to $11.22 | 0 to 0 | n/a | Zero primary conversions for four weeks |

Bid competition: auction insights are unavailable on this token. Rank-lost impression share is the proxy. Highest rank loss, 30 days: Quality Paralegal main campaign 78 percent, Progetto Shades & Blinds and Exterior 63 percent, Patio Style Outdoor Furniture 62 percent ($2 ceiling by design), Affordable Critter 61 percent, Herrell Search 66 percent, Aqua Coat 56 percent. Highest budget loss: Filutowski Brand Awareness 90 percent and Branded 87 percent, Rover Reno In-Home Euthanasia 88 percent, Patio Style Outdoor Kitchens 73 percent, American Impact Impact Windows 47 percent. Highest CPCs: American Impact Impact Windows $47 average with keywords at $91 to $161, Rover Veterinary Care (before pause) $29 to $39 on euthanasia terms, Precision GPR Concrete Scanning $27.

## Changes made in the past week (Nov 23 to Nov 30) and their impact

| Account | When | Who | What | Impact so far |
|---|---|---|---|---|
| American Impact | Nov 23 to 28 | tom@, paidads@, robbie@ | Kitchen Remodel re-enabled with $100 budget and $40 CPC ceiling (Nov 23), Impact Windows budget $300 to $200 (Nov 24), two ad groups paused (Nov 24, 28), 7 keywords paused, new K3 Financing ad group (Nov 25), 161 negatives added Nov 20 to 30, Performance Max paused Nov 28 | Search spend $2,613 to $2,181 and conversions 1 to 4 this week; Kitchen Remodel 3 conversions on $722 ($241). PMax had 4 conversions on $688 the week it was paused. Next week is the first search-only week |
| Patio Style | Nov 23 to 30 | paidads@ | Napoleon and Twin-Eagles keyword sets rebuilt three times (Nov 23, 27, 29: 73 keywords added, 29 removed, several moved from phrase to broad), keyword bids $12 to $15 set on Napoleon, Pergolas budget $25 to $10 (Nov 30) | Grill campaigns $412 this week, 0 primary conversions, 6 all-conversions (local actions). "big green egg site" $66, "napoleon grills black friday sale" $24. Pergolas 0 conversions on $767 in 30 days before the cut |
| Precision GPR | Nov 26 | sheokand003@ | One keyword re-enabled in Utility Mapping, 8 campaign assets updated, 2 ads edited | No measurable effect yet |
| Florida Sealcoating | Nov 23 to 26 | sheokand003@ | New Pothole Repair ad groups in Commercial and Residential (56 keywords), 8 removed, Commercial budget $38 to $28 to $38, Residential $30 to $40, 20 keywords paused | 4 conversions on $601 this week, in line with the prior week; pothole groups too new to judge |
| Scootz | Nov 28 | tom@ | tCPA $75 to $45, budget briefly $75 to $45 and back to $75 | tCPA $75 (Nov 20) had tripled CPC to $5.35 this week; the $45 target restores the pre-Nov 20 posture. Measure next Monday |
| Rover Reno PPC | Nov 23 | tom@ | One ad group re-enabled in In-Home Euthanasia | 3 conversions this week at $77 |
| Affordable Critter | Nov 24 | sheokand003@ | 5 keywords paused, 1 ad edited | No effect visible |
| Quality Paralegal | Nov 19 (prior week) | tom@ | "demanda por manutencion" phrase added | On target |
| Herrell Plumbing | Nov 23 | tom@ | 19 campaign negatives | Out of scope pending decision |

Earlier in November and still relevant: Dave cut Precision GPR daily budgets from $104 to $84 on Nov 6 (Location 18 to 13, GPR Scanning 15 to 10, Branded 10 to 8, Services 18 to 13, Utility Mapping 15 to 12). Tom restructured Scootz into six themed ad groups on Nov 3 and set the Rover Reno campaigns to presence-only targeting on Nov 12. Dave paused all of Rover Veterinary Care on Nov 15. Tom paused five Progetto RSAs on Nov 10.

### Worklist reconciliation (reports/ppc-worklist-2026-09-08.md and Sep 14 change lists)

Landed since Sep 14: Scootz restructure into themed groups and move to Maximize Conversions (Sep 14 deep dive 3, items 2 and 3); Patio Style brand campaign stays on its Sep 4 fix; Progetto moved to Maximize Clicks with ceilings (Sep 14 one-liner); Precision GPR budgets trimmed and Michael Phone Number action now records (10 in October). Not landed: Aqua Coat master list attachment (item 7), Florida Sealcoating competitor negatives (deep dive 5 item 1), Precision GPR "gprs" and price negatives (Sep 14 deep dive 2), Patio Style second RSAs (item 13 and deep dive one-liner), All Phase Jacksonville Orlando campaign pause (item 6), All Phase phrase negatives for leslie and pinch a penny, Counseling Group tel-tap manual test (item 10; the action records now, 5 in October and 2 in November, so the tag is alive), Filutowski scope decision.

## Deep dive 1: American Impact (974-265-3397), score 49 F, new

Context: new under the MCC since Sep 14. Three editors outside REK touched it in November: contact@57clicks.com (36 changes Nov 3 to 5), americanimpactandenergy@gmail.com (23 changes Nov 5 to 8) and Recommendations Auto-Apply is not present. REK editors: paidads@ 243, tom@ 104, robbie@ 1.

| Category | Score |
|---|---|
| Conversion Tracking | 50 |
| Wasted Spend | 30 |
| Account Structure | 55 |
| Keywords & Targeting | 40 |
| Ads & Assets | 75 |
| Bidding & Settings | 45 |

Snapshot, 30 days: ten campaigns, three enabled. Search $14,965 for 13 primary conversions ($1,151), Performance Max $6,895 for 19 ($363), LSA $686 for 7 (out of scope). October: search $15,635 for 32 ($489), PMax $8,953 for 82 ($109).

| Campaign | Status | Budget/day | Spend | Clicks | CPC | Conv | CPA | Search IS | Lost to budget |
|---|---|---|---|---|---|---|---|---|---|
| Search / Impact Windows / Orlando For Web | enabled, Max Clicks, $60 ceiling | $200 | $12,795 | 275 | $46.53 | 10 | $1,280 | 33% | 47% |
| Leads-Performance Max-1 | paused Nov 28 | $100 | $6,895 | 2,628 | $2.62 | 19 | $363 | 17% | 34% |
| AIE / Search / Bathroom Remodel | paused Nov 10 | $155 | $807 | 16 | $50.44 | 0 | n/a | 35% | 35% |
| AIE / Search / Kitchen Remodel | enabled Nov 23, Max Clicks, $40 ceiling | $100 | $722 | 35 | $20.63 | 3 | $241 | 51% | 10% |
| AIE / Search / Home Renovation | paused Nov 10 | $156 | $641 | 16 | $40.06 | 0 | n/a | 54% | 17% |

### Findings

**The Impact Windows campaign buys clicks at $47 and converts one in 27.** Average CPC $46.53, keyword CPCs of $91 ("impact window company"), $102 ("window replacement company", paused), $123, $141, $158 and $161 ("window replacement near me", paused). Ten conversions on $12,795. Zero-conversion keywords over $10 total $6,023, led by "replacement windows orlando" $705 (5 clicks), "impact resistant windows" phrase $644 (QS 2), "window replacement company orlando" $494 (paused) and "impact window contractor" $368. The converting terms are supplier and fabricator queries ("window suppliers near me" $468 for 1.3, "window fabricators near me" $477 for 0.3, "mi windows series 3540" $368 for 1), which are now negatives; the campaign's search intent is leaking toward wholesale and DIY.

**Visible zero-conversion search terms cost $4,961, and most of the worst are already fixed.** "weathertite windows reviews" $504, "windowwall orlando" $262, "commercial windows and doors near me" $219, "lowes window replacement" $168, "ply gem windows" $122, "polk county windows and doors" $99, "livingston windows" $35 and "cws aluminum windows" $34 are all negatives today (added Nov 12 to 30). Still open: "powerhrg com phone number" $172, "everlasting bath and shower" $89, "one and done bath solutions" $84, "bathremodel tech reviews" $59, "long home bathroom" $43, "guardian shield windows and doors reviews" $23, "ventanas de impacto" $46 (Spanish), "condo window replacement" $77, "vinyl replacement windows" $35, "window glass company near me" $48, "paver company orlando" $39, "wrap countertop" $30.

**Performance Max was the account's best campaign and it is paused.** October: 82 conversions at $109. November to Nov 28: 19 counted at $363, but 13 lead-form submissions between Nov 11 and 17 were recorded in all_conversions only (the action was not primary and included during that span). Counting them, PMax November is 32 conversions at $215. The pause on Nov 28 removes the account's cheapest leads while the $1,280-CPA search campaign stays on. If the pause is about lead quality (the Zoho "Appointment booked (Pre-Qualified)" upload recorded 1 in 30 days), say so in the context; if it is about cost, the numbers point the other way.

**Conversion tracking.** 20 actions. Primary and included: Calls from ads (60s), First Time Phone Call (upload), Submit lead form, two LSA lead types. "CTC Calls Phone Click" recorded 84 all-conversions but is secondary; "GET MY FREE QUOTE (Button Click)" 34 all-conversions, secondary; "Page view (homepage)" 603, secondary, correct. The 60-second call action fell from 64 in October to 22 in November, in step with the spend cuts (weekly: 18, 23, 11, 12, 5, 2, 11, 3). Enhanced conversions status: unavailable through the API on this token; check in the UI.

**Quality Score.** 56 enabled keywords at QS 1 to 3 carrying $2,418: "window replacement near me" phrase QS 3 $644, "impact resistant windows" phrase QS 2 $644 and exact QS 2 $215, "home remodel" QS 3 $303, "bathroom renovation" QS 3 $283, every impact-door exact keyword QS 2 to 3. Expected CTR is BELOW_AVERAGE on all of them; landing page is BELOW_AVERAGE on the impact windows and doors set.

**Budget whiplash.** The Impact Windows daily budget moved $832 to $406 (57clicks, Nov 5), $406 to $1,200 (client, Nov 8), $1,200 to $800 to $600 (Tom, Nov 9), $600 to $300 (Tom, Nov 13), $300 to $200 (paidads, Nov 24). Max Clicks learning restarted at each step. The campaign also ran on search partners and the display network for four days (57clicks turned both on Nov 5, Tom turned both off Nov 9) and had AI Max enabled for the same four days.

### Prepared change list

1. Agree with the client on who edits the account. Three parties changed budgets and statuses in the same week. Until that is settled, the REK changes will keep being undone.
2. Impact Windows: move from Maximize Clicks to Manual CPC or Maximize Conversions with a target. With 10 conversions a month Maximize Conversions is thin, so Manual CPC with bids capped at $25 to $30 on the exact and phrase impact keywords is the safer step. Pause "replacement windows orlando" ($705, 0), "window replacement orlando" ($316, 0) and "impact window contractor" ($368, 0); keep "impact windows orlando" exact and the hurricane and impact door exacts at lower bids.
3. Shared negative list additions, phrase: powerhrg, power home remodeling, everlasting, one and done, bathremodel, long home, guardian shield, condo, ventanas, wrap countertop, vinyl, glass company, paver, renewal by andersen. Already present, skipped: weathertite, windowwall, lowes, ply gem, polk county, livingston, cws, winchoice, lawson, mi windows, window shoppe, stevens kitchens, commercial, reviews, average cost, jalousie, suppliers, supply, fabricators, pgt, andersen, pella, window world, newsouth, champion, home depot.
4. Re-enable Performance Max at $100 a day with the Oct asset groups and the ADS-037 and ADS-040 negative lists it already carries, unless the client has said the PMax leads are bad. Confirm "Submit lead form" stays primary and included; the Nov 11 to 17 gap says someone toggled it.
5. Kitchen Remodel: 3 conversions on $722 in its first week back is the best search CPA in the account. Hold at $100 a day and watch the K3 Financing group.
6. Rebuild the two impact-door ad groups' RSAs with the keyword in headline one; QS 2 to 3 across the board is an ad relevance and landing page problem, not a bid problem.

## Deep dive 2: Patio Style (596-555-8707), score 49 F, down 17

Context applied: the client's primary conversion is Get Directions, then calls, then contact forms (protocol). The score drop is mostly category one: the account no longer counts the thing the client cares about.

| Category | Score |
|---|---|
| Conversion Tracking | 40 |
| Wasted Spend | 50 |
| Account Structure | 60 |
| Keywords & Targeting | 55 |
| Ads & Assets | 40 |
| Bidding & Settings | 55 |

| Campaign | Bidding | Budget/day | Spend | Clicks | CPC | Primary conv | All conv | Search IS | Lost to budget |
|---|---|---|---|---|---|---|---|---|---|
| PS / Search / Outdoor Furniture | Max Clicks, $2.50 ceiling | $30 | $918 | 576 | $1.59 | 3 | 377 | 18% | 20% |
| PS / Search / Pergolas & Louvered Roofs | Max Clicks | $10 (was $25 until Nov 30) | $767 | 54 | $14.20 | 0 | 34 | 24% | 42% |
| PS / Search / Outdoor Kitchens | Manual CPC | $20 | $632 | 61 | $10.36 | 3 | 18 | 13% | 73% |
| PS / Search / Brand | Max Conversions | $10 | $279 | 42 | $6.64 | 6 | 22 | 51% | 33% |
| Twin-Eagles & Delta Heat Search 18 Nov | Max Clicks | $80 | $255 | 15 | $17.00 | 0 | 1 | 36% | 44% |
| Napoleon Search 18 Nov | Manual CPC | $50 | $196 | 18 | $10.89 | 0 | 5 | 51% | 0% |

30 days: $3,049, 12 primary conversions (Calls from ads 5, Website Call Conversions 4, Thank you page 3), $254. October: $2,015 for 14 at $144.

### Findings

**Directions are secondary and excluded.** "Get directions (GTM) 11 Sep" recorded 33 and the GA4 get_directions import 33 in 30 days, both in all_conversions only, and both were already secondary on Oct 1. Google-hosted "Local actions - Directions" added 65. In the Sep 14 window directions counted as primary and the account showed 166 conversions at $12. Today the Brand campaign's Maximize Conversions strategy sees 6 conversions a month, and the account's CPA reads $254 against a client who measures showroom visits. Two outcomes: if the client changed their mind, update the protocol context and the Sep 14 note; if not, set one of the two directions actions back to primary and included (one, not both, or directions double count) and leave the other secondary.

**Four secondary actions are miscategorized as GET_DIRECTIONS**: "Phone Call Click 29/ Sep", "Send a messages landing page 29 Sep", "Send us a messages 11 Sep" and the plain "Get directions". Category drives Google's goal grouping, so a phone click filed under directions is wrong even while secondary. "Store visits" fell from 31 in October to 8.

**The two Nov 18 grill campaigns have spent $451 for 0 primary conversions in twelve days**, with Twin-Eagles on an $80 daily budget. Keyword sets were rebuilt three times (Nov 23, 27, 29), the last pass moving Napoleon terms from phrase to broad. Leaks: "big green egg site" $66, "green egg on sale" $18, "red green egg grill" $17, "small blackstone" $18 (blackstone is a negative in the Master list but that list is not attached to the grill campaigns), "blaze for grill" $13, "rockwell social grill" $14, "napoleon grills black friday sale" $24, "built in gas grill" $15. "napoleon gas grills" phrase $142 for 0. The grill campaigns carry the 128-member "Napoleon & Twin-Eagles & Delta Heat" list but not Master Negatives.

**Pergolas: $767 for 0 primary conversions.** "pergola contractor" phrase $380 (paused Nov 18), "outdoor pergola" exact QS 1 $63, "retractable pergola" QS 1 $57, "adjustable louvered pergola" $44. The ad in New Pergolas 07 Oct is POOR. The budget cut to $10 a day on Nov 30 is the right direction; the group needs a new RSA before more money.

**Outdoor Kitchens is the one non-brand campaign converting**: 3 primary on $632 ($211), "outdoor kitchen contractors" 2 on $85, "custom outdoor kitchen builder" 1 on $76. It loses 73 percent of impressions to a $20 budget while Twin-Eagles has $80 and Napoleon $50 with nothing to show. "built in outdoor kitchen" QS 1 $164 for 0 is the drag; "304 stainless steel outdoor kitchen cabinets" $33 and "modular outdoor kitchen cabinets" $11 are cabinet-supply queries.

**Ads.** 11 of 12 enabled ad groups have one RSA, the same finding as Sep 4 and Sep 14; the Pergolas RSA is POOR.

### Prepared change list

1. Decide the directions question with the client this week (attention item 3). If directions stay primary, restore one directions action to primary and included and re-score; most of this deep dive's category-one deduction disappears.
2. Recategorize the four GET_DIRECTIONS-labelled secondary actions (two as PHONE_CALL_LEAD, two as CONTACT).
3. Budgets: Twin-Eagles $80 to $30, Napoleon $50 to $25, Outdoor Kitchens $20 to $40. Attach Master Negatives to both grill campaigns. Add to the grill list, phrase: big green egg, green egg, blaze, rockwell, black friday, for sale, sale, assembly, showrooms, thor, casual kitchens, cabinets, 304, modular, stainless steel. Already present: blackstone, paradise grills. Keep azenco and struxure out of the pergola list (brands the store carries) unless the client says otherwise.
4. Pergolas: new RSA with "louvered pergola" and "pergola installation Orlando" in headlines, pause "outdoor pergola" exact and "retractable pergola" (QS 1, $120, 0), hold at $10 a day until the ad is live.
5. Second RSAs in the top four single-ad groups: Patio Furniture - Local, Outdoor Dining Sets, New Outdoor Kitchens 14 Oct, Napoleon.
6. Stop rebuilding the grill keyword sets every four days. Three rebuilds in twelve days means nothing has had a week of data.

## Deep dive 3: Progetto Shades (416-010-8247), score 51 F

Context: relaunched Sep 8 to 10 by Tom with six themed campaigns; the Sep 14 one-liner recommended Maximize Clicks with a ceiling for two weeks, then switching the converting campaign to Maximize Conversions. All six are still on Maximize Clicks eleven weeks later. Time zone America/Los_Angeles; the account targets San Diego.

| Category | Score |
|---|---|
| Conversion Tracking | 55 |
| Wasted Spend | 30 |
| Account Structure | 70 |
| Keywords & Targeting | 30 |
| Ads & Assets | 70 |
| Bidding & Settings | 55 |

| Campaign | Ceiling | Budget/day | Spend | Clicks | CPC | Conv | All conv | Lost to rank |
|---|---|---|---|---|---|---|---|---|
| Shades & Blinds | $10 | $50 | $1,519 | 419 | $3.63 | 0 | 23 | 63% |
| Shutters | $12 | $30 | $917 | 172 | $5.33 | 2 | 5 | 47% |
| Motorized & Smart | $9 | $16 | $488 | 80 | $6.10 | 0 | 1 | 53% |
| Drapery & Curtains | $12 | $12 | $373 | 61 | $6.11 | 1 | 7 | 47% |
| Exterior & Patio | $4 | $7 | $224 | 67 | $3.34 | 1 | 2 | 63% |
| Brand | $2 | $5 | $21 | 13 | $1.62 | 0 | 1 | 8% |

30 days: $3,542, 4 primary conversions (all "Contact" form), $885. October: $2,348 for 4 at $587. Daily spend is a steady $100 to $150, so the budgets are being spent; the problem is what they buy.

### Findings

**$2,782 on 41 keywords with zero primary conversions, 79 percent of spend.** "window coverings" phrase $757 (208 clicks, QS 3, 8 all-conversions from local actions), "shutters for windows" $218 (QS 2), "smart home shades" $188, "blackout curtains" exact $153 (QS 2), "window shade store" $145, "best motorized shades" $117, "patio sun shade" $106 (QS 2), "best window shades" $105, "window shutters" exact $76, "window treatment store" $74 (QS 1), "hunter douglas" $63. The one keyword with a conversion in Shades & Blinds is none; the campaign's $1,519 produced nothing counted.

**Quality Score is the account's problem.** 44 enabled keywords at QS 1 to 3 carry $1,919 (54 percent of spend). All 44 report landing page experience BELOW_AVERAGE and 40 report expected CTR BELOW_AVERAGE. That is a site and ad relevance finding, not a bid finding; a $10 ceiling cannot fix it. Rank-lost share of 47 to 63 percent on every non-brand campaign follows from the same cause.

**Mobile: $3,309 of $3,542 for 3 conversions.** Desktop $151 for 1. For a custom window treatment showroom the mobile share is plausible, but with a BELOW_AVERAGE landing page on every keyword, a mobile bid adjustment of -30 percent (Maximize Clicks accepts device adjustments) is the one lever that acts this week.

**Conversion tracking.** "Contact" (web form) is the only primary action recording: 4. "Call ((858) 338-1678)" is primary but excluded from Conversions and recorded 0 in 30 days (1 in October); "Calls from ads" primary and included, 0 in 30 days (1 in October); "Clicks to call" (Google hosted) 1. Three call paths and one call in 60 days for a showroom business is a tracking question before it is a demand question: test the website call action and confirm the call asset number is live. "Lead form website" (GA4) is secondary and last fired Oct 3. "YouTube channel subscriptions" and "YouTube follow-on views" are primary and included; set them secondary.

**Search terms.** Visible zero-conversion terms $2,015 on 330 terms, almost all on-theme (shutters, blinds, curtains), which confirms the leak is conversion rate, not relevance. Off-theme: "macy's curtains and valances" $9, "chrisdowa curtains" $8, "the blind and shutter pros" $11, "shutter guys escondido" $7, "smartwings" and "ryse smart shades" (DIY motor brands) $14, "how much are window shutters" and three "cost" variants $55, "curtains for living room" and "curtains for bedroom" $20, "sheer curtains" $9, "bohemian window coverings" $8.

### Prepared change list

1. Pause the eleven zero-conversion keywords above $60 in Shades & Blinds, Motorized and Drapery ($1,844 in 30 days). Keep "shutter store" ($491, 1), "drapery near me" ($139, 1), "patio shades" (the one converting term) and the exact brand set.
2. Cut Shades & Blinds from $50 to $20 a day and move $20 to Shutters, the only campaign with two conversions. Total daily stays near $120.
3. Mobile bid adjustment -30 percent on the five non-brand campaigns until the landing pages are fixed.
4. Negatives to iLP - Global Negatives, phrase: macy's, macys, chrisdowa, smartwings, ryse, shutter guys, blind and shutter pros, how much, living room, bedroom, bohemian, sheer, bluetooth, panel track, makers, escondido. Already present, skipped: ikea, amazon, walmart, home depot, lowes, target, wayfair, diy, curtains (note: "curtains" as a negative already exists and conflicts with the Drapery & Curtains campaign; check its match type and scope before adding more).
5. Landing pages: every QS 1 to 3 keyword reports BELOW_AVERAGE landing page. Send the campaign-level URLs to the web team with the keyword list; this is the finding that moves the score.
6. Conversion actions: set the two YouTube actions secondary; manual test of the (858) website call action and the call asset; set "Call ((858) 338-1678)" to included if it fires.
7. Hold on Maximize Conversions. Four conversions a month cannot train it. Revisit when any campaign has 15 in 30 days.

## Deep dive 4: Precision GPR (554-113-4760), score 54 F, up 4

Context applied: under active cleanup since Aug; monthly budget $2,500, Tom will accept more if conversions hold; judge on CPA. October (Oct 1 to 30 in this run's data): $3,064 for 24 conversions at $128. November window (Oct 31 to Nov 29): $2,385 for 10 at $239. Spend is down 22 percent and CPA is up 87 percent. By Tom's rule the month is not flagged for overspend, but conversions fell by more than half, so it is flagged on outcome.

| Category | Score |
|---|---|
| Conversion Tracking | 55 |
| Wasted Spend | 40 |
| Account Structure | 55 |
| Keywords & Targeting | 45 |
| Ads & Assets | 85 |
| Bidding & Settings | 40 |

| Campaign | Budget/day (Nov 6) | Spend | Clicks | CPC | Conv | CPA | October conv | Lost to budget |
|---|---|---|---|---|---|---|---|---|
| LP Search - Concrete Scanning | $18 | $511 | 19 | $26.89 | 1 | $511 | 3.5 | 18% |
| LP Search - Services | $13 (was $18) | $443 | 27 | $16.41 | 1 | $443 | 5 | 35% |
| LP Search - Utility Mapping | $12 (was $15) | $395 | 30 | $13.17 | 1 | $395 | 3.5 | 31% |
| LP Search - GPR Scanning | $10 (was $15) | $334 | 27 | $12.37 | 2 | $167 | 3 | 47% |
| LP Search - Location | $13 (was $18) | $289 | 15 | $19.27 | 1 | $289 | 2 | 13% |
| LP Branded | $8 (was $10) | $288 | 29 | $9.93 | 1 | $288 | 2.5 | 45% |
| LP DSA - All Pages | $10 | $124 | 21 | $5.90 | 3 | $41 | 4.5 | 25% |

### Findings

**Conversions by action, October to November**: lp_contact_form 8 to 4, Michael Phone Number (305) 10 to 2, Calls from ads 5 to 2, Calls from Smart Campaign Ads 1 to 2. The (305) and (786) website call actions that were silent on Sep 14 now record (10 and 0; the (786) one is still zero, test it). Nothing suggests a tag break; the drop is spread across actions and campaigns.

**"gprs" is still not a negative and cost $271 this month**: "gprs tampa" $71, "gprs orlando" $50, "gprs service" $26, "gprs" $46, "gprs florida" $27, "gprs scanning" $20, "gprs locations" $19, "gprsinc com" $12. GPRS is a national competitor, so some of this may be a deliberate conquest play; "gprs concrete scanning" phrase is a live keyword ($168, 1 conversion) and Dave added "gprs scanning" as a positive on Nov 15. If it is conquest, keep the service terms and exclude the navigational ones: gprsinc, gprs locations, gprs tampa, gprs orlando, gprs florida. If not, add "gprs" phrase to LP NKWs. Either way it has been open since Sep 4.

**The $1,355 of zero-conversion keywords is concentrated in three phrase terms**: "Underground Utility Survey" $335 (23 clicks, QS 4, same keyword flagged Sep 14 at $240), "Ground Scanning Services" $240 and "Concrete Scanning" $235 (9 clicks at $26). "ground penetrating radar surveys" $98 and "Underground Scanning Services" $96 add to it. DSA - All Pages, which Sep 4 proposed pausing, is the account's cheapest campaign this month (3 conversions, $41), so that item is withdrawn; Location ($289, 1) stays on the list.

**Other leaks, $150**: equipment and DIY ("rebar finder" $33, "gepard gpr 3d" $18, "subsite locator" $17, "ditch witch cable locator" $11, "underground sonar detector" $6, "post tension slab x ray" $16), 811 and locate services ("1 800 dig" $18, "sunshine dig" $17, "mygeorgia811" $20, "utility marking" $24), and the Branded campaign matching generic queries ("underground contractors near me" $27, "ultrasonic tomography" $16, "ground penetrating radar gpr" $16, "structural engineer" $9). "811" and "ditch witch" are already negatives; the rest are new.

**Bidding.** Seven campaigns on Maximize Conversions with 1 to 3 conversions each in 30 days, unchanged finding. Consolidating Services, Utility Mapping and Location into one campaign would give the strategy 3 conversions a month instead of 1 each; still thin, but less so.

### Prepared change list

1. LP NKWs additions, phrase: rebar, rebar finder, gepard, subsite, sonar, detector, post tension, x ray, tomography, mygeorgia811, 1 800 dig, sunshine dig, utility marking, marking, underground contractors, structural engineer, for sale, price, gs9000, em locator. Already present, skipped: 811, ditch witch, equipment, rental, low cost, before you dig, utility locator. Decide the gprs question (above) before adding gprs.
2. Branded: exact and phrase brand only; add phrase negatives contractors, engineer, tomography, radar to the Branded campaign.
3. Cap or pause "Underground Utility Survey" ($575 for 1 conversion across Sep and Nov), "Ground Scanning Services" and "Concrete Scanning" phrase; keep the exact variants.
4. Pause Location ($289, 1) and fold its two "near me" groups into Services.
5. Test the (786) website call action, still zero.
6. Hold budgets where Dave set them Nov 6 ($84 a day, $2,520 a month). The cuts are on plan; the conversion drop is the thing to watch next Monday.

## Filutowski Eye Institute (192-870-7876): scope note, 42 F, unchanged

No REK user in 30 days of change history, in fact no changes at all in November. Spend halved since the Sep 14 window ($17,496 to $9,494) because the Brand Awareness budget is $211 a day today against $430 then; that change predates Nov 1. The structure problems are unchanged: "lasik treatment cost" broad is $4,567 (48 percent of spend) and matches competitor clinics ("florida eye clinic altamonte" $145, "tomoka eye" $146 across three variants, "mid florida eye center" $72, "dr coan" $61, "advanced eye care sanford" $64, "premier eye care" $58, "volusia eye" $46, "lake eye" $31, "millennium eye" $30); 18 hidden Universal Analytics goals are still primary and included; YouTube follow-on views still primary; every one of the five ad groups has a single RSA and the Branded RSA is POOR. New this run: all five campaigns are BUDGET_CONSTRAINED, Branded loses 87 percent of impressions at a $28 CPA while Brand Awareness converts at $150 with 90 percent lost to budget; fourteen paused cataract ads are DISAPPROVED for DESTINATION_NOT_WORKING. Some competitor-name searches convert here ("garay eye care" 2, "todd fleming md" 1, "dr sheridan clermont" 1, "florida eye clinic curry ford" 1), so the Sep 14 competitor negative list should exclude garay, fleming, sheridan and curry ford if it is ever applied. Enhanced conversions status: unavailable through the API; the Sep 14 note said ON, which for a medical practice should be off without a BAA. The Sep 14 prepared change list stands. Tom: engaged, audit-only, or linked only.

## No action needed this week (one-liners)

- **M&S Asphalt Paving (57 F):** reactivated in October with three Manual CPC campaigns, no changes since. Paving - Volusia carries the account (5 conversions, $152); Paving - Orlando Metro $284 for 0 and Sealcoating & Repairs $9. Two "Calls from ads" actions are both primary (one ONE_PER_CLICK, one MANY_PER_CLICK), a double-count risk; keep one. Seven of eight ad groups have one RSA. New negatives, phrase: resin, pervious, painting, masci, james asphalt, manchester, blacktop, minimum, 1000 sq ft, sealed, paving llc. Already present: how thick, temperature, tile, allstate, does asphalt, average cost, belgium block. Due for a first deep dive next Monday.
- **Rover Reno PPC (63 D):** new Reno, Nevada account, 19 conversions at $51, on target. Every one of seven ad groups has one RSA and the Competitors RSA is POOR; the Brand ad is APPROVED_LIMITED for PHONE_NUMBER_IN_AD_TEXT. The old Leads-Search-1 campaign ($44 CPA) was paused Nov 9 in favor of the themed set. The 35-member "negative keywords" list is attached only to the paused campaign; attach it to the four live ones. New negatives: banfield, peaceful crossings, when to, signs, put to sleep. Already present: vca, spca, reviews, mount rose animal. In-Home Euthanasia loses 88 percent to a $19 budget at $45 a conversion; a client ask for $30 a day is justified.
- **Quality Paralegal Services (63 D, on target):** 42 conversions at $31. Health findings only: the top ad group's RSA is POOR and four of five groups have one RSA; 76 percent of spend is broad; one ad is DISAPPROVED (paused) for GOVERNMENT_DOCUMENTS_AND_OFFICIAL_SERVICES. The main converting keyword is "family law attorney near me" broad (QS 1, $337, 13 conversions) for a non-lawyer paralegal service; Google's legal-services rules and Florida UPL rules both make attorney and lawyer terms a compliance check, not just a QS one. "attorney" and "lawyer" are already negatives in the Tier 1 list, which the broad keyword bypasses. New negatives: denuncia, cargos, free notary, bradenton, hillsborough, civil law, full custody.
- **Florida Sealcoating (64 D):** 18 conversions at $138 against October's 31 at $108. Daily budgets total $98 ($2,940 a month), on the $3,000 plan; weekend spend is $5 a day by schedule. The Sep 14 competitor and supplier negatives are still missing: "gem seal orlando" $28 this week again, plus "all asphalt services" $45, "stripe it rite" $17, "streamline paving" $10, "parking lot pros" $8, "g force" $5, "advanced asphalt" $11, "central florida blacktop" $12, "asphalt companies pensacola" $14, "1 800 asphalt" $15, "repaint parking lot lines" $33. Already present: seal master, dmi paving, garcia civil, b & r parking lot, costello, diy, pavers, paint. New: gem seal, ppg, absolute asphalt, seal right, martin paving, kennedy, american asphalt, all asphalt, stripe it rite, streamline, parking lot pros, g force, advanced asphalt, blacktop specialist, millings, cold mix, who sells, hot patch, repaint, pensacola, 1 800 asphalt, cosmonaut, collegiate. "Call (1-8-333-PAVEIT)" still zero in 60 days; test or remove. Dave's Nov 23 to 26 pothole restructure measures next week. Due for deep dive next Monday.
- **The Counseling Group (65 D):** $581 at $26 a day on plan, 2 form conversions, 0 "Calls from ads" since Oct 7 (1 in October). The tel-tap action is alive (5 in October, 2 in November) so the Sep worklist test is closed; the open test is the call asset. Informational queries at $4 each: "how can i get over depression", "how do i fight depression", "how do you treat anxiety", "escitaloprám 5 mg", "ect therapy" ($8), "lavender for depression", "hand reflexology for anxiety", "5 senses for anxiety". New negatives, phrase: ect, escitalopram, lavender, reflexology, workshop, imago, support groups, 5 senses, homework, medicine, treatments, types, how much, emergency, premarital, pre marital; exact: hedy schleifer, janice boes, kelly walker, john gallagher, christine whittaker, restored purpose. Already present: how to, what is, what does, antidepressant, supplements, medication, psychiatrist, patrick gorman, stan tatkin, support group, postpartum, low cost. None of the proposals blocks a relevant query. Enhanced conversions: API field unavailable this run; confirm OFF in the UI (healthcare, no BAA). Due for deep dive next Monday.
- **Aqua Coat (69 D):** 12 conversions at $36, steady. The 248-member "Master Negative Lisst" is still attached only to the paused "Aqua Coat | Search" campaign, open since Sep 4; the live campaign runs on 89 campaign and 36 ad-group negatives. Pool Equipment group still live ("swimming pool equipment" $58, "pool cleaning equipment" $14, 0 conversions; "pool equipment installers near me" did convert once). New negatives: fresh finish, mr pool, aqua custom, aqua wizard, holloway, red rhino, pool rails, rails, scp, handrail, aqua dreams, pcs pools, aqua pools, equipment. Already present: pinch a penny, wholesale, supplies, repair kit, leak detection, pool heater.
- **All Phase Pool Remodeling (70 C):** 14 conversions at $60, flat with October. Brand term is $268 of $841 inside non-brand groups, down from 62 percent in Sep. "Call ((888) 714-7665)" recorded 4 in October and 0 in November; "Phone Calls 60s+" still zero; test both. "pinch a penny" exists as an exact negative only, so "pinch a penny kirkman", "lake mary", "altamonte springs", "mount dora" cost $39; change it to phrase. Same for "leslie's" (exact long form only). New: pipepoxy, atlas pools, aqua pools, general contractors, pool services, cleaners, coatings. Dave swapped 9 keywords for phrase versions Nov 10.
- **Scootz (71 C, up 13):** Tom's Nov 3 restructure (Brand, Disney, Universal, Orlando Generic, ECV and Wheelchair, Folding and Portable, plus a Brand - Legacy group still enabled with three ads) and the move to Maximize Conversions landed. 35 conversions at $64; October 31 at $48. The tCPA $75 set Nov 20 tripled CPC this week; Tom reset it to $45 on Nov 28, measure next Monday. The GA4 form_submit action is still secondary and has recorded nothing in 60 days; Booqable Purchases (29) and Calls from ads (6) carry the account. Competitor terms convert here ("gold mobility scooters orlando" 1, "scooterbug orlando florida" 1), so no competitor negatives proposed. Six of seven groups have one RSA; the Brand - Legacy group can be paused now that Brand has its own group. Budget $75 a day was set by the client (justin.mccarthy088@gmail.com) Nov 8.
- **Affordable Critter Solutions (78 C):** 19 conversions at $16, best in the fleet. $10 a day losing 28 percent to budget; the $15 ask from Sep stands. Eleven paused campaigns still there. "Contact Us (Default Google Ads Profile)" is a Universal Analytics goal still primary and included; set secondary.
- **Rover Veterinary Care:** paused Nov 15, see attention item 5. Before the pause: $1,550 for 10 conversions at $155; "dog dementia when to put down" $74 and "lap of love palm beach reviews" $19 were the leaks. The Sep 14 change list is moot while paused.
- **REK Marketing (own account):** Philadelphia and San Diego lead campaigns launched Nov 2, $1,413 for 0 primary conversions in four weeks (1 GBP Free Read on the paused GBP campaign). 19 keywords at QS 1 to 3 including "website design company" QS 1. Not a client, for the record.
- **Color Masters:** new under the MCC; three REK-built search campaigns spent $1,019 in October (Residential Painting $988) and have been paused since before Nov 1. Report as paused; no change list until it restarts.
- **All Phase Jacksonville:** "Orlando" campaign ENABLED and NOT_ELIGIBLE, zero spend, worklist item 6 still open. LSA paused.
- **Straightline Fence:** the search campaign with the COMPROMISED_SITE disapproval is gone (removed); only the LSA campaign remains, out of scope.
- **Jupiter Boat Supply, Spectrum Electric:** no enabled campaigns, nothing to do.

Out of scope, for the record only: LSA spend in the window: American Impact Windows & Doors LSA $3,158, Straightline Fence $2,137 (paused Nov 2 by Robbie, serving again), Byers Fence (LSA) $1,700, Citrus Sanford $1,572 and St. Pete $1,166 (both LSA campaigns paused, replaced by client-run PMax), American Impact LSA $686, Herrell LSA $500 (paused), Roeling Green Lawns $321, All Phase Orlando LSA $307, Color Masters LSA $36. ABC Pressure Wash, Statewide Home Remodeling, ProShield and Spectrum Electric spent nothing.

## Optimization opportunities (fleet)

New negatives, deduped against live shared lists and campaign negatives, by account: American Impact (deep dive 1 item 3), Patio Style (deep dive 2 item 3), Progetto Shades (deep dive 3 item 4), Precision GPR (deep dive 4 item 1), Florida Sealcoating, Counseling Group, Aqua Coat, All Phase, M&S, Rover Reno, Quality Paralegal (one-liners above). Dropped as already present are listed next to each. Flagged conflicts: Progetto's existing "curtains" negative versus the Drapery & Curtains campaign; Precision GPR's "gprs" depends on whether conquest is intended; Patio Style's azenco and struxure are brands the store carries.

New keywords to add: American Impact exact "impact windows orlando" is live and should get the budget the broad-intent phrases are burning; Patio Style exact "outdoor kitchen orlando" (1 conversion on $54 this week, matched through phrase); Scootz phrase "scooter rental in orlando for disney" (2 conversions on $7); Rover Reno exact "at home euthanasia reno" variants already present and converting; Quality Paralegal exact "paralegal en español" (2 conversions on $4); Aqua Coat exact "pool heater near me" (1 on $7); Florida Sealcoating exact "commercial driveway contractor" (1 on $26).

Bid and budget adjustments: American Impact Impact Windows off Maximize Clicks and onto capped Manual CPC, PMax back on; Patio Style Twin-Eagles $80 to $30, Napoleon $50 to $25, Outdoor Kitchens $20 to $40; Progetto Shades & Blinds $50 to $20 with $20 to Shutters and a -30 percent mobile adjustment; Precision GPR hold Dave's Nov 6 budgets; Rover Reno In-Home Euthanasia $19 to $30 (client ask); Affordable Critter $10 to $15 (client ask, carried from Sep); Scootz hold tCPA $45 for a week before judging.

Competitive read (rank-lost share as the proxy): Quality Paralegal loses 78 percent to rank on its main campaign and still converts at $31, so it is winning the auctions it enters cheaply; Progetto's 47 to 63 percent rank loss is a Quality Score story (landing page), not an auction one; Rover Reno is budget-limited, not rank-limited (1 to 8 percent rank loss); American Impact Impact Windows loses 21 percent to rank and 47 percent to budget at $47 a click, which means the auction is simply expensive and the fix is intent, not bids; Filutowski loses almost nothing to rank and 79 to 90 percent to budget everywhere, so the budgets are pointed at the wrong campaigns.

## Prioritized weekly action plan

1. **Critical, Tom today: American Impact ownership.** Agree who edits the account (REK, 57clicks, the client). Then deep dive 1 items 2 to 4: Impact Windows off Maximize Clicks with capped bids and the three zero-conversion phrase keywords paused; PMax back on at $100 a day unless the client has rejected its leads; confirm "Submit lead form" stays primary.
2. **Critical, Tom with the client: Patio Style directions.** Confirm whether Get Directions is still the primary conversion. If yes, restore one directions action to primary and included. Then cut the two grill budgets, raise Outdoor Kitchens, attach Master Negatives to the grill campaigns, stop the four-day keyword rebuilds.
3. **Critical, REK: Progetto Shades.** Pause the eleven zero-conversion keywords over $60, Shades & Blinds $50 to $20, mobile -30 percent, send the QS 1 to 3 keyword list and landing URLs to the web team. Test the (858) call action.
4. **Critical, REK: Precision GPR.** Decide the gprs question, add the 20 new negatives, cap or pause the three big zero-conversion phrase keywords, pause Location. Test the (786) website call action. Hold budgets.
5. **High, Tom: scope decisions.** Herrell Plumbing (Tom is clearly managing it), Citrus Sanford and St. Pete PMax (client-run), Filutowski (eleven weeks open). Also confirm the Rover Veterinary Care pause is intended. Each needs one line in the protocol's Known account context.
6. **High, REK: Florida Sealcoating** competitor and supplier negatives (third report in a row), PAVEIT call action test.
7. **Medium, REK: M&S Asphalt** duplicate call action, second RSAs, Orlando Metro review; **Rover Reno** attach the negative list, second RSAs, fix the POOR Competitors RSA and the phone number in the Brand ad; **Quality Paralegal** POOR RSA and the attorney-keyword compliance check.
8. **Medium, REK: Aqua Coat** attach the master list (fourth report), pause Pool Equipment; **Counseling Group** call asset test and the informational negatives; **All Phase** convert "pinch a penny" and "leslie" to phrase, test the two zero call actions.
9. **Low: Scootz** pause Brand - Legacy group, measure tCPA $45; **Affordable Critter** UA goal to secondary, budget ask; **All Phase Jacksonville** pause the Orlando campaign (item 6, third report).

## Rotation

Deep-dived this run: American Impact, Patio Style, Progetto Shades, Precision GPR. Due next Monday: Florida Sealcoating, The Counseling Group, Aqua Coat (all three carried since Sep 14), M&S Asphalt Paving and Rover Reno PPC (first deep dives). The week after: Quality Paralegal Services, Scootz, All Phase Pool Remodeling, Affordable Critter Solutions.

## Data notes

- Account discovery returned 34 client accounts. Compare next week against this run's list.
- The google-ads client library in the cloud container (version 35.1.0) supports API v23 to v26; tools/gaql.py was run with GOOGLE_ADS_API_VERSION=v26. Three v22 field names are gone in v26: campaign.start_date and end_date (now start_date_time, end_date_time), campaign.maximize_clicks (now campaign.target_spend), and customer.conversion_tracking_setting.enhanced_conversions_for_leads_enabled, which returned "unrecognized field" in every variant tried. Enhanced conversions status is therefore unavailable from the API this run for every account; check the healthcare accounts (Counseling Group, Filutowski) in the UI.
- Recommendation impact and keyword detail fields also returned "unrecognized field" on this token; only recommendation type and campaign were pulled.
- Change history was pulled from Nov 1 (the API allows 30 days). Conversion action edits are not included in change history, which is why the Patio Style directions demotion and the American Impact lead-form gap cannot be dated or attributed.
- Search-term tables use Google's visible terms only. Confirmed waste is a floor. Patio Style's visible terms cover 56 percent of search spend, Precision GPR 41 percent, American Impact 46 percent, Progetto 57 percent.
- Quality Score is reported only for keywords with enough recent impressions; "n/a" was treated as unknown.
- "October" in the month-over-month comparisons is Oct 1 to Oct 30, so it excludes Oct 31, which falls in the 30-day window.
- Score deltas are against Sep 14 because no report exists between Sep 14 and today. Week-over-week metrics are Nov 23 to 29 against Nov 16 to 22.
- The credential file was written with mode 600, read only by the google-ads client, and deleted before this report was written. No value from it appears anywhere in the session output.
