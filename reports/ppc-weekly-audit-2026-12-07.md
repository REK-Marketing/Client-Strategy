# PPC Weekly Audit - 2026-12-07 (Google Ads fleet)

Run: Monday Dec 7, 2026, scheduled cloud session through tools/gaql.py (google-ads Python client, API v26) against MCC 656-695-7229. Windows: 30 days Nov 7 to Dec 6; this week Nov 30 to Dec 6; last week Nov 23 to Nov 29. Score deltas are against the Sep 14 report, the last fleet report in this repo; the intervening weeks have no report here, so a delta covers twelve weeks, not one. Auction insight metrics skipped (Basic access token). Nothing in any account was changed.

Protocol followed: docs/weekly-google-ads-audit-protocol.md. All 35 client accounts were discovered and pulled; every query succeeded, so nothing in this report is "unavailable". Deep dives: Patio Style (worst score, 23-point drop), Progetto Shades (second worst), Precision GPR (CPA doubled), Herrell Plumbing (first time scored) and All Phase Pool Remodeling (11-point drop). One-liners for the rest.

The google-ads.yaml from the Drive folder dave-ads-setup (Sep 8 version) authenticated on the first try. It was copied to the home directory with mode 600, used only by the client library, and deleted before this report was written. The installed client library no longer ships API v22, which tools/gaql.py defaults to; this run set GOOGLE_ADS_API_VERSION=v26. Three field names changed in v26 (enhanced conversions setting, campaign start and end dates, recommendation impact); the queries were adjusted and rerun.

## Attention items (read first)

1. **Nothing vanished from the MCC.** Every account in the Sep 14 report is still linked except Premium Walk-In Clinic and Premium Medication Refills, both expected absences. Nine accounts are new under the MCC since Sep 14: American Impact, American Impact Windows & Doors LSA, Color Masters, Color Masters LSA, Keegan Construction, ProShield, Quality Paralegal Services, Rover Reno PPC and All Phase Pool Remodeling (Orlando LSA).

2. **American Impact (974-265-3397) is fully paused as of Dec 3 and 4 after spending $15,489 in 30 days for 24 primary conversions ($645 each).** This account is REK-managed (Tom, Navdeep and Robbie account for 401 of 402 change events). Tom paused Bathroom and Home Renovation on Nov 10 and Performance Max on Nov 28; Robbie paused Search Impact Windows and Kitchen Remodel on Dec 3 and the LSA campaign on Dec 4. Navdeep built new ad groups and ads inside Search Impact Windows on Dec 3, hours before it was paused. Spend this week was $417 with zero conversions. The protocol has no context for this account, so the pause is reported, not judged. If the pause is a client stop, no action. If it is a rebuild, the pre-pause numbers in the one-liner below are the baseline.

3. **Patio Style (596-555-8707) is no longer counting showroom directions.** Both directions actions ("Get directions (GTM) 11 Sep" and the GA4 get_directions import) are now secondary and excluded from Conversions; on Sep 14 the GTM action was primary and included. The protocol says directions is the client's primary conversion. 70 directions were recorded in 30 days and none counted, so the account shows 10 conversions at $383 instead of about 80. Two new grill campaigns launched Nov 18 have spent $1,308 with zero conversions, and daily budgets now total $215, about $6,500 a month against $3,831 spent in the last 30 days. Deep dive 1.

4. **Progetto Shades (416-010-8247) spent $3,478 for 8 conversions ($435 each).** 45 enabled keywords sit at Quality Score 1 to 3 and carry $2,533, 73 percent of spend. "window coverings" phrase alone spent $784 for zero conversions. Every campaign is on Maximize Clicks. Deep dive 2.

5. **Precision GPR (554-113-4760) cost per conversion is $288 on $2,307**, against $138 in October and $117 in September. Spend is under the $2,500 line, so by the Nov 4 rule this is a CPA flag, not a budget flag. Deep dive 3.

6. **Citrus Landscape Solutions Sanford (661-421-1700) and St. Pete (776-474-8949) now run Performance Max pay-per-lead campaigns, $6,503 and $3,566 in 30 days.** The protocol lists Citrus x3 as LSA-only and out of scope. All edits are by mferreira@citruslandscapesolutions.com, so this looks client-run. Not scored; Tom to confirm whether REK touches these.

7. **Keegan Construction (145-989-4386): paused, pre-launch, as expected.** The inherited "Kitchen Remodeling Orlando Leads" campaign still carries its $130/day budget, its ad still lands on keeganconstructionfl.com, there are 26 enabled keywords and zero negatives, and Kaizen's login added 275 keywords on Nov 11 before the handover. No REK change has landed yet, which is fine four days after the Dec 3 start, but the $130/day has to be cut to plan before anyone enables it.

8. **REK Marketing (390-315-5264), REK's own account, spent $1,406 in 30 days with zero conversions** on the Philadelphia and San Diego web design campaigns and the GBP Verification campaign. Internal, but it is the only account in the fleet with no recorded conversion on any of its 10 primary actions. Manual trigger test on the Philadelphia form and call actions recommended before concluding the tags are broken.

9. **Straightline Fence And Supply (550-094-8786) no longer has a search campaign.** Only the LSA campaign remains (ENABLED, $2,030 in 30 days). The Sep 14 COMPROMISED_SITE item is closed by removal. The account is now LSA-only and out of scope.

## Coverage

| Platform | Accounts visible | Scored | Notes |
|---|---|---|---|
| Google Ads | 35 client accounts, 1 manager | 16 | Excluded: 11 LSA-only accounts (Citrus x3 now carry client-run PMax, see item 6), Byers Fence x2 (not REK PPC). Not scorable: American Impact (paused Dec 3), Keegan and Color Masters (pre-launch, paused), ProShield (search and PMax paused, LSA only), Jupiter Boat Supply (paused), All Phase Jacksonville (search campaign paused). Filutowski is scored but its REK scope is still unconfirmed. |

Search, Performance Max and Display spend in the 30-day window: $26,801 across the 15 REK-managed scored accounts (including REK's own $1,406), plus $9,484 at Filutowski Eye Institute and $15,489 at American Impact. Local Services campaigns are excluded from every figure in this report.

## Fleet table (worst first)

REK Health Score (A 90+, B 80 to 89, C 70 to 79, D 60 to 69, F below 60). Delta is against Sep 14. Waste is confirmed irrelevant spend visible in search terms over 30 days, a floor. Status: Critical, Needs attention, On target.

| Rank | Account | ID | 30d spend | Primary conv | CPA | Score | Grade | Delta | Status | Top finding | Waste/mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Patio Style | 596-555-8707 | $3,831 | 10 | $383 | 43 | F | -23 | Critical | Directions actions demoted to secondary; two grill campaigns $1,308 with 0 conversions; budgets $215/day | $340 |
| 2 | REK Marketing (internal) | 390-315-5264 | $1,406 | 0 | n/a | 45 | F | new | Critical | Zero conversions on 10 primary actions; 16 zero-conversion keywords carry $1,363 | $135 |
| 3 | Progetto Shades | 416-010-8247 | $3,478 | 8 | $435 | 46 | F | new | Critical | 45 keywords at QS 1 to 3 carry 73% of spend; all campaigns on Maximize Clicks | $65 |
| 4 | Precision GPR | 554-113-4760 | $2,307 | 8 | $288 | 47 | F | -3 | Critical | CPA doubled since October; $1,579 on 19 zero-conversion keywords; "gprs" competitor terms not in the negative list | $255 |
| 5 | Filutowski Eye Institute | 192-870-7876 | $9,484 | 100 | $95 | 52 | F | +10 | Needs attention (scope) | "lasik treatment cost" broad still $4,517 with $168 of visible spend on LASIK terms; Enhanced Conversions ON at a medical practice | $664 |
| 6 | Florida Sealcoating | 168-852-7101 | $2,762 | 22 | $126 | 60 | D | -3 | Needs attention | CPA $78 to $126 since September; $1,259 on 19 zero-conversion keywords; 11 of 11 ad groups one RSA | $180 |
| 7 | Herrell Plumbing | 113-422-7395 | $3,593 | 37 | $97 | 60 | D | new | Needs attention | Search campaign $1,013 for 7 conversions ($145) with QS 1 on "plumber near me"; PMax does the work at $86 | $130 |
| 8 | Rover Veterinary Care | 750-667-5721 | $1,340 | 9 | $149 | 60 | D | -1 | Needs attention | Dark Nov 15 to Nov 29 (Manoj paused, Tom re-enabled); $601 on 14 zero-conversion keywords | $25 |
| 9 | The Counseling Group | 657-069-3617 | $561 | 2 | $280 | 60 | D | -6 | Needs attention | 10 zero-conversion keywords carry $352 of $561; tel-tap action still secondary, 1 in 30 days | $44 |
| 10 | All Phase Pool Remodeling | 103-111-7688 | $836 | 13 | $64 | 61 | D | -11 | Needs attention | CPA $26 to $64; "All Phase - Brand" ENABLED but NOT_ELIGIBLE (ad groups paused); Pinch A Penny terms | $62 |
| 11 | Aqua Coat Pool Plastering | 285-714-0527 | $461 | 9 | $51 | 61 | D | -3 | Needs attention | 248-member master list still attached only to the paused campaign; pool equipment keywords $107 | $158 |
| 12 | M&S Asphalt Paving | 827-724-4095 | $1,085 | 4 | $271 | 61 | D | new | Needs attention | Two "Calls from ads" actions both primary, two call actions categorized as lead forms; info queries | $100 |
| 13 | Rover Reno PPC | 961-477-3743 | $1,024 | 19 | $54 | 63 | D | new | On target | In-Home Euthanasia loses 86% of impressions to a $19/day budget at $49 CPA; negative list attached only to the paused campaign | $75 |
| 14 | Quality Paralegal Services | 447-153-2607 | $1,365 | 48 | $28 | 68 | D | new | On target | Healthy; 74% broad spend converting; 5 of 5 ad groups one RSA | $36 |
| 15 | Scootz | 185-574-5478 | $2,459 | 46 | $53 | 69 | D | +11 | On target | Moved to Maximize Conversions; Booqable purchases counting; 7 of 7 ad groups one RSA | $41 |
| 16 | Affordable Critter Solutions | 227-108-4521 | $293 | 16 | $18 | 76 | C | 0 | On target | Clean; $10/day losing 32% to budget at an $18 CPA | none confirmed |
| none | American Impact | 974-265-3397 | $15,489 | 24 | $645 | n/a | paused | new | Critical (confirm) | All campaigns paused Dec 3 and 4. See attention item 2 | n/a |
| none | Keegan Construction | 145-989-4386 | $0 | 0 | n/a | n/a | pre-launch | new | Watch | Inherited $130/day campaign paused; rebuild not started. See attention item 7 | n/a |
| none | Color Masters | 426-092-9847 | $0 | 0 | n/a | n/a | pre-launch | new | Watch | Three REK-built search campaigns (Residential, Commercial, Brand) paused, budgets $45, $25, $8 | n/a |
| none | ProShield | 771-172-8482 | $0 | 0 | n/a | n/a | paused | new | Watch | Search and PMax paused; LSA campaign LIMITED with $0 spend; all edits by the client login | n/a |
| none | Citrus Landscape Sanford, St. Pete | 661-421-1700, 776-474-8949 | $6,503, $3,566 | 62, 29 | $105, $123 | n/a | scope | new | Confirm scope | Client-run PMax pay-per-lead. See attention item 6 | n/a |
| none | Jupiter Boat Supply, All Phase Jacksonville (search), Byers Fence | | $0, $0, $1,249 | | | n/a | paused or excluded | | | Byers search and PMax paused Nov; not REK PPC | n/a |

## Week over week (Nov 30 to Dec 6 against Nov 23 to Nov 29, search, PMax and display only)

| Account | Spend | Clicks | CTR | CPC | Conv | CPA | Read |
|---|---|---|---|---|---|---|---|
| Filutowski Eye Institute | $2,092 to $2,943 (+41%) | 139 to 197 | 5.5% to 5.4% | $15.05 to $14.94 | 18 to 23 | $116 to $128 | Budgets edited Dec 5 and Dec 7 (change_status, no change_event, so Editor or UI by Accalia) |
| Patio Style | $932 to $1,432 (+54%) | 169 to 228 | 5.8% to 5.6% | $5.52 to $6.28 | 3 to 3 | $311 to $477 | Off target. New Pergolas campaign Dec 2; Twin-Eagles $80/day |
| Herrell Plumbing | $699 to $1,064 (+52%) | 97 to 108 | 3.6% to 3.3% | $7.21 to $9.86 | 8 to 9 | $87 to $118 | CPC up 37%; PMax carries the week |
| Florida Sealcoating | $601 to $813 (+35%) | 95 to 102 | 7.1% to 6.9% | $6.33 to $7.97 | 5 to 5 | $120 to $163 | Off target this week; Tom changed the Residential budget Dec 1 (now $50/day) |
| Progetto Shades | $757 to $783 (+3%) | 174 to 176 | 4.4% to 4.5% | $4.35 to $4.45 | 5 to 1 | $151 to $783 | Off target |
| Precision GPR | $544 to $673 (+24%) | 39 to 56 | 7.2% to 6.8% | $13.96 to $12.02 | 2 to 4 | $272 to $168 | Better week, still far above the $138 October CPA |
| Scootz | $642 to $589 (-8%) | 120 to 124 | 8.2% to 7.2% | $5.35 to $4.75 | 8 to 13 | $80 to $45 | On target |
| Quality Paralegal Services | $287 to $402 (+40%) | 83 to 119 | 6.1% to 7.0% | $3.45 to $3.38 | 10 to 15 | $29 to $27 | On target |
| Rover Veterinary Care | $0 to $400 | 0 to 45 | n/a to 10.3% | n/a to $8.88 | 0 to 4 | n/a to $100 | Re-enabled Nov 30 after two dark weeks |
| Rover Reno PPC | $232 to $247 (+6%) | 91 to 80 | 15.1% to 14.4% | $2.55 to $3.09 | 3.5 to 3.5 | $66 to $71 | Flat |
| M&S Asphalt Paving | $244 to $239 (-2%) | 21 to 19 | 10.9% to 5.6% | $11.63 to $12.56 | 1 to 1 | $244 to $239 | Flat, thin |
| All Phase Pool Remodeling | $176 to $186 (+6%) | 27 to 17 | 3.8% to 2.4% | $6.51 to $10.97 | 2 to 2 | $88 to $93 | CPC up 68% on fewer clicks |
| The Counseling Group | $135 to $167 (+24%) | 33 to 39 | 4.9% to 5.0% | $4.08 to $4.28 | 0 to 1 | n/a to $167 | Small numbers, normal here |
| Aqua Coat | $89 to $143 (+61%) | 15 to 26 | 2.0% to 5.8% | $5.93 to $5.50 | 1 to 1 | $89 to $143 | Small numbers |
| REK Marketing | $303 to $167 (-45%) | 27 to 15 | 3.1% to 2.2% | $11.22 to $11.13 | 0 to 0 | n/a | San Diego paused; Philadelphia still 0 conversions |
| Affordable Critter Solutions | $69 to $54 (-22%) | 21 to 15 | 7.6% to 7.4% | $3.28 to $3.60 | 4 to 2 | $17 to $27 | Flat |
| American Impact | $2,868 to $417 (-85%) | 361 to 15 | 4.2% to 2.3% | $7.95 to $27.83 | 8 to 0 | $359 to none | Paused mid-week |

Bid competition: auction insights are unavailable on this token. Rank-lost impression share over 30 days is the proxy. Highest rank loss: Quality Paralegal main campaign 72 percent, QPS Immigration 72 percent, Herrell Search 68 percent, Progetto Shades & Blinds 64 percent, Progetto Exterior & Patio 62 percent, Patio Style Outdoor Furniture 59 percent, Affordable Critter 57 percent, M&S Paving campaigns 52 to 56 percent, Aqua Coat 53 percent. Largest CPC increases this week: All Phase ($6.51 to $10.97), Herrell ($7.21 to $9.86), Florida Sealcoating ($6.33 to $7.97). Budget-capped (lost to budget above 60 percent): all five Filutowski campaigns (63 to 90 percent), Rover Reno In-Home Euthanasia 86 percent, Rover Reno Pet Cremation 81 percent, Rover Reno Competitor 79 percent, Patio Style Outdoor Kitchens 82 percent, Precision GPR Branded 64 percent, Scootz 58 percent.

## Changes made in the past week (Nov 30 to Dec 7) and their impact

change_event misses Editor uploads, shared-list keywords and conversion action settings, so change_status counts are given where they tell a different story.

| Account | When | Who | What | Impact so far |
|---|---|---|---|---|
| American Impact | Dec 3, Dec 4 | robbie@rekmarketing.com | Paused Search Impact Windows and Kitchen Remodel (Dec 3), paused the LSA campaign (Dec 4) | Spend stopped. Account now fully paused. See attention item 2 |
| American Impact | Dec 3 | paidads@rekmarketing.com | Two new ad groups, ten new RSAs, 40+ keywords added inside Search Impact Windows | Never served; campaign paused the same morning |
| Patio Style | Dec 2 | paidads@rekmarketing.com | Old Pergolas campaign paused; new "Search | Pergolas & Louvered Roofs 2 Dec" built on Maximize Clicks at $25/day with search partners and geo settings changed | $124, 11 clicks, 0 conversions in five days. Too early |
| Patio Style | Dec 3, Dec 6 | paidads@rekmarketing.com | About 55 campaign negatives added to Twin-Eagles & Delta Heat; 87 campaign criterion changes via change_status this week | Zero-conversion grill terms still visible (see deep dive 1) |
| Herrell Plumbing | Nov 30, Dec 2 | tom@rekmarketing.com | Paused four keywords, added five campaign negatives, changed the call asset conversion action | 9 conversions this week, up from 8; Search CPC rose to $9.86 |
| Rover Veterinary Care | Nov 30 | tom@rekmarketing.com | Re-enabled all four search campaigns (Manoj paused them Nov 15) | $400, 45 clicks, 4 conversions at $100 |
| Progetto Shades | Nov 30 | tom@rekmarketing.com | Two RSAs edited; change_status shows 21 ad and 4 budget changes this week (Editor) | 1 conversion on $783 this week |
| Florida Sealcoating | Dec 1 | tom@rekmarketing.com | Residential Services budget changed (now $50/day); change_status shows 6 budget changes this week | Spend +35%, CPA $120 to $163 |
| Precision GPR | this week | no change_event | change_status: 7 campaign and 7 budget edits (Editor) | Budgets now sum to $84/day. 4 conversions this week, best in the window |
| The Counseling Group | this week | no change_event | change_status: 11 ad edits, 1 budget edit (Editor); budget now $26.50/day | 1 conversion |
| M&S Asphalt | this week | no change_event | change_status: 24 keyword edits (Editor) | Flat |
| Filutowski | Nov 30, Dec 5, Dec 7 | catie.daus@gmail.com (API), plus Editor or UI | 1 keyword added via API; 78 ad edits and budget edits on all five campaigns via change_status | Spend +41%, 23 conversions |
| Keegan Construction | Dec 3 00:01 | system | One campaign budget change_status row tied to a shared set on the inherited campaign; budget still $130/day | None; campaign paused |
| Scootz, Quality Paralegal, Rover Reno, All Phase, Aqua Coat, Affordable Critter, REK Marketing | | | No bid, keyword, budget or negative changes this week beyond asset refreshes | |

### Sep 8 worklist reconciliation (reports/ppc-worklist-2026-09-08.md)

Landed since Sep 14: item 6 (All Phase Jacksonville "Orlando" campaign is now PAUSED), Scootz moved to Maximize Conversions, All Phase master negatives attached to the live campaign, Filutowski now has shared negative lists ("Search Terms" 34, "Brand Awareness" 15) on all live campaigns. Not landed: Aqua Coat master list still on the paused campaign only; Patio Style single-RSA ad groups (now 12 of 12); Florida Sealcoating competitor negatives partly (dmi is present, all asphalt services and masci are not). Straightline items closed by removal of the search campaign.

## Deep dive 1: Patio Style (596-555-8707), score 43 F, down 23

| Category | Score |
|---|---|
| Conversion Tracking | 40 |
| Wasted Spend | 35 |
| Account Structure | 55 |
| Keywords & Targeting | 45 |
| Ads & Assets | 40 |
| Bidding & Settings | 50 |

Snapshot, 30 days: six enabled search campaigns plus one paused. $3,831, 806 clicks, 10 counted conversions.

| Campaign | Bidding | Budget/day | Spend | Clicks | Conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|
| PS / Search / Outdoor Furniture | Maximize Clicks | $30 | $901 | 547 | 5 | 20.8% | 20.0% | 59.2% |
| Twin-Eagles & Delta Heat Search 18 Nov | Maximize Clicks | $80 | $800 | 71 | 0 | 34.8% | 53.3% | 12.0% |
| PS / Search / Outdoor Kitchens | Manual CPC | $20 | $633 | 52 | 2 | 11.0% | 82.4% | 6.6% |
| PS / Search / Pergolas & Louvered Roofs (paused Dec 2) | Maximize Clicks | $10 | $596 | 44 | 0 | 28.3% | 31.8% | 40.0% |
| Napoleon Search 18 Nov | Manual CPC | $50 | $508 | 41 | 0 | 54.1% | 0.1% | 45.8% |
| PS / Search / Brand | Maximize Conversions | $10 | $268 | 40 | 3 | 61.7% | 30.0% | 8.3% |
| Search / Pergolas & Louvered Roofs 2 Dec | Maximize Clicks | $25 | $124 | 11 | 0 | 24.3% | 14.8% | 60.9% |

### Findings

**The client's primary conversion is not being counted.** Conversion actions by 30-day volume: Local actions Other engagements 237 (Google-hosted, not countable), Local actions Directions 66, Local actions Website visits 59, Get directions (GTM) 11 Sep 36, GA4 get_directions 34, Clicks to call 6, Store visits 5, Calls from ads 5, GA4 click_to_call 4, Thank you page 3, Website Call Conversions 2. Only Calls from ads, Website Call Conversions and Thank you page are primary and included, so the account reports 10 conversions. On Sep 14, Get directions (GTM) was primary and included. Someone demoted both directions actions between Sep 14 and today; conversion action edits do not appear in change_event, so the who and when are unavailable. Every bidding strategy in the account is now learning from 10 signals a month instead of about 80, and the Brand campaign on Maximize Conversions has almost nothing to optimize toward. The protocol says directions counted as primary is intended, so this is either an unlogged decision or a mistake. Confirm with Tom before the fix.

Also in the action list: "Send us a messages 11 Sep", "Send a messages landing page 29 Sep" and "Phone Call Click 29/ Sep" are categorized as GET_DIRECTIONS. They are secondary, so nothing is miscounted, but the categories are wrong.

**The two grill campaigns have spent $1,308 for zero conversions in 19 days.** Twin-Eagles & Delta Heat ($80/day) and Napoleon ($50/day) were built by Navdeep on Nov 18. Visible search terms: Napoleon $420 on 33 clicks, Twin-Eagles $510 on 45 clicks, no conversions in either. By token: "napoleon" $408, "green egg" $101, "paradise" (Paradise Grills, a competitor) $97, "blackstone" $33, "smoker" $29, "griddle" $20, "pellet" $17, "member's mark" $16, "blaze" $13, "lowes" $9. The campaigns share a 128-member negative list, and about 55 negatives were added to Twin-Eagles on Dec 3 and Dec 6, but "paradise" lives only in the Master Negatives list, which is not attached to either grill campaign. Napoleon has two campaign negatives. "napoleon gas grills" phrase is at QS 3 after $235, "napoleon built-in gas grill" broad has $219, "high end outdoor grills" phrase $190.

**Budgets are running ahead of history.** Enabled daily budgets total $215, about $6,500 a month. The account spent $3,831 in the last 30 days and $1,432 this week, up 54 percent. No budget approval for the grill campaigns or the Dec 2 Pergolas rebuild is in the protocol context. Confirm with the client before the next invoice.

**Keywords and ads.** 164 enabled keywords. 45 zero-conversion keywords carry $2,876 (cost over $10, 30 days); the biggest are "pergola contractor" phrase $251, "patio furniture store near me" phrase $244 (156 clicks), the grill keywords above and "built in outdoor kitchen" phrase $165 at QS 1. 12 keywords at QS 1 to 3 carry $276. All 12 enabled ad groups have a single RSA. Outdoor Furniture, the campaign that produced 5 of the 10 counted conversions, loses 59 percent of impressions to rank at $30/day.

### Prepared change list (suggestions only, nothing executed)

1. Confirm first: restore "Get directions (GTM) 11 Sep" to primary and included, and leave the GA4 get_directions import secondary so a tap counts once. If the GA4 import is preferred instead, make that one primary. Either way one directions action must count.
2. Confirm first: pause Napoleon Search 18 Nov and cut Twin-Eagles & Delta Heat to $25/day until the directions fix gives the account a conversion signal. Nineteen days and $1,308 with nothing to show is enough for a brand-name grill test.
3. Greenlight: attach the Master Negatives list (57) to both grill campaigns, which brings in "paradise", "blackstone", "replacement" and "cover". Add to the shared "Napoleon & Twin-Eagles & Delta Heat" list, phrase match: pellet, traeger, who makes, griddle, pizza oven, blaze, lowes, home depot, costco, sam's club. Dropped as already present: big green egg, blackstone, smoker, member's mark, kamado, weber, sale, black friday, site, parts.
4. Greenlight: pause "built in outdoor kitchen" phrase (QS 1, $165, 0 conversions) and "pergola contractor" phrase ($251, 0 conversions, now in the paused campaign; do not carry it into the Dec 2 rebuild).
5. Greenlight: a second RSA in each of the 12 ad groups, starting with Outdoor Furniture's six.
6. Confirm first: move $10/day from the grill campaigns to Outdoor Furniture, which converts and loses 59 percent to rank.
7. Fix the GET_DIRECTIONS category on the three message and phone-click actions (cosmetic, but it will confuse the next audit).

## Deep dive 2: Progetto Shades (416-010-8247), score 46 F, first scored since the Sep relaunch

| Category | Score |
|---|---|
| Conversion Tracking | 55 |
| Wasted Spend | 30 |
| Account Structure | 70 |
| Keywords & Targeting | 30 |
| Ads & Assets | 45 |
| Bidding & Settings | 45 |

Snapshot, 30 days: six enabled search campaigns, all Maximize Clicks. $3,478, 812 clicks, 8 primary conversions, 45 all conversions.

| Campaign | Budget/day | Spend | Clicks | Conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|
| Shades & Blinds | $50 | $1,513 | 421 | 0 | 15.9% | 19.7% | 64.4% |
| Shutters | $30 | $899 | 164 | 3 | 32.3% | 20.8% | 47.0% |
| Motorized & Smart | $16 | $472 | 80 | 1 | 20.8% | 25.5% | 53.7% |
| Drapery & Curtains | $12 | $345 | 59 | 2 | 26.2% | 27.7% | 46.1% |
| Exterior & Patio | $7 | $225 | 73 | 1 | 17.5% | 20.2% | 62.3% |
| Brand | $5 | $24 | 15 | 1 | 86.2% | 0% | 13.8% |

### Findings

**Quality Score is the account's problem.** Of 107 enabled keywords, 45 sit at QS 1 to 3 and they carry $2,533, 73 percent of 30-day spend. "window coverings" phrase: QS 3, $784, 218 clicks, 0 conversions. "shutter store" phrase: QS 1, $426, 2 conversions. "shutters for windows" phrase: QS 2, $268, 0. "smart home shades" phrase QS 3 $171, "blackout curtains" exact QS 2 $171, "patio sun shade" phrase QS 2 $97, all zero. Rank-lost impression share is 46 to 64 percent on every non-brand campaign; with QS this low, Maximize Clicks is buying the cheap bottom of each auction. The fix is landing page and ad relevance per ad group, not bids.

**Tracking counts half the funnel.** Primary and included: Calls from ads, Contact, Progetto Contact (offline), plus YouTube follow-on views and channel subscriptions (harmless on search but should be secondary). "Call ((858) 338-1678)", the website call action, is primary but excluded from Conversions, so website calls are not counted. "Lead form website" is secondary. 30-day counted: Progetto Contact (offline) 4, Contact 4. Not counted: Web form (start) 2, Text click 1, Local actions 30. Eight conversions a month is thin for any automated bidding, which is probably why the account sits on Maximize Clicks.

**Waste is low, relevance is the issue.** Visible zero-conversion search-term spend is $1,958 of $1,987, but almost all of it is on-topic (shutters, blinds, shades, curtains, San Diego). Confirmed irrelevant: "how much" and "cost" questions about $45 ("cost" is in the iLP Global Negatives list but "how much are shutters" still served), "lace curtains" and "curtains for living room" in Shades & Blinds $22. The iLP Global Negatives list (333) is attached to all six campaigns and already covers diy, amazon, lowes, home depot, ikea, target, walmart, wayfair.

**Ads.** 9 of 9 enabled ad groups have a single RSA. Tom edited two ads Nov 30 and change_status shows 21 ad edits this week, so this is being worked.

### Prepared change list

1. Greenlight: pause "window coverings" phrase ($784, QS 3, 0 conversions) and "shutters for windows" phrase ($268, QS 2, 0). Together they are 30 percent of spend with nothing to show.
2. Greenlight: add "how much" and "how much are" as phrase negatives to the iLP list. Add "curtain" and "curtains" as phrase negatives on Shades & Blinds only (Drapery & Curtains keeps them). Dropped as present: cost, lace, diy, amazon, lowes, home depot, ikea, target, walmart, wayfair, awning.
3. Confirm first: set "Call ((858) 338-1678)" to included so website calls count, and move the two YouTube actions to secondary.
4. Greenlight: second RSA in each of the 9 ad groups, written to the ad group theme (the QS 1 to 3 keywords are an ad relevance and landing page problem; check that each ad group's final URL is the matching product page, not the home page).
5. Hold bidding on Maximize Clicks until conversions reach 15 a month; a target CPA now would starve the campaigns.
6. Confirm first: move Shades & Blinds from $50 to $35/day and give $15 to Shutters, which has produced 3 of the 8 conversions at 47 percent rank loss.

## Deep dive 3: Precision GPR (554-113-4760), score 47 F, down 3

| Category | Score |
|---|---|
| Conversion Tracking | 60 |
| Wasted Spend | 40 |
| Account Structure | 50 |
| Keywords & Targeting | 45 |
| Ads & Assets | 40 |
| Bidding & Settings | 40 |

Snapshot, 30 days: seven enabled search campaigns, all Maximize Conversions. $2,307, 167 clicks, $13.81 CPC, 8 primary conversions at $288. September was $117, October $138. Spend is below the $2,500 line and below October's $3,163, so per the Nov 4 rule this is a CPA flag only.

| Campaign | Budget/day | Spend | Clicks | Conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|
| **LP Search - Concrete Scanning | $18 | $583 | 20 | 2 | 59.1% | 27.1% | 13.8% |
| **LP Search - Services | $13 | $409 | 29 | 1 | 43.1% | 41.9% | 15.0% |
| **LP Search - Utility Mapping | $12 | $377 | 32 | 1 | 29.0% | 40.4% | 30.6% |
| **LP Search - GPR Scanning | $10 | $337 | 29 | 2 | 34.5% | 45.5% | 20.1% |
| **LP Branded | $8 | $252 | 26 | 1 | 17.6% | 63.6% | 18.8% |
| **LP Search - Location | $13 | $213 | 13 | 0 | 53.7% | 38.0% | 8.3% |
| **LP DSA - All Pages | $10 | $137 | 18 | 1 | 17.7% | 48.2% | 34.1% |

### Findings

**Seven campaigns on Maximize Conversions with one conversion each.** Each strategy is learning from almost nothing. The structure (one campaign per service, each $8 to $18 a day) splits 8 conversions seven ways. Consolidating to two or three campaigns, or moving to Manual CPC or Maximize Clicks with a CPC cap while volume is this low, would give the bidding something to work with.

**$1,579 of $2,170 keyword spend produced no conversion.** 19 keywords over $10: "Underground Utility Survey" phrase $300, "Concrete Scanning" phrase $246, "Ground Scanning Services" phrase $222, "Gpr Scanning Near Me" exact $120 (QS 3), "Underground Scanning Services" phrase $92, "ground penetrating radar surveys" phrase $80, "Ground Penetrating Radar" exact $72 (QS 3), "concrete x ray" phrase $69. 12 keywords at QS 1 to 3 carry $365.

**GPRS, the national competitor, is leaking in.** "gprs tampa" $71, "gprs orlando" $76 across two campaigns, "gprs service" $26, "gprs" $22: $195 with zero conversions. "gprs" is not in the 227-member LP NKWs list. "rebar finder" $33 (a product search) and "underground contractors near me" $27 (served from the Branded campaign) are also absent. The LP NKWs list already covers contractor, jobs, salary, rental, equipment and cost.

**Tracking.** Three website call actions (two numbers plus "Michael Phone Number") and "Calls from ads" are all primary and MANY_PER_CLICK; "Calls from Smart Campaign Ads" is also primary. One phone call can count in two places. lp_contact_form (4) and Calls from ads (3) produced 7 of the 8 counted conversions. Enhanced Conversions is ON; not a healthcare account, so no BAA concern.

**Ads.** 23 of 23 enabled ad groups have a single RSA. Manoj's 17 changes in 30 days were ad edits, campaign asset edits and two keywords. change_status shows 7 campaign and 7 budget edits this week with no change_event row, so Tom has been in Editor.

### Prepared change list

1. Greenlight: add to LP NKWs, phrase match: gprs, rebar finder, rebar locator, for sale, price. Dropped as present: contractor, jobs, salary, rental, equipment, cost. Note "underground contractors near me" matched through the Branded campaign; add "contractors" there as well since "contractor" singular will not block the plural.
2. Greenlight: pause "Ground Scanning Services" phrase ($222, 0), "Underground Scanning Services" phrase ($92, 0) and "Gpr Scanning Near Me" exact ($120, QS 3, 0). Keep "Concrete Scanning" and "Underground Utility Survey" one more month; they are the core service terms and the Services campaign may be cannibalizing them.
3. Confirm first: merge Services, Location and DSA into GPR Scanning (they share the same conversion goal and spent $759 for 2 conversions), and move the combined campaigns to Maximize Clicks with a $12 CPC ceiling until monthly conversions pass 15. Keep Concrete Scanning and Utility Mapping separate.
4. Confirm first: set the two secondary website call actions to one per click, or make one of the three website call actions primary and the others secondary, so a call counts once.
5. Greenlight: second RSA in the eight ad groups that spent over $50.

## Deep dive 4: Herrell Plumbing (113-422-7395), score 60 D, first time scored

| Category | Score |
|---|---|
| Conversion Tracking | 65 |
| Wasted Spend | 60 |
| Account Structure | 70 |
| Keywords & Targeting | 55 |
| Ads & Assets | 45 |
| Bidding & Settings | 60 |

Snapshot, 30 days: Pay-per-lead PMax ($78.57/day) $2,580 for 30 conversions ($86), all of them LSA pay-per-lead goal actions (Message leads 19, Phone calls 11). Herrell Plumbing - Search (Maximize Clicks, $33/day) $1,013, 305 clicks, 7 conversions ($145). Combined $3,593 for 37 conversions at $97. Enhanced Conversions OFF.

### Findings

**The Search campaign is the weak half.** 50 enabled keywords, 9 zero-conversion keywords over $10 carry $470: "clogged drain" phrase $155 (46 clicks, QS 3), "water heater installation" phrase $116, "drain cleaning" phrase $48 (QS 3), "plumber near me" phrase $40 and exact $21 (both QS 1), "leak detection" phrase $35, "tankless water heater installation" phrase $18 (QS 1). Ten keywords at QS 1 to 3 carry $360. "water heater replacement" (QS 3) is the only keyword with real volume and conversions ($229, 2). Rank-lost impression share is 68 percent at $7.53 CPC rising to $9.86 this week.

**Search terms are mostly research queries.** Visible zero-conversion spend $461 of $471. Pricing and how-to: "labor cost to install 50 gallon water heater" $12, "water heater replacement cost", "how much does a water heater cost", "water heater prices", "cost of ao smith water heater", "do you need a permit to replace a water heater", "tankless water heater cost", "labor cost to replace electric water heater", "how much is a new water heater" and similar, about $109 combined. Product and brand: "ao smith water heater" $11 plus "cost of ao smith" $7 and "rheem tankless water heater cost" $4. Tom added 98 campaign negatives in 30 days (146 total on the Search campaign) including permit, drano, sealant, stop leaks, diy, how to and faucet, so the list is being worked, but "cost", "how much", "price", "labor" and "ao smith" are not there yet.

**Tracking is layered, not dirty.** Calls from ads (MANY_PER_CLICK), Calls from Smart Campaign Ads, Smart campaign ad clicks to call and Calls from website are all primary and included alongside the two LSA pay-per-lead goals. On Search this produced Calls from ads 2 and Calls from website 2 in 30 days, so the double-count exposure is small today. Form lead (thank-you page) is primary (2); the GA4 generate_lead import is secondary (1), which is the right way round.

**Ads.** 6 of 6 Search ad groups have a single RSA. The campaign has no shared negative list.

### Prepared change list

1. Greenlight: Search campaign negatives, phrase match: cost, how much, price, prices, labor, ao smith, rheem, bradford white, youtube, garbage disposal (Herrell does not sell disposals through this campaign; confirm), family owned, within. Dropped as present: permit, drano, sealant, stop leaks, diy, how to, faucet.
2. Greenlight: pause "plumber near me" phrase and exact (QS 1, $61, 0 conversions) and "tankless water heater installation" phrase (QS 1, $18, 0). Hold "clogged drain" and "water heater installation" one more month; they are core services and the negatives above should clean them.
3. Confirm first: since the PMax pay-per-lead campaign is producing 30 of 37 conversions at $86, consider moving $10/day of the Search budget to PMax, or holding Search at $33 while QS improves.
4. Greenlight: second RSA in all six Search ad groups, each written to its service (General Plumber, Drain Cleaning, Water Heaters, Leak Repair and the other two).
5. Confirm first: set "Smart campaign ad clicks to call" and "Calls from Smart Campaign Ads" to secondary; they are legacy Smart campaign actions and "Calls from ads" covers the same event.

## Deep dive 5: All Phase Pool Remodeling (103-111-7688), score 61 D, down 11

Short dive, triggered by the drop. 30 days: one live campaign "All Phase Pool Remodeling" (Maximize Conversions, $30/day) spent $836 for 13 conversions at $64; September was $26. Calls From Ads 10, Request quote 3. 33 enabled keywords, all broad. Lost to rank 43 percent, lost to budget 43 percent, CPC $6.91 rising to $10.97 this week on 17 clicks.

Findings: "All Phase - Brand" (Maximize Clicks, $10/day) is ENABLED but NOT_ELIGIBLE because every ad group in it is paused; it spends nothing but it is a dead campaign in the enabled list. The All Phase Master Negatives list (378) is now attached to the live campaign, which fixes the Sep finding. Pinch A Penny searches ("pinch a penny sanford", "kirkman", "lake mary", "altamonte springs") spent $47 with zero conversions, plus "atlas pools orlando" $8 and "paradise pools" $7. Zero-conversion keywords are small ($46 over four). 3 of 3 ad groups have one RSA. Tom and Manoj made 70 changes in 30 days, mostly campaign assets and 17 new keywords.

Change list: 1. Greenlight: add "pinch a penny", "atlas pools", "paradise pools" as phrase negatives to All Phase Master Negatives (none present). 2. Greenlight: pause "All Phase - Brand" or re-enable an ad group in it; an enabled campaign with no eligible ad groups will mislead the next person who reads the account. 3. Greenlight: second RSA in Pool Renovations, Pool Resurfacing and Tile & Spillways. 4. Watch the CPA; 13 conversions at $64 is still inside what a pool remodel is worth, and the week-over-week CPC jump is on 17 clicks.

## One-liners for the rest

- **Filutowski Eye Institute (192-870-7876), 52 F, +10.** Better than September: 100 conversions at $95 on $9,484, shared negative lists now exist, the junk UA goals are gone from the primary list. Still: "lasik treatment cost" broad spent $4,517 of the $4,594 Brand Awareness campaign, and of $3,137 visible search-term spend in that campaign only $168 was on LASIK terms; $664 went to other providers with zero conversions (Premier Eye Care $137, Tomoka $126, Coan $96, You and Eyes $77, Scruggs $77, Echegaray $66, Volusia Eye $46, McGruder $39), none of which is in a negative list. Enhanced Conversions is ON at a medical practice. All five ad groups have one RSA. Budgets were edited Dec 5 and Dec 7 and the account is budget-capped on every campaign (63 to 90 percent lost to budget on $411/day). No REK login appears in change history; the editor is Accalia Marketing. Scope still needs Tom's call. Prepared list if REK is engaged: add the eight provider names above to the "Search Terms" shared list (dedupe: florida eye clinic exists only on the paused PMax campaign; walmart, lenscrafters, costco, medicaid, oftalmologo, pediatric and near me are present), replace the broad catch-all with the phrase and exact LASIK set from the Sep 14 report, turn Enhanced Conversions off, second RSA per ad group. Due for a full deep dive next week if scope is confirmed.
- **Florida Sealcoating (168-852-7101), 60 D, -3.** $2,762 for 22 conversions at $126 (September $78). Manoj made 117 changes in 30 days (63 keywords added, 8 removed, 7 ad edits), Tom changed the Residential budget Dec 1. $1,259 on 19 zero-conversion keywords: "asphalt sealcoating contractors" phrase $196, "parking lot striping near me" broad $183, "asphalt company orlando" phrase $138, "asphalt paving services" broad $99, "commercial sealcoating" broad $89. Competitor names in search terms: "all asphalt services inc" $45, "dmi paving" $34 (dmi is already a negative, this was before it landed), "garcia civil contractors" $41 (excluded). "asphalt plants" $59 served although "plant" is in the master list, so the entry is probably exact or phrase on a different form; add "plants" and "asphalt plant". Add "all asphalt", "masci", "james asphalt" (competitors) and "repaint" (DIY) as phrase negatives. 11 of 11 ad groups one RSA. Budgets $108/day sum to about $3,300 a month against the $3,000 ramp; 30-day spend is $2,762, so pacing is fine. Due for deep dive next week.
- **Rover Veterinary Care (750-667-5721), 60 D, -1.** Manoj paused all four search campaigns Nov 15; Tom re-enabled them Nov 30. The two dark weeks explain the $0 last week. Since Nov 30: $400, 4 conversions at $100. 30 days: $1,340, 9 conversions at $149. Both Sep 14 findings persist in part: Competitors campaign $287 for 1 conversion ("lap of love" exact $81, 0), Brand campaign now clean at $31 for 2. $601 on 14 zero-conversion keywords. 6 of 6 ad groups one RSA. Negative coverage is good (Account Negatives Master, 332, attached to every live campaign). "pet angel memorial center" $25 is the only new competitor leak; "laps of love" exists only on a paused campaign. Add both to Account Negatives Master only if the Competitors campaign is meant to be defensive rather than conquest. Enhanced Conversions OFF.
- **The Counseling Group (657-069-3617), 60 D, -6.** $561 for 2 primary conversions at $280; budget $26.50/day on the Mon to Fri schedule is on plan. Tom worked the account in Editor this week (11 ad edits, 1 budget edit, no change_event rows). 10 zero-conversion keywords carry $352: "help with depression" phrase $78, "anxiety therapy" phrase $56, "marriage counseling" phrase $43, "therapist near me" exact $39, "therapist winter park" phrase $38, "couples counseling" $24, "couples therapy" $20. Website Phone Click (tel tap) is still secondary with 1 all-conversion in 30 days; it has existed since Aug 12, so the tag is firing but rarely. Other-therapist names in search terms ($33: john gallagher, janice boes, laura miller, kelly walker, dr gulyayeva, patrick gorman) are candidates for the Competitor Names list. "does ect work for anxiety" and "anxiety treatment types" suggest "ect" and "types" as negatives; "premarital islamic counselling" is a confirm-first item, not a token to block. Enhanced Conversions OFF, correct. 4 of 4 ad groups one RSA. Small numbers are normal here; the keyword list is the only real lever.
- **Aqua Coat Pool Plastering (285-714-0527), 61 D, -3.** $461 for 9 conversions at $51. The 248-member "Master Negative Lisst" is still attached only to the paused "Aqua Coat | Search" campaign; the live campaign runs on 89 campaign negatives. Pool equipment keywords still spend: "swimming pool equipment" broad $58, "pool cleaning equipment" broad $49, plus "pool heater companies" $16, "how much is a new pool pump motor" $8, "aquacal" $7, "pinch a penny seminole" $8, "next level pools" $6, "red rhino leak detection" $6. Broad match is 91 percent of spend. Attach the master list to the live campaign (same ask as Sep 14), pause the two equipment keywords, add "heater", "pump", "aquacal", "pinch a penny", "leak detection" as phrase negatives. 5 of 5 ad groups one RSA.
- **M&S Asphalt Paving (827-724-4095), 61 D, new to scoring (was paused).** Three Manual CPC campaigns, $1,085 for 4 conversions at $271. Tracking: "Call ((386) 215-7466)" and "Calls from ads" are categorized as SUBMIT_LEAD_FORM, and "Calls from ads" plus "Calls from ads (1)" are both primary, so one ad call can count twice (30-day volume is 3 calls total, so the exposure is small). Keyword waste is low ($121 over four), but search terms are research-heavy: "black top driveway cost" $25, "what is the minimum temperature for laying asphalt" $13, "how thick should asphalt be" $13, "does asphalt need to be sealed" $12, "resin bound driveway cost" $12, "cobblestone driveway" $13, plus competitors "masci asphalt" $13, "james asphalt" $13, "allstate paving" $13. Suggest phrase negatives: cost, how thick, temperature, resin, cobblestone, masci, james asphalt, allstate. 8 of 8 ad groups one RSA. Editor work this week (24 keyword edits). Fix the two call action categories and set one "Calls from ads" to secondary.
- **Rover Reno PPC (961-477-3743), 63 D, new.** $1,024 for 19 conversions at $54; Book appointment 15, website calls 4. In-Home Euthanasia ($19/day) loses 86 percent of impressions to budget at $49 CPA; Pet Cremation loses 81 percent. This is the clearest budget opportunity in the fleet: confirm with the client and raise In-Home Euthanasia to $30/day. The "negative keywords" list (35) is attached only to the paused Leads-Search-1; the four live campaigns use campaign-level negatives (46, 19, 6, 3). "humane society reno" phrase is an enabled keyword (QS 3, $34, 0 conversions) and "reno humane society" and "nevada humane society reno" spent another $28; pause the keyword and add "humane society" as a phrase negative on Competitor Conquest (present only on the paused campaign). Add "cemetery" ($13, not present). 7 of 7 ad groups one RSA.
- **Quality Paralegal Services (447-153-2607), 68 D, new.** $1,365 for 48 conversions at $28: Calls from ads 29, Contact form 15, Website calls 4. Healthy. 74 percent of spend is broad match and it converts; "family law attorney near me" is QS 1 but produced 16 conversions on $394. Zero-conversion spend $176. Spanish criminal-law queries ("como retirar los cargos de una denuncia") suggest "denuncia" and "cargos" as phrase negatives on the Spanish campaign; "legal" is already a negative but "legal" alone served $19, so check its match type. "child support bradenton florida" $7: add "bradenton" if the service area is Orlando. 5 of 5 ad groups one RSA. No action beyond negatives and ads.
- **Scootz (185-574-5478), 69 D, +11.** The Sep 14 findings were fixed: the campaign is on Maximize Conversions, Booqable Purchases (36) and Calls from ads (10) are the counted actions, GA4 purchase and form_submit are secondary so purchases count once. $2,459 for 46 conversions at $53, 13 conversions this week at $45. Zero-conversion keywords $188 (Disney and Universal ECV terms with 5 to 9 QS, keep). Competitor names "buena vista scooters" $12 and "easy go orlando" $12 are not negatives ("scooterbug" is). 7 of 7 ad groups one RSA, which is the only structural gap left. 58 percent lost to budget at $75/day; conversions support a raise if the client wants volume.
- **Affordable Critter Solutions (227-108-4521), 76 C, unchanged.** $293 for 16 conversions at $18. Clean. $10/day loses 32 percent to budget; same note as September. 2 of 2 ad groups one RSA. No action needed.
- **REK Marketing (390-315-5264), 45 F, internal.** Philadelphia ($25/day, Manual CPC) $720 for 0 conversions, San Diego $466 for 0 (paused), GBP Verification $221 for 0 (paused). No primary action has recorded a conversion in 30 days. Zero-conversion keywords: "custom website design" phrase $335 and $259, "website for my business" $158 and $124, "small business website" $92 (QS 2), "google business profile verification help" $64. Search terms show free-builder intent: "create website free", "carrd website", "adobe portfolio", "are the free website guys legit" ($70 not yet excluded; "straw page" and "website maker" are). Manual trigger test on PHIL Free Audit Form and the two Philadelphia call actions before any keyword work. Internal account; Tom decides.
- **American Impact (974-265-3397), not scored, paused.** Pre-pause 30-day baseline: Search Impact Windows $8,194 for 4 conversions, Leads PMax $5,059 for 17, Kitchen Remodel $831 for 3, Bathroom Remodel $764 for 0, Home Renovation $641 for 0. Primary actions: Submit lead form, Calls from ads (60s), First Time Phone Call, plus six Google-hosted local actions set primary. Enhanced Conversions ON. If the account restarts, it needs its own Known account context entry (budget, who approved, which of the five campaigns come back).
- **Keegan Construction (145-989-4386), paused, pre-launch.** See attention item 7. Also: "Submit lead form (3)" is primary but excluded from Conversions, and two "Calls from ads" actions are both primary (one ONE_PER_CLICK, one MANY_PER_CLICK), the double-count the protocol says to check. Fix both before launch. Enhanced Conversions is ON; not healthcare, so acceptable, but it is Kaizen's setting, not REK's.
- **Color Masters (426-092-9847), paused, pre-launch.** Three REK-named search campaigns (Residential Painting $45/day, Commercial Painting $25/day, Brand $8/day), all paused, no spend, no change_event in 30 days. Tracking is ready: lead form, website call, Calls from ads primary; GA4 generate_lead secondary. No context in the protocol; add a Known account context entry when it launches.
- **ProShield (771-172-8482), paused.** Search "Repair Service Search" ($103/day) and PMax "Estimation tool" ($65/day) paused; LSA campaign ENABLED but LIMITED with $0 spend. All four change events are by the client login. No REK involvement visible; confirm whether this is a client or only a link.
- **All Phase Pool Remodeling - Jacksonville (918-824-8896).** The leftover "Orlando" search campaign is now PAUSED (Tom, three campaign status changes in 30 days). Worklist item 6 closed. The LSA campaign is also paused. Nothing leaking.
- **Jupiter Boat Supply (216-859-2093).** Two Shopping campaigns paused, no spend, no changes. Paused.
- **Byers Fence (870-428-8862).** Search and PMax campaigns paused by the client in November after $1,249 and 7 conversions. Not REK PPC, excluded, for the record only.
- **LSA-only accounts (out of scope):** ABC Pressure Wash, All Phase Orlando LSA ($209), American Impact Windows & Doors LSA ($2,545, paused), Byers Fence LSA ($1,423), Color Masters LSA ($36), Citrus Sarasota (paused), Roeling Green Lawns ($353), Spectrum Electric (paused), Statewide Home Remodeling ($0), Straightline Fence ($2,030). LSA spend in parentheses for reference only.

## Prioritized weekly action plan

Nothing below was executed. Greenlight items are inside the standing scope of negatives, pauses and ad coverage; confirm-first items touch budgets, bidding, conversion settings or client intent.

1. **Patio Style, today.** Ask Tom whether the directions actions were demoted on purpose. If not, restore "Get directions (GTM) 11 Sep" to primary and included. Decide on the two grill campaigns ($1,308, 0 conversions): pause Napoleon, cut Twin-Eagles to $25/day. Attach Master Negatives to both grill campaigns; add the grill negatives in deep dive 1. Confirm the $215/day budget total with the client.
2. **American Impact, today.** Confirm why everything is paused and whether REK is rebuilding or the client stopped. If rebuilding, write the Known account context entry (budget, approver, campaigns) before anything is re-enabled.
3. **Progetto Shades, this week.** Pause "window coverings" and "shutters for windows". Add "how much" negatives and "curtain" on Shades & Blinds. Include the (858) website call action. Second RSA per ad group with product-page final URLs. Hold Maximize Clicks.
4. **Precision GPR, this week.** Add gprs, rebar finder, for sale, price to LP NKWs and "contractors" to Branded. Pause the three zero-conversion keywords in deep dive 3. Propose the three-campaign consolidation and a CPC cap to Tom.
5. **Herrell Plumbing, this week.** Add the pricing and brand negatives (cost, how much, price, labor, ao smith, rheem). Pause "plumber near me" (QS 1, both match types). Second RSA in all six ad groups. Propose moving the two Smart-campaign call actions to secondary.
6. **Aqua Coat, this week.** Attach the master negative list to the live campaign (open since Sep 14). Pause the two pool equipment keywords; add heater, pump, aquacal, pinch a penny, leak detection.
7. **Rover Reno, this week.** Confirm-first: raise In-Home Euthanasia from $19 to $30/day (86 percent lost to budget at $49 CPA). Greenlight: pause "humane society reno", add "humane society" and "cemetery" negatives.
8. **All Phase, this week.** Add pinch a penny, atlas pools, paradise pools negatives. Pause or fix "All Phase - Brand". Second RSAs.
9. **Florida Sealcoating, this week.** Add "plants", "asphalt plant", "all asphalt", "masci", "james asphalt", "repaint" negatives. Review the 19 zero-conversion keywords with Manoj; "asphalt sealcoating contractors" ($196) and "asphalt company orlando" ($138) are first to pause. Second RSAs in 11 ad groups.
10. **M&S Asphalt, this week.** Fix the two call actions categorized as lead forms; set one "Calls from ads" to secondary. Add the research negatives.
11. **The Counseling Group, this week.** Pause "help with depression" phrase ($78, 0) and move "marriage counseling", "couples counseling", "couples therapy" ($87, 0 across three) to exact match. Add the six therapist names to Competitor Names. Confirm-first on "premarital islamic counselling".
12. **Keegan Construction, before launch.** Cut the inherited campaign's $130/day to the $16/day kitchen plan or rebuild it; set "Submit lead form (3)" to included; demote one of the two "Calls from ads" actions. Nothing to do on spend yet.
13. **REK Marketing, Tom's call.** Trigger test the Philadelphia form and call tags. If they fire, the keyword list in the one-liner is the work; if they do not, fix tags before spending another $25/day.
14. **Filutowski, Tom's call.** Confirm scope. If REK is engaged, the Sep 14 change list still applies and the competitor-name negatives above are new.
15. **Scope confirmations for Tom:** Citrus Sanford and St. Pete PMax (client-run, $10,069 in 30 days), ProShield, Color Masters launch timing.

Fleet-level: 14 of 16 scored accounts have at least one enabled ad group with a single RSA (every ad group in 13 of them). This is the one fix that applies everywhere and has been open since September.

## Rotation

Deep-dived this run: Patio Style, Progetto Shades, Precision GPR, Herrell Plumbing, All Phase. Due next: Filutowski (if scope confirmed), Florida Sealcoating, Scootz, Rover Veterinary Care, The Counseling Group. The following week: Aqua Coat, M&S Asphalt, Rover Reno, Quality Paralegal, Affordable Critter.

## Housekeeping for the protocol

- tools/gaql.py defaults to API v22, which the current client library (35.1.0) no longer ships. Either set GOOGLE_ADS_API_VERSION=v26 in the routine or change the default. In v26 the enhanced conversions flag is customer.conversion_tracking_setting.effective_enablement_setting (values ON and OFF), campaign dates are start_date_time and end_date_time, and recommendation impact must be selected as recommendation.impact.
- Known account context needs entries for American Impact, Color Masters, Quality Paralegal Services, Rover Reno PPC and ProShield, and a scope decision on the Citrus PMax campaigns.
- Patio Style's entry should state which directions action is the primary one, since the account now has two.
