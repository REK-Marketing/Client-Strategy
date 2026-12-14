# PPC Weekly Audit - 2026-12-14 (Google Ads fleet)

Run: Monday Dec 14, 2026, scheduled cloud session through tools/gaql.py (google-ads Python client 35.2.0, API v26) against MCC 656-695-7229. Windows: 30 days Nov 14 to Dec 13; this week Dec 7 to Dec 13; last week Nov 30 to Dec 6; 90-day gate window Sep 12 to Dec 10 (three-day conversion lag held back). Score deltas are against the Dec 7 report. Auction insight metrics skipped (Basic access token). Nothing in any account was changed.

Protocol followed: docs/weekly-google-ads-audit-protocol.md. All 35 client accounts were discovered and pulled, 27 queries each, and every query succeeded, so nothing in this report is "unavailable". Every performance recommendation below was run through tools/adstats.py; items that fail a gate are listed under "Not enough data yet" with the number needed. Deep dives: Rover Veterinary Care, Progetto Shades and Patio Style (all three over their agreed budgets), Florida Sealcoating and Scootz (rotation), and a short dive on The Counseling Group (rotation). One-liners for the rest.

The google-ads.yaml from the Drive folder dave-ads-setup (Sep 8 version) authenticated on the first try. It was copied to the home directory with mode 600, used only by the client library, and deleted before this report was written. tools/gaql.py now defaults to API v26 (it defaulted to v22, which the client library no longer ships).

## Attention items (read first)

1. **Nothing vanished from the MCC.** The same 35 client accounts as Dec 7 are linked. No new accounts.

2. **Three accounts are over their agreed monthly budget, and one more needs a scope answer.** Details in the budget table below.
   - Rover Veterinary Care (750-667-5721): enabled daily budgets total $110, which allows $3,344 a month against the agreed $2,000 (ceiling $2,200). $1,021 spent Dec 1 to 13; at the last seven days' rate ($92 a day) December lands at about $2,670, 133 percent of the agreed figure and 121 percent of the ceiling. The budgets were edited in Google Ads Editor (no change_event rows): In-Home Pet Euthanasia on Dec 7, Competitors and Pet Cremation Services on Dec 14. Tom has managed this account since Dec 3. Previous budget values are not visible to the API.
   - Progetto Shades (416-010-8247): November $3,502, 135 percent of the agreed $2,600. December is at $1,446 after 13 days and projects to about $3,066 (118 percent). Tom cut four campaign budgets on Dec 11 ($50 to $30, $16 to $12, $12 to $8, $7 to $5), taking the daily total from $120 to $90, which still allows $2,736 a month (105 percent). The $120 a day was the September relaunch setting.
   - Patio Style (596-555-8707): November $3,219, 161 percent of the agreed $2,000. December is at $1,839 after 13 days, $927 of it on the two grill campaigns before Tom paused them on Dec 9. Tom then cut Outdoor Furniture ($30 to $10), Outdoor Kitchens ($20 to $10) and paused the Dec 2 Pergolas campaign on Dec 10, so the account now runs on $30 a day. December still lands at about $2,379 (119 percent) because of what was spent before the cuts. At $30 a day January would spend about $912, 46 percent of the agreed figure, so the January budgets need a decision.
   - Herrell Plumbing (113-422-7395): agreed $1,000 "PPC only". The Search campaign alone spent $957 in November (96 percent) and its $33 a day is $1,003 a month. The Pay-per-lead Performance Max campaign spent another $1,959 in November and $1,381 so far in December. If the $1,000 covers both, Herrell ran at 295 percent in November and projects to about $3,829 in December. Tom to say which reading is right; the budgets page entry should name the campaigns it covers.
   - M&S Asphalt Paving (827-724-4095): spend is inside the agreed $1,200 (November $1,091, December projecting about $1,099), but the enabled daily budgets sum to $49, which allows $1,490 a month, 124 percent. Tom changed the budgets on Dec 2 and Paving - Volusia again on Dec 12. A finding, not a breach.

3. **Manoj's login is clean and gone from Precision GPR.** No sheokand003 change appears in any account after Dec 10. His last edits were in Precision GPR on Dec 9 at 04:56 UTC (three RSA edits in the Services and Location campaigns, one keyword, one ad group negative), inside his Dec 3 to Dec 10 window. The Precision GPR user list now shows only the two client admins, so the standing note about his Standard access is closed.

4. **ProShield (771-172-8482) is now a REK launch and has no Known account context and no agreed budget.** Tom removed the client's old "Repair Service Search" campaign on Dec 11, built "Search | Repair | SD Areas" ($49 a day, Manual CPC, 190 keywords, 672 campaign negatives, 44 location targets, five ad groups with one RSA each, one RSA still pending review) and "Search | Brand" ($5 a day, paused), and enabled the Repair campaign today, Dec 14, at 08:37 UTC. $0 spent so far. Both a protocol entry and a budgets-page row are needed before the first invoice. The LSA campaign is ENABLED and ELIGIBLE with 10 clicks and $0 in 30 days.

5. **Keegan Construction (145-989-4386): LSA is live, Search is still pre-launch.** Tom created the Local Services campaign on Dec 8 (ENABLED, ELIGIBLE, $0 spent, six assets, ad schedule set) and Robbie set the service types on Dec 11. The API shows a $256.02 a day budget on it, the same figure as the paused Rover Jupiter LSA campaign, so it looks like a Google default rather than a REK setting; confirm the weekly LSA budget in the LSA dashboard against the $1,500 combined plan. The inherited search campaign is still paused at $130 a day with no rebuild started. The agreement's launch window for the bathroom and kitchen search campaigns (weeks 2 to 3) runs to about Dec 24, so nothing is late yet.

6. **Patio Style is still not counting showroom directions.** Both directions actions remain secondary and excluded. In 30 days the GTM action recorded 39 and the GA4 import 34; the account reports 12 conversions (Calls from ads 6, website calls 3, thank-you page 3). The Dec 7 confirm-first item is still open.

7. **Scootz: Tom removed the $45 target CPA on Dec 7 and the week that followed is the best in the window.** 18 conversions on $469 ($26 each) against 13 the week before. The trend gate reads 18 as a real change (baseline 9.2 a week, normal band 1.5 to 16.8, p = 0.006), and the week's conversion rate (18 of 158 clicks) against the prior 90 days (100 of 4,273) passes gate 2 (p < 0.001). One week; keep the setting and read it again next Monday.

8. **Citrus Landscape Solutions Sanford (661-421-1700): Robbie raised the Performance Max budget from $178 to $222.50 a day on Dec 8.** The protocol lists Citrus as client-run and out of scope, and Tom is a Standard user on the account. A REK login is now editing its budget, so the scope line needs Tom's word either way. Sanford spent $6,238 for 59 conversions ($106) and St. Pete $2,942 for 23 ($128) in 30 days. Not scored.

9. **Attribution switch:** still on last click today: American Impact "Submit lead form" (primary, included, account paused), Jupiter Boat Supply "Purchase (1)" (account paused), All Phase Jacksonville "Submit lead form" (primary, excluded, account paused). Patio Style and Quality Paralegal are confirmed data-driven on every lead action. Google's own LSA and local actions stay on last click as expected.

10. **No account has a target CPA on file.** Gate 1 (zero conversions) in tools/adstats.py needs one and refuses to run without it, so every zero-conversion keyword in this report sits on the watch list with its click count against the gate's click threshold. Tom to set a target CPA for at least the seven accounts he manages so next week's run can judge them.

## Coverage

| Platform | Accounts visible | Scored | Notes |
|---|---|---|---|
| Google Ads | 35 client accounts, 1 manager | 15 | Excluded: 11 LSA-only accounts (Citrus x3 carry client-run PMax, see item 8), Byers Fence x2 (not REK PPC), Filutowski Eye Institute (marked not managed by REK on the Dec 9 budgets page; one-liner for the record). Not scorable: American Impact (paused), Keegan and Color Masters (pre-launch), ProShield (enabled today, $0), Jupiter Boat Supply (paused), All Phase Jacksonville (paused). |

Search, Performance Max and Display spend in the 30-day window: $26,170 across the 15 scored accounts (including REK's own $1,086), plus $9,536 at Filutowski, $9,180 at the two Citrus accounts, $8,464 at American Impact before its pause and $1,261 at Byers Fence. Local Services campaigns are excluded from every figure in this report.

## Agreed monthly budgets

Spend is search, PMax and display only. Projection = month to date plus the remaining 18 days at the last seven days' rate, capped at the enabled daily budgets. Over 110 percent on spend or projection is an attention item; daily budgets allowing over 120 percent are a finding.

| Account | Agreed | Nov spend | Nov % | Dec 1 to 13 | Dec projection | Proj % | Daily budgets x 30.4 | Budgets % | Read |
|---|---|---|---|---|---|---|---|---|---|
| Rover Veterinary Care (Jupiter) | $2,000 (max $2,200) | $1,530 | 77% (dark Nov 15 to 29) | $1,021 | $2,670 | 133% | $3,344 | 167% | Over. Budgets edited in Editor Dec 7 and Dec 14 |
| Progetto Shades | $2,600 | $3,502 | 135% | $1,446 | $3,066 | 118% | $2,736 | 105% | Over. Tom cut budgets Dec 11 |
| Patio Style | $2,000 | $3,219 | 161% | $1,839 | $2,379 | 119% | $912 | 46% | Over for Dec; Tom cut to $30 a day Dec 9 to 10 |
| Herrell Plumbing | $1,000 PPC only | $2,952 (Search $957) | 295% (Search 96%) | $1,821 (Search $440) | $3,829 (Search $1,034) | 383% (Search 103%) | $3,392 (Search $1,003) | 339% (Search 100%) | Confirm whether PMax pay-per-lead is inside the $1,000 |
| M&S Asphalt Paving | $1,200 | $1,091 | 91% | $425 | $1,099 | 92% | $1,490 | 124% | Budgets allow 124%, finding |
| Precision GPR | $2,500 hard max | $2,465 | 99% | $1,001 | $2,306 | 92% | $2,554 | 102% | On plan. Budgets edited in Editor Dec 11 to 13 |
| Florida Sealcoating | $3,000 | $2,674 | 89% | $1,260 | $2,844 | 95% | $2,675 | 89% | On plan |
| Scootz | $2,280 | $2,266 | 99% | $973 | $2,179 | 96% | $2,280 | 100% | On plan |
| Quality Paralegal Services | $1,520 | $1,381 | 91% | $586 | $1,295 | 85% | $1,520 | 100% | On plan |
| American Impact | $25,000 | $21,054 | 84% | $193 | $193 | 1% | $0 | 0% | Paused since Dec 3 and 4 |
| Keegan Construction | $1,500 combined | $483 (inherited campaign, Nov 1 to 4) | n/a | $0 | $0 | 0% | $0 search | 0% | Pre-launch; LSA live with $0 |

No agreed budget on file (list until one is entered): The Counseling Group ($601 in 30 days), All Phase Pool Remodeling ($897), Aqua Coat ($420), Affordable Critter Solutions ($300), Rover Reno PPC ($1,030), REK Marketing ($1,086), Byers Fence (not managed), and now ProShield (enabled today) and Color Masters (pre-launch). Marked not managed by REK, no check: Filutowski, Spectrum Electric.

## Fleet table (worst first)

REK Health Score (A 90+, B 80 to 89, C 70 to 79, D 60 to 69, F below 60). Delta is against Dec 7. Waste is confirmed irrelevant spend visible in search terms over 30 days in campaigns that are still enabled, a floor. Status: Critical, Needs attention, On target.

| Rank | Account | ID | 30d spend | Primary conv | CPA | Score | Grade | Delta | Status | Top finding | Waste/mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REK Marketing (internal) | 390-315-5264 | $1,086 | 0 | n/a | 44 | F | -1 | Critical (Tom's call) | Philadelphia $744 for 0 conversions; one conversion on the whole account in 90 days; trigger test still pending | $80 |
| 2 | Patio Style | 596-555-8707 | $3,804 | 12 | $317 | 47 | F | +4 | Critical | Directions still uncounted; Nov 161% of agreed; grill campaigns paused Dec 9 after $1,550 and 0 counted conversions; now $30 a day | $30 |
| 3 | Progetto Shades | 416-010-8247 | $3,392 | 8 | $424 | 49 | F | +3 | Critical | Nov 135% of agreed, Dec projecting 118%; 49 keywords at QS 1 to 3 carry 72% of spend; 0 conversions this week | $95 |
| 4 | Precision GPR | 554-113-4760 | $2,301 | 12 | $192 | 56 | F | +9 | Needs attention | CPA back from $288 to $192; "gprs" competitor terms still not negatives ($178); 22 of 23 ad groups now have two RSAs | $211 |
| 5 | Rover Veterinary Care (Jupiter) | 750-667-5721 | $1,197 | 9 | $133 | 57 | F | -3 | Critical | Daily budgets allow 167% of agreed, Dec projecting 133%; CPA inside the Sep to Nov baseline | $85 |
| 6 | Herrell Plumbing | 113-422-7395 | $3,695 | 36 | $103 | 58 | F | -2 | Needs attention | Budget scope unclear (295% or 96%); Search 0 conversions this week; 6 of 6 ad groups one RSA | $35 |
| 7 | M&S Asphalt Paving | 827-724-4095 | $1,064 | 5 | $213 | 58 | F | -3 | Needs attention | Daily budgets allow 124% of agreed; two call actions still categorized as lead forms; 7 of 8 ad groups one RSA | $75 |
| 8 | Rover Reno PPC | 961-477-3743 | $1,030 | 13 | $79 | 60 | D | -3 | Needs attention | Master list now on all live campaigns (landed); website call action secondary; 7 of 7 ad groups one RSA | $40 |
| 9 | Quality Paralegal Services | 447-153-2607 | $1,313 | 40 | $33 | 64 | D | -4 | On target | Healthy; 5 of 5 ad groups one RSA, two POOR; "HAS_ADS_DISAPPROVED" is a paused ad group | $50 |
| 10 | All Phase Pool Remodeling | 103-111-7688 | $897 | 9 | $100 | 64 | D | +3 | On target | Brand ad group re-enabled Dec 7 (landed); "Contact Form" primary but excluded; 0 conversions this week is normal variation | $65 |
| 11 | Aqua Coat Pool Plastering | 285-714-0527 | $420 | 10 | $42 | 65 | D | +4 | On target | Master list still only on the paused campaign, and it would block 3 converting terms and 26 live keywords, so do not attach it as is | $55 |
| 12 | The Counseling Group | 657-069-3617 | $601 | 3 | $200 | 65 | D | +5 | On target | Tom's 34 negatives landed Dec 7; every ad group now has two RSAs; small numbers normal | $10 |
| 13 | Florida Sealcoating | 168-852-7101 | $2,676 | 25 | $107 | 66 | D | +6 | On target | CPA $126 to $107; 10 conversions this week; competitor names still not negatives; 9 of 12 ad groups now two RSAs | $85 |
| 14 | Scootz | 185-574-5478 | $2,395 | 53 | $45 | 71 | C | +2 | On target | Target CPA removed Dec 7, best week in the window; 72% lost to budget; 6 of 7 ad groups one RSA | $50 |
| 15 | Affordable Critter Solutions | 227-108-4521 | $300 | 15 | $20 | 77 | C | +1 | On target | Clean; $10 a day losing 32% to budget at a $20 CPA | none confirmed |
| none | Filutowski Eye Institute | 192-870-7876 | $9,536 | 100 | $95 | n/a | not REK | was 52 | For the record | Marked not managed by REK; Accalia edits only; Enhanced Conversions still ON at a medical practice | n/a |
| none | American Impact | 974-265-3397 | $8,464 | 20 | $423 | n/a | paused | n/a | Paused | All campaigns paused Dec 3 and 4; $193 residual on Dec 1 | n/a |
| none | ProShield | 771-172-8482 | $0 | 0 | n/a | n/a | launched today | n/a | Watch | See attention item 4 | n/a |
| none | Keegan Construction | 145-989-4386 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | LSA created Dec 8; search not built. See attention item 5 | n/a |
| none | Color Masters | 426-092-9847 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | Three paused REK campaigns, no changes in 30 days | n/a |
| none | Citrus Landscape Sanford, St. Pete | 661-421-1700, 776-474-8949 | $6,238, $2,942 | 59, 23 | $106, $128 | n/a | scope | n/a | Confirm scope | Robbie raised the Sanford budget Dec 8. See attention item 8 | n/a |
| none | Jupiter Boat Supply, All Phase Jacksonville (search), Byers Fence | | $0, $0, $1,261 | | | n/a | paused or excluded | | | Byers re-enabled its PMax Dec 8 (client login); not REK PPC | n/a |

## Week over week (Dec 7 to 13 against Nov 30 to Dec 6, search, PMax and display only)

Context only. Nothing in the action plan comes from this table.

| Account | Spend | Clicks | CTR | CPC | Conv | CPA | Read |
|---|---|---|---|---|---|---|---|
| Patio Style | $1,432 to $637 (-56%) | 228 to 122 | 5.6% to 7.4% | $6.28 to $5.22 | 3 to 4 | $477 to $159 | Grill campaigns paused Dec 9, budgets cut Dec 9 and 10 |
| Progetto Shades | $783 to $736 (-6%) | 176 to 161 | 4.5% to 4.6% | $4.45 to $4.57 | 1 to 0 | $783 to n/a | Below the trend gate (baseline 1.6 a week) |
| Rover Veterinary Care | $400 to $641 (+60%) | 45 to 78 | 10.3% to 14.8% | $8.88 to $8.22 | 4 to 5 | $100 to $128 | Spend up on raised budgets; conversions normal variation |
| Florida Sealcoating | $813 to $635 (-22%) | 102 to 91 | 6.9% to 4.7% | $7.97 to $6.98 | 5 to 10 | $163 to $64 | Inside the normal band (upper bound 10.1) |
| Scootz | $589 to $469 (-20%) | 124 to 158 | 7.2% to 7.9% | $4.75 to $2.97 | 13 to 18 | $45 to $26 | Real change per gate 6, see attention item 7 |
| The Counseling Group | $167 to $159 (-5%) | 39 to 37 | 5.0% to 4.2% | $4.28 to $4.30 | 1 to 1 | $167 to $159 | Small numbers, normal here |
| Precision GPR | $673 to $507 (-25%) | 56 to 53 | 6.8% to 5.9% | $12.02 to $9.57 | 4 to 4 | $168 to $127 | Normal variation |
| Herrell Plumbing | $1,064 to $786 (-26%) | 108 to 116 | 3.3% to 4.0% | $9.86 to $6.78 | 9 to 6 | $118 to $131 | Search 0 conversions on $225; PMax 6 |
| All Phase Pool Remodeling | $186 to $270 (+45%) | 17 to 34 | 2.4% to 8.8% | $10.97 to $7.93 | 2 to 0 | $93 to n/a | Zero is inside the normal band (0.5 to 5.7, p = 0.046) |
| Aqua Coat | $143 to $79 (-45%) | 26 to 14 | 5.8% to 2.5% | $5.50 to $5.66 | 2 to 3 | $71 to $26 | Small numbers |
| M&S Asphalt Paving | $239 to $262 (+10%) | 19 to 22 | 5.6% to 6.7% | $12.56 to $11.91 | 1 to 2 | $239 to $131 | Flat, thin |
| Rover Reno PPC | $247 to $251 (+2%) | 80 to 77 | 14.4% to 16.1% | $3.09 to $3.26 | 3.5 to 2 | $71 to $125 | Flat |
| Quality Paralegal Services | $402 to $276 (-31%) | 119 to 73 | 7.0% to 5.3% | $3.38 to $3.77 | 15 to 6 | $27 to $46 | Inside the normal band (2.3 to 24.2) |
| Affordable Critter Solutions | $54 to $81 (+51%) | 15 to 23 | 7.4% to 5.8% | $3.60 to $3.54 | 2 to 3 | $27 to $27 | Flat |
| REK Marketing | $167 to $203 (+22%) | 15 to 19 | 2.2% to 4.0% | $11.13 to $10.68 | 0 to 0 | n/a | Philadelphia only |
| Filutowski Eye Institute | $2,943 to $2,246 (-24%) | 197 to 166 | 5.4% to 6.6% | $14.94 to $13.53 | 26 to 20 | $113 to $112 | Budgets edited on all seven campaigns Dec 12 and 13 (Accalia) |

Bid competition: auction insights are unavailable on this token. Rank-lost impression share over 30 days is the proxy. Highest rank loss among enabled search campaigns over $100: QPS Immigration Document Prep 72 percent, Herrell Search 67 percent, QPS main campaign 66 percent, Progetto Shades & Blinds 64 percent, Progetto Exterior & Patio 63 percent, Affordable Critter 57 percent, M&S Orlando Metro 55 percent, Patio Style Outdoor Furniture 55 percent. Budget-capped (lost to budget above 60 percent): Filutowski on all five campaigns (67 to 90 percent), Patio Style Outdoor Kitchens 80 percent, Scootz 72 percent, Precision GPR Branded 64 percent. Largest CPC moves this week: All Phase $10.97 to $7.93, Herrell $9.86 to $6.78, Scootz $4.75 to $2.97, all down.

## Changes made in the past week (Dec 7 to 14) and their impact

change_event misses Editor uploads, shared-list keywords and conversion action settings, so change_status is cited where it tells a different story.

| Account | When | Who | What | Impact so far |
|---|---|---|---|---|
| Patio Style | Dec 9 | tom@rekmarketing.com | Twin-Eagles budget $80 to $20 and Napoleon $50 to $20, then both campaigns paused; Pergolas 2 Dec $25 to $15; Outdoor Furniture $30 to $25 | Grill spend stopped after $1,550 since Nov 18 with 0 counted conversions (16 directions and store visits recorded, none counted) |
| Patio Style | Dec 10 | tom@rekmarketing.com | Outdoor Kitchens $20 to $10, Outdoor Furniture $25 to $10, Pergolas 2 Dec paused | Account now $30 a day; this week $637, 4 conversions |
| Patio Style | Dec 8 to 9 | paidads@rekmarketing.com | 101 campaign negatives added (78 on Dec 8, 23 on Dec 9), keyword edits in Pergolas 2 Dec at 23:30 UTC Dec 9, twelve hours before Tom paused it | Nothing to measure in the paused campaigns |
| Progetto Shades | Dec 11 | tom@rekmarketing.com | 50 campaign negatives (Shades & Blinds 32, Motorized 8, Shutters 6, Exterior 2, Drapery 2) including "how much", "curtains" broad on Shades & Blinds, "lace", "umbrella"; four budgets cut; change_status also shows 17 ad edits and 58 ad group asset edits (Editor) | 7 of 9 ad groups now carry two or more RSAs (was 0 of 9). 0 conversions this week, too early |
| Rover Veterinary Care | Dec 7 | tom@rekmarketing.com | 28 campaign negatives (Competitors 13, Pet Cremation 8, In-Home 7); In-Home Pet Euthanasia budget edited (Editor) | Spend $400 to $641 |
| Rover Veterinary Care | Dec 14 | tom@rekmarketing.com | 10 location exclusions (5 each on In-Home and Pet Cremation); Competitors and Pet Cremation budgets and all four campaign settings edited (Editor) | Too early; see deep dive 1 |
| Scootz | Dec 7 | tom@rekmarketing.com | Target CPA $45 removed from Maximize Conversions | 18 conversions at $26, up from 13 at $45. Real change per gate 6 |
| All Phase | Dec 7 | tom@rekmarketing.com | "All Phase - Brand" ad group re-enabled | Brand campaign serves again: $50, 23 clicks, 0 counted conversions, 92 percent impression share; still flagged BIDDING_STRATEGY_LIMITED on Maximize Clicks |
| The Counseling Group | Dec 7 | tom@rekmarketing.com | 34 campaign negatives (six therapist names, ect, support groups, mindful practice); 9 ad edits (Editor) | 1 conversion on $159; every ad group now has two or more RSAs |
| Precision GPR | Dec 9 | sheokand003@gmail.com | 3 RSA edits (Services, Location), 1 keyword, 1 ad group negative | Last Manoj change anywhere. Inside his window |
| Precision GPR | Dec 10 to 14 | no change_event (Editor) | Six paused campaigns edited Dec 10; all seven live budgets Dec 11 to 13; all seven live campaigns Dec 14 | Budgets still sum to $84 a day. 4 conversions this week at $127 |
| Keegan Construction | Dec 8, Dec 11 | tom@, robbie@rekmarketing.com | LSA campaign created with ad schedule and six assets; service types changed | $0 so far |
| ProShield | Dec 11, Dec 14 | tom@rekmarketing.com | Old Repair campaign removed; two new search campaigns built; Repair campaign enabled Dec 14 08:37 UTC; 1,483 campaign criterion rows in change_status (negatives and locations) | $0 so far. See attention item 4 |
| Citrus Sanford | Dec 8 | robbie@rekmarketing.com | PMax budget $178 to $222.50 a day | Out of scope, see attention item 8 |
| Herrell Plumbing | Dec 13, Dec 14 | no change_event (Editor) | Search budget edited Dec 13 (still $33); Search campaign and all six ad groups edited Dec 14 | Being worked today; nothing to measure |
| Florida Sealcoating | Dec 7, 8, 12 | no change_event (Editor) | Budgets on Residential, Commercial, Branded and Remarketing edited; now $40, $28, $15, $5 (was $108 a day total on Dec 7, now $88) | 10 conversions this week |
| Rover Reno | Dec 7, Dec 11 to 14 | tom@rekmarketing.com and Editor | Master negatives list attached to all four live campaigns Dec 7; Brand RSA edited Dec 11; budgets and campaigns touched Dec 12 to 14, values unchanged ($19, $9, $5, $2) | Dec 7 list item landed |
| American Impact | Dec 10 | tom@rekmarketing.com | Call asset phone number changed | Account paused, no effect |
| Affordable Critter | Dec 7 | tom@rekmarketing.com | Two RSAs edited | Flat |
| Quality Paralegal, M&S, Aqua Coat, REK Marketing | | Editor only | Budget, campaign and ad group rows in change_status with values unchanged; M&S Paving - Volusia budget Dec 12 | Nothing to measure |
| Filutowski | Dec 7, Dec 12 to 14 | catie.daus@gmail.com (API) plus Editor or UI | 3 negatives in Eye Surgery; budgets on all seven campaigns; campaign and ad group edits Dec 14 | Not REK |

### Dec 7 action plan reconciliation

Landed: Patio Style item 2 (Napoleon paused, Twin-Eagles cut and then paused) and most of item 3 (Navdeep's 101 negatives); Progetto item 2 (pricing and curtain negatives) and item 4 (second RSAs in 7 of 9 ad groups); Precision GPR item 5 (second RSAs, 22 of 23); Rover Reno master list attached to the live campaigns; All Phase item 2 (Brand ad group re-enabled), item 3 (second RSAs) and the "pinch a penny" negative; Florida Sealcoating "plants" negative and second RSAs in 9 of 12 ad groups; Counseling item 11 (therapist names); Aqua Coat second RSAs (5 of 5); Keegan LSA started.

Not landed: Patio Style directions (item 1) and the GET_DIRECTIONS category fix; Progetto (858) call action; Precision GPR "gprs" negatives and the call action cleanup; Herrell negatives and RSAs; M&S call action categories; Rover Reno "humane society" and the website call action; Keegan inherited budget and tracking fixes; REK Marketing trigger test.

Withdrawn after the 90-day gate: Precision GPR item 2 (all three keywords converted over 90 days: "Ground Scanning Services" 4 conversions on $785, "Underground Scanning Services" 2 on $371, "Gpr Scanning Near Me" 1 on $332); Herrell item 1's cost, how much and price negatives (two of Herrell's four converting terms in 90 days are "average cost of a tankless water heater" and "how much does a 40 gallon hot water heater cost"); Herrell item 2 ("plumber near me" has 24 clicks of the 144 the gate needs); Aqua Coat's "attach the master list" (it would block "pool heater near me", "pool repair companies near me" and "pool repair tampa", which converted, plus 26 enabled keywords) and the pause of "swimming pool equipment" (3 conversions on $256 in 90 days); Counseling's "help with depression" pause (1 conversion on $93); Progetto item 1 pauses (see deep dive 2).

## Deep dive 1: Rover Veterinary Care (750-667-5721), score 57 F, down 3

Context applied: call reporting is OFF on purpose, so zero "Calls from ads" and zero phone_calls are expected. The counted actions are Click to call (on website), Book appointment and the contact form. Reported CPA overstates the true cost per lead.

| Category | Score |
|---|---|
| Conversion Tracking | 60 |
| Wasted Spend | 55 |
| Account Structure | 65 |
| Keywords & Targeting | 55 |
| Ads & Assets | 60 |
| Bidding & Settings | 35 |

Snapshot, 30 days: four enabled search campaigns, all Maximize Conversions. $1,197, 134 clicks, 9 primary conversions at $133 (Click to call on website 6, Book appointment 3, form 0). 90 days: $5,301 for 46 conversions, $115, 90 percent range $90 to $150, inside the Sep 7 to Nov 29 baseline of $121 ($93 to $159). The account clears the 30-conversion gate; no single campaign does.

| Campaign | Budget/day | 30d spend | Clicks | Conv | 90d spend | 90d conv | 90d CPA | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|
| Pet Cremation Services | $30 | $467 | 67 | 2 | $1,987 | 16 | $124 | 53% | 20% | 27% |
| In-Home Pet Euthanasia | $50 | $416 | 22 | 2.7 | $1,937 | 13.2 | $146 | 86% | 0% | 14% |
| Competitors | $20 | $291 | 35 | 2 | $1,197 | 9.5 | $126 | 53% | 33% | 14% |
| Brand Campaign | $10 | $23 | 10 | 2.3 | $179 | 7.2 | $25 | 96% | 0% | 4% |

### Findings

**The budgets allow $3,344 a month against $2,000 agreed and a $2,200 ceiling.** December is at $1,021 after 13 days (Pet Cremation $403, In-Home $318, Competitors $281, Brand $18). The last seven days ran $92 a day, which lands December at about $2,670. To finish at $2,200 the remaining 18 days can average $65 a day. The budget edits were made in Editor on Dec 7 (In-Home) and Dec 14 (Competitors, Pet Cremation), so the previous values and the exact increase are not visible; the Dec 7 report did not list this account's budgets either. This is the contract check, so it does not need a gate. Which campaign to cut is a performance call, and none of the four has 30 conversions in 90 days, so the API cannot rank them; the cut should be proportional or Tom's judgement.

**Performance is steady.** Weekly conversions since Sep 14: 5, 7, 4, 3, 2, 4, 7, 5, 4, 4, 5. This week's 5 is normal variation (band 0 to 8.1). In-Home Pet Euthanasia at $50 a day has 86 percent impression share and 0 percent lost to budget, so it is not spending its budget; Pet Cremation at $30 a day spends about $33 a day.

**Negatives landed, a few leaks remain.** Tom's 28 negatives on Dec 7 cover pet angel, laps of love and naples, which the Dec 7 report named. Still visible with zero conversions: "bridges in home pet euthanasia" $42 across two campaigns (Bridges is a competitor, absent from every list), "hemangiosarcoma in dogs when to euthanize" $20 (research), "pet sematary near me" $14 and "dog cemetery" $11 ("pet cemetery" is a broad negative in the master list, which does not cover these two), "monarch pet cremation" $8 (only the exact phrase "monarch pet memorial services" is in the list), "faithful companion" $6, "twin oaks pet crematory" $5, "petsmart cremation cost" $3. The 10 location exclusions Tom added today are not yet reflected in search terms.

**Keywords and ads.** 114 enabled keywords, all phrase or exact. 12 zero-conversion keywords over $10 carry $448 in 30 days, but over 90 days "pet cremation" converted 4 times on $310 and "pet cremation services" 4.3 times on $648, so the 30-day list is a watch list. Six keywords at QS 1 to 3 carry $120; "lap of love" exact (QS 3, $111) converted once. The Competitors RSA is still POOR, as in September. Cat Euthanasia and In-Home Pet Euthanasia ad groups have one RSA each. Mobile carries all 9 conversions on $976; desktop $163 and tablet $58 produced none (too few clicks to test).

### Prepared change list (suggestions only, nothing executed)

1. Confirm first (contract): bring the daily budgets back to about $65 a day for the rest of December, or get the client's written OK for the higher run rate. If the cut is proportional: In-Home $30, Pet Cremation $18, Competitors $12, Brand $5.
2. Greenlight (verified, not the client's business): add to Account Negatives - Master, phrase match: bridges, twin oaks, faithful companion, petsmart, hemangiosarcoma, dog cemetery, sematary, monarch pet. Dropped as present: pet angel, laps of love, naples, pet cemetery (broad), low cost. No enabled keyword contains any of these tokens.
3. Greenlight: second RSA in Cat Euthanasia and In-Home Pet Euthanasia; rewrite the POOR Competitors RSA.
4. Not enough data yet (gate 1 needs 39 clicks at the account's 7.5 percent rate, and a target CPA): "dog euthanasia" phrase QS 10, 8 clicks of 39 ($178, 90 days); "pet cremation near me" 23 of 39 ($188); "pet crematorium" 9 of 39 ($71). Readable in about four weeks at the current rate if a target CPA is set.

## Deep dive 2: Progetto Shades (416-010-8247), score 49 F, up 3

| Category | Score |
|---|---|
| Conversion Tracking | 55 |
| Wasted Spend | 35 |
| Account Structure | 70 |
| Keywords & Targeting | 30 |
| Ads & Assets | 65 |
| Bidding & Settings | 35 |

Snapshot, 30 days: six enabled search campaigns, all Maximize Clicks. $3,392, 782 clicks, 8 primary conversions at $424 (Progetto Contact offline 6, Contact 4 across campaigns, some fractional). 90 days: $8,271, 1,837 clicks, 19 conversions, $435. Below the 30-conversion gate, so no CPA range and no bid or budget recommendation on performance grounds.

| Campaign | Budget/day (Dec 11) | 30d spend | Clicks | Conv | 90d spend | 90d conv | Lost to rank |
|---|---|---|---|---|---|---|---|
| Shades & Blinds | $50 to $30 | $1,465 | 402 | 0 | $3,577 | 5 | 64% |
| Shutters | $30 | $896 | 159 | 3 | $1,992 | 5 | 44% |
| Motorized & Smart | $16 to $12 | $460 | 75 | 1 | $1,239 | 2 | 53% |
| Drapery & Curtains | $12 to $8 | $344 | 61 | 2 | $781 | 3 | 50% |
| Exterior & Patio | $7 to $5 | $203 | 69 | 1 | $639 | 2 | 63% |
| Brand | $5 | $25 | 16 | 1 | n/a | n/a | 16% |

### Findings

**The agreed budget was missed in November and will be missed in December.** November $3,502 against $2,600 (135 percent). December $1,446 through Dec 13 (Shades & Blinds $600, Shutters $398, Motorized $204, Drapery $154, Exterior $86, Brand $4). Tom's Dec 11 cut takes the daily total from $120 to $90, which projects December at about $3,066 (118 percent) and allows $2,736 a month going forward (105 percent). Landing December at $2,600 needs about $64 a day for the remaining 18 days. The $120 a day dates from the September relaunch; no other login has touched budgets here.

**Quality Score is still the account's problem.** 107 enabled keywords; 49 at QS 1 to 3 carry $2,458 of $3,392 (72 percent). 39 zero-conversion keywords over $10 carry $2,706. "window coverings" phrase: QS 3, $740 and 204 clicks in 30 days, $1,266 and 339 clicks for 1 conversion in 90 days. Against the rest of the account (18 conversions on 1,498 clicks) that is 0.29 percent versus 1.2 percent, but with 39 keywords scanned the gate needs p below 0.0013 and Fisher gives 0.23, so the Dec 7 pause does not survive. "shutters for windows" phrase (QS 2, $448, 78 clicks, 0 in 90 days), "window shade store" ($248, 67 clicks, 0), "blackout curtains" exact ($293, 51 clicks, 0) and "best motorized shades" ($235, 36 clicks, 0) are all short of the 290 clicks gate 1 needs at the account's 1.03 percent rate, and gate 1 also needs a target CPA that is not on file. Min-sample: 2,913 clicks, about 16 weeks, before a CPA call is possible at all.

**Desktop converts, mobile does not.** 30 days: desktop $141, 42 clicks, 3 conversions; mobile $3,146, 717 clicks, 5 conversions; tablet $104, 23 clicks, 0. Desktop 7.1 percent against mobile 0.7 percent passes gate 2 (p = 0.007, three segments tested, alpha 0.017). This is the one performance finding in the account that clears a gate. It argues for a mobile bid adjustment or a mobile landing page check, not a pause.

**Tracking.** Unchanged from Dec 7: "Call ((858) 338-1678)" is primary but excluded, so website calls do not count; YouTube follow-on views and channel subscriptions are primary and included; Lead form website is secondary. Local actions recorded 23 directions and engagements that cannot be counted.

**Negatives and ads.** Tom's 50 negatives on Dec 11 cover the Dec 7 asks (how much, curtains broad on Shades & Blinds, lace, umbrella on Exterior). Still visible: "sunburst shutters for sliding glass doors" $13 (Sunburst Shutters is a competitor brand, absent), "chrisdowa curtains" $8 (retail brand, absent), "curtains for living room" $24 and "sheer curtains" $9 served before the curtains negative landed. 7 of 9 ad groups now have two or more RSAs (Designer Brands and Brand have one); 15 of the 20 enabled RSAs are rated AVERAGE, 5 GOOD.

### Prepared change list

1. Confirm first (contract): either cut to about $64 a day for the rest of December or get the client's approval for about $3,000. The Dec 11 cut was not enough on its own.
2. Confirm first (performance, gate 2 passed): a negative mobile bid adjustment on the five non-brand campaigns, or first check that the mobile landing pages load the same forms and phone link as desktop. Manual CPC or Maximize Clicks both accept device adjustments.
3. Ask Tom for a target CPA. Without it, none of the 39 zero-conversion keywords can be judged.
4. Greenlight (verified): add "sunburst" and "chrisdowa" as phrase negatives to iLP Global Negatives. Dropped as present: how much, curtains, lace, umbrella, labor cost, diy, amazon, lowes, home depot, ikea, target, walmart, wayfair.
5. Confirm first: set "Call ((858) 338-1678)" to included; move the two YouTube actions to secondary.
6. Greenlight: second RSA in Designer Brands and Brand; rewrite the AVERAGE RSAs toward the ad group theme (the QS 1 to 3 scores are ad relevance and landing page scores).
7. Hold Maximize Clicks. 19 conversions in 90 days is below the gate for any automated target.
8. Not enough data yet: "window coverings" (gate 2 fails at 39 tests), "shutters for windows" 78 of 290 clicks, "window shade store" 67 of 290, "blackout curtains" 51 of 290, "best motorized shades" 36 of 290.

## Deep dive 3: Patio Style (596-555-8707), score 47 F, up 4

| Category | Score |
|---|---|
| Conversion Tracking | 40 |
| Wasted Spend | 50 |
| Account Structure | 55 |
| Keywords & Targeting | 50 |
| Ads & Assets | 40 |
| Bidding & Settings | 50 |

Snapshot, 30 days: $3,804, 738 clicks, 12 counted conversions at $317. Three campaigns are now enabled at $10 a day each: Outdoor Furniture, Outdoor Kitchens, Brand. Four are paused: Twin-Eagles & Delta Heat and Napoleon (Tom, Dec 9), Pergolas & Louvered Roofs 2 Dec (Tom, Dec 10), the old Pergolas campaign (Navdeep, Dec 2).

| Campaign | Status | Budget/day | 30d spend | Clicks | Counted conv | All conv | 90d spend | 90d conv |
|---|---|---|---|---|---|---|---|---|
| Twin-Eagles & Delta Heat Search 18 Nov | paused Dec 9 | was $80 | $975 | 79 | 0 | 4 | $975 | 0 |
| PS / Search / Outdoor Furniture | enabled | $30 to $10 | $802 | 482 | 6 | 317 | $2,655 | 40 |
| PS / Search / Outdoor Kitchens | enabled | $20 to $10 | $616 | 46 | 2 | 15 | $1,570 | 7 |
| Napoleon Search 18 Nov | paused Dec 9 | was $50 | $575 | 46 | 0 | 12 | $575 | 0 |
| PS / Search / Pergolas & Louvered Roofs | paused Dec 2 | $10 | $392 | 32 | 0 | 35 | $1,544 | 1 |
| PS / Search / Brand | enabled | $10 | $241 | 35 | 4 | 22 | $735 | 12 |
| Search / Pergolas & Louvered Roofs 2 Dec | paused Dec 10 | $25 to $15 | $203 | 18 | 0 | 4 | $203 | 0 |

### Findings

**The grill test is over: $1,550 since Nov 18, 0 counted conversions, 16 directions and store visits that were not counted.** Tom cut both budgets and paused both campaigns on Dec 9, which closes Dec 7 item 2. Navdeep added 101 campaign negatives on Dec 8 and 9 and edited keywords in Pergolas 2 Dec at 23:30 UTC on Dec 9; Tom paused that campaign twelve hours later. The two of them are working the same account in opposite directions on the same day. The protocol says nobody else is assigned to this account besides Navdeep; Tom's edits should be on his radar.

**December lands at about $2,379 (119 percent) and January is set to underspend.** $1,839 was spent before the cuts. At the $30 a day now in force the next 18 days add about $540. For January, $66 a day matches the agreed $2,000. Outdoor Furniture is the only campaign that clears the 30-conversion gate: 90 days $2,655, 40 conversions, $66, range $51 to $88. It lost 55 percent of impressions to rank at $30 a day and now has $10.

**Directions are still not counted (Dec 7 item 1, open).** Both directions actions are secondary and excluded: Get directions (GTM) 11 Sep recorded 39 in 30 days (10 this week), the GA4 import 34 (9 this week), Local actions directions 61, Store visits 36.5. Counted: Calls from ads 6, Website Call Conversions 3, Thank you page 3. The Brand campaign on Maximize Conversions had 4 signals in 30 days. The three message and phone-click actions are still categorized GET_DIRECTIONS.

**Keywords, terms and ads.** 78 enabled keywords. 13 zero-conversion keywords over $10 carry $323; the largest, "outdoor fire pit" phrase ($52, 28 clicks; 90 days $102, 65 clicks, 0), is 65 of the 124 clicks gate 1 needs at the account's 2.4 percent rate. "patio furniture orlando" exact and "outdoor furniture orlando" exact show zero this month but converted 4 and 1 times over 90 days; keep. 5 keywords at QS 1 to 3 carry $41. In the enabled campaigns the only clearly off-topic term is "synergy outdoor kitchens & more" $30 (a competitor, absent from every list). 7 of 8 enabled ad groups have one RSA (Patio Furniture has two). Two ad groups inside the enabled Outdoor Kitchens campaign are paused (Outdoor Kitchens, Built-in Grills).

### Prepared change list

1. Confirm first: restore one directions action to primary and included (the GTM action, with the GA4 import left secondary so a tap counts once). Same ask as Dec 7 and Sep 28.
2. Confirm first (contract and performance): January daily budgets. $66 a day total matches $2,000. Outdoor Furniture is the campaign with readable numbers ($66 CPA on 40 conversions) and it is the one Tom cut hardest; the suggestion is Outdoor Furniture $40, Outdoor Kitchens $16, Brand $10. Nothing changes before the client approves.
3. Greenlight (verified): "synergy" phrase negative on Outdoor Kitchens, or in Master Negatives.
4. Greenlight: second RSA in the seven single-RSA ad groups, Outdoor Furniture first.
5. Housekeeping: re-enable or remove the two paused ad groups inside Outdoor Kitchens; fix the GET_DIRECTIONS category on the three message and phone-click actions.
6. Not enough data yet: "outdoor fire pit" 65 of 124 clicks; "outdoor kitchen design" exact 4 clicks; the grill keywords are in paused campaigns and off the list.

## Deep dive 4: Florida Sealcoating (168-852-7101), score 66 D, up 6

| Category | Score |
|---|---|
| Conversion Tracking | 70 |
| Wasted Spend | 55 |
| Account Structure | 65 |
| Keywords & Targeting | 60 |
| Ads & Assets | 75 |
| Bidding & Settings | 70 |

Snapshot, 30 days: three search campaigns on Maximize Conversions plus a $5 a day remarketing display campaign. $2,676, 401 clicks, 25 conversions at $107 (Calls from ads 16, Call (407) 6, Free Estimate Form 3). 90 days: $9,267, 82 conversions, $113, range $94 to $137. November $2,674 for 20 conversions. Budget $88 a day after Tom's Editor edits on Dec 7, 8 and 12 (Residential $40, Commercial $28, Branded $15, Remarketing $5), 89 percent of the $3,000 ramp. Pacing is on plan.

| Campaign | Budget/day | 30d spend | Clicks | CPC | Conv | 90d conv | 90d CPA | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|---|
| Commercial Services | $28 | $1,084 | 47 | $23.07 | 9 | 32 | $115 | 22% | 51% | 27% |
| Residential Services | $40 | $1,060 | 49 | $21.63 | 10 | 26.5 | $125 | 25% | 44% | 32% |
| Branded | $15 | $378 | 40 | $9.46 | 6 | 14.5 | $125 | 54% | 29% | 18% |
| FL - Remarketing (display) | $5 | $153 | 265 | $0.58 | 0 | 9 | $50 | n/a | n/a | n/a |

### Findings

**Healthier than Dec 7.** CPA $126 to $107 in 30 days; this week 10 conversions on $635 ($64), inside the normal band (upper bound 10.1). Manoj's last changes were Nov 23 to 26 (two ad groups, 54 keywords, assets, two budget edits); Tom's work since Dec 1 is budgets in Editor. 9 of 12 ad groups now carry two RSAs (Pothole Repair in both campaigns and the display Audience List have one).

**Clicks are expensive and half the impressions are lost to budget.** $21 to $23 a click on the service campaigns with 44 to 51 percent lost to budget. There is $12 a day of headroom under the $3,000 ramp. A budget move is a performance change; the account clears the 30-conversion gate, but there is no target CPA on file to test $113 against, so this is a question for Tom, not a recommendation.

**Competitor and supplier names still serve.** "all asphalt services inc" $34, "dmi paving and sealcoating" $34 ("dmi paving" is a negative on Branded only, so Commercial and Residential are open), "lewis property services" $17, "gem seal orlando" $28 (gem seal is a phrase negative on all three campaigns; served before it landed). "asphalt plants" $59 served before "plants" landed as a phrase negative on all three campaigns this month. "masci asphalt" is in the master list. "all asphalt", "james asphalt", "lewis property" and "repaint" are absent.

**Keywords.** 169 enabled, 16 percent of spend on broad. 14 zero-conversion keywords over $10 carry $758 in 30 days, but over 90 days "parking lot striping near me" broad converted 3 times on $429, "driveway sealcoating" 4 on $225, "paving and sealcoating services" 2.5 on $174 and "florida sealcoating" phrase (QS 10) 2 on $651. None of the 90-day zero-conversion keywords reaches the 44 clicks gate 1 needs at the account's 6.6 percent rate ("commercial sealcoating" broad 4 clicks, "parking lot repair orlando" 3, "residential asphalt paving" 7). Five keywords at QS 1 to 3 carry $47. "florida sealcoating" phrase at $17 a click inside Branded is a brand term at non-brand prices; "gem seal orlando" and "florida seal coating" generic variants are what it matches.

**Structure.** Two ad groups inside the enabled Residential campaign are paused (Driveway Sealing, Crack Sealing). Enhanced Conversions is ON; not healthcare, acceptable.

### Prepared change list

1. Greenlight (verified): add to Florida Sealcoating - Master Negatives, phrase match: all asphalt, dmi, lewis property, james asphalt, garcia civil. Dropped as present: masci, gem seal, plants, dmi paving (Branded only, superseded by "dmi" on the list), blacktop variants. No enabled keyword contains these tokens.
2. Greenlight: second RSA in Commercial Pothole Repair and Residential Pothole Repair.
3. Housekeeping: re-enable or remove Driveway Sealing and Crack Sealing inside Residential.
4. Tom's call: $12 a day of headroom under the ramp; Commercial loses 51 percent to budget at a $115 90-day CPA. Needs a target CPA to turn into a recommendation.
5. Not enough data yet: all 14 zero-conversion keywords (largest 22 clicks of 44 in 90 days).

## Deep dive 5: Scootz (185-574-5478), score 71 C, up 2

Short dive. One campaign, Maximize Conversions, $75 a day, 72 percent of impressions lost to budget. 30 days $2,395, 921 clicks, 53 conversions at $45 (Booqable Purchases 34, Calls from ads 19; GA4 purchase and form_submit secondary, so purchases count once). 90 days $5,471, 118 conversions, $46, range $40 to $54. November $2,266 (99 percent of agreed), December projecting $2,179 (96 percent).

Tom removed the $45 target CPA on Dec 7. The week after: $469, 158 clicks, 18 conversions, $26, CPC $2.97 (from $4.75). Gate 6 calls 18 a real change against the 9.2 a week baseline; gate 2 confirms the week's rate against the prior 90 days. One week is one data point, so keep the setting and read it again next Monday rather than acting on it.

Keywords: 30 enabled, none below QS 5. 10 zero-conversion keywords over $10 carry $342 in 30 days; over 90 days "disney scooter rental" converted once on $126 and "ecv rental orlando" once on $86. "disney world electric scooter rental" (42 clicks, $50, 0 in 90 days) is 42 of the 112 clicks gate 1 needs at 2.7 percent. Search terms: competitor names "scooterbug rentals" $17, "easy go orlando" $15, "lake buena vista scooters" $10, "scooter bug disney world" $9, $51 in 30 days with no conversions; none is a negative ("scooterbug orlando photos" exact is the only entry). Wheelchair terms ($40) match the ECV and Wheelchair ad group and are on topic. 6 of 7 ad groups have one RSA (Brand - Legacy has three).

Change list: 1. Confirm first: competitor names as phrase negatives (scooterbug, scooter bug, easy go, buena vista scooters) or keep them as conquest. 2. Greenlight: second RSA in the six single-RSA ad groups. 3. Tom's call: 72 percent lost to budget at a $46 CPA on 118 conversions; the agreed $2,280 is the client's figure, and there is no target CPA on file to test against. 4. Not enough data yet: "disney world electric scooter rental" 42 of 112 clicks; the rest of the zero-conversion list is under 35 clicks each.

## Deep dive 6: The Counseling Group (657-069-3617), score 65 D, up 5

Short dive. One Manual CPC campaign at $26.50 a day on the Mon to Fri schedule. 30 days $601, 141 clicks, 3 conversions (Form Lead 2, Calls from ads 1); Website Phone Click (tel tap) recorded 1, still secondary. November $611. 90 days $1,837, 8 conversions, below every gate; small numbers are normal here. Enhanced Conversions OFF, correct for a mental-health client. No agreed budget on file; the protocol's $25 a day plan is about $650 a month, and $26.50 is within it.

Tom's Dec 7 work landed: 34 campaign negatives including the six therapist names from the Dec 7 list (john gallagher, janice boes, laura miller, kelly walker, gulyayeva, gorman), ect, support groups and mindful practice; 9 ad edits in Editor, and every ad group now carries two or more RSAs (was 4 of 4 single). The Depression ad group has one POOR RSA among three. The Dec 7 suggestion to pause "help with depression" is withdrawn: it converted once on $93 in 30 days. 9 zero-conversion keywords over $10 carry $260; gate 1 needs 160 clicks at the account's 1.9 percent rate and the largest, "anxiety therapy", has 41 in 90 days. Visible terms left: "jo ann cook winter park" $5 (a therapist, absent), "renovacion conyugal orlando" $4 and "premarital islamic counselling" $4 (confirm-first, not tokens to block), "anxiety treatment types" earlier ("types" absent; low value, skip).

Change list: 1. Greenlight (verified): "jo ann cook" phrase to the Competitor Names list. 2. Greenlight: rewrite the POOR RSA in Depression. 3. Confirm first: whether Spanish and faith-specific couples queries are wanted. 4. Not enough data yet: all 9 zero-conversion keywords (41 of 160 clicks at most).

## One-liners for the rest

- **Precision GPR (554-113-4760), 56 F, +9.** $2,301 for 12 conversions at $192 (Dec 7: $288); 90 days $8,099 for 61 at $133, range $107 to $166; this week 4 at $127, normal variation. November $2,465 (99 percent of the $2,500 line), December projecting $2,306. Manoj's last edits were Dec 9 (inside his window) and his login is off the account's user list. Tom has been in Editor Dec 10 to 14 (six paused campaigns Dec 10, all seven live budgets Dec 11 to 13, all seven live campaigns Dec 14); budgets still sum to $84 a day. 22 of 23 ad groups now carry two RSAs (0 of 23 on Dec 7). Still open: "gprs" is absent from LP NKWs and the GPRS competitor terms spent $178 in 30 days (gprs $41, gprs orlando $41, gprs tampa $36, gprs concrete scanning $34, gprs service $26) plus "rebar finder" $33; three website call actions and "Calls from ads" are all primary; four ad groups are paused inside enabled campaigns. Withdrawn after the 90-day check: the three Dec 7 keyword pauses (all converted). Not enough data yet: "Ground Penetrating Radar" exact QS 3 ($250, 26 of the 29 clicks gate 1 needs at 10 percent), "ground penetrating radar surveys" ($273, 13 of 29), "concrete x ray" ($89, 3 of 29); all also need a target CPA. Change list: greenlight gprs, rebar finder, rebar locator as phrase negatives in LP NKWs (dropped as present: contractor, contractors, jobs, salary, rental, equipment, cost); confirm-first the call action cleanup; ask for a target CPA.
- **Herrell Plumbing (113-422-7395), 58 F, -2.** Pay-per-lead PMax $2,704 for 29 (Message leads 21, Phone calls 8) at $93, 90 days $89 with range $67 to $121; Search $991 for 7 at $142, 0 conversions this week on $225, 8 conversions in 90 days so no range. See attention item 2 for the budget scope question. Withdrawn: the cost, how much and price negatives (they would block two of the four converting terms in 90 days) and the "plumber near me" pause (24 of 144 clicks). Still true: "plumber near me" phrase and exact are QS 1 ($67), 10 keywords at QS 1 to 3 carry $381, 6 of 6 ad groups have one RSA, four legacy Smart-campaign call actions are primary. Greenlight (verified, product and brand searches): phrase negatives "leak detectors", "flo by moen", "pipeline dredge", "ge gas water heater" ($21 in 30 days); dropped as present: permit, drano, diy, how to, faucet. Tom is in the Search campaign today (budget Dec 13, campaign and all six ad groups Dec 14, Editor), so read next week before anything else. Enhanced Conversions OFF.
- **M&S Asphalt Paving (827-724-4095), 58 F, -3.** $1,064 for 5 conversions at $213; 90 days $2,338 for 18, below the gate. Spend inside the $1,200 (Nov 91 percent, Dec projecting 92 percent) but daily budgets allow $1,490 (124 percent): Paving - Volusia $30, Orlando Metro $13, Sealcoating $6; Tom set them Dec 2 and touched Volusia Dec 12. Unchanged from Dec 7: "Calls from ads" and "Call ((386) 215-7466)" are categorized SUBMIT_LEAD_FORM and two "Calls from ads" actions are primary. 7 of 8 ad groups one RSA. Negatives: how thick, temperature, allstate, manchester, resin bound and the cost variants are present; greenlight (verified) cobblestone, hexpave, pervious, masci, james asphalt as phrase negatives on Master Negatives ($62 in 30 days). Not enough data yet: "driveway paving companies" phrase in Orlando Metro ($109, 10 of 33 clicks; the same keyword in Volusia converted). Confirm first: trim the daily budgets to about $39 so they allow 100 percent.
- **Rover Reno PPC (961-477-3743), 60 D, -3.** $1,030 for 13 conversions at $79 (Book appointment 10, Calls from ads 1, plus 2 website calls on a secondary action). 90 days $2,153 for 46 at $47 (range $37 to $61), but 28 of those came from Leads-Search-1, paused, so the live campaigns are In-Home $604 for 12 ($50), Pet Cremation $284 for 2.7, Competitor Conquest $166 for 3.3. Landed: Reno - Master Negatives (97) is now on all four live campaigns (Tom, Dec 7). Open: "humane society" absent ("humane society reno" keyword QS 3, $34, 6 of 49 clicks, plus $28 of search terms; confirm first since the keyword was added on purpose); "animal cemetery" $13 absent (greenlight "cemetery"); "Call ((775) 800-6463)" website call action is secondary (confirm first: make it primary); 7 of 7 ad groups one RSA, Competitors POOR. In-Home Euthanasia now loses 19 percent to budget (86 percent on Dec 7) at the same $19 a day. No agreed budget on file.
- **Quality Paralegal Services (447-153-2607), 64 D, -4.** $1,313 for 40 conversions at $33 (Calls from ads 26, Contact form 11, Calls from website 3); 90 days $4,300 for 167 at $26, range $23 to $29. This week 6 on $276 after 15; inside the normal band (2.3 to 24.2). November 91 percent, December projecting 85 percent, budgets 100 percent. All four lead actions data-driven, confirmed. The main campaign's HAS_ADS_DISAPPROVED flag comes from a paused ad group ("Affordable and experienced Paralegal") and a removed one; no serving ad is disapproved. 5 of 5 ad groups one RSA; "Help in all types of divorces" and the Spanish "Ad group 1" RSAs are POOR. 17 keywords at QS 1 to 3 carry $502 but "family law attorney near me" (QS 1) produced 14 conversions on $382, so QS is not a waste signal here. Confirm first: "denuncia" and "cargos" (criminal queries, $10) and "bradenton" ($7, outside the service area). Budgets touched in Editor Dec 11 to 12, values unchanged.
- **All Phase Pool Remodeling (103-111-7688), 64 D, +3.** Main campaign $847 for 9 at $94 (Calls From Ads 8, Request quote 1); 90 days $2,528 for 38 at $67, range $51 to $89. 0 conversions this week on $270 is inside the band (0.5 to 5.7). Tom re-enabled the Brand ad group Dec 7, so "All Phase - Brand" serves again ($50, 23 clicks, 0 counted, 16 local actions) and is flagged BIDDING_STRATEGY_LIMITED on Maximize Clicks. "pinch a penny" phrase landed as a campaign negative; "atlas pools", "paradise pools" ($7), "stone mart" ($41) and "oxygen pools" ($11) are absent (greenlight, verified). Tracking: "Contact Form" is primary but excluded (2 in 30 days not counted; confirm first, include it or merge with Request quote), and three call actions are primary (Calls From Ads MANY_PER_CLICK 8, Phone Calls 60s+ 0, Call (888) 0). 0 of 4 ad groups single RSA now. Two ad groups paused inside the main campaign (Decks & Pavers, Pool Equipment). No agreed budget on file; budgets $40 a day.
- **Aqua Coat Pool Plastering (285-714-0527), 65 D, +4.** $420 for 10 at $42; 90 days $1,427 for 42 at $34, range $26 to $45. The 248-member Master Negative Lisst is still only on the paused campaign, and the required test says it must stay that way as it stands: it would block 3 of 20 converting 90-day terms ("pool heater near me", "pool repair companies near me", "pool repair tampa", via "pool heater" and "pool repair" phrase) and 26 enabled keywords ("pool cleaning equipment", "pool heating equipment", "pinch a penny near me", "pebble tec pool repair" and others). The Sep 14 and Dec 7 "attach it" items are withdrawn. "swimming pool equipment" broad converted 3 times on $256 in 90 days, so its pause is withdrawn too. Greenlight (verified, competitor and brand names): campaign phrase negatives aquacal, fresh finish, next level pools, gilleys, mr pool, red rhino ($35 in 30 days); dropped as present on the live campaign: none of the list's entries are. Not enough data yet: "pool cleaning equipment" broad ($53, 7 of 16 clicks). 0 of 5 ad groups single RSA now. 91 percent broad. Manoj's Dec 3 edits were inside his window.
- **Affordable Critter Solutions (227-108-4521), 77 C, +1.** $300 for 15 at $20; 90 days $901 for 45 at $20, range $16 to $26. $10 a day loses 32 percent to budget. 0 of 2 ad groups single RSA. Three ad groups paused inside the enabled campaign (Animal Removal dynamic, Attic Restoration, Animal Attic), housekeeping only. Eleven legacy actions are primary with zero volume (harmless). No action needed.
- **REK Marketing (390-315-5264), 44 F, -1, internal.** Philadelphia ($25 a day, Manual CPC) $744 for 0 conversions in 30 days, $1,037 and 93 clicks for 0 in 90 days; the whole account has one conversion in 90 days (GBP Verification, now paused). Gate 1 at the account's 0.44 percent rate needs 680 clicks, so no keyword can be judged; the question is the tag, and the Dec 7 trigger test on PHIL Free Audit Form and the two Philadelphia call actions is still the first step. Free-builder and vertical terms keep serving: "create website free" $23, "adobe portfolio" $12 ("adobe" is a broad negative in the list, so this served before it landed), "websites for photographers" $12, "websites for realtors" $12, "best website for bands" $12. "hvac website design" $12 is a prospect, not waste. 1 of 1 ad group single RSA. Tom's call.
- **Filutowski Eye Institute (192-870-7876), not scored from this week.** Marked not managed by REK on the Dec 9 budgets page, so it joins Byers Fence as record-only. $9,536 for 100 conversions at $95; "lasik treatment cost" broad $4,574 for 32; all five campaigns 67 to 90 percent lost to budget at $411 a day; Enhanced Conversions ON at a medical practice; 5 of 5 ad groups one RSA, the Branded RSA POOR; every disapproved ad is paused or removed. Editors: catie.daus@gmail.com (Dec 7 negatives) and Editor or UI edits on all seven budgets Dec 12 to 13. No REK login in 30 days.
- **American Impact (974-265-3397), paused.** $193 on Dec 1 was the tail of the Dec 3 and 4 pause. November $21,054 (84 percent of $25,000). "Submit lead form" still last click. Tom changed a call asset phone number Dec 10. The LSA campaign is paused too. Needs a Known account context entry before anything restarts.
- **Keegan Construction (145-989-4386), pre-launch.** See attention item 5. Unchanged from Dec 7: "Submit lead form (3)" primary but excluded, two "Calls from ads" actions both primary (one ONE_PER_CLICK, one MANY_PER_CLICK), inherited campaign at $130 a day, the 360-member Negative Keyword List attached only to that campaign. Fix the tracking and the budget before any search campaign is enabled.
- **Color Masters (426-092-9847), pre-launch.** Three paused REK campaigns ($45, $25, $8), no change_event in 30 days, change_status shows three budget rows with values unchanged. No context, no agreed budget.
- **ProShield (771-172-8482), launched today.** See attention item 4. Tracking is in place (Website form lead GTM and First Time Phone Call primary; call 60s+ and phone link click secondary). Score it from next week.
- **Citrus Landscape Sanford and St. Pete.** See attention item 8. Enhanced Conversions OFF on both. Sarasota is paused.
- **All Phase Pool Remodeling - Jacksonville (918-824-8896).** Search and LSA campaigns paused; Tom touched the campaigns Dec 1 and 3; "Submit lead form" still last click, primary but excluded. Nothing leaking.
- **Jupiter Boat Supply (216-859-2093).** Paused, no changes. "Purchase (1)" still last click.
- **Byers Fence (870-428-8862).** The client re-enabled the October PMax campaign Dec 8; $1,261 for 8 conversions in 30 days. Not REK PPC, for the record only.
- **LSA-only accounts (out of scope):** Straightline Fence ($2,054, 18 leads; Robbie removed a service Dec 10), Byers Fence LSA ($1,251), American Impact Windows & Doors LSA ($1,226, now paused), Roeling Green Lawns ($237), All Phase Orlando LSA ($237), Color Masters LSA ($36), ABC Pressure Wash, Statewide Home Remodeling, Spectrum Electric and Citrus Sarasota ($0).

## Prioritized weekly action plan

Nothing below was executed. Greenlight items are inside the standing scope of negatives and ad coverage and passed the verified-break test or the 90-day gate; confirm-first items touch budgets, bidding, conversion settings or client intent. All change lists are addressed to Tom.

1. **Rover Veterinary Care, today (contract).** Budgets allow $3,344 against $2,000 agreed and a $2,200 ceiling; December projects $2,670. Cut to about $65 a day for the rest of the month or get written approval. Then the eight negatives and the two RSAs in deep dive 1.
2. **Progetto Shades, today (contract).** December projects $3,066 against $2,600; the Dec 11 cut needs to go to about $64 a day or the client needs to approve $3,000. Then the desktop-versus-mobile finding (gate 2 passed), the (858) call action, two negatives, two RSAs. Set a target CPA so the keyword list can be judged.
3. **Patio Style, today.** Directions action to primary (open since Sep 28). January budgets at $66 a day total, Outdoor Furniture first. "synergy" negative, seven RSAs, two paused ad groups, action categories. Note that Tom and Navdeep edited the same campaign in opposite directions on Dec 9.
4. **Herrell Plumbing, today (contract).** Say whether the $1,000 covers the pay-per-lead PMax campaign. If it does, Herrell is the largest budget miss in the fleet; if not, Search is on plan. Then the four product negatives and six RSAs.
5. **ProShield, this week.** Write the Known account context entry and the budgets-page row. The Repair campaign has been live since this morning at $49 a day.
6. **Precision GPR, this week.** Greenlight gprs, rebar finder, rebar locator in LP NKWs ($211 a month). Confirm-first the call action cleanup. Set a target CPA.
7. **M&S Asphalt, this week.** Confirm-first: daily budgets to about $39 so they allow 100 percent of $1,200. Fix the two call action categories and the duplicate "Calls from ads". Five competitor and material negatives.
8. **Rover Reno, this week.** Confirm-first: website call action to primary; "humane society" negative. Greenlight "cemetery". Seven RSAs, rewrite the POOR Competitors ad.
9. **Aqua Coat, this week.** Do not attach the master list. Add the six curated competitor negatives instead.
10. **Florida Sealcoating, this week.** Five competitor negatives on the master list, two RSAs, two paused ad groups. Tom's call on the $12 a day of headroom.
11. **All Phase, this week.** Confirm-first: "Contact Form" action included or merged. Greenlight atlas pools, paradise pools, stone mart, oxygen pools. Decide the Brand campaign's bidding (Maximize Clicks is flagged limited).
12. **Scootz, this week.** Keep the no-target setting and re-read next Monday. Confirm-first on competitor names. Six RSAs.
13. **Quality Paralegal, this week.** Two POOR RSAs, five single-RSA ad groups. Confirm-first on the Spanish criminal queries and "bradenton".
14. **The Counseling Group, this week.** "jo ann cook" to Competitor Names; rewrite the POOR Depression RSA.
15. **Keegan Construction, before Dec 24.** Confirm the LSA weekly budget against the $1,500 combined plan. Before any search campaign is enabled: cut or rebuild the inherited $130 a day campaign, include "Submit lead form (3)", demote one of the two "Calls from ads" actions.
16. **REK Marketing, Tom's call.** Trigger test the Philadelphia form and call actions before another $25 a day.
17. **Scope and housekeeping for Tom:** Citrus Sanford budget edits by Robbie (in scope or not); Filutowski now excluded as not managed; American Impact and Color Masters need context entries before they restart; target CPAs for the seven accounts Tom manages so gate 1 can run.

Fleet-level: nine of the fifteen scored accounts still have at least one enabled ad group with a single RSA (Dec 7: fourteen of sixteen). All ad groups are single-RSA in Herrell, Rover Reno, Quality Paralegal and REK Marketing, and in ProShield at launch. All Phase, Aqua Coat and The Counseling Group are now fully covered.

## Not enough data yet (fleet)

Every item here failed a gate this run. Gate 1 (zero conversions) could not run anywhere because no account has a target CPA on file; the click counts are against the gate's click threshold at each account's own 90-day rate.

| Account | Item | Status | Needed |
|---|---|---|---|
| Progetto Shades | "window coverings" phrase pause | 1 conv on 339 clicks, p = 0.23 at 39 tests | gate 2 alpha 0.0013; or a target CPA and gate 1 |
| Progetto Shades | "shutters for windows", "window shade store", "blackout curtains", "best motorized shades" | 78, 67, 51, 36 clicks | 290 clicks each at 1.03 percent, plus a target CPA |
| Progetto Shades | any bid, budget or target change on performance grounds | 19 conv in 90 days | 30 conv, about 16 weeks |
| Precision GPR | "Ground Penetrating Radar" exact, "gpr surveys", "concrete x ray" | 26, 13, 3 clicks | 29 clicks plus a target CPA |
| Patio Style | "outdoor fire pit" phrase | 65 clicks | 124 clicks plus a target CPA |
| Rover Veterinary Care | "dog euthanasia", "pet cremation near me", "pet crematorium" | 8, 23, 9 clicks | 39 clicks plus a target CPA |
| Rover Veterinary Care | campaign-level CPA ranking for the budget cut | 16, 13.2, 9.5, 7.2 conv | 30 conv per campaign |
| Herrell Plumbing | "plumber near me" QS 1 pause; Search campaign CPA | 24 clicks; 8 conv | 144 clicks; 30 conv |
| Scootz | "disney world electric scooter rental" | 42 clicks | 112 clicks |
| Florida Sealcoating | 14 zero-conversion keywords | 22 clicks at most | 44 clicks |
| The Counseling Group | 9 zero-conversion keywords; any CPA call | 41 clicks at most; 8 conv | 160 clicks; 30 conv |
| M&S Asphalt | "driveway paving companies" in Orlando Metro; any CPA call | 10 clicks; 18 conv | 33 clicks; 30 conv |
| Rover Reno | "humane society reno" pause | 6 clicks | 49 clicks |
| Aqua Coat | "pool cleaning equipment" broad | 7 clicks | 16 clicks |
| REK Marketing | any keyword judgement | 93 clicks on Philadelphia | 680 clicks at 0.44 percent; tag test first |
| All Phase | this week's zero | inside the band, p = 0.046 | nothing; do not act |

## Rotation

Deep-dived this run: Rover Veterinary Care, Progetto Shades, Patio Style, Florida Sealcoating, Scootz, The Counseling Group. Due next week: Aqua Coat, M&S Asphalt, Rover Reno, Quality Paralegal, Affordable Critter, plus Herrell Plumbing once the budget scope is answered and ProShield's first scored week. The week after: Precision GPR, All Phase, REK Marketing.

## Housekeeping for the protocol

- tools/gaql.py now defaults to API v26; the routine no longer needs GOOGLE_ADS_API_VERSION set.
- Known account context needs entries for ProShield (REK launch Dec 11 to 14, $49 a day Search, LSA live), American Impact, Color Masters, Quality Paralegal Services and Rover Reno PPC, and a scope decision on Citrus (Robbie now edits the Sanford budget).
- The budgets table needs a row for ProShield and a note on Herrell saying which campaigns the $1,000 covers.
- Precision GPR's note about Manoj's Standard access can be removed; his login is no longer on the account.
- Rover Veterinary Care's entry should record the budget values Tom intends, since Editor edits leave no trace of the previous figures.
- Target CPAs: none on file for any account. Gate 1 cannot run without one. A per-account target in the protocol (or on the budgets page) would let the zero-conversion watch lists turn into decisions.
- Filutowski: now excluded from scoring as not managed by REK, consistent with the Dec 9 budgets page. If that is wrong, say so and it returns to the table next week at its Dec 7 score.
