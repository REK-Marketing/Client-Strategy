# PPC Weekly Audit - 2026-12-28 (Google Ads fleet)

Run: Monday Dec 28, 2026, scheduled cloud session through the google-ads Python client 35.2.0 (API v26) against MCC 656-695-7229. Windows: 30 days Nov 28 to Dec 27; this week Dec 21 to Dec 27; last week Dec 14 to Dec 20; 90-day gate window Sep 26 to Dec 24 (three-day conversion lag held back). Score deltas are against the Dec 21 report. Auction insight metrics skipped (Basic access token). Nothing in any account was changed.

Protocol followed: docs/weekly-google-ads-audit-protocol.md. All 33 client accounts were discovered and pulled, 30 queries each. Five queries failed on the first pass because API v26 renamed fields (the enhanced-conversions flag, campaign start and end dates, conversion-action metrics, recommendation impact fields); they were rewritten and re-run, and every query then succeeded, so no figure below is "unavailable". Every performance recommendation was run through tools/adstats.py; items that fail a gate sit under "Not enough data yet". Deep dives follow the rotation set on Dec 21: Rover Veterinary Care, Patio Style, Precision GPR, All Phase and REK Marketing. One-liners for the rest. No account dropped 10 points.

The google-ads.yaml from the Drive folder dave-ads-setup (Sep 8 version) authenticated on the first try. It was copied to the home directory with mode 600, used only by the client library, and deleted before this report was committed. The BigQuery budgets table was not reachable from this session (no project credential), so the agreed budgets are the protocol's Dec 14 copy.

Christmas fell inside this week (Dec 25). Several accounts show a low-conversion week. Where the trend gate calls it a real change, that is said below, with the holiday named as the obvious confound; nothing in the action plan acts on a one-week dip.

## Attention items (read first)

1. **Precision GPR (554-113-4760): form leads stopped counting on Dec 22, the day Tom's new ads went live.** 30 responsive search ads were added in Editor on Dec 22 and 23 (no change_event rows, change_status only) and 54 of the 57 enabled RSAs now land on precisiongpr.com/concrete-offer and /utility-offer. Since then the primary form action "precisiongpr.com (web) lp_contact_form" (a GA4 event) has recorded nothing, while the secondary, excluded "LP - Form Lead" (a Google tag page action) fired on Dec 22, 26 and 27, its first three ever in 90 days. "Michael Phone Number (305)", also secondary, recorded two calls on Dec 21. The week shows 0 counted conversions on $605 and 49 clicks when at least five leads arrived. This is a verified break in the primary set, not a performance problem: either set "LP - Form Lead" to primary and included (and check that it and lp_contact_form never both fire on one page), or add the GA4 event to the two offer pages. Until it is fixed, December CPA ($189 counted) and the 90-day CPA ($146, range $116 to $185) overstate the true cost per lead. The contract line still stands: December projects to about $2,608, 104 percent of the $2,500 hard maximum, at $86 a day against $84 of budgets.

2. **ProShield (771-172-8482): Tom's Dec 28 negatives block four of the account's own enabled keywords.** At 08:49 UTC today he added "garage door won't close" and "garage door won't open" as phrase negatives on the Repair campaign. The same two texts are still enabled keywords in Repair - General, phrase and exact, QS 1, $265 on 10 clicks and 0 conversions in 30 days. Pause the four keywords (or remove the negatives) so the account does not carry keywords that can never serve. The rest of the week is good news: Tom cut the Repair budget from $98 back to $49 a day on Dec 23, which closes last week's item 6; the account now allows $54 a day ($1,642 a month). Still no agreed budget on the budgets page and no Known account context entry. 14 days live: $1,166, 51 clicks at $22.86, 3 counted conversions.

3. **Herrell Plumbing (113-422-7395): the pay-per-lead Performance Max campaign hit its monthly budget on Dec 21 and has served $0 since.** No change_event; the campaign is still ENABLED and ELIGIBLE at $78.57 a day. December PMax spend is $2,332 against a monthly allowance of about $2,389 ($78.57 x 30.4), so this is the pay-per-lead monthly cap, not a break. It also means December lands at about $3,340 (PMax $2,332 plus Search at $30 a day), 334 percent of the agreed $1,000 if the $1,000 covers PPC in full, or about $1,000 (100 percent) if it covers Search only. This is the fourth week without the scope answer. Search this week: $374 for 4 conversions.

4. **Progetto Shades (416-010-8247): Tom cut the daily budgets to $78 on Dec 24 (Shades & Blinds $30 to $24, Motorized & Smart $12 to $6, from the mobile app).** December still lands at about $2,908, 112 percent of the agreed $2,600, because $2,601 was spent by Dec 27; the cut was about a third of what last week's item asked ($49 a day). The tracking concern eases: 3 counted conversions this week ("Contact" Dec 21, "Progetto Contact (offline)" Dec 26 twice) after two zero weeks, so both actions fire. 46 enabled keywords at QS 1 to 3 still carry 70 percent of spend.

5. **Patio Style (596-555-8707): directions are uncounted for the 13th week, and Navdeep accepted a Google keyword recommendation on Dec 27 that added "tables chairs for sale".** The three new phrase keywords (outdoor patio table set, outdoor patio furniture table and chairs, tables chairs for sale) went into the Patio Furniture ad group with client type GOOGLE_ADS_RECOMMENDATIONS. The third is not patio-specific and will match dining and kitchen furniture queries; make it "outdoor tables chairs for sale" or remove it. December lands at about $2,203, 110 percent of the agreed $2,000, all of it spend before the Dec 9 cuts; January at the current $17 a day would be about $517, 26 percent. The client still needs to choose a January figure. Directions recorded this month and not counted: Local actions 36, GTM 19, GA4 19, store visits 11.

6. **M&S Asphalt Paving (827-724-4095): a new "Millings - Volusia" campaign appeared in Editor between Dec 22 and 24 and the daily budgets now allow $55 a day, $1,672 a month, 139 percent of the agreed $1,200.** One ad group (Recycled Millings, 10 keywords, $4 bid), one RSA still PENDING review, no impressions yet, $6 a day. Orlando Metro also reads $13 a day against the $12 Tom set on Dec 2. Spend is inside the budget (December projects to $1,015, 85 percent), so this is the daily-budget finding, not an overspend. 0 conversions this week; 90 days 18 conversions, below the CPA gate.

7. **Rover Veterinary Care Jupiter (750-667-5721): budgets still allow 134 percent ($110 a day, $3,344) against $2,500, and the Dec 14 negatives have not landed.** December is at $1,932 after 27 days, projecting $2,162 (86 percent), so spend is fine. "bridges in home pet euthanasia" served again for $42, "dog with slipped disc put to sleep" $48. This week's 1 conversion on $403 is normal variation (trend gate, band 0 to 8.8). Deep dive 3.

8. **Keegan Construction (145-989-4386): the launch window in the service agreement has passed with nothing built.** Weeks 2 to 3 after the Dec 3 start ended about Dec 24. The account still holds only the paused inherited campaign ($130 a day) and the LSA campaign Tom set to $81 a day on Dec 15, which shows 6 to 10 impressions a day, 0 clicks and $0 since Dec 14. No change in the account since Dec 16. Weekly search-term and bid work is a contract deliverable; a January 4 run with no search campaign is a real miss.

9. **Quality Paralegal (447-153-2607) and Florida Sealcoating (168-852-7101) both cleared the trend gate downward in Christmas week.** Quality Paralegal: 4 conversions on 81 clicks against a 15-week baseline of about 13; the conversion-rate test against the prior 12 weeks does not pass (p = 0.08), so clicks held and fewer people called. Florida Sealcoating: 1 conversion on $493 against a baseline of about 6.5, and the rate test does pass (1 of 105 clicks against 77 of 1,112, p = 0.017). Both accounts had no structural change this week (Quality Paralegal has had no change_event in 30 days; Florida Sealcoating's last was Dec 16). The protocol's three-day lag and the holiday both sit inside this week. Read both again on Jan 4; nothing in the action plan acts on them. Scootz passed the same gate upward: 19 conversions, the best week in the series.

10. **All Phase Pool Remodeling (103-111-7688): "Contact Form" is now primary and included, which closes a Dec 7 item, and December is back inside the line.** $927 through Dec 27, projecting $1,060 (106 percent). The daily budgets still allow $1,216 (122 percent). 7 conversions this week after 4, normal variation. Deep dive 4.

11. **Aqua Coat (285-714-0527): the live campaign carries broad negatives "estimate", "reviews", "hire" and "guarantee" inside a 98-member generic list.** "estimate" blocks every "pool resurfacing estimate" query for an account whose top form action is called Free Estimate; no term containing "estimate" has had a click in 90 days, which is what a blocker looks like. Confirm-first: remove those four from the campaign negatives. Everything else is healthy (4 conversions this week, $22 each).

12. **Attribution switch, Dec 24: done.** Every lead action in a scored account is on data-driven attribution. The only website or call actions still on last click are in paused accounts (All Phase Jacksonville "Submit lead form", Jupiter Boat Supply "Purchase (1)") plus Patio Style's secondary GA4 generate_lead import. Fractional conversions this week (Rover Jupiter 3.7, Rover Reno 13.5, Precision GPR 0.7 and 0.3) are the model, not a tracking fault.

13. **Manoj is clean again.** No sheokand003 change in any account after Dec 10 (last anywhere: Precision GPR, Dec 9). The Precision GPR user list holds only the two client admins. The standing protocol note can come out.

14. **No account vanished since Dec 21.** 33 client accounts, the same list. The two American Impact links are still INACTIVE in customer_client_link; the status of that engagement is still unconfirmed.

15. **No account has a target CPA on file**, so gate 1 (zero conversions) could not run anywhere again; every zero-conversion keyword sits on a watch list with its click count against the gate threshold.

## Coverage

| Platform | Accounts visible | Scored | Notes |
|---|---|---|---|
| Google Ads | 33 client accounts, 1 manager | 16 | Same list as Dec 21. Excluded: 12 LSA-only accounts (ABC Pressure Wash, All Phase Jacksonville, All Phase Orlando LSA, Byers Fence LSA, Citrus x3, Color Masters LSA, Roeling Green Lawns, Spectrum Electric, Statewide Home Remodeling, Straightline Fence), Byers Fence (not REK PPC), Filutowski Eye Institute (not managed by REK). Not scorable: Keegan Construction and Color Masters (pre-launch), Jupiter Boat Supply (paused). |

Search, Performance Max and Display spend in the 30-day window: $26,002 across the 16 scored accounts (including REK's own $694), plus $9,263 at Filutowski, $7,729 at the two live Citrus accounts and $970 at Byers Fence. Local Services campaigns are excluded from every figure in this report.

## Agreed monthly budgets

Spend is search, PMax and display only. Projection = month to date plus the remaining 4 days at the last seven days' rate, capped at the enabled daily budgets. Over 110 percent on spend or projection is an attention item; daily budgets allowing over 120 percent are a finding.

| Account | Agreed | Nov spend | Nov % | Dec 1 to 27 | Dec projection | Proj % | Daily budgets x 30.4 | Budgets % | Read |
|---|---|---|---|---|---|---|---|---|---|
| Herrell Plumbing | $1,000 PPC only | $2,952 (Search $957) | 295% (Search 96%) | $3,218 (Search $886) | $3,340 (Search $1,006) | 334% (Search 101%) | $3,392 (Search $1,003) | 339% (Search 100%) | PMax hit its monthly cap Dec 21; scope unanswered, fourth week |
| Progetto Shades | $2,600 | $3,502 | 135% | $2,601 | $2,908 | 112% | $2,371 | 91% | Over on spend; budgets cut to $78 Dec 24, now inside for January |
| Patio Style | $2,000 | $3,176 | 159% | $2,135 | $2,203 | 110% | $517 | 26% | On the line because of pre-Dec 9 spend; January needs a decision |
| Precision GPR | $2,500 hard max | $2,465 | 99% | $2,272 | $2,608 | 104% | $2,554 | 102% | Over the max on projection; counted CPA is inflated by the tracking break |
| All Phase Pool Remodeling | $1,000 | $903 | 90% | $927 | $1,060 | 106% | $1,216 | 122% | Inside; budgets allow 122% |
| Scootz | $2,280 | $2,266 | 99% | $1,982 | $2,258 | 99% | $2,280 | 100% | On plan |
| Rover Veterinary Care (Jupiter) | $2,500 | $1,530 | 61% | $1,932 | $2,162 | 86% | $3,344 | 134% | Inside; budgets allow 134% |
| Florida Sealcoating | $3,000 | $2,674 | 89% | $2,389 | $2,671 | 89% | $2,675 | 89% | On plan |
| Quality Paralegal Services | $1,520 | $1,381 | 91% | $1,183 | $1,333 | 88% | $1,520 | 100% | On plan |
| Aqua Coat Pool Plastering | $500 | $457 | 91% | $389 | $439 | 88% | $456 | 91% | On plan |
| M&S Asphalt Paving | $1,200 | $1,091 | 91% | $891 | $1,015 | 85% | $1,672 | 139% | Budgets allow 139% after the new Millings campaign |
| Keegan Construction | $1,500 combined | $483 (inherited, Nov 1 to 4) | n/a | $0 | $0 | 0% | $0 search; LSA $81 a day | n/a | Pre-launch, launch window passed |

No agreed budget on file (list until one is entered): The Counseling Group ($574 in 30 days, $26.50 a day on a Monday to Friday schedule), Affordable Critter Solutions ($312, $10 a day), Rover Reno PPC ($1,047, $35 a day), REK Marketing ($694, $10 a day), ProShield ($1,166 in 14 days, $54 a day allowed since Dec 23), Color Masters (pre-launch), Byers Fence (not managed). Marked not managed by REK, no check: Filutowski, Spectrum Electric. Removed since Dec 21: American Impact (no longer under the MCC).

Who changed budgets this week, from change history: Tom on Progetto (Dec 24, down), ProShield (Dec 23, down); Navdeep on Patio Style (Dec 21, down to $7 and $7); an Editor upload on M&S (Millings campaign and budget, Dec 22 to 24, no change_event). Nobody raised a budget through the web client this week.

## Fleet table (worst first)

REK Health Score (A 90+, B 80 to 89, C 70 to 79, D 60 to 69, F below 60). Delta is against Dec 21. Waste is confirmed irrelevant spend visible in search terms over 30 days in campaigns that are still enabled, a floor. Status: Critical, Needs attention, On target.

| Rank | Account | ID | 30d spend | Primary conv | CPA | Score | Grade | Delta | Status | Top finding | Waste/mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REK Marketing (internal) | 390-315-5264 | $694 | 0 | n/a | 44 | F | 0 | Critical (Tom's call) | $2,509 and 252 clicks for 1 conversion in 90 days; nine QS 1 to 2 keywords carry 41% of spend; trigger test still pending | $60 |
| 2 | Patio Style | 596-555-8707 | $2,718 | 12 | $227 | 48 | F | 0 | Critical | Directions uncounted (13th week); "tables chairs for sale" added by recommendation Dec 27; 6 of 7 ad groups one RSA; January at 26% | $70 |
| 3 | Progetto Shades | 416-010-8247 | $2,888 | 6 | $481 | 50 | F | +2 | Critical | Budgets cut to $78 Dec 24 but December lands at 112%; 46 QS 1 to 3 keywords carry 70% of spend; conversions returned (3 this week) | $30 |
| 4 | Precision GPR | 554-113-4760 | $2,585 | 13 | $199 | 54 | F | -3 | Critical | Form leads recording on a secondary action since Dec 22 (new landing pages); 0 counted this week with 5 leads; projecting 104% of the hard max | $150 |
| 5 | M&S Asphalt Paving | 827-724-4095 | $981 | 4 | $245 | 56 | F | -1 | Needs attention | New Millings campaign lifts budgets to 139%; two call actions still categorized as lead forms; 8 of 9 ad groups one RSA | $40 |
| 6 | Herrell Plumbing | 113-422-7395 | $3,491 | 31 | $113 | 57 | F | 0 | Needs attention | PMax capped at its monthly budget Dec 21; scope answer still missing (334% or 101%); 6 of 6 ad groups one RSA; QS 1 on "plumber near me" | $50 |
| 7 | ProShield | 771-172-8482 | $1,166 | 3 | $389 | 58 | F | +1 | Needs attention | Dec 28 negatives block four enabled keywords; budget back to $49 (good); no agreed budget or context entry; 6 of 6 ad groups one RSA | $400 in 30d, most closed since |
| 8 | Rover Veterinary Care (Jupiter) | 750-667-5721 | $1,952 | 13 | $150 | 60 | D | 0 | Needs attention | Budgets allow 134%; Dec 14 negatives not landed; Competitors RSA still POOR; 1 this week is normal variation | $160 |
| 9 | Rover Reno PPC | 961-477-3743 | $1,047 | 15.5 | $68 | 60 | D | 0 | Needs attention | 7 of 7 ad groups one RSA, Competitors POOR; website call action still secondary; "cemetery" not landed; no change since Dec 11 | $40 |
| 10 | All Phase Pool Remodeling | 103-111-7688 | $1,008 | 13 | $78 | 64 | D | +2 | On target | Contact Form now counted; projection 106%; budgets 122%; eleven competitor and retail names in the terms ($200) | $200 |
| 11 | Quality Paralegal Services | 447-153-2607 | $1,295 | 40 | $32 | 65 | D | 0 | On target | 4 conversions in Christmas week (real change by gate, read again Jan 4); 5 of 5 ad groups one RSA, two POOR; new RSAs sit paused and PENDING | $20 |
| 12 | Aqua Coat Pool Plastering | 285-714-0527 | $463 | 10 | $46 | 67 | D | 0 | On target | "estimate", "reviews", "hire", "guarantee" are broad negatives on the live campaign; competitor names from Dec 14 not landed; 4 this week | $130 |
| 13 | Florida Sealcoating | 168-852-7101 | $2,587 | 24 | $108 | 67 | D | 0 | On target | 1 conversion in Christmas week (real change by gate, read again Jan 4); 90-day CPA $115 (95 to 140); two single-RSA groups and two paused groups unchanged | $100 |
| 14 | The Counseling Group | 657-069-3617 | $574 | 2 | $287 | 68 | D | 0 | On target | Two zero weeks are normal here; $545 in December against the $650 plan; nothing leaking | $15 |
| 15 | Scootz | 185-574-5478 | $2,241 | 67 | $33 | 73 | C | +1 | On target | Best week in the series (19 conversions at $25); no-target setting keeps passing; 59% lost to budget; 6 of 7 ad groups one RSA | none confirmed |
| 16 | Affordable Critter Solutions | 227-108-4521 | $312 | 14 | $22 | 78 | C | 0 | On target | Clean; 1 this week is normal; $10 a day loses 33% to budget at $19 | none confirmed |
| none | Filutowski Eye Institute | 192-870-7876 | $9,263 | 101 | $92 | n/a | not REK | n/a | For the record | $411 a day allowed, 75 to 90% lost to budget; two campaigns carry disapproved ads; Accalia edits only | n/a |
| none | Keegan Construction | 145-989-4386 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | Launch window passed; LSA live at $81 a day with 0 clicks. See attention item 8 | n/a |
| none | Color Masters | 426-092-9847 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | Three paused REK campaigns, no changes in 30 days, no context | n/a |
| none | Citrus Landscape Sanford, St. Pete | 661-421-1700, 776-474-8949 | $5,274, $2,455 | 48, 18 | $110, $136 | n/a | scope | n/a | Confirm scope | No REK change this week; Sanford PMax at $222.50 a day | n/a |
| none | Jupiter Boat Supply, Byers Fence | 216-859-2093, 870-428-8862 | $0, $970 | 0, 7 | n/a, $139 | n/a | paused or excluded | n/a | | Byers paused both campaigns Dec 21 ($43 that day); nothing since | n/a |

## Week over week (Dec 21 to 27 against Dec 14 to 20, search, PMax and display only)

Context only. Nothing in the action plan comes from this table. Christmas Day is inside this week.

| Account | Spend | Clicks | CTR | CPC | Conv | CPA | Read |
|---|---|---|---|---|---|---|---|
| Patio Style | $160 to $136 (-15%) | 57 to 55 | 6.8% to 6.7% | $2.80 to $2.48 | 1 to 3 | $160 to $45 | $17 a day |
| Progetto Shades | $619 to $536 (-13%) | 138 to 118 | 5.0% to 4.8% | $4.49 to $4.55 | 0 to 3 | n/a to $179 | Budgets cut Dec 24; conversions back |
| Rover Veterinary Care | $508 to $403 (-21%) | 46 to 43 | 12.3% to 11.3% | $11.05 to $9.36 | 3 to 1 | $169 to $403 | Normal variation (gate 6) |
| Florida Sealcoating | $636 to $493 (-23%) | 86 to 105 | 4.5% to 1.9% | $7.40 to $4.69 | 8 to 1 | $80 to $493 | Real change by gate 6; Christmas week; read again Jan 4 |
| Scootz | $525 to $483 (-8%) | 175 to 217 | 7.0% to 7.8% | $3.00 to $2.23 | 13 to 19 | $40 to $25 | Real change upward (gate 6) |
| The Counseling Group | $132 to $116 (-12%) | 31 to 28 | 5.1% to 4.9% | $4.25 to $4.16 | 0 to 0 | n/a | Small numbers, normal here |
| Precision GPR | $666 to $605 (-9%) | 62 to 49 | 6.0% to 6.7% | $10.74 to $12.35 | 5 to 0 | $133 to n/a | Zero is the tracking break (attention item 1); gate 6 says normal variation on the counted series |
| Herrell Plumbing | $1,023 to $374 (-63%) | 124 to 74 | 4.2% to 4.1% | $8.25 to $5.05 | 9 to 4 | $114 to $93 | PMax capped Dec 21; Search only since |
| All Phase Pool Remodeling | $307 to $232 (-24%) | 31 to 40 | 4.8% to 10.8% | $9.91 to $5.81 | 4 to 7 | $77 to $33 | Normal variation; Brand carried 6 calls |
| Aqua Coat | $122 to $86 (-29%) | 18 to 10 | 4.4% to 3.3% | $6.79 to $8.64 | 0 to 4 | n/a to $22 | Normal variation |
| M&S Asphalt Paving | $250 to $216 (-14%) | 21 to 17 | 7.3% to 7.1% | $11.91 to $12.71 | 1 to 0 | $250 to n/a | Thin |
| Rover Reno PPC | $265 to $218 (-18%) | 90 to 69 | 17.3% to 12.5% | $2.95 to $3.16 | 4 to 4 | $66 to $54 | Flat |
| Quality Paralegal Services | $334 to $263 (-21%) | 84 to 81 | 5.9% to 6.2% | $3.97 to $3.24 | 13 to 4 | $26 to $66 | Real change by gate 6; rate test fails (p 0.08); Christmas week |
| Affordable Critter Solutions | $75 to $71 (-6%) | 22 to 17 | 9.9% to 7.4% | $3.43 to $4.17 | 5 to 1 | $15 to $71 | Normal variation (band 0 to 7.6) |
| REK Marketing | $103 to $86 (-17%) | 10 to 8 | 3.8% to 2.9% | $10.30 to $10.72 | 0 to 0 | n/a | Still 0 |
| ProShield | $627 to $539 (-14%) | 28 to 23 | 3.1% to 4.0% | $22.38 to $23.45 | 2 to 1 | $313 to $539 | Second week live; budget halved Dec 23 |
| Filutowski Eye Institute | $2,127 to $1,896 (-11%) | 163 to 182 | 5.3% to 4.9% | $13.05 to $10.41 | 31 to 20 | $69 to $95 | Not REK |

Bid competition: auction insights are unavailable on this token. Rank-lost impression share over 30 days is the proxy. Highest rank loss among enabled search campaigns over $100: Quality Paralegal main campaign 72 percent and Immigration Document Prep 69 percent, Herrell Search 66 percent, Progetto Shades & Blinds 64 percent and Exterior & Patio 60 percent, M&S Orlando Metro 59 percent, Affordable Critter 57 percent, Progetto Motorized 55 percent, Patio Style Outdoor Furniture 54 percent, M&S Volusia 52 percent and Sealcoating 52 percent, Rover Reno Brand 52 percent. Budget-capped (lost to budget above 50 percent): Filutowski on four campaigns (75 to 90 percent), Patio Style Outdoor Kitchens 85 percent, Precision GPR Branded 63 percent, All Phase main 60 percent, Scootz 59 percent, Precision GPR Services 59 percent, ProShield Repair 59 percent, Quality Paralegal Spanish 58 percent, Precision GPR Utility Mapping 51 percent and DSA 51 percent, Florida Sealcoating Commercial 50 percent. Largest CPC moves this week: Herrell $8.25 to $5.05 (PMax gone from the mix), All Phase $9.91 to $5.81, Florida Sealcoating $7.40 to $4.69 (display clicks in the mix), Rover Jupiter $11.05 to $9.36, Scootz $3.00 to $2.23, Precision GPR $10.74 to $12.35.

## Changes made in the past week (Dec 21 to 28) and their impact

change_event misses Editor uploads, shared-list keywords and conversion action settings, so change_status is cited where it tells a different story. The fleet-wide change_status CAMPAIGN_BUDGET and CAMPAIGN "CHANGED" rows on Dec 24, 27 and 28 with no value change are Google-side refreshes again (Rover Jupiter still $30, $50, $20, $10; Quality Paralegal still $28, $17, $5) and are not listed below.

| Account | When | Who | What | Impact so far |
|---|---|---|---|---|
| Precision GPR | Dec 22 to 23 | Editor upload, no login in change_event | 30 RSAs added (Concrete Scanning 6, Utility Mapping 10, GPR Scanning 6, Services 8) and 24 ad edits; 54 of 57 enabled RSAs now land on /concrete-offer or /utility-offer | Form leads moved to the secondary "LP - Form Lead" action; 0 counted conversions this week. Attention item 1 |
| ProShield | Dec 21 to 28, daily | tom@rekmarketing.com (web client and mobile app) | Repair budget $98 to $49 (Dec 23); competitor negatives rj garage door, access garage door, golden state garage, castle garage, open sesame, johnson garage, pierce garage, precision doors; DIY negatives lining up, aligning, without power; "garage door won't close" and "garage door won't open" as negatives (Dec 28); 5 keywords paused Dec 21 to 24 (fix garage door, garage door fix, broken garage door, fix garage door opener, garage door opener not working) | $539, 23 clicks, 1 conversion this week. The two Dec 28 negatives collide with four enabled keywords. Attention item 2 |
| Progetto Shades | Dec 24 | tom@rekmarketing.com (mobile app) | Budgets: Shades & Blinds $30 to $24, Motorized & Smart $12 to $6 | Daily total $90 to $78; December still lands at 112% |
| Patio Style | Dec 21, 23, 27 | paidads@rekmarketing.com | Budgets Outdoor Furniture and Outdoor Kitchens $9 to $7 (Dec 21); 3 campaign negatives on Outdoor Furniture (bj's outdoor, amish adirondack chairs, wicker chairs) and a bid change $12.96 to $13.00 (Dec 23); 3 phrase keywords added via a Google recommendation (Dec 27) | Account at $17 a day; this week $136 for 3 conversions. "tables chairs for sale" needs a word. Attention item 5 |
| M&S Asphalt Paving | Dec 22 to 24 | Editor upload | New campaign Millings - Volusia ($6 a day, 1 ad group, 10 keywords, 1 RSA pending review); keyword edits across the three live campaigns; Orlando Metro budget reads $13 | No impressions yet. Budgets now allow 139% of $1,200 |
| Herrell Plumbing | Dec 27 to 28 | change_status only (ad group, ad and budget rows on the Search campaign; a campaign row on PMax at 11:23 UTC today) | Values unchanged at pull time ($33 and $78.57) | Nothing to measure; PMax stopped on its own cap Dec 21 |
| Quality Paralegal | Dec 22 to 27 | change_status only | Ad rows changed on five days; three RSAs sit PAUSED with ad strength PENDING in the two main ad groups | No change_event in 30 days. If these are new ads, they are not yet enabled |
| Rover Veterinary Care | none | | No change_event since Tom's Dec 14 location exclusions; change_status shows 7 keyword rows Dec 22 and ad rows through Dec 26 | Dec 14 negatives not added |
| Florida Sealcoating | none since Dec 16 | | change_status shows only asset and ad rows | |
| All Phase, Aqua Coat, Rover Reno, Scootz, The Counseling Group, Affordable Critter, REK Marketing | none this week | | Last change_event Dec 14, Dec 14, Dec 11, Dec 17, Dec 17, Dec 17, Dec 14 respectively | Dec 21 lists for these accounts have not been applied |
| Keegan Construction | none since Dec 15 | | LSA budget still $81 a day; customer asset row Dec 16 | Search not built |
| Byers Fence | Dec 21 | byersfence83@gmail.com | PMax campaign paused (Search paused the same morning) | Not REK PPC |
| Filutowski | Dec 21 | catie.daus@gmail.com (API) | 2 keywords added ("ophthalmologist orlando") | Not REK |

### Dec 21 action plan reconciliation

Landed: ProShield budget back to $49 (item 6, the confirm part); Progetto budgets down (item 2, partly: $78 a day, not $49); Progetto trigger test answered by live conversions (item 2); All Phase "Contact Form" included (item 5); ProShield DIY negatives lining up and aligning, plus eight competitor names (item 6).

Not landed: American Impact status (item 1); Herrell scope answer, four product negatives, "harrell" removal, six RSAs (item 3); Precision GPR dig-line negatives and call action cleanup (item 4), and the account picked up a new tracking break; All Phase budgets to $33 or a recorded OK, ten competitor negatives (item 5); ProShield context entry and budgets row, four DIY negatives (nothing in the way, excessive closing force, loud noise, makes a noise), six RSAs, the "AI-qualified call leads" action (item 6); Rover Jupiter budgets, ten negatives, POOR RSA, two RSAs (item 7); Scootz wheelchair confirmation, six RSAs (item 8); Patio Style directions, January budgets, synergy, six RSAs, three paused groups (item 9); M&S budgets (moved the other way), call categories, seven negatives, seven RSAs (item 10); Rover Reno call action, four negatives, POOR RSA, seven RSAs (item 11); Aqua Coat twelve competitor negatives, two paused groups (item 12); Florida Sealcoating negatives, two RSAs, two paused groups, 1-8-333-PAVEIT test (item 13); Quality Paralegal POOR RSA, five RSAs (item 14); Keegan LSA weekly budget, search build, inherited budget, tracking (item 15); REK Marketing trigger test, seven vertical negatives (item 16); target CPAs, Citrus scope, Manoj note (item 18).

## Deep dive 1: Precision GPR (554-113-4760), score 54 F, down 3

| Category | Score |
|---|---|
| Conversion Tracking | 45 |
| Wasted Spend | 60 |
| Account Structure | 55 |
| Keywords & Targeting | 55 |
| Ads & Assets | 60 |
| Bidding & Settings | 50 |

Context applied: under active cleanup since Aug 2026; Tom manages it since Dec 10; the $2,500 is a hard maximum and the account is judged on cost per conversion.

Snapshot, 30 days: seven enabled search campaigns, all Maximize Conversions with no target. $2,585, 229 clicks at $11.29, 13 counted conversions at $199 (lp_contact_form 8, Calls from ads 3, Calls from Smart Campaign Ads 2). 90 days: $8,011, 618 clicks, 55 conversions, $146 (range $116 to $185). Weekly counted conversions since Sep 14: 7, 6, 9, 7, 2.5, 6.5, 5, 6, 0, 2, 2, 4, 4, 5, 0; the trend gate calls this week's zero normal variation (band 0 to 9.3) on the counted series, but the counted series is wrong for this week, see below.

| Campaign | Budget/day | 30d spend | Clicks | Counted conv | All conv | 90d spend | 90d conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|
| LP Search - Concrete Scanning | $18 | $569 | 27 | 1.3 | 8.3 | $1,689 | 7.8 | 51% | 39% | 11% |
| LP Search - Services | $13 | $408 | 32 | 2.0 | 9.0 | $1,413 | 9.0 | 33% | 59% | 8% |
| LP Search - Utility Mapping | $12 | $378 | 40 | 1.0 | 10.0 | $1,240 | 6.5 | 27% | 51% | 22% |
| LP Search - Location | $13 | $355 | 21 | 2.7 | 5.7 | $1,061 | 5.7 | 49% | 39% | 12% |
| LP Search - GPR Scanning | $10 | $313 | 31 | 2.0 | 7.0 | $1,250 | 8.0 | 36% | 48% | 16% |
| LP DSA - All Pages | $10 | $297 | 40 | 3.0 | 12.0 | $724 | 11.5 | 13% | 51% | 37% |
| LP Branded | $8 | $266 | 38 | 1.0 | 9.0 | $633 | 6.5 | 14% | 63% | 24% |

### Findings

**The primary form action went silent on Dec 18 and a secondary action took over on Dec 22.** Daily all-conversions since Dec 15: lp_contact_form 0.7, 0.3, 2, 2 (Dec 15 to 18) then nothing; "LP - Form Lead" 1 on Dec 22, 1 on Dec 26, 1 on Dec 27, its first entries since a single one earlier in the quarter. "LP - Form Lead" is a Google tag page action (type WEBPAGE, one per click), secondary and excluded; lp_contact_form is a GA4 custom event, primary and included. The switch lines up with the Editor upload of 30 RSAs on Dec 22 and 23: 33 enabled RSAs now land on precisiongpr.com/concrete-offer and 21 on /utility-offer, 3 on the home page. The offer pages carry the Google tag and not the GA4 event, or the GA4 event name differs there. Either way the week's counted total is 0 when 3 forms and 2 "Michael Phone Number (305)" calls (also secondary) arrived. This is a verified break in the primary set. "LP - Call" (primary, included) has never fired and "Phone Call" (primary, DEFAULT category, included) has never fired; "**LP - Calls From Ads" is secondary and has never fired. Five call actions are primary (Calls from ads, Calls from Smart Campaign Ads, Smart campaign ad clicks to call, LP - Call, Phone Call); only the first two record anything.

**Spend is at the hard maximum and the real CPA is unknown until the tag is fixed.** November $2,465 (99 percent). December $2,272 through Dec 27, the last seven days at $86 a day against $84 of budgets, landing at about $2,608 (104 percent). Counted 90-day CPA $146 (range $116 to $185) against $142 last week, both spend and CPA up, which is the protocol's condition; but at least five December leads are sitting on secondary actions, so the counted CPA overstates the true one. Judge the month after the fix, with the secondary actions added back.

**Quality Score and the watch list.** 58 enabled keywords (38 phrase, 19 exact, 1 broad). Eleven at QS 1 to 3 carry $432 (19 percent): "Ground Penetrating Radar" exact QS 3 ($108, 11 clicks, 0 in 30 days; $286, 29 clicks, 0 in 90), "Utility Survey" phrase QS 2 ($88, converted once), "concrete x ray" phrase QS 3 in Location ($66), "gpr concrete scanning" QS 2 ($53, converted once). 19 zero-conversion keywords over $10 carry $1,228 in 30 days, but the largest converted over 90 days: "Underground Utility Survey" 4 on $828, "Ground Scanning Services" 3 on $757, "Concrete Scanning" 3 on $722. Gate 1 needs 62 clicks at the account's 8.9 percent rate plus a target CPA; "Ground Penetrating Radar" exact is at 29 of 62.

**The GPRS competitor traffic still converts and stays.** "gprs" $88, "gprs orlando" $58 and "gprs concrete scanning" $34 this month; over 90 days gprs terms converted 5.5 times. Last week's withdrawal stands. Real waste is dig-line and engineering firm queries: "sunshine dig" $17, "topographic survey" $15, "diggers hotline website" $11, "ontario dig authority phone number" $10, "digsafe florida" $10, "parking garage restoration contractors" $12, "level engineering and inspection" $10, "intertek tampa" $8, "ssmc survey" $8, "sunshine locates" $8, "s&n locating" $9, "concrete scanning and cutting" $25, about $150 in 30 days. Dedupe against LP NKWs (227 members) and the two campaign negatives: none of these tokens is present; "811", "before you dig" and "geoscope locating" are. Converting-terms test: "compaction test company" (1), "civil engineering" (1), "engineering companies near me" (1) and "superior technologies orlando" (1) all converted in 90 days, so "compaction", "engineering" and "superior" must not be negatives.

**Structure and ads.** Seven paused ad groups sit inside live campaigns (Precisiongpr in Branded; Concrete Scanning; Tampa Bay, Orlando and Concrete X Ray Orlando in Location; Utility Scanning in Services; Utility Map in Utility Mapping). Every enabled ad group now has two RSAs after the upload, but four of them are POOR (Gpr Concrete Scanning, Concrete X Ray Near Me, Ground Scanning Services, Slab Scanning). Devices: desktop 29 conversions on 234 clicks (12.4 percent), mobile 26 on 380 (6.8 percent); the gate-2 test at three segments gives p = 0.019 against alpha 0.017, so no device recommendation. Mobile bid modifiers of 0.25 to 0.85 are already on five campaigns.

### Prepared change list (suggestions only, nothing executed)

1. Verified, today: fix the form tracking. Open /concrete-offer and /utility-offer, submit a test form, and see which action fires. If it is "LP - Form Lead", set it to primary and included and confirm lp_contact_form does not also fire there. If neither fires, the offer pages are missing the tag. Then recount December with the secondary actions added back before any budget call.
2. Confirm first (contract): December projects to $2,608 against the $2,500 maximum. Holding the seven budgets at $84 a day lands about $2,608; $57 a day for Dec 28 to 31 lands at $2,500.
3. Greenlight (verified, not the client's business): phrase negatives in LP NKWs: sunshine dig, sunshine locates, digsafe, dig safe, diggers hotline, dig authority, topographic, intertek, ssmc, level engineering, parking garage, s&n locating, cutting. No enabled keyword and no converting term contains these. Not added: gprs, compaction, engineering, superior, 811 (present), before you dig (present).
4. Housekeeping: set the three never-firing primary call actions (Smart campaign ad clicks to call, LP - Call, Phone Call) to secondary so one call cannot count twice when a tag does fire; keep Calls from ads and Calls from Smart Campaign Ads.
5. Greenlight: rewrite the four POOR RSAs; remove or re-enable the seven paused ad groups.
6. Not enough data yet: "Ground Penetrating Radar" exact (29 of 62 clicks plus a target CPA); any bid or budget change on performance until the tracking is fixed and recounted.

## Deep dive 2: Patio Style (596-555-8707), score 48 F, unchanged

| Category | Score |
|---|---|
| Conversion Tracking | 40 |
| Wasted Spend | 55 |
| Account Structure | 55 |
| Keywords & Targeting | 50 |
| Ads & Assets | 40 |
| Bidding & Settings | 50 |

Context applied: the client's primary conversion is Get Directions, then calls, then forms; Directions counted as primary would be intended. Agreed budget $2,000 a month. Navdeep (paidads@) is the only assigned manager; Tom's last edit was Dec 10. Data-driven attribution since Dec 10.

Snapshot, 30 days: $2,718, 519 clicks, 12 counted conversions at $227 (Calls from ads 7, Thank you page 3, Website Call 2). 90 days: $7,587, 2,205 clicks, 39 conversions, $195 (range $149 to $259). Three enabled campaigns at $17 a day in total since Navdeep's Dec 21 cut; four paused campaigns still hold $1,573 of the 30-day spend (Twin-Eagles $885, Napoleon $405, Pergolas 2 Dec $203, old Pergolas $80).

| Campaign | Status | Budget/day | Bidding | 30d spend | Clicks | Counted conv | All conv | 90d spend | 90d conv | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PS / Search / Outdoor Furniture | enabled | $7 | Maximize Clicks, $2.50 ceiling | $507 | 325 | 5 | 220 | $2,356 | 18 | 27% | 54% |
| PS / Search / Outdoor Kitchens | enabled | $7 | Manual CPC | $470 | 37 | 2 | 10 | $1,562 | 5 | 85% | 6% |
| PS / Search / Brand | enabled | $3 | Maximize Conversions | $168 | 30 | 5 | 18 | $677 | 15 | 15% | 2% |
| Twin-Eagles & Delta Heat 18 Nov | paused Dec 9 | $20 | | $885 | 72 | 0 | 4 | $975 | 0 | | |
| Napoleon 18 Nov | paused Dec 9 | $20 | | $405 | 31 | 0 | 6.5 | $575 | 0 | | |
| Pergolas & Louvered Roofs 2 Dec | paused Dec 10 | $15 | | $203 | 18 | 0 | 4 | $203 | 0 | | |
| PS / Search / Pergolas & Louvered Roofs | paused Dec 2 | $10 | | $80 | 6 | 0 | 1 | $1,282 | 1 | | |

### Findings

**Directions are still not counted, thirteenth week.** Local actions - Directions recorded 42 in 30 days (36 in December), Get directions (GTM) 24, the GA4 import 25, Store visits 15.5; all four are excluded. The counted set is 7 calls from ads, 3 thank-you pages and 2 website calls. The Brand campaign on Maximize Conversions is learning from 5 signals a month. The three "Send us a message" and "Phone Call Click" actions are still categorized GET_DIRECTIONS. Open since Sep 28.

**December lands on the line and January is set to underspend.** $2,135 through Dec 27 at $19 a day for the last seven, projecting about $2,203 (110 percent). The overage is the $1,839 spent before Dec 9. At $17 a day January would be about $517 (26 percent of $2,000). Outdoor Furniture is the only campaign that clears the 30-conversion gate over 90 days (18 conversions, it does not; the account does at 39, $195, range $149 to $259). Last week's suggestion of $66 a day for January still stands as the figure that matches the agreement; the client decides.

**Navdeep accepted a Google keyword recommendation on Dec 27.** Three phrase keywords went into the Patio Furniture ad group with client type GOOGLE_ADS_RECOMMENDATIONS at 23:12 UTC: "outdoor patio table set", "outdoor patio furniture table and chairs", "tables chairs for sale". The third has no outdoor or patio word and will match indoor dining and kitchen furniture queries at $2.50 a click; the Master Negatives list has "indoor furniture" phrase, which catches only queries that say "indoor". Check that auto-apply recommendations is off in the account settings; this one was applied by a logged-in user, which is fine, but the keyword text is not.

**Keywords, terms and ads.** 67 enabled keywords (48 phrase, 19 exact). Five at QS 1 to 3 carry $37. Ten zero-conversion keywords over $10 carry $345; the largest, "outdoor kitchen design" exact ($119, 11 clicks, 0 in 90 days), is 11 of the 320 clicks gate 1 needs at the account's 1.8 percent rate. In the enabled campaigns, generic "outdoor kitchen" queries with no conversion cost $236 in 30 days ("outdoor kitchen" $64, "outdoor kitchen companies near me" $41, "outdoor kitchens near me" $20) and the campaign loses 85 percent of impressions to budget at $7 a day, so it buys a thin slice of a broad query set; this is a budget-and-intent question for Navdeep, not a negative. Confirmed waste: "synergy outdoor kitchens & more" $30 (competitor, absent from every list for the third week), "vestivium outdoor kitchen reviews" $14, "martha stewart patio set" and "martha stewart 3 piece patio set tj maxx" $9, "hampton bay patio furniture" $3, about $70. Dedupe: wicker chairs and bj's outdoor were added Dec 23. Six of seven enabled ad groups have one RSA (Patio Furniture - Local, Outdoor Dining Sets, Patio Umbrellas & Shade, Premium Brands at AVERAGE, Brand, New Outdoor Kitchens); three ad groups are paused inside enabled campaigns (Fire Pits & Fireplaces, Outdoor Kitchens, Built-in Grills).

### Prepared change list

1. Confirm first: restore one directions action to primary and included (the GTM action, GA4 import left secondary so a tap counts once). Same ask as Sep 28, Dec 7, Dec 14 and Dec 21.
2. Confirm first (contract and performance): January daily budgets. $66 a day matches $2,000 (suggested split Outdoor Furniture $40, Outdoor Kitchens $16, Brand $10, as on Dec 14); $17 a day is 26 percent. Nothing changes before the client chooses.
3. Confirm first: change "tables chairs for sale" to "outdoor tables chairs for sale" phrase, or remove it. Check the auto-apply recommendations setting.
4. Greenlight (verified, competitor and retail brands): phrase negatives synergy, vestivium, martha stewart, hampton bay, tj maxx in Master Negatives. No enabled keyword or converting term contains them.
5. Greenlight: second RSA in the six single-RSA ad groups, Patio Furniture - Local and New Outdoor Kitchens first; rewrite the AVERAGE Premium Brands RSA.
6. Housekeeping: re-enable or remove the three paused ad groups inside enabled campaigns; fix the GET_DIRECTIONS category on the three message and phone-click actions.
7. Not enough data yet: "outdoor kitchen design" exact (11 of 320 clicks plus a target CPA); any CPA call on a single campaign (Outdoor Furniture 18 of 30).

## Deep dive 3: Rover Veterinary Care Jupiter (750-667-5721), score 60 D, unchanged

| Category | Score |
|---|---|
| Conversion Tracking | 60 |
| Wasted Spend | 55 |
| Account Structure | 65 |
| Keywords & Targeting | 60 |
| Ads & Assets | 60 |
| Bidding & Settings | 60 |

Context applied: call reporting is OFF on purpose (texts on the real number), so zero "Calls from ads" and zero phone_calls are expected and no forwarding number or website call conversion is recommended. The counted actions are Click to call (on website), Book appointment and the contact form; reported CPA overstates the true cost per lead. Agreed budget $2,500 since Dec 14. Baseline Sep 7 to Nov 29: $121 (range $93 to $159).

Snapshot, 30 days: four enabled search campaigns, all Maximize Conversions, $110 a day in total. $1,952, 212 clicks at $9.21, 13 counted conversions at $150 (Click to call on website 9, Book appointment 4; the secondary website call action recorded 1 and the thank-you page 4). 90 days: $5,707, 619 clicks, 43 conversions, $133 (range $103 to $174), inside the baseline. Weekly counted conversions since Sep 14: 5, 7, 4, 3, 2, 4, 7, 5, 4, 4, 5, 3, 1; this week's 1 is normal variation (band 0 to 8.8).

| Campaign | Budget/day | 30d spend | Clicks | Conv | 90d spend | 90d conv | 90d CPA | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|
| Pet Cremation Services | $30 | $826 | 100 | 4.0 | $2,140 | 16.0 | $134 | 56% | 20% | 24% |
| In-Home Pet Euthanasia | $50 | $559 | 34 | 3.7 | $2,090 | 10.9 | $192 | 86% | 0% | 14% |
| Competitors | $20 | $539 | 67 | 3.0 | $1,335 | 9.5 | $141 | 52% | 33% | 14% |
| Brand Campaign | $10 | $28 | 11 | 2.3 | $142 | 6.6 | $22 | 96% | 0% | 4% |

### Findings

**Spend is inside the new figure but the budgets still allow 134 percent.** December $1,932 through Dec 27 at $58 a day for the last seven, landing at about $2,162 (86 percent of $2,500). The four budgets sum to $110 a day ($3,344 a month). In-Home Pet Euthanasia at $50 a day spends $19 a day and loses nothing to budget; Pet Cremation at $30 spends $28 and loses 20 percent; Competitors at $20 loses 33 percent. Which campaign to trim is a performance call and no single campaign has 30 conversions in 90 days, so the suggestion is the same as Dec 14: proportional, or Tom's judgement. $82 a day allows exactly $2,500.

**The Dec 14 negatives have not landed; the leaks are the same ones plus two.** "bridges in home pet euthanasia" $42 (two campaigns), "dog with slipped disc put to sleep" $48 (research), "lots of love dog euthanasia" $22, "hemangiosarcoma in dogs when to euthanize" $20, "pet sematary near me" $14, "dog cemetery" $11, "monarch pet cremation" $8, "pet cremation naples fl" $8 and "pet angel memorial center florida" $25 (naples and pet angel are negatives since Dec 7; these clicks fall in the Nov 28 to Dec 6 part of the window). Confirmed irrelevant spend about $160 in 30 days. Conquest terms that look like waste but are not: "lap of love" terms ($32, $21, $11; "lap of love jupiter" converted once and "laps of love" 2.5 times in 90 days), "safe passages pet cremation" ($18 and $21; "safe passage pet cremation" is an enabled keyword), "monarch pet memorial services" is an enabled keyword, so only the "monarch pet cremation" variant leaks and it is left alone.

**Keywords and ads.** 108 enabled keywords, 106 phrase and 2 exact. Four at QS 1 to 3 spent $0. 15 zero-conversion keywords over $10 carry $775 in 30 days, but "pet cremation" phrase converted 4 times on $342 and "pet cremation services" 4 times on $591 over 90 days; "dog euthanasia" phrase QS 10 ($95, 7 clicks; $225, 11 clicks in 90 days, 0) is 11 of the 80 clicks gate 1 needs at the account's 6.9 percent rate, "pet cremation near me" 21 of 80, "pet crematorium" 14 of 80. Six enabled ad groups; Cat Euthanasia and In-Home Pet Euthanasia have one RSA each (both GOOD); the Competitors ad group has two RSAs and one is still POOR (unchanged since September). Mobile carries 34 of 43 conversions on $4,450; desktop 9 on $1,168; tablet 0 on $89.

**Tracking.** Unchanged and correct for this client: Click to call (on website), Book appointment and the form are primary and included; Calls from ads is primary but records nothing because call reporting is off, which is expected. Enhanced conversions reads OFF.

### Prepared change list

1. Confirm first (contract): daily budgets to about $82 (In-Home $35, Pet Cremation $25, Competitors $15, Brand $7) or a recorded OK for $110.
2. Greenlight (verified, not the client's business): phrase negatives in Account Negatives - Master: bridges, lots of love, hemangiosarcoma, sematary, dog cemetery, faithful companion, twin oaks, petsmart, slipped disc. Dropped as present: pet angel, pet cemetery (broad), naples, pet cremation of palm beach county. Not added: safe passage, monarch pet memorial services, lap of love (enabled conquest keywords).
3. Greenlight: rewrite the POOR Competitors RSA; second RSA in Cat Euthanasia and In-Home Pet Euthanasia.
4. Not enough data yet: "dog euthanasia" phrase (11 of 80 clicks plus a target CPA), "pet cremation near me" (21 of 80), "pet crematorium" (14 of 80); any CPA call on a single campaign (largest 16 of 30).

## Deep dive 4: All Phase Pool Remodeling (103-111-7688), score 64 D, up 2

| Category | Score |
|---|---|
| Conversion Tracking | 65 |
| Wasted Spend | 60 |
| Account Structure | 60 |
| Keywords & Targeting | 60 |
| Ads & Assets | 75 |
| Bidding & Settings | 60 |

Context applied: two Ads accounts by design; 918-824-8896 holds the paused Jacksonville LSA and is not a duplicate. Agreed budget $1,000 search only.

Snapshot, 30 days: two enabled search campaigns. $1,008, 126 clicks at $8.00, 13 counted conversions at $78 (Calls From Ads 10, Request quote 2, Call (888) 1). 90 days: $2,854, 379 clicks, 44 conversions, $65 (range $50 to $85). Weekly counted conversions since Sep 14: 2, 3, 5, 2, 3, 5, 1, 4, 4, 4, 2, 2, 0, 4, 7; this week's 7 is normal variation by the trend gate.

| Campaign | Budget/day | Bidding | 30d spend | Clicks | Conv | 90d spend | 90d conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|
| All Phase Pool Remodeling | $30 | Maximize Conversions | $897 | 77 | 5 | $2,752 | 36 | 15% | 60% | 24% |
| All Phase - Brand | $10 | Maximize Clicks, $3 ceiling | $111 | 49 | 8 | $102 | 8 | 93% | 1% | 6% |

### Findings

**"Contact Form" is now primary and included.** It reads primary=True, included=True this week after months as primary but excluded; it has not recorded a counted conversion since (its last all-conversion was Nov 29), so nothing double counts yet. Calls From Ads (many per click), Call (888), Request quote and Contact Form make up the primary set; Phone Calls 60s+ is primary and has never fired. Local actions and store visits stay excluded. Fine.

**December is inside the line; the daily budgets are not.** $927 through Dec 27 at $33 a day, landing at about $1,060 (106 percent). The budgets allow $40 a day, $1,216 (122 percent). Tom's Dec 14 location criteria and the Dec 3 Brand changes are the last edits. The Brand campaign is on Maximize Clicks with a $3 ceiling and reads BIDDING_STRATEGY_LIMITED; it produced 6 of the month's 10 calls from ads on $111, almost all from "all phase pool remodeling" exact (8 conversions on $83), which is the brand doing its job.

**Broad match carries the spend and the competitor names.** 13 broad keywords carry $693 of $821 keyword spend (84 percent). The visible search terms in the main campaign include eleven competitor and retail names with no conversion: "stone mart orlando" $41, "love tile" $23, "leslies pool lake mary" $20 plus two more Leslie's queries $11, "pool solutions ormond beach" $20, "pools by bradley" $20, "pinch a penny sanford" and two more $22 ("pinch a penny" is now a campaign phrase negative; these clicks predate it), "fibertech pool resurfacing" $14, "oxygen pools deland fl" $11, "paradise pools" $7, "pool perfection llc" $4, "all season pools" $4, "florida stucco" $4, about $200 in 30 days. Also "pool" alone, $54 for one click. Not negatives: "pinnacle pools" converted once in 90 days, "clearance pool tile" converted once, "pebbletec" converted once. Dedupe against All Phase Master Negatives (378) and the 22 campaign negatives: none of the eleven names is present; pinch a penny and pool store are.

**Watch list.** Seven zero-conversion keywords over $10 carry $470: "pool remodeling services" broad ($160, 11 clicks; 9 in 90 days, 0), "swimming pool resurfacing near me" broad ($148, 18 clicks; 13 in 90 days, 0), "pool tile replacement" broad ($94, 5 clicks; 11 in 90 days, 0). Gate 1 needs 47 clicks at the account's 11.6 percent rate plus a target CPA; the largest is at 13 of 47. All four enabled ad groups have two or more RSAs (GOOD 4, EXCELLENT 2, AVERAGE 2); Decks & Pavers and Pool Equipment are paused inside the main campaign.

### Prepared change list

1. Confirm first (contract): trim the main campaign to about $23 a day so the two budgets allow 100 percent of $1,000, or record the client's OK for $40.
2. Greenlight (verified, competitor and retail names): phrase negatives in All Phase Master Negatives: stone mart, love tile, leslie, leslies, pool solutions, pools by bradley, fibertech, oxygen pools, paradise pools, pool perfection, all season pools, florida stucco. Dropped as present: pinch a penny, pool store. Not added: pinnacle, clearance, pebble (converting or enabled).
3. Housekeeping: set the never-firing "Phone Calls 60s+" to secondary; re-enable or remove the two paused ad groups.
4. Not enough data yet: "pool remodeling services" (11 of 47 clicks plus a target CPA), "swimming pool resurfacing near me" (18 of 47), "pool tile replacement" (5 of 47); Brand campaign bidding (8 conversions in 90 days).

## Deep dive 5: REK Marketing (390-315-5264), score 44 F, unchanged, internal

| Category | Score |
|---|---|
| Conversion Tracking | 40 |
| Wasted Spend | 40 |
| Account Structure | 55 |
| Keywords & Targeting | 30 |
| Ads & Assets | 55 |
| Bidding & Settings | 50 |

Snapshot, 30 days: one enabled campaign, REK - Philadelphia - Search - Leads, Manual CPC at $10 a day since Dec 14. $694, 64 clicks at $10.84, 0 counted conversions; the account's only counted conversion in 90 days is one GBP Verification form on Nov 5 in a campaign paused since. 90 days: $2,509, 252 clicks, 1 conversion. The Philadelphia campaign alone: $617 and 57 clicks in 30 days, $1,279 and 0 conversions in 90 days, 16 percent impression share, 57 percent lost to budget, 27 percent to rank.

### Findings

**The campaign has never recorded a conversion and the tag has never been tested.** Three primary actions sit on the campaign (Philly - Call from Ad Extension, PHIL - Call from Website Visit (Swap), PHIL - Web Design Form) and none has ever fired; PHIL - Free Audit Form is secondary and has never fired either. 107 clicks in 90 days at a 0.4 percent account rate would need about 1,424 clicks to clear gate 1 even with a target CPA, so no keyword can be judged on conversions. The Dec 7 request for a trigger test of the Philadelphia form and call actions is still open and comes before any other item.

**Quality Score is the keyword finding.** 32 enabled keywords in one enabled ad group (Philadelphia Web Design). Nine at QS 1 to 2 carry $245 (41 percent): "small business website" phrase QS 2 ($175, 16 clicks), "website design company" phrase QS 1 ($45), "web design company philadelphia" exact QS 2 ($18), "website design philadelphia" exact QS 1 ($9). "custom website design" phrase has no score and carries $336 on 31 clicks ($676, 62 clicks in 90 days). The one RSA is GOOD; two ad groups are paused inside the campaign (Philadelphia SEO Services, Philadelphia Web Design - Free Offer).

**Waste is vertical and template queries.** "adobe portfolio" $12, "websites for photographers" $12, "onassis web media" $12, "what is carrd" $11, "american eagle website design reviews" $10, "salon websites" $4, "website design bucks county pa" $7, about $60 in 30 days. Dedupe against Campaign Negatives (193) and the 60 campaign negatives: adobe, carrd, american eagle, church website and wix are present. "hvac website design" $12 is an enabled keyword ("hvac website design philadelphia"), not waste.

### Prepared change list

1. Verified, Tom's call: trigger test the Philadelphia form and both call actions. Nothing else here matters until a conversion can be recorded.
2. Greenlight (verified, not the service): phrase negatives in Campaign Negatives: photographer, photographers, salon, jewelry, onassis, site swan, franchise, for sale, magento. Dropped as present: adobe, carrd, american eagle, church, wix. Not added: hvac (keyword).
3. Housekeeping: decide whether the two paused ad groups come back or go.
4. Not enough data yet: every keyword (largest 62 of 1,424 clicks).

## One-liners for the rest

- **Progetto Shades (416-010-8247), 50 F, up 2.** See attention item 4. 30 days $2,888 for 6 at $481 (Progetto Contact offline 4, Contact 2); 90 days $8,643 for 15 at $576, below the CPA gate. Tom cut the budgets to $78 a day on Dec 24; December lands at about $2,908 (112 percent) because $2,601 was already spent. 46 QS 1 to 3 keywords carry $2,030 of $2,888 (70 percent); "window coverings" phrase QS 3 $517 for 2, "shutter store" phrase QS 1 $337 for 0 (2 in 90 days). 17 of 20 RSAs AVERAGE; Designer Brands and Brand one RSA each. "sunburst shutters for sliding glass doors" $13 served again; sunburst and chrisdowa still absent from iLP Global Negatives. "Call ((858) 338-1678)" still primary but excluded; the two YouTube actions still primary and included. Budget-lost 21 to 32 percent on every service campaign at $78 a day.
- **Herrell Plumbing (113-422-7395), 57 F, unchanged.** See attention item 3. 30 days $3,491 for 31 at $113; PMax $2,514 for 23 (Message leads 14, Phone calls 9) at $109, Search $977 for 8 (Form lead 6, Calls from ads 1, First Time Phone Call 1) at $122. 90 days PMax $4,291 for 46, $93 (range $73 to $121); Search $1,753 for 10, below the gate. Six of six ad groups one RSA, four AVERAGE. QS 1 on "plumber near me" phrase and exact ($64, 0). "harrell" broad negative still on both live campaigns. The Dec 14 product negatives (leak detectors, pipeline dredge, flo by moen, ge gas water heater) not added; "water leak detectors" $9, "pipeline dredge" $4 and "flo by moen" $4 served again. Enhanced conversions reads OFF.
- **M&S Asphalt Paving (827-724-4095), 56 F, down 1.** See attention item 6. 30 days $981 for 4 at $245; 90 days $2,584 for 18 at $144, below the gate. "Call ((386) 215-7466)" and "Calls from ads" still categorized SUBMIT_LEAD_FORM; the never-firing "Calls from ads" still primary. Eight of nine ad groups one RSA (the new Millings RSA pending). Dec 14 negatives not added: "cobblestone driveway" $13 and "hexpave driveway" $13 served again, "scorpion paving" $11 new. "driveway paving companies" phrase: 6.5 conversions on $919 in Volusia, 0 on 13 clicks in Orlando Metro (13 of 67 for gate 1).
- **ProShield (771-172-8482), 58 F, up 1.** See attention item 2. 14 days live: $1,166, 51 clicks at $22.86, 3 counted (AI-qualified call leads 2, First Time Phone Call 1). Repair $49 a day since Dec 23, Brand $5, LSA campaign enabled at $168 a day with 17 clicks and $0 in 30 days. 181 enabled keywords, 18 at QS 1 to 3 carrying $413 (55 percent). Six of six ad groups one RSA. Still open: Known account context entry, budgets row, "AI-qualified call leads" (counted twice this month and not in the conversion action list), four DIY negatives (nothing in the way, excessive closing force, loud noise, makes a noise; "garage door won t close nothing in the way" $31 and "excessive closing force" $28 served again).
- **Rover Reno PPC (961-477-3743), 60 D, unchanged.** 30 days $1,047 for 15.5 at $68 (Book appointment 13.5, Calls from ads 2); 90 days $2,304 for 44 at $52 (range $41 to $68). Seven of seven ad groups one RSA, Competitors POOR. "Call ((775) 800-6463)" still secondary. "animal cemetery" $13 served again (cemetery not added), "west coast pet memorial near me" $9 (competitor), "my dog just passed away" $12, "hamster cremation" $6. Conquest still converts (forever companion reno 2.5, hearts companion 2). No change since Dec 11. Users: info@rovervetcare.com and Tom, both admin.
- **Quality Paralegal Services (447-153-2607), 65 D, unchanged.** See attention item 9. 30 days $1,295 for 40 at $32 (Calls from ads 24, Contact form 11, Calls from website 5); 90 days $4,146 for 138 at $30 (range $26 to $35). Five of five ad groups one enabled RSA; the two POOR ones are still enabled (Spanish Ad group 1, Help in all types of divorces) and three newer RSAs sit paused with PENDING strength. The main campaign reads HAS_ADS_DISAPPROVED, but the disapproved ads are paused expanded text ads and a paused call ad, so nothing live is affected. Rank loss 72 and 69 percent at the $27 target is the target doing its job. No change_event in 30 days.
- **Aqua Coat Pool Plastering (285-714-0527), 67 D, unchanged.** See attention item 11. 30 days $463 for 10 at $46 (Call 813 5, Free Estimate 2, Phone Calls 60+ 2, form 1); 90 days $1,352 for 37 at $37 (range $28 to $49). 4 this week after 0, normal variation. The Dec 14 competitor names not added: "fresh finish pools" $15, "gulfstream pools" $14, "aquacal" $11, "next level pools" $6, "gilleys" $5, "luv tile" $4 served again, plus "pinch a penny" $34 and "epoxy paint for pools" $18. Two paused ad groups inside the live campaign (Decks, Pool Equipment).
- **Florida Sealcoating (168-852-7101), 67 D, unchanged.** See attention item 9. 30 days $2,587 for 24 at $108 (Calls from ads 14, Free Estimate Form 6, Call 407 4); 90 days $8,959 for 78 at $115 (range $95 to $140). November 89 percent, December projecting 89 percent, budgets $88 a day ($40, $28, $15, display $5). Weekend and Friday spend sits near $5 on the ad schedule. Two single-RSA groups (both Pothole Repair) and two paused groups (Driveway Sealing, Crack Sealing) unchanged. Dec 14 competitor negatives not added: "lewis property services" $17, "asphalt team" $16, "superior roadway services" $7, "dmi paving and sealcoating" $10 (dmi is a negative on Branded only). "all asphalt" stays withdrawn (converted 0.5). "asphalt plants" $59 served although "plants" is a phrase negative; check the date of that click.
- **The Counseling Group (657-069-3617), 68 D, unchanged.** $574 for 2 at $287; 90 days $1,844 for 6, below every gate; two zero weeks are normal here. $545 in December on the $650 plan at $26.50 a day, Monday to Friday. Enhanced conversions reads OFF, correct. Competitor names from the window are already negatives (mindful practice, laura miller, gulyayeva, jo ann cook; those clicks predate Dec 7 and Dec 17). Nothing new to add. Standing confirm-first on faith-specific queries ("catholic marriage therapist" $4, "premarital islamic counselling" $4).
- **Scootz (185-574-5478), 73 C, up 1.** 30 days $2,241 for 67 at $33 (Booqable Purchases 43, Calls from ads 24); 90 days $5,817 for 131 at $44 (range $38 to $52). This week 19 conversions on $483, the best week since September and a real change upward by the trend gate; the last two weeks convert at 8.2 percent against 3.0 percent before Dec 7 (gate 2, p below 0.001), so the no-target setting keeps its result. 59 percent of impressions lost to budget at $75 a day; November 99 percent, December 99 percent. 28 keywords, none below QS 5. Six of seven ad groups one RSA (all EXCELLENT or GOOD). Wheelchair negatives from Dec 17: still a confirm-first on intent.
- **Affordable Critter Solutions (227-108-4521), 78 C, unchanged.** $312 for 14 at $22 (Calls From Ads 7, Website calls 5, form 2); 90 days $888 for 46 at $19. 1 this week after 5 is normal variation. $10 a day loses 33 percent to budget. Nothing leaking beyond "dr critter" $4 and "a&e wildlife removal" $3. The $15 a day client ask stands.
- **Filutowski Eye Institute (192-870-7876), not scored, not REK.** $9,263 for 101 at $92 in 30 days; 90 days $38,934 for 455 at $86. Four of five campaigns lose 75 to 90 percent to budget at $411 a day. Cataracts and Eye Surgery campaigns carry disapproved ads. Five of five ad groups one RSA. Only catie.daus@gmail.com edits (two keywords Dec 21). For the record.
- **Keegan Construction (145-989-4386), pre-launch, overdue.** See attention item 8. Tracking unchanged: "Submit lead form (3)" primary but excluded, two "Calls from ads" actions both primary. Inherited campaign paused at $130 a day with the 360-member list attached only to it. LSA campaign $81 a day, 6 to 10 impressions a day, 0 clicks, $0. Tom is a Standard user; keeganconstruction1@gmail.com is the admin. Robbie edited the LSA criteria Dec 11.
- **Color Masters (426-092-9847), pre-launch.** Three paused REK campaigns ($45, $25, $8), no change in 30 days. No context, no agreed budget. The LSA account shows 57 clicks and $0 in 30 days.
- **Citrus Landscape Sanford and St. Pete.** No REK change this week. Sanford PMax: $5,274 for 48 at $110 in 30 days, this week $1,060 for 10; St. Pete $2,455 for 18 at $136, this week $622 for 4. Enhanced conversions reads OFF on both. Sarasota paused. Scope still needs Tom's word.
- **All Phase Pool Remodeling - Jacksonville (918-824-8896).** Search and LSA paused, nothing leaking; "Submit lead form" still last click, the one lead action in the fleet that did not move on Dec 24 (paused account, expected).
- **Jupiter Boat Supply (216-859-2093).** Paused, no changes. "Purchase (1)" still last click.
- **Byers Fence (870-428-8862).** The client paused both campaigns Dec 21 after $970 for 7 in 30 days. Not REK PPC.
- **LSA-only accounts (out of scope):** Straightline Fence ($2,135, 18 leads, 47 all), Byers Fence LSA ($1,692, 11), Roeling Green Lawns ($218, 5), All Phase Orlando LSA ($202, 5), ABC Pressure Wash (the client raised the LSA budget from $285.71 to $1,428.57 a day on Dec 4 with its own login; 4 clicks, $0), Color Masters LSA ($0), Statewide Home Remodeling ($0), Spectrum Electric and Citrus Sarasota (paused).

## Optimization opportunities (fleet)

New negatives, deduped against live lists, enabled keywords and converting 90-day terms, by account: Precision GPR (sunshine dig, sunshine locates, digsafe, dig safe, diggers hotline, dig authority, topographic, intertek, ssmc, level engineering, parking garage, s&n locating, cutting), Rover Jupiter (bridges, lots of love, hemangiosarcoma, sematary, dog cemetery, faithful companion, twin oaks, petsmart, slipped disc), All Phase (stone mart, love tile, leslie, leslies, pool solutions, pools by bradley, fibertech, oxygen pools, paradise pools, pool perfection, all season pools, florida stucco), Patio Style (synergy, vestivium, martha stewart, hampton bay, tj maxx), REK Marketing (photographer, photographers, salon, jewelry, onassis, site swan, franchise, for sale, magento), plus the Dec 21 lists that have not landed for Herrell (leak detectors, pipeline dredge, flo by moen, ge gas water heater), M&S (masci, cobblestone, hexpave, pervious, james asphalt, allison asphalt, whitehurst, now also scorpion paving), Rover Reno (cemetery, hamster, passed away, peaceful crossings, west coast pet memorial), Aqua Coat (fresh finish, gulfstream, aquacal, aqua cal, next level pools, gilleys, mr pool, holloway, luv tile, aquabella, pinch a penny, epoxy), Florida Sealcoating (lewis property, asphalt team, superior roadway, dmi on the service campaigns), ProShield (nothing in the way, excessive closing force, loud noise, makes a noise), Progetto (sunburst, chrisdowa).

Negatives to remove or reconcile: Aqua Coat "estimate", "reviews", "hire", "guarantee" (broad, on the live campaign); Herrell "harrell" broad (blocks a converting brand misspelling); ProShield "garage door won't close" and "garage door won't open" against the four enabled keywords of the same text (pause the keywords or drop the negatives). Confirm with Tom: Scootz wheelchair set.

New keywords to add: none recommended this week. Patio Style's three Dec 27 additions came from a Google recommendation; one of them should be narrowed (attention item 5).

Bid and budget adjustments, all contract items or confirm-first: Precision GPR to about $57 a day for Dec 28 to 31 or a recorded OK to finish at $2,608; Rover Jupiter budgets to about $82 a day or a recorded OK for $110; All Phase main campaign to about $23 a day or a recorded OK for $40; M&S to about $39 a day (the new Millings campaign included) or a recorded OK for $55; Patio Style January budgets ($66 a day matches $2,000); Progetto's January daily total ($78 now allows $2,371, 91 percent, which is inside); Herrell PMax once the scope is answered. No bid-strategy change clears a gate this week.

Competitive read (rank-lost share as the proxy): Quality Paralegal loses 72 and 69 percent to rank at a $27 target and converts at $30, so the target is doing its job and this week's dip is demand, not rank; Herrell Search loses 66 percent at a $20 ceiling with QS 1 and 3 on its main keywords, a landing page and Quality Score story before a bid story; Progetto loses 45 to 64 percent on every service campaign with 70 percent of spend on QS 1 to 3 keywords, the same story; Patio Style Outdoor Furniture loses 54 percent to rank at a $2.50 ceiling and 27 percent to budget at $7 a day; Precision GPR loses more to budget (39 to 63 percent) than to rank (8 to 37 percent), so at the hard maximum the lever is query quality, not bids. Conquest keeps paying where it is run on purpose: Rover Reno (forever companion, hearts companion), Rover Jupiter (lap of love terms), Scootz (buena vista, scooter king, gold mobility), Precision GPR (gprs).

## Prioritized weekly action plan

Nothing below was executed. Greenlight items are inside the standing scope of negatives and ad coverage and passed the verified-break test or the dedupe; confirm-first items touch budgets, bidding, conversion settings or client intent. All change lists are addressed to Tom.

1. **Precision GPR, today.** Test the form on /concrete-offer and /utility-offer and fix the primary set ("LP - Form Lead" to primary and included, or the GA4 event onto the offer pages). Recount December with the secondary actions before judging the $2,608 against the $2,500 maximum. Then the thirteen dig-line negatives and the call action cleanup.
2. **ProShield, today.** Pause the four "garage door won't close" and "won't open" keywords or remove the two Dec 28 negatives. Write the Known account context entry and the budgets-page row ($54 a day since Dec 23). Four DIY negatives, six RSAs, the "AI-qualified call leads" action.
3. **Herrell Plumbing, today (contract).** Say whether the $1,000 covers the pay-per-lead PMax campaign; December is $3,340 or $1,006 depending on the answer. PMax restarts on Jan 1 at $78.57 a day unless the budget changes. Then the four product negatives, "harrell", six RSAs.
4. **Patio Style, this week.** Directions action to primary (open since Sep 28). January budget decision from the client ($17 a day is 26 percent, $66 a day is 100 percent). Narrow or remove "tables chairs for sale". Five competitor negatives, six RSAs, three paused ad groups.
5. **Keegan Construction, this week.** The agreement's search launch is overdue. Build bathroom and kitchen search campaigns at about $33 and $16 a day, or record with the client why the launch moved. Before any search campaign is enabled: cut or rebuild the inherited $130 a day campaign, include "Submit lead form (3)", demote one of the two "Calls from ads" actions. Confirm the LSA weekly budget behind the $81 a day.
6. **M&S Asphalt, this week (contract).** Budgets to about $39 a day across four campaigns or a recorded OK for $55. Fix the two call action categories and the duplicate "Calls from ads". Eight negatives, eight RSAs (Millings once its RSA is approved).
7. **Progetto Shades, this week.** $78 a day is inside for January; the December overage is sunk. Sunburst and chrisdowa, the (858) and YouTube actions, two RSAs, and a Quality Score plan for the 46 keywords that carry 70 percent of spend.
8. **Rover Veterinary Care, this week.** Budgets to about $82 a day or a recorded OK for $110. Nine negatives, the POOR Competitors RSA, two second RSAs.
9. **All Phase, this week.** Main campaign to about $23 a day or a recorded OK for $40. Twelve competitor and retail negatives. Demote "Phone Calls 60s+".
10. **Aqua Coat, this week.** Remove "estimate", "reviews", "hire", "guarantee" from the live campaign's negatives (confirm first). Twelve competitor negatives, two paused ad groups.
11. **Rover Reno, this week.** Website call action to primary. Five negatives, the POOR Competitors RSA, seven RSAs.
12. **Quality Paralegal and Florida Sealcoating, Jan 4.** Read the Christmas-week dip again with another week of data. Nothing to change on it now. Quality Paralegal: enable or remove the three paused PENDING RSAs, rewrite the two POOR ones. Florida Sealcoating: four competitor negatives, two RSAs, two paused groups, the 1-8-333-PAVEIT test.
13. **Scootz, this week.** Keep the no-target setting. Confirm the wheelchair negatives. Six RSAs.
14. **REK Marketing, Tom's call.** Trigger test the Philadelphia form and call actions. Nine vertical negatives.
15. **The Counseling Group and Affordable Critter.** No action needed beyond the standing confirm-first on faith-specific queries (Counseling) and the $15 a day client ask (Critter).
16. **Scope and housekeeping for Tom:** American Impact status (two inactive links, third week); Citrus Sanford scope; target CPAs for the seven accounts Tom manages so gate 1 can run; remove the Manoj Standard-access note from the protocol; add ProShield to Known account context; record Keegan's revised launch date.

Fleet-level: eleven of the sixteen scored accounts have at least one enabled ad group with a single RSA (Herrell 6 of 6, Rover Reno 7 of 7, Quality Paralegal 5 of 5, REK Marketing 1 of 1, ProShield 6 of 6, M&S 8 of 9, Patio Style 6 of 7, Scootz 6 of 7, Rover Jupiter 2 of 6, Florida Sealcoating 2 of 11, Progetto 2 of 9). Fully covered: All Phase, Aqua Coat, The Counseling Group, Precision GPR (after the Dec 22 upload) and Affordable Critter.

## Not enough data yet (fleet)

Every item here failed a gate this run. Gate 1 (zero conversions) could not run anywhere because no account has a target CPA on file; the click counts are against the gate's click threshold at each account's own 90-day rate (15 items scanned).

| Account | Item | Status | Needed |
|---|---|---|---|
| Precision GPR | any CPA, bid or budget judgement | counted conversions understated since Dec 22 | fix the tag and recount first |
| Precision GPR | desktop versus mobile | 29 of 234 against 26 of 380, p = 0.019 at alpha 0.017 | gate 2; no device change |
| Precision GPR | "Ground Penetrating Radar" exact | 29 clicks, 0 in 90 days | 62 clicks plus a target CPA |
| Rover Veterinary Care | "dog euthanasia" phrase, "pet cremation near me", "pet crematorium" | 11, 21, 14 clicks | 80 clicks plus a target CPA |
| Rover Veterinary Care | this week's 1 conversion | normal variation (band 0 to 8.8) | nothing; do not act |
| Patio Style | "outdoor kitchen design" exact | 11 clicks | 320 clicks plus a target CPA |
| Patio Style | Outdoor Furniture CPA | 18 of 30 conversions | 30 |
| All Phase | "pool remodeling services", "swimming pool resurfacing near me", "pool tile replacement" | 11, 18, 5 clicks | 47 clicks plus a target CPA |
| All Phase | this week's 7 after 4 | normal variation | nothing; do not act |
| REK Marketing | any keyword judgement | 62 clicks at most | 1,424 clicks; tag test first |
| Quality Paralegal | this week's 4 conversions | real change by gate 6, rate test p = 0.08 | one more week; Christmas inside the window |
| Florida Sealcoating | this week's 1 conversion | real change by gate 6, rate test p = 0.017 | one more week; Christmas inside the window |
| Herrell Plumbing | Search campaign CPA; "plumber near me" QS 1 | 10 of 30 conversions; 35 clicks | 30 conversions; 998 clicks plus a target CPA at the Search rate |
| ProShield | everything performance-related | 51 clicks, 3 conversions | 3,563 clicks at the account rate; weeks of data |
| M&S Asphalt | "driveway paving companies" in Orlando Metro; any CPA call | 13 clicks; 18 conversions | 67 clicks; 30 |
| Progetto Shades | 35 zero-conversion keywords; any bid or budget change on performance | largest 52 clicks; 15 conversions | 738 clicks plus a target CPA; 30 |
| Rover Reno | "dog cremation" broad, "in home euthanasia"; live-campaign CPA | 61 (converted 2.7 in 90 days), 28 clicks; 18 of 30 | 105 clicks; 30 |
| Scootz | "scooter rental near me" exact, "disney scooter rental" | 44, 84 clicks (each converted once) | 158 clicks plus a target CPA |
| The Counseling Group | 9 zero-conversion keywords; any CPA call | 41 clicks at most; 6 conversions | 411 clicks; 30 |
| Aqua Coat | this week's 4 after 0 | normal variation | nothing; do not act |

## Rotation

Deep-dived this run: Precision GPR, Patio Style, Rover Veterinary Care, All Phase, REK Marketing. Due next week (Jan 4): Florida Sealcoating, Scootz, The Counseling Group, plus Quality Paralegal if the Christmas-week dip holds. The week after (Jan 11): Progetto Shades, Herrell Plumbing, M&S Asphalt, ProShield, Rover Reno, Aqua Coat, Affordable Critter begin the January cycle.

## Housekeeping for the protocol

- Precision GPR: add a line that the search campaigns land on /concrete-offer and /utility-offer since Dec 22, 2026, and name which conversion action the offer-page forms fire once Tom has tested it.
- ProShield still needs a Known account context entry (REK launch Dec 14, Tom manages, Repair $49 a day since Dec 23 after a Dec 16 to 23 spell at $98, Brand $5, LSA live at $168 a day) and a budgets-page row.
- Keegan: the agreement's weeks 2 to 3 launch window has passed; record the revised launch date and the LSA weekly budget Tom intends.
- Herrell: note that the pay-per-lead PMax campaign stops at its monthly budget (about $2,389 at $78.57 a day) and restarts on the first of the month, so a December spend figure for Herrell is bounded at about $3,400 whatever the daily rate.
- The Manoj Standard-access note on Precision GPR can be removed; the user list holds only the two client admins and no change of his appears after Dec 10.
- Attribution switch: done on Dec 24. The remaining last-click lead actions are in paused accounts (All Phase Jacksonville, Jupiter Boat Supply). The attribution paragraph in Known account context can be shortened to that.
- API v26 field changes for the pull script: customer.conversion_tracking_setting.enablement_setting and effective_enablement_setting replace the enhanced-conversions flag; campaign.start_date and end_date are gone (start_date_time exists); metrics.conversions cannot be selected from conversion_action (use all_conversions there and take counted conversions from campaign segmented by conversion_action_name); recommendation impact fields are gone.
- Audit hygiene: a "no change_event" account can still have a new campaign. M&S gained a whole campaign this week with zero change_event rows; compare the campaign list with last week's report before writing "no change".
- Target CPAs: still none on file for any account. Gate 1 cannot run without one.

## Data notes

- Account discovery returned 33 client accounts, the same as Dec 21. The two American Impact links remain INACTIVE in customer_client_link.
- Search-term tables use Google's visible terms only. Confirmed waste is a floor.
- Quality Score is reported only for keywords with enough recent impressions; "n/a" was treated as unknown.
- Change history was pulled from Nov 29 (the API allows 30 days). Conversion action edits and shared-list keyword edits are not included. Editor uploads appear only in change_status.
- Enhanced conversions: the v26 field effective_enablement_setting reads OFF for Rover Jupiter, Herrell, The Counseling Group, both Citrus accounts, Jupiter Boat Supply, All Phase Jacksonville and Byers Fence, and ON everywhere else, as on Dec 21.
- The BigQuery budgets table was unreachable from this session; the agreed figures are the protocol's Dec 14 copy.
- The credential file was written with mode 600, read only by the google-ads client, and deleted before this report was committed. No value from it appears anywhere in the session output.
