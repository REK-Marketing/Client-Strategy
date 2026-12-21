# PPC Weekly Audit - 2026-12-21 (Google Ads fleet)

Run: Monday Dec 21, 2026, scheduled cloud session through the google-ads Python client 35.2.0 (API v26) against MCC 656-695-7229. Windows: 30 days Nov 21 to Dec 20; this week Dec 14 to Dec 20; last week Dec 7 to Dec 13; 90-day gate window Sep 19 to Dec 17 (three-day conversion lag held back). Score deltas are against the Dec 14 report. Auction insight metrics skipped (Basic access token). Nothing in any account was changed.

Protocol followed: docs/weekly-google-ads-audit-protocol.md. All 33 client accounts were discovered and pulled, 26 queries each, and every query succeeded, so no figure below is "unavailable" except where the API no longer carries the field (see data notes). Every performance recommendation was run through tools/adstats.py; items that fail a gate sit under "Not enough data yet". Deep dives follow the rotation set on Dec 14 (Aqua Coat, M&S Asphalt, Rover Reno, Quality Paralegal, Affordable Critter, Herrell Plumbing, ProShield), plus Progetto Shades because December has one counted conversion. One-liners for the rest.

The google-ads.yaml from the Drive folder dave-ads-setup (Sep 8 version) authenticated on the first try. It was copied to the home directory with mode 600, used only by the client library, and deleted before this report was written. The BigQuery budgets table was not reachable from this session (no project credential), so the agreed budgets are the protocol's Dec 14 copy.

## Attention items (read first)

1. **Two accounts vanished from the MCC since Dec 14: American Impact (974-265-3397) and American Impact Windows & Doors LSA (455-392-1895).** Both are gone from customer_client, both manager links read INACTIVE in customer_client_link, and a direct query on each returns "user doesn't have permission". Both accounts had been paused since Dec 3 and 4, and American Impact carried the fleet's largest agreed budget ($25,000). Confirm whether REK ended the engagement or the client removed the links. If the client is still REK's, request a new link; if not, remove the two rows from the protocol and the budgets page.

2. **Progetto Shades (416-010-8247) has spent $2,065 in December for one counted conversion, and the month still projects to 117 percent of the agreed $2,600.** Zero counted conversions on 299 clicks over the last two weeks. At the account's 90-day rate (0.93 percent) that is a 6 percent chance by luck alone, so it is not a verified break, but "Progetto Contact (offline)" was last seen Dec 3 and "Contact" Nov 28. Trigger test both before another week at $88 a day. The contract check needs no gate: December lands at about $3,038 unless the daily total drops from $90 to about $49 for the last 11 days.

3. **Herrell Plumbing (113-422-7395) is in its third week without a budget scope answer.** If the agreed $1,000 covers the pay-per-lead Performance Max campaign, November was 295 percent and December projects to $4,072 (407 percent), the largest miss in the fleet. If it covers Search only, Search is at $978 in 30 days and on plan. Tom to say which.

4. **Precision GPR (554-113-4760) projects past its hard maximum.** The last seven days ran $95 a day against $84 of daily budgets, and December lands at about $2,591, 104 percent of the $2,500 hard max. The protocol says judge this account on cost per conversion, and 90-day CPA is $142 (range $114 to $179) against $133 on Dec 14; both spend and CPA are up, which is the condition the protocol names. Nothing changed in the account since Dec 10 besides Editor-style campaign touches.

5. **All Phase Pool Remodeling (103-111-7688) projects to 113 percent of its agreed $1,000.** $695 through Dec 20, the last seven days at $44 a day against $40 of budgets, December about $1,135. The daily budgets allow $1,216 (122 percent). Both the projection and the budgets cross the protocol's lines. Tom added five location criteria to the main campaign on Dec 14.

6. **ProShield (771-172-8482): Tom doubled the Repair campaign budget from $49 to $98 a day on Dec 16 by accepting a Google recommendation (client type GOOGLE_ADS_RECOMMENDATIONS).** The account now allows $103 a day, $3,131 a month, with no agreed budget on file and no Known account context entry. Six days live: $627, 26 clicks at $23.99, 2 conversions. Tom has worked the account every day since launch (about 140 campaign negatives, 7 ad group negatives, keyword pauses), which is the cadence the protocol asks for; the budget doubling on day three with two conversions is the item to confirm.

7. **Three Dec 14 recommendations are withdrawn after the converting-terms test.** Precision GPR: "gprs" as a negative would have blocked 5.5 conversions in 90 days ("gprs orlando" 1.5, "gprs", "gprs company", "gprs service", "gprs tampa" 1.0 each); the GPRS competitor traffic converts and the two enabled "gprs" keywords should stay. Florida Sealcoating: "all asphalt" would block "all asphalt services", which converted 0.5 this month. Scootz: the competitor names proposed as confirm-first negatives ("buena vista scooters" converted three times in 30 days, "scooterbug orlando florida", "gold mobility", "scooter king", "bp mobility", "cloud of goods", "rascal" once each) are conquest wins; do not add them.

8. **Scootz: the no-target setting passes gate 2 after two weeks.** Dec 7 to 20: 29 conversions on 333 clicks (8.7 percent) against 104 on 3,744 clicks from Sep 19 to Dec 6 (2.8 percent), p below 0.001. CPC rose from $1.41 to about $3.00 and clicks fell by two thirds, so the account buys fewer, better clicks; December CPA is $39 against $44 over 90 days. Keep the setting. Separately, Tom added six wheelchair negatives on Dec 17 (wheelchair rental, wheelchair rental near me, wheelchair rental orlando, rent a wheelchair, manual wheelchair, mobile wheelchair rentals) while the ECV and Wheelchair ad group still runs "electric wheelchair rental disney world"; "motor wheelchair rental" converted once in 90 days. Confirm the intent is to drop generic wheelchair queries.

9. **Rover Veterinary Care (750-667-5721) is inside its new agreed budget, but the daily budgets still allow 134 percent.** The protocol raised the agreed figure to $2,500 on Dec 14. December is at $1,529 after 20 days, projecting $2,328 (93 percent). The four budgets still sum to $110 a day ($3,344 a month). The eight Dec 14 negatives have not landed ("bridges in home pet euthanasia" served again for $42).

10. **Keegan Construction (145-989-4386): Tom set the LSA budget on Dec 15 ($256.02 to $35.71, then $81 a day in the API).** $81 a day is about $2,462 a month on its own against the $1,500 combined plan, so check the weekly figure in the LSA dashboard. Search is still the paused inherited campaign at $130 a day; the agreement's launch window for the bathroom and kitchen search campaigns runs to about Dec 24 and nothing has been built yet. $0 spent in December.

11. **Manoj is clean.** No sheokand003 change in any account after Dec 10 (last anywhere: Precision GPR, Dec 9). The Precision GPR user list holds only the two client admins. The standing note can come out of the protocol.

12. **Citrus Landscape Sanford: Tom added twelve assets on Dec 15 (internal tool and web client).** Robbie raised the budget Dec 8. Two REK logins now edit an account the protocol lists as client-run and out of scope. Sanford spent $5,120 for 47 conversions in 30 days, St. Pete $2,166 for 17. The scope line still needs Tom's word.

13. **Attribution switch, Dec 24.** The only lead actions still on last click are in paused accounts: All Phase Jacksonville "Submit lead form" and Jupiter Boat Supply "Purchase (1)". American Impact is gone from the MCC. Every scored account's lead actions are already data-driven; the Dec 28 run should expect fractional conversions and small credit shifts and not read them as performance.

14. **No account has a target CPA on file**, so gate 1 (zero conversions) could not run anywhere again; every zero-conversion keyword sits on a watch list with its click count against the gate threshold.

## Coverage

| Platform | Accounts visible | Scored | Notes |
|---|---|---|---|
| Google Ads | 33 client accounts, 1 manager | 16 | 2 vanished since Dec 14 (American Impact x2). Excluded: 12 LSA-only accounts (ABC Pressure Wash, All Phase Jacksonville, All Phase Orlando LSA, Byers Fence LSA, Citrus x3, Color Masters LSA, Roeling Green Lawns, Spectrum Electric, Statewide Home Remodeling, Straightline Fence), Byers Fence (not REK PPC), Filutowski Eye Institute (not managed by REK). Not scorable: Keegan Construction and Color Masters (pre-launch), Jupiter Boat Supply (paused). ProShield scored for the first time. |

Search, Performance Max and Display spend in the 30-day window: $26,513 across the 16 scored accounts (including REK's own $823), plus $9,499 at Filutowski, $7,286 at the two live Citrus accounts and $1,243 at Byers Fence. Local Services campaigns are excluded from every figure in this report.

## Agreed monthly budgets

Spend is search, PMax and display only. Projection = month to date plus the remaining 11 days at the last seven days' rate, capped at the enabled daily budgets. Over 110 percent on spend or projection is an attention item; daily budgets allowing over 120 percent are a finding.

| Account | Agreed | Nov spend | Nov % | Dec 1 to 20 | Dec projection | Proj % | Daily budgets x 30.4 | Budgets % | Read |
|---|---|---|---|---|---|---|---|---|---|
| Herrell Plumbing | $1,000 PPC only | $2,952 (Search $957) | 295% (Search 96%) | $2,844 (Search $650) | $4,072 (Search $978) | 407% (Search 98%) | $3,392 (Search $1,003) | 339% (Search 100%) | Scope unanswered, third week |
| Progetto Shades | $2,600 | $3,502 | 135% | $2,065 | $3,038 | 117% | $2,736 | 105% | Over; one counted conversion in December |
| All Phase Pool Remodeling | $1,000 | $903 | 90% | $695 | $1,135 | 113% | $1,216 | 122% | Over on projection; budgets allow 122% |
| Precision GPR | $2,500 hard max | $2,465 | 99% | $1,667 | $2,591 | 104% | $2,554 | 102% | Over the max on projection; CPA also up |
| Patio Style | $2,000 | $3,176 | 159% | $1,999 | $2,186 | 109% | $517 | 26% | Spend before the Dec 9 cuts; now $17 a day, January needs a decision |
| Scootz | $2,280 | $2,266 | 99% | $1,498 | $2,322 | 102% | $2,280 | 100% | On plan |
| Rover Veterinary Care (Jupiter) | $2,500 (since Dec) | $1,530 | 61% | $1,529 | $2,328 | 93% | $3,344 | 134% | Inside the new figure; budgets allow 134% |
| Florida Sealcoating | $3,000 | $2,674 | 89% | $1,896 | $2,864 | 95% | $2,675 | 89% | On plan |
| Quality Paralegal Services | $1,520 | $1,381 | 91% | $920 | $1,444 | 95% | $1,520 | 100% | On plan |
| Aqua Coat Pool Plastering | $500 | $457 | 91% | $303 | $468 | 94% | $456 | 91% | On plan |
| M&S Asphalt Paving | $1,200 | $1,091 | 91% | $675 | $1,068 | 89% | $1,490 | 124% | Budgets allow 124%, unchanged since Dec 2 |
| Keegan Construction | $1,500 combined | $483 (inherited, Nov 1 to 4) | n/a | $0 | $0 | 0% | $0 search; LSA $81 a day in the API | n/a | Pre-launch; confirm the LSA weekly budget |

Removed from the table: American Impact (no longer under the MCC). No agreed budget on file (list until one is entered): The Counseling Group ($592 in 30 days), Affordable Critter Solutions ($300), Rover Reno PPC ($1,049), REK Marketing ($823), ProShield ($627 in six days, $103 a day allowed), Color Masters (pre-launch), Byers Fence (not managed). Marked not managed by REK, no check: Filutowski, Spectrum Electric.

## Fleet table (worst first)

REK Health Score (A 90+, B 80 to 89, C 70 to 79, D 60 to 69, F below 60). Delta is against Dec 14. Waste is confirmed irrelevant spend visible in search terms over 30 days in campaigns that are still enabled, a floor. Status: Critical, Needs attention, On target.

| Rank | Account | ID | 30d spend | Primary conv | CPA | Score | Grade | Delta | Status | Top finding | Waste/mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REK Marketing (internal) | 390-315-5264 | $823 | 0 | n/a | 44 | F | 0 | Critical (Tom's call) | Philadelphia cut to $10 a day Dec 14; still 0 conversions on $1,179 and 107 clicks in 90 days; trigger test still pending | $60 |
| 2 | Progetto Shades | 416-010-8247 | $3,179 | 6 | $530 | 48 | F | -1 | Critical | One counted conversion in December on $2,065; projecting 117% of agreed; 47 QS 1 to 3 keywords carry 73% of spend | $60 |
| 3 | Patio Style | 596-555-8707 | $3,359 | 12 | $280 | 48 | F | +1 | Critical | Directions still uncounted (12th week); Navdeep cut budgets again Dec 14 and Dec 21, account now $17 a day, 26% of agreed; 6 of 7 ad groups one RSA | $45 |
| 4 | Herrell Plumbing | 113-422-7395 | $3,757 | 36 | $104 | 57 | F | -1 | Needs attention | Budget scope unanswered (407% or 98%); 6 of 6 ad groups one RSA; QS 1 on "plumber near me" | $25 |
| 5 | M&S Asphalt Paving | 827-724-4095 | $1,066 | 5 | $213 | 57 | F | -1 | Needs attention | Budgets allow 124%; two call actions still categorized as lead forms; 7 of 8 ad groups one RSA; no change since Dec 2 | $60 |
| 6 | Precision GPR | 554-113-4760 | $2,432 | 15 | $162 | 57 | F | +1 | Needs attention | Projecting 104% of the hard max with CPA up ($133 to $142 over 90 days); four call actions primary; 7 paused ad groups inside live campaigns; "gprs" negative withdrawn | $120 |
| 7 | ProShield | 771-172-8482 | $627 | 2 | $313 | 57 | F | new | Needs attention | Budget doubled to $98 a day on day three via a Google recommendation; $24 a click; 6 of 6 ad groups one RSA; no context or budget on file | $130 |
| 8 | Rover Veterinary Care (Jupiter) | 750-667-5721 | $1,549 | 12 | $129 | 60 | D | +3 | Needs attention | Inside the new $2,500 but budgets allow 134%; Dec 14 negatives not landed; Competitors RSA still POOR | $100 |
| 9 | Rover Reno PPC | 961-477-3743 | $1,049 | 14 | $75 | 60 | D | 0 | Needs attention | 7 of 7 ad groups one RSA, Competitors POOR; website call action still secondary; "cemetery" not landed | $25 |
| 10 | All Phase Pool Remodeling | 103-111-7688 | $955 | 8 | $119 | 62 | D | -2 | Needs attention | Projecting 113% of agreed, budgets 122%; "Contact Form" still primary but excluded; four competitor names from Dec 14 not landed | $100 |
| 11 | Quality Paralegal Services | 447-153-2607 | $1,310 | 44 | $30 | 65 | D | +1 | On target | Healthy, 13 conversions this week; 5 of 5 ad groups one RSA, Spanish RSA POOR | $40 |
| 12 | Aqua Coat Pool Plastering | 285-714-0527 | $444 | 7 | $63 | 67 | D | +2 | On target | Tom's nine liner and leak negatives landed Dec 14; competitor names from Dec 14 not yet; 0 this week is normal variation | $55 |
| 13 | Florida Sealcoating | 168-852-7101 | $2,695 | 28 | $96 | 67 | D | +1 | On target | CPA $96; Tom freed six "contractors" keywords Dec 16; "all asphalt" negative withdrawn; two single-RSA groups and two paused groups unchanged | $75 |
| 14 | The Counseling Group | 657-069-3617 | $592 | 2 | $296 | 68 | D | +3 | On target | Dec 14 items landed (jo ann cook, Depression RSA rewritten); 0 this week is normal here | $8 |
| 15 | Scootz | 185-574-5478 | $2,376 | 54 | $44 | 72 | C | +1 | On target | No-target setting passes gate 2; 78% lost to budget; wheelchair negatives need a yes; 6 of 7 ad groups one RSA | none confirmed |
| 16 | Affordable Critter Solutions | 227-108-4521 | $300 | 17 | $18 | 78 | C | +1 | On target | Clean; Tom added roadkill, carcass and a competitor Dec 17; $10 a day loses 33% to budget at $18 | none confirmed |
| none | Filutowski Eye Institute | 192-870-7876 | $9,499 | 100 | $95 | n/a | not REK | n/a | For the record | $411 a day allowed, 90% lost to budget on four campaigns; Branded RSA POOR; Accalia edits only | n/a |
| none | Keegan Construction | 145-989-4386 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | LSA budget set Dec 15; search not built; window closes about Dec 24. See attention item 10 | n/a |
| none | Color Masters | 426-092-9847 | $0 | 0 | n/a | n/a | pre-launch | n/a | Watch | Three paused REK campaigns, no changes in 30 days, no context | n/a |
| none | Citrus Landscape Sanford, St. Pete | 661-421-1700, 776-474-8949 | $5,120, $2,166 | 47, 17 | $109, $127 | n/a | scope | n/a | Confirm scope | Tom added assets Dec 15. See attention item 12 | n/a |
| none | Jupiter Boat Supply, Byers Fence | 216-859-2093, 870-428-8862 | $0, $1,243 | 0, 9 | n/a, $138 | n/a | paused or excluded | n/a | | Byers re-paused both campaigns Dec 21 (client login) | n/a |

Vanished since Dec 14: American Impact (974-265-3397, was paused) and American Impact Windows & Doors LSA (455-392-1895, was paused). See attention item 1.

## Week over week (Dec 14 to 20 against Dec 7 to 13, search, PMax and display only)

Context only. Nothing in the action plan comes from this table.

| Account | Spend | Clicks | CTR | CPC | Conv | CPA | Read |
|---|---|---|---|---|---|---|---|
| Patio Style | $637 to $160 (-75%) | 122 to 57 | 7.4% to 6.8% | $5.22 to $2.80 | 4 to 1 | $159 to $160 | Budgets cut to $17 a day |
| Progetto Shades | $736 to $619 (-16%) | 161 to 138 | 4.6% to 5.0% | $4.57 to $4.49 | 0 to 0 | n/a | Second week at zero; below the trend gate |
| Rover Veterinary Care | $641 to $508 (-21%) | 78 to 46 | 14.8% to 12.3% | $8.22 to $11.05 | 5 to 3 | $128 to $169 | Normal variation (gate 6) |
| Florida Sealcoating | $635 to $636 (0%) | 90 to 86 | 4.6% to 4.5% | $7.06 to $7.40 | 10 to 8 | $64 to $80 | Normal variation |
| Scootz | $469 to $525 (+12%) | 158 to 175 | 7.9% to 7.0% | $2.97 to $3.00 | 18 to 11 | $26 to $48 | Normal variation; two-week read in attention item 8 |
| The Counseling Group | $159 to $132 (-17%) | 37 to 31 | 4.2% to 5.1% | $4.30 to $4.25 | 1 to 0 | $159 to n/a | Small numbers, normal here |
| Precision GPR | $507 to $666 (+31%) | 53 to 62 | 5.9% to 5.9% | $9.57 to $10.74 | 4 to 5 | $127 to $133 | Normal variation; spend over budget pace |
| Herrell Plumbing | $786 to $1,023 (+30%) | 116 to 124 | 4.0% to 4.2% | $6.78 to $8.25 | 6 to 9 | $131 to $114 | Search 2 conversions after 0; PMax 7 |
| All Phase Pool Remodeling | $270 to $307 (+14%) | 34 to 31 | 8.8% to 4.8% | $7.93 to $9.91 | 0 to 4 | n/a to $77 | Below the trend gate (baseline under 3 a week) |
| Aqua Coat | $79 to $122 (+54%) | 14 to 18 | 2.5% to 4.4% | $5.66 to $6.79 | 3 to 0 | $26 to n/a | Normal variation (p above 0.05) |
| M&S Asphalt Paving | $262 to $250 (-5%) | 22 to 21 | 6.7% to 7.3% | $11.91 to $11.91 | 2 to 1 | $131 to $250 | Thin |
| Rover Reno PPC | $251 to $265 (+6%) | 77 to 90 | 16.1% to 17.3% | $3.26 to $2.95 | 2 to 4 | $125 to $66 | Normal variation |
| Quality Paralegal Services | $276 to $334 (+21%) | 73 to 84 | 5.3% to 5.9% | $3.77 to $3.97 | 6 to 13 | $46 to $26 | Normal variation |
| Affordable Critter Solutions | $78 to $75 (-4%) | 22 to 22 | 5.5% to 9.9% | $3.54 to $3.43 | 4 to 5 | $19 to $15 | Flat |
| REK Marketing | $203 to $103 (-49%) | 19 to 10 | 4.0% to 3.8% | $10.68 to $10.30 | 0 to 0 | n/a | Budget cut Dec 14 |
| ProShield | $0 to $627 | 0 to 28 | 3.1% | $22.38 | 0 to 2 | $313 | First week live |
| Filutowski Eye Institute | $2,246 to $2,127 (-5%) | 166 to 163 | 6.6% to 5.3% | $13.53 to $13.05 | 20 to 31 | $112 to $69 | Not REK |

Bid competition: auction insights are unavailable on this token. Rank-lost impression share over 30 days is the proxy. Highest rank loss among enabled search campaigns over $100: QPS Immigration Document Prep 71 percent, QPS main campaign 70 percent, Herrell Search 68 percent, Progetto Shades & Blinds 65 percent and Exterior & Patio 61 percent, M&S Orlando Metro 59 percent, Affordable Critter 57 percent, Progetto Motorized 55 percent, M&S Volusia 52 percent, Patio Style Outdoor Furniture 51 percent. Budget-capped (lost to budget above 50 percent): Filutowski on four campaigns (90 percent), Patio Style Outdoor Kitchens 81 percent, Scootz 78 percent, Precision GPR Branded 64 percent and Services 57 percent, ProShield Repair 59 percent, All Phase main 53 percent, Florida Sealcoating Commercial 52 percent. Largest CPC moves this week: Rover Jupiter $8.22 to $11.05, All Phase $7.93 to $9.91, Herrell $6.78 to $8.25, Patio Style $5.22 to $2.80 (grill campaigns gone).

## Changes made in the past week (Dec 14 to 21) and their impact

change_event misses Editor uploads, shared-list keywords and conversion action settings, so change_status is cited where it tells a different story. One hygiene finding first: change_status shows CAMPAIGN_BUDGET "CHANGED" rows on Dec 18, 20 and 21 and CUSTOMER_ASSET rows on Dec 16 in nearly every account, with no change_event and no change in the budget values since Dec 14 (Rover Jupiter still $30, $50, $20, $10; Precision GPR still $84 a day in total). Those are Google-side refreshes, not Editor uploads. A change_status budget row should be read as an Editor edit only when the value differs from the previous report.

| Account | When | Who | What | Impact so far |
|---|---|---|---|---|
| ProShield | Dec 14 to 21, daily | tom@rekmarketing.com | Repair campaign enabled Dec 14 08:37 UTC; about 140 campaign negatives (spring sizes and wire gauges Dec 14, DIY and how-to tokens Dec 15, competitor names Dec 16 to 19, "lining up" and "aligning" Dec 21), 7 ad group negatives, keyword pauses Dec 18 and 21; budget $49 to $98 on Dec 16 via a Google recommendation; 17 campaign assets Dec 16 | $627, 26 clicks, 2 conversions in six days. 59% lost to budget at $98 |
| Patio Style | Dec 14, Dec 21 | paidads@rekmarketing.com | Budgets: Outdoor Furniture $10 to $9 to $7, Outdoor Kitchens $10 to $9 to $7, Brand $10 to $5 to $3 | Account at $17 a day; this week $160 for 1 conversion. Opposite direction from the Dec 14 ask ($66 a day for January) |
| Patio Style | Dec 16 | paidads@rekmarketing.com | 13 campaign negatives on Outdoor Kitchens (stono, pratt guys, mouras x2, pro fit, weber x2, mont alpi x2, kitchenaid, coyote, outdoor grill kitchen ideas, rta outdoor living reviews) | Competitor and appliance-brand leaks closed; "synergy" still absent |
| Rover Veterinary Care | Dec 14 | tom@rekmarketing.com | 10 location exclusions (5 each on In-Home Pet Euthanasia and Pet Cremation Services) | Too early to read; search terms show no out-of-area queries this week |
| Aqua Coat | Dec 14 | tom@rekmarketing.com | 9 campaign negatives (fiberglass, leak, leaks, leaking, tear, tears, liner, liners, vinyl); one keyword paused; one ad group edited | Liner and leak queries gone from the term list. The six competitor names from Dec 14 were not added |
| All Phase | Dec 14 | tom@rekmarketing.com | 5 positive campaign criteria added to the main campaign (location or schedule) | Spend $270 to $307; 4 conversions |
| Florida Sealcoating | Dec 16 | tom@rekmarketing.com | Removed the campaign negative "contractors" from Commercial Services; swapped the ad group negative "asphalt paving" from broad to exact in Residential | The removed negative had been blocking six enabled keywords ("parking lot striping contractors", "asphalt repair contractors", "paving contractors in my area" and three more). Good fix |
| Scootz | Dec 17 | tom@rekmarketing.com | 6 campaign negatives on wheelchair rental queries; change_status also shows 51 ad edits the same day (Editor) | See attention item 8 |
| The Counseling Group | Dec 17 | tom@rekmarketing.com | 6 campaign negatives (jo ann cook, 5 senses, acupressure, havening, emotional freedom technique, progressive muscle relaxation); 1 ad update | Dec 14 items landed; Depression ad group no longer carries a POOR RSA |
| Affordable Critter | Dec 17 | tom@rekmarketing.com | 3 campaign negatives (roadkill, carcass, a1 home pest control) | Clean account stays clean |
| Progetto Shades | Dec 15 | tom@rekmarketing.com | 5 ad updates; change_status shows asset and ad edits Dec 16, 19, 20 and 21 with no event (Editor) | 0 conversions this week |
| REK Marketing | Dec 14 | tom@rekmarketing.com | Philadelphia budget $25 to $10; 2 ad updates | Spend $203 to $103; still 0 |
| Keegan Construction | Dec 15 | tom@rekmarketing.com | LSA budget $256.02 to $35.71 to $81.00 | $0 spent |
| Herrell Plumbing | Dec 15, 16 | tom@rekmarketing.com | 3 asset updates; change_status Dec 19 shows 61 asset and 56 ad group asset changes with no event | Nothing to measure yet |
| Citrus Sanford | Dec 15 | tom@rekmarketing.com | 12 assets (internal tool), 4 campaign assets, 4 customer assets | Out of scope, see attention item 12 |
| Byers Fence | Dec 16, 18, 21 | byersfence83@gmail.com | 5 ad group negatives, 19 campaign negatives, then both campaigns paused Dec 21 | Not REK PPC |
| Filutowski | Dec 14 | catie.daus@gmail.com (API) | 1 negative | Not REK |
| Precision GPR, M&S Asphalt, Rover Reno, Quality Paralegal | | none | No change_event since Dec 9, Dec 2, Dec 11 and none in 30 days respectively; change_status rows are assets, ads and the system budget refresh | Dec 14 lists for these four accounts have not been applied |

### Dec 14 action plan reconciliation

Landed: The Counseling Group (jo ann cook, POOR RSA rewritten); Aqua Coat (Tom's own nine negatives and a paused ad group, not the six competitor names); Scootz re-read (gate 2 passes); Florida Sealcoating "contractors" fix (not on the list, but the right call); ProShield is being worked daily (context entry still missing).

Not landed: Rover Jupiter negatives and two RSAs; Progetto (858) call action, YouTube actions, sunburst and chrisdowa, two RSAs; Patio Style directions (open since Sep 28), January budgets (moved the other way), synergy, seven RSAs; Herrell scope answer, four product negatives, six RSAs; Precision GPR call action cleanup (the gprs negative is withdrawn); M&S budgets, call categories, five negatives; Rover Reno website call action, cemetery, seven RSAs; Florida Sealcoating negatives (one withdrawn), two RSAs, two paused groups; All Phase Contact Form, four competitor names; Quality Paralegal RSAs; Keegan inherited budget and tracking; REK Marketing trigger test; target CPAs for the seven accounts Tom manages.

## Deep dive 1: Progetto Shades (416-010-8247), score 48 F, down 1

| Category | Score |
|---|---|
| Conversion Tracking | 50 |
| Wasted Spend | 35 |
| Account Structure | 70 |
| Keywords & Targeting | 30 |
| Ads & Assets | 65 |
| Bidding & Settings | 40 |

Snapshot, 30 days: six enabled search campaigns, all Maximize Clicks with CPC ceilings. $3,179, 714 clicks, 6 primary conversions at $530 (Progetto Contact offline 4, Contact 2). 90 days: $8,712, 1,930 clicks, 18 conversions, $484. Below the 30-conversion gate, so no CPA range and no bid or budget recommendation on performance grounds.

| Campaign | Budget/day | Ceiling | 30d spend | Clicks | Conv | 90d spend | 90d conv | Lost to rank |
|---|---|---|---|---|---|---|---|---|
| Shades & Blinds | $30 | $10 | $1,321 | 361 | 0 | $3,720 | 4 | 65% |
| Shutters | $30 | $12 | $875 | 144 | 2 | $2,170 | 5 | 47% |
| Motorized & Smart | $12 | $9 | $442 | 71 | 1 | $1,308 | 2 | 55% |
| Drapery & Curtains | $8 | $12 | $335 | 61 | 2 | $845 | 3 | 45% |
| Exterior & Patio | $5 | $4 | $186 | 65 | 0 | $629 | 2 | 61% |
| Brand | $5 | $2 | $19 | 12 | 1 | $41 | 2 | 19% |

### Findings

**December is $2,065 for one counted conversion (Dec 3).** Weekly counted conversions since Sep 14: 4, 3, 2, 0, 0, 2, 0, 0, 0, 2, 5, 1, 0, 0. The trend gate refuses to call it (baseline under 3 a week). At the account's 0.93 percent rate, zero on the last 299 clicks has a 6 percent probability, so this is not a verified break. It is close enough that the two website actions should be trigger-tested this week: "Progetto Contact (offline)" last recorded Dec 3, "Contact" Nov 28. Google-hosted local actions kept recording (29 directions and 52 other engagements in 90 days, all excluded), which says the ads still reach people.

**The agreed budget will be missed again.** November 135 percent. December projects to about $3,038 (117 percent) at the current $88 a day; the Dec 11 cut to $90 of budgets was not enough. Landing at $2,600 needs about $49 a day for the rest of the month. This is the contract check, so it needs no gate.

**Quality Score is unchanged.** 47 enabled keywords at QS 1 to 3 carry $2,324 of $3,179 (73 percent). "window coverings" phrase: QS 3, $668 and 184 clicks for 0 in 30 days, $1,375 and 372 clicks for 1 in 90 days; 17 of 22 enabled RSAs are AVERAGE. The desktop-versus-mobile finding from Dec 14 does not survive the 90-day retest: desktop 3 of 124 clicks against mobile 15 of 1,753 gives p = 0.11 at the three-segment alpha of 0.017, so it is withdrawn.

**Tracking unchanged from Dec 7.** "Call ((858) 338-1678)" is primary but excluded; YouTube follow-on views and channel subscriptions are primary and included on a search account; "Lead form website" is secondary.

**Negatives and ads.** "sunburst shutters for sliding glass doors" $13 and "chrisdowa curtains" $8 served again; neither token is in iLP Global Negatives or any campaign. Dedupe: how much, curtains, lace, umbrella, amazon are present. "hunter douglas" and "somfy" are enabled keywords (Designer Brands), not waste. Designer Brands and Brand still have one RSA each.

### Prepared change list (suggestions only, nothing executed)

1. Verified, today: trigger test "Contact" and "Progetto Contact (offline)" on progettoshades.com. If either fails to fire, nothing else in this list matters.
2. Confirm first (contract): cut the daily total to about $49 for Dec 22 to 31, or get the client's approval for about $3,000 in December.
3. Greenlight (verified, competitor and retail brands): phrase negatives "sunburst" and "chrisdowa" in iLP Global Negatives. No enabled keyword or converting term contains either.
4. Confirm first: set "Call ((858) 338-1678)" to included; move the two YouTube actions to secondary.
5. Greenlight: second RSA in Designer Brands and Brand; rewrite the AVERAGE RSAs toward the ad group theme.
6. Ask Tom for a target CPA. 37 zero-conversion keywords ($2,610 in 30 days) cannot be judged without one, and gate 1 needs 321 clicks each at this account's rate; "window coverings" is the only one past that count and it converted once.
7. Hold Maximize Clicks. 18 conversions in 90 days is below the gate for any automated target.

## Deep dive 2: Herrell Plumbing (113-422-7395), score 57 F, down 1

| Category | Score |
|---|---|
| Conversion Tracking | 55 |
| Wasted Spend | 60 |
| Account Structure | 60 |
| Keywords & Targeting | 50 |
| Ads & Assets | 45 |
| Bidding & Settings | 60 |

Snapshot, 30 days: $3,757, 474 clicks, 36 conversions at $104. Pay-per-lead Performance Max $2,780 for 28 (Message leads 20, Phone calls 8) at $99, $78.57 a day; Search $978 for 8 (Form lead 5, Calls from website 2, Calls from ads 1) at $122, $33 a day on Maximize Clicks with a $20 ceiling. 90 days: PMax $3,761 for 42, $90 (range $69 to $118); Search $1,529 for 9, below the gate. The two paused Smart campaigns and the paused LSA campaign still hold the account's history (96 and 198 Smart conversions, 45 LSA leads in the window).

### Findings

**The budget scope question is now the account's biggest item.** Reading one: the $1,000 covers PPC in full, and Herrell ran 295 percent in November and projects 407 percent in December. Reading two: the $1,000 is Search only, and Search is at 98 percent. The budgets page entry says "PPC only"; the Dec 14 report asked which campaigns that covers and there is no answer yet. Nothing below the budget line can be recommended until it is.

**Search converts rarely and expensively.** 8 conversions on $978 in 30 days, 9 on $1,529 in 90 days (Search CVR 2 percent against the account's 7.6 percent including PMax). 68 percent of impressions are lost to rank at $3.39 a click. Ten enabled keywords at QS 1 to 3 carry $413: "water heater replacement" QS 3 ($253, 2 conversions), "plumber near me" phrase and exact QS 1 ($65, 0), "drain cleaning" QS 3 ($47, 0), "tankless water heater installation" QS 3 ($37, 0). All six enabled ad groups still run one RSA, four of them AVERAGE.

**Cost and price queries dominate the zero-conversion terms, and the protocol says leave them.** "tankless water heater cost", "labor cost to install water heater", "how much is a new water heater", "water heater prices" and ten more add to about $100 in 30 days, but two of the four converting 90-day terms are cost queries ("average cost of a tankless water heater", "how much does a 40 gallon hot water heater cost"), and both converted again this month. The Dec 14 withdrawal stands.

**The Dec 14 product negatives were not added.** "water leak detectors" $9 and "pipeline dredge" $4 served again; "flo by moen" and "ge gas water heater" did not appear this month. Dedupe: none of the four is present; "harrell" is a broad negative in both live campaigns, yet "harrell plumbing orlando" converted once in 90 days and "harold plumbing orlando" once this month, so the misspelling negative is costing a brand lead.

**Tracking.** Four legacy Smart-campaign call actions remain primary with zero volume; "Form lead (thank-you page)" and the GA4 generate_lead import both fired 5 times in 30 days, the GA4 one secondary, so forms count once. Enhanced conversions reads OFF.

### Prepared change list

1. Confirm first (contract): answer the scope question. If PMax is inside the $1,000, the PMax budget ($78.57 a day, $2,389 a month) is the line to cut, and that is a performance call that clears the gate (42 conversions, $69 to $118).
2. Greenlight (verified, product and brand searches): phrase negatives "leak detectors", "pipeline dredge", "flo by moen", "ge gas water heater" on the Search campaign.
3. Confirm first: remove the broad negative "harrell" from both live campaigns. It blocks a misspelled brand search that converted.
4. Greenlight: second RSA in each of the six Search ad groups, Water Heaters and General Plumber first.
5. Housekeeping: set the four Smart-campaign call actions to secondary.
6. Not enough data yet: "plumber near me" QS 1 (32 of the 38 clicks gate 1 needs at 7.6 percent, plus a target CPA); "water heater installation" (50 clicks, 0 in 90 days, past the click gate but no target CPA on file); Search campaign CPA (9 of 30 conversions).

## Deep dive 3: ProShield (771-172-8482), score 57 F, first scored week, provisional

| Category | Score |
|---|---|
| Conversion Tracking | 70 |
| Wasted Spend | 45 |
| Account Structure | 75 |
| Keywords & Targeting | 55 |
| Ads & Assets | 45 |
| Bidding & Settings | 40 |

Snapshot: "Search | Repair | SD Areas" enabled Dec 14 at $49 a day, Manual CPC, five ad groups (General, Springs, Openers, Off Track & Cables, Areas), 184 enabled keywords (76 percent phrase, 24 percent exact), 779 campaign negatives, 24 ad group negatives. "Search | Brand" at $5 a day on Maximize Clicks. The LSA campaign is ENABLED and ELIGIBLE at $168 a day in the API with 15 clicks and $0 in 30 days. Six days of data: $627, 28 clicks, $22.38 a click, 2 conversions (First Time Phone Call 1, an AI-qualified call lead 1). 59 percent of impressions lost to budget before the Dec 16 increase.

### Findings

**The budget was doubled on day three.** Tom accepted a Google budget recommendation on Dec 16 that took the Repair campaign from $49 to $98 a day. With Brand, the account allows $103 a day, $3,131 a month. There is no agreed budget on the budgets page and no Known account context entry, so there is nothing to check this against. Two conversions in six days is also far too little to judge the extra $49 a day on performance grounds (gate 1 at this account's rate would need about 2,500 clicks). This is a confirm-first item: write the agreed figure down before the first invoice.

**Clicks are expensive and most of the visible spend is DIY and competitor traffic.** $353 of $374 visible search-term spend had no conversion: "garage door won t close nothing in the way" $31, "garage excessive closing force detected" $28, "chamberlain garage door not closing all the way" $28, "my garage door won t open all the way" $28, "my garage door makes a loud noise" $27, "lining up garage sensors" $23, "garage door springs 225" $23, plus competitors "all pro quality garage doors" $23 and "elite garage door service" $23. Tom has added negatives for most of these since (lining up, aligning, all pro, elite, the spring sizes); "excessive closing force", "nothing in the way" and "loud noise" are still open. "chamberlain" is an enabled keyword (opener repair), so the Chamberlain DIY query is a keyword problem, not a negative.

**Keywords and ads.** Eight keywords at QS 1 to 3; "broken garage door" phrase QS 3 spent $83 on 3 clicks. All six ad groups run one RSA (five GOOD, one EXCELLENT). The two conversion actions that count are sensible (First Time Phone Call, Website form lead GTM); website call 60s+ and phone link click are secondary. One counted conversion came from an "AI-qualified call leads" action that does not appear in the conversion_action list, so it is a Google-created action; check where it lives before it double counts a phone call.

### Prepared change list

1. Confirm first (contract): the agreed monthly budget. The account allows $3,131 a month today. Add the row to the budgets page and the Known account context entry (launch Dec 14, Tom manages, Repair at $98 a day since Dec 16).
2. Greenlight (verified, DIY by definition): phrase negatives "nothing in the way", "excessive closing force", "loud noise", "makes a noise". Dropped as present: lining up, aligning, all pro, elite, access garage, golden state, rollers, the spring size tokens.
3. Confirm first: "chamberlain garage door opener repair" is an enabled keyword that pulls DIY troubleshooting queries at $28 a click. Exact match only, or pause until the DIY negatives have a week of data.
4. Greenlight: second RSA in each of the six ad groups.
5. Housekeeping: find the "AI-qualified call leads" action and decide whether it or "First Time Phone Call" is the one that counts a call.
6. Not enough data yet: everything performance-related. Twelve zero-conversion keywords ($454) have 1 to 3 clicks each.

## Deep dive 4: M&S Asphalt Paving (827-724-4095), score 57 F, down 1

| Category | Score |
|---|---|
| Conversion Tracking | 50 |
| Wasted Spend | 65 |
| Account Structure | 65 |
| Keywords & Targeting | 60 |
| Ads & Assets | 40 |
| Bidding & Settings | 60 |

Snapshot, 30 days: three Manual CPC search campaigns. $1,066, 89 clicks at $11.98, 5 conversions at $213 (Estimate Form 3, Call (386) 2). 90 days: $2,577, 219 clicks, 18 conversions, $143, below the 30-conversion gate. No change_event since Tom's Dec 2 budget trims; change_status shows only asset, ad and system rows since.

| Campaign | Budget/day | 30d spend | Clicks | CPC | Conv | 90d conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|
| Paving - Volusia | $30 | $647 | 51 | $12.69 | 2 | 15 | 42% | 6% | 52% |
| Paving - Orlando Metro | $13 | $362 | 32 | $11.32 | 3 | 3 | 36% | 5% | 59% |
| Sealcoating & Repairs - Volusia | $6 | $57 | 6 | $9.49 | 0 | 0 | 36% | 8% | 55% |

### Findings

**Nothing on the Dec 14 list has moved.** The daily budgets still sum to $49 ($1,490 a month, 124 percent of the agreed $1,200) even though spend is inside the budget (November 91 percent, December projecting 89 percent). "Call ((386) 215-7466)" and "Calls from ads" are still categorized SUBMIT_LEAD_FORM, and two "Calls from ads" actions are primary (one has never fired). Seven of eight ad groups still run one RSA. The five competitor and material negatives were not added: "masci asphalt" $13, "cobblestone driveway" $13, "hexpave driveway" $13 served again this month. "manchester sealcoating" $11 and "resin bound driveway cost" $12 served even though "manchester" and "resin bound" are phrase negatives on all three campaigns; those clicks predate the negatives or matched before they applied, so no new action there.

**Orlando Metro is thin.** 3 conversions on $549 in 90 days against Volusia's 15 on $1,936. "driveway paving companies" phrase has 6.5 conversions on $946 in Volusia and 0 on 12 clicks in Orlando Metro; 12 clicks is a third of the 35 gate 1 needs at the account's 8.2 percent rate. Watch list, not a pause.

**Volusia is flagged BUDGET_CONSTRAINED at $30 a day but loses only 6 percent to budget**; the constraint is Google's label, not a pacing problem. Rank loss of 52 to 59 percent at $12 a click on Manual CPC is the real limit on volume.

### Prepared change list

1. Confirm first (contract): trim the daily budgets to about $39 so they allow 100 percent of $1,200 (Volusia $26, Orlando Metro $10, Sealcoating $3), or leave them and record that the client accepts 124 percent of headroom.
2. Verified break: recategorize "Call ((386) 215-7466)" and "Calls from ads" as PHONE_CALL_LEAD; set the "Calls from ads" action that has never fired to secondary so one call cannot count twice.
3. Greenlight (verified, competitor and material names): phrase negatives masci, cobblestone, hexpave, pervious, james asphalt, allison asphalt, whitehurst on Master Negatives (which is attached to all three live campaigns). Dropped as present: manchester, resin bound, the cost variants. No enabled keyword or converting term contains these tokens.
4. Greenlight: second RSA in the seven single-RSA ad groups, Volusia Asphalt Paving and Orlando Metro Driveway Paving first.
5. Not enough data yet: "driveway paving companies" in Orlando Metro (12 of 35 clicks); any CPA, bid or budget call on performance (18 of 30 conversions).

## Deep dive 5: Rover Reno PPC (961-477-3743), score 60 D, unchanged

| Category | Score |
|---|---|
| Conversion Tracking | 60 |
| Wasted Spend | 65 |
| Account Structure | 65 |
| Keywords & Targeting | 60 |
| Ads & Assets | 40 |
| Bidding & Settings | 65 |

Snapshot, 30 days: four enabled search campaigns on Maximize Conversions, $35 a day in total. $1,049, 364 clicks at $2.88, 14 conversions at $75 (Book appointment 11, Calls from ads 2, plus 1 website call on the secondary action). 90 days: $2,211 for 39 at $57 (range $43 to $75), but 20 of those came from Leads-Search-1, paused; the live campaigns have 19 in 90 days and sit below the gate.

| Campaign | Budget/day | 30d spend | Clicks | Conv | 90d spend | 90d conv | Search IS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|---|
| Reno In-Home Euthanasia | $19 | $587 | 195 | 9 | $732 | 13 | 62% | 22% | 16% |
| Reno Pet Cremation | $9 | $277 | 115 | 2 | $355 | 2.7 | 45% | 26% | 28% |
| Reno Competitor Conquest | $5 | $162 | 47 | 3 | $203 | 3.3 | 32% | 23% | 45% |
| Reno Brand | $2 | $23 | 7 | 0 | $40 | 0 | 31% | 26% | 43% |

### Findings

**Steady and cheap, with the same three structural gaps as Dec 14.** All seven enabled ad groups run one RSA and the Competitors RSA is POOR (the other six are GOOD or EXCELLENT). "Call ((775) 800-6463)" is still secondary and recorded one website call this month that did not count. The Reno Master Negatives list (97) is on all four live campaigns.

**Competitor conquest works here too.** "forever companion reno" converted twice on $31 this month and "hearts companion" once on $14; "banfield reno" and "humane society clinic" converted once each in 90 days. The Dec 14 confirm-first item to add "humane society" as a negative is withdrawn: the keyword "humane society reno" (QS 3, $30, 5 clicks, 0) is a conquest term the client chose, and the query family converts. Note the cross-campaign conflicts are already in place (forever companion, hearts companion, lap of love and codapet are negatives on the non-conquest campaigns), which is correct.

**Leaks are small.** "animal cemetery" $13 (the Dec 14 "cemetery" negative was not added), "hamster cremation near me" $6, "my dog just passed away" and "what do i do" $12 together (grief research), "peaceful crossings in home pet euthanasia" $7 (a competitor, absent from every list). About $38 in 30 days.

**Watch list.** 17 zero-conversion keywords over $10 carry $408 in 30 days; the largest, "in home euthanasia" phrase, has 26 clicks in 90 days against the 59 gate 1 needs at the account's 5 percent rate. "lap of love" exact (QS 3, 23 clicks, 0 in 90 days) is the next; both are watch list items.

### Prepared change list

1. Confirm first: set "Call ((775) 800-6463)" to primary and included, so website calls count alongside bookings.
2. Greenlight (verified): phrase negatives "cemetery", "hamster", "passed away", "peaceful crossings" on Reno Master Negatives. No enabled keyword or converting term contains them.
3. Greenlight: rewrite the POOR Competitors RSA; second RSA in all seven ad groups, In-Home Euthanasia groups first.
4. Withdrawn: the "humane society" negative.
5. Not enough data yet: "in home euthanasia" (26 of 59 clicks), "lap of love" exact (23 of 59), "same day at home euthanasia" (20 of 59); any CPA call on the live campaigns (19 of 30 conversions).

## Deep dive 6: Quality Paralegal Services (447-153-2607), score 65 D, up 1

Short dive, healthy account. Two Maximize Conversions campaigns (the main one carries a $27 target CPA) and a $5 a day Immigration Document Prep campaign on Maximize Clicks. 30 days $1,310, 366 clicks, 44 conversions at $30 (Calls from ads 26, Contact form 12, Calls from website 6); 90 days $4,220 for 149 at $28, range $25 to $33. This week 13 conversions on $334, normal variation. November 91 percent of the agreed $1,520, December projecting 95 percent, budgets exactly 100 percent. All lead actions data-driven. No change_event in 30 days; change_status shows ad and criterion edits Dec 16 to 21 with no event (Editor).

Still open from Dec 14: 5 of 5 ad groups run one RSA, four AVERAGE and the Spanish "Ad group 1" POOR; the paused "Affordable and experienced Paralegal" ad group still makes the main campaign report HAS_ADS_DISAPPROVED (no serving ad is disapproved). Immigration Document Prep: $141 for 1 conversion in 30 days, $324 for 2 in 90 days, 71 percent lost to rank at a $3 ceiling; too thin to judge. Terms: "como retirar los cargos de una denuncia" $10 (criminal query, confirm-first as before), "abogados de divorcio en kissimmee fl" $29 (on topic), "legal" $21 and "law" $3 single-word queries from the broad "family law attorney near me" (QS 1, but 30 conversions on $973 in 90 days, so not a waste signal).

Change list: 1. Greenlight: rewrite the POOR Spanish RSA; second RSA in all five ad groups. 2. Confirm first: "denuncia" and "cargos" as phrase negatives on the Spanish campaign ($10 in 30 days, criminal intent). 3. Housekeeping: remove or re-enable the two paused ad groups inside the main campaign. 4. Not enough data yet: Immigration Document Prep (2 conversions in 90 days); "paralegal services near me" exact QS 3 (11 of the 27 clicks gate 1 needs).

## Deep dive 7: Aqua Coat Pool Plastering (285-714-0527), score 67 D, up 2

Short dive. One Maximize Conversions campaign at $15 a day. 30 days $444, 75 clicks, 7 conversions at $63 (Call (813) 3.5, Free Estimate 1.5, Contact Form 1, Phone Calls 60s+ 1); 90 days $1,363 for 36 at $38, range $29 to $51. This week 0 on 18 clicks; the trend gate reads it as normal variation. November 91 percent of the agreed $500, December projecting 94 percent.

Tom's Dec 14 work: nine campaign negatives (fiberglass, leak, leaks, leaking, tear, tears, liner, liners, vinyl), one keyword paused, Pool Equipment ad group now paused alongside Decks. Liner and leak queries are gone from the term list. The six competitor names from the Dec 14 list were not added and served again: "fresh finish pools" $15, "gulfstream pools" $14, "aquacal" and "aqua cal heat pumps" $11, "next level pools" $6, "gilleys custom pools" $5, "mr pool" $5 (mr pool is an exact ad group negative in the now-paused Pool Equipment group only). "pinch a penny" variants $34 served even though "pinch a penny" is a phrase entry in the Master Negative Lisst, because that list is only on the paused campaign; the live campaign has the two exact ad-group entries. "epoxy paint for pools" $18 is the same story ("epoxy" broad on the master list only). The Dec 14 finding stands: the master list must not be attached as is (it would block three converting terms and 26 enabled keywords), so the fix is to copy the handful of entries that matter to the live campaign.

All four enabled ad groups have two or more RSAs. 95 percent of spend is broad match, and the watch list's four keywords all converted over 90 days. Enhanced conversions reads ON (not healthcare).

Change list: 1. Greenlight (verified, competitor and brand names): campaign phrase negatives fresh finish, gulfstream, aquacal, aqua cal, next level pools, gilleys, mr pool, holloway, luv tile, aquabella, pinch a penny, epoxy on "Aqua Coat Pool Plastering - M". None blocks an enabled keyword or a converting 90-day term. 2. Housekeeping: Decks and Pool Equipment paused inside the live campaign; remove or re-enable. 3. Not enough data yet: nothing; the account's zero-conversion list is empty over 90 days.

## Deep dive 8: Affordable Critter Solutions (227-108-4521), score 78 C, up 1

Short dive. One Maximize Conversions campaign at $10 a day. 30 days $300, 84 clicks, 17 conversions at $18 (Website calls 7, Calls From Ads 6, web form 4); 90 days $891 for 48 at $19, range $15 to $24. 33 percent of impressions lost to budget and 57 percent to rank. Tom added roadkill, carcass and "a1 home pest control" as campaign negatives on Dec 17, which closes the only three off-topic queries of the month. Both enabled ad groups carry two or more RSAs. One keyword on the watch list ("animal removal company", 12 clicks of the 18 gate 1 needs). Eleven paused campaigns and three paused ad groups inside the live campaign are housekeeping only. Eleven legacy conversion actions are primary with zero volume, harmless. No agreed budget on file. No action needed. The $10 a day is the constraint and $15 remains a fair client ask, which is a client decision.

## One-liners for the rest

- **REK Marketing (390-315-5264), 44 F, unchanged, internal.** Tom cut Philadelphia from $25 to $10 a day on Dec 14. $823 in 30 days, $1,179 and 107 clicks for 0 conversions in 90 days on that campaign; the whole account has one conversion in 90 days (GBP Verification, paused). Gate 1 would need 730 clicks at the account's 0.4 percent rate, so no keyword can be judged; the Dec 7 trigger test on the Philadelphia form and call actions is still the first step. "custom website design" phrase alone is $379 for 0 in 30 days. Vertical and builder terms keep serving ("websites for photographers", "websites for realtors", "best website for bands", "salon websites", $40); "adobe", "carrd" and "american eagle" are already in the Campaign Negatives list, so those clicks predate the entries. Greenlight (verified): phrase negatives photographer, photographers, realtor, realtors, bands, salon, onassis on Campaign Negatives; "hvac" stays, it is an enabled keyword. Tom's call on the campaign itself.
- **Patio Style (596-555-8707), 48 F, up 1.** The grill campaigns are gone and the account is down to $17 a day after Navdeep's cuts on Dec 14 and Dec 21 (Outdoor Furniture $7, Outdoor Kitchens $7, Brand $3). This week $160 for 1 conversion; December lands at about $2,186 (109 percent) because of spend before Dec 9, and January at $17 a day would be about $517, 26 percent of the agreed $2,000. The Dec 14 suggestion ($66 a day: Outdoor Furniture $40, Outdoor Kitchens $16, Brand $10) stands and needs the client's answer. Outdoor Furniture is the campaign with readable numbers: 90 days $2,518 for 31 conversions, $81 (range $60 to $112), and it now has $7 a day. Directions are still not counted, the twelfth week: GTM 32, GA4 import 30, Local actions 50 and Store visits 22 in 30 days, all excluded; counted 12. Outdoor Kitchens loses 81 percent of impressions to budget at $7 a day and $13.54 a click. Navdeep's 13 negatives on Dec 16 closed the appliance-brand and competitor leaks; "synergy outdoor kitchens & more" ($30) is still absent (greenlight, verified). Six of seven ad groups one RSA; three ad groups paused inside enabled campaigns. Two people are still editing budgets in this account in different directions.
- **Precision GPR (554-113-4760), 57 F, up 1.** See attention items 4 and 7. 30 days $2,432 for 15 at $162; 90 days $8,083 for 57 at $142 (range $114 to $179); weekly conversions 2, 2, 4, 4, 5, recovering. No login has changed anything since Manoj's Dec 9 edits; change_status shows six campaign touches on Dec 10 (Editor) and the system budget refresh. Still open from Dec 14: four call actions primary (Calls from ads MANY_PER_CLICK, Calls from Smart Campaign Ads, LP - Call, Phone Call), three website call actions secondary and silent; seven ad groups paused inside enabled campaigns; nine keywords at QS 1 to 3 carry $380. Withdrawn: the gprs negatives (five converting terms). New leaks, all absent from LP NKWs: "sunshine dig" $17, "subsite locator" $17, "diggers hotline website" $11, "ontario dig authority phone number" $10, "ultrasonic tomography" $16, "topographic survey" $15, "intertek tampa" $8, "level engineering and inspection" $10; the Branded campaign's broad "precision gpr" keyword is what matches the engineering-firm queries. Greenlight (verified): phrase negatives sunshine dig, subsite, diggers hotline, ontario, ultrasonic, topographic, intertek on LP NKWs; "compaction" stays ("compaction test company" converted); "survey" stays (six enabled keywords). Confirm first: the call action cleanup and the Branded broad keyword to phrase. Not enough data yet: "Ground Penetrating Radar" exact QS 3 (26 of 31 clicks), "ground penetrating radar surveys" (15 of 31), "concrete x ray" phrase (6 of 31), all also need a target CPA.
- **Rover Veterinary Care (750-667-5721), 60 D, up 3.** See attention item 9. 30 days $1,549 for 12 at $129 (Click to call on website 8, Book appointment 4); 90 days $5,495 for 47 at $117 (range $92 to $151), inside the Sep 7 to Nov 29 baseline ($121, $93 to $159). Enhanced conversions reads OFF. Dec 14 negatives not landed: "bridges in home pet euthanasia" $42 again, "lots of love dog euthanasia" $22, "hemangiosarcoma in dogs when to euthanize" $20, "pet sematary near me" $14, "dog cemetery" $11, "monarch pet cremation" $8, "faithful companion" $6, "dog with slipped disc put to sleep" $48. Dedupe: pet angel and naples are present on all three service campaigns; "pet cemetery" is a broad entry on Account Negatives - Master (which is on all four live campaigns) and does not cover "dog cemetery" or "sematary"; "monarch pet memorial services" exists only as exact. Greenlight (verified) stands: bridges, lots of love, hemangiosarcoma, sematary, dog cemetery, monarch pet, faithful companion, twin oaks, petsmart, slipped disc, phrase, on the master list; none blocks an enabled keyword or a converting term. "safe passages pet cremation" ($10) is an enabled keyword, not waste. Competitors RSA still POOR (six POOR RSAs are enabled across the account, the others paired with better ads); Cat Euthanasia and In-Home Pet Euthanasia still one RSA each. Confirm first: bring the four budgets to about $82 a day so they allow 100 percent of $2,500 (In-Home $35, Pet Cremation $25, Competitors $15, Brand $7), or record that the client accepts $110.
- **All Phase Pool Remodeling (103-111-7688), 62 D, down 2.** See attention item 5. 30 days $955 for 8 at $119 (Calls From Ads 5, Request quote 2, Call (888) 1); 90 days $2,757 for 39 at $71 (range $54 to $94). This week 4 on $307 after 0; below the trend gate. "Contact Form" is still primary but excluded (1 this month not counted). Brand is on Maximize Clicks and flagged BIDDING_STRATEGY_LIMITED; "Phone Calls 60s+" has never fired. Competitor names from Dec 14 not landed and served again: "stone mart orlando" $41, "oxygen pools deland fl" $11, "paradise pools" $7; plus new "love tile" $23, "pool solutions ormond beach" $20, "fibertech pool resurfacing" $14, "all season pools" $4, "pool perfection llc" $4, "florida stucco" $4, and "pebbletec" $42 (the master list has six "pebble tec" phrase entries that do not match the one-word spelling). "pinch a penny" is a phrase negative on the campaign and the four pinch a penny queries ($34) predate it. Greenlight (verified): phrase negatives stone mart, oxygen pools, paradise pools, love tile, pool solutions, fibertech, all season pools, pool perfection, florida stucco, pebbletec on All Phase Master Negatives. Confirm first: include "Contact Form" or merge it with Request quote; trim the budgets to about $33 a day ($1,000) or record the client's OK for $40. Not enough data yet: "pool remodeling services" broad ($122, 6 of 28 clicks), "pool tile replacement" (12 of 28).
- **Florida Sealcoating (168-852-7101), 67 D, up 1.** 30 days $2,695 for 28 at $96 (Calls from ads 17, Free Estimate Form 6, Call (407) 5); 90 days $9,091 for 81 at $112 (range $93 to $136); this week 8 on $636, normal variation. November 89 percent, December projecting 95 percent, budgets $88 a day. Tom's Dec 16 fix freed six "contractors" keywords and tightened an ad group negative. Dec 14 negatives: "lewis property services" $17 served again (absent); "all asphalt" withdrawn (converting); "dmi" is present on Branded only, "garcia civil contractors" exact in one ad group. "asphalt plants" $59 and "gem seal orlando" $28 served although "plants" and "gem seal" are phrase negatives on all three campaigns; those clicks predate the entries. New: "streamline paving" $10, "parking lot pros" $8, "superior roadway services" $7, "asphalt team" $16 (competitors, absent). Greenlight (verified): phrase negatives lewis property, streamline paving, parking lot pros, superior roadway, asphalt team, james asphalt on the master list, and "dmi" on Commercial and Residential. One RSA in Residential Driveway Paving & Repair is still pending review (approval UNKNOWN). Two Pothole Repair ad groups one RSA each; Driveway Sealing and Crack Sealing paused inside Residential. "Call (1-8-333-PAVEIT)" has never fired in 90 days; creation date unknown, manual test rather than a finding. Not enough data yet: 11 zero-conversion keywords (largest "parking lot striping near me" 24 of 44 clicks, and it converted twice in 90 days).
- **Scootz (185-574-5478), 72 C, up 1.** See attention item 8. 30 days $2,376 for 54 at $44 (Booqable Purchases 34, Calls from ads 20); 90 days $5,632 for 127 at $44 (range $38 to $52). November 99 percent, December projecting 102 percent of $2,280. 78 percent of impressions lost to budget. 28 enabled keywords, none below QS 5. Six of seven ad groups one RSA (all EXCELLENT). Confirm first: the six wheelchair negatives against the ECV and Wheelchair ad group. Withdrawn: competitor-name negatives (they convert). Not enough data yet: "disney scooter rental" (76 of 93 clicks, 1 conversion in 90 days), "foldable scooter rental orlando" (55 of 93, 1 conversion), "disney world electric scooter rental" (43 of 93).
- **The Counseling Group (657-069-3617), 68 D, up 3.** $592 for 2 at $296; 90 days $1,856 for 6, below every gate; small numbers are normal here. Budget $26.50 a day on the Mon to Fri schedule, $611 in November, on the $650 plan. Enhanced conversions reads OFF, correct for a mental-health client. Tom's Dec 17 negatives landed (jo ann cook plus five alternative-therapy tokens) and the Depression ad group no longer has a POOR RSA; every ad group has two or more RSAs. Tel-tap action still secondary (7 in 90 days, last Nov 19, 0 since). Terms this week are research and name searches under $8 each; "escitaloprám", "ect", "medication" and "renovacion conyugal" are already negatives. Confirm first (unchanged): whether faith-specific couples queries ("premarital islamic counselling", "catholic marriage therapist") are wanted. Not enough data yet: 9 zero-conversion keywords (largest 42 of 216 clicks).
- **Filutowski Eye Institute (192-870-7876), not scored, not REK.** $9,499 for 100 conversions at $95 in 30 days; 90 days $42,101 for 498 at $85 (range $79 to $91). Four of five campaigns lose 90 percent of impressions to budget at $411 a day in total. Five of five ad groups one RSA, the Branded RSA POOR. Only catie.daus@gmail.com edits (one negative Dec 14). For the record.
- **Keegan Construction (145-989-4386), pre-launch.** See attention item 10. Unchanged tracking: "Submit lead form (3)" primary but excluded, two "Calls from ads" actions both primary (one ONE_PER_CLICK, one MANY_PER_CLICK). Inherited campaign paused at $130 a day with the 360-member list attached only to it. Tom is a Standard user; keeganconstruction1@gmail.com is the admin.
- **Color Masters (426-092-9847), pre-launch.** Three paused REK campaigns ($45, $25, $8), no change_event in 30 days. No context, no agreed budget.
- **Citrus Landscape Sanford and St. Pete.** See attention item 12. Sanford: $5,120 for 47 at $109 in 30 days, this week $942 for 7 after $1,793 for 16. St. Pete: $2,166 for 17 at $127. Enhanced conversions reads OFF on both. Sarasota is paused.
- **All Phase Pool Remodeling - Jacksonville (918-824-8896).** Search and LSA paused, nothing leaking; "Submit lead form" still last click and moves on Dec 24.
- **Jupiter Boat Supply (216-859-2093).** Paused, no changes. "Purchase (1)" still last click.
- **Byers Fence (870-428-8862).** The client enabled both campaigns Dec 8 and paused them again Dec 21 after $1,243 for 9 conversions. Not REK PPC.
- **LSA-only accounts (out of scope):** Straightline Fence ($2,133, 18 leads), Byers Fence LSA ($1,848, 12), Roeling Green Lawns ($281, 7), All Phase Orlando LSA ($272, 7; Tom removed one criterion Dec 14), Color Masters LSA ($36, 1), ABC Pressure Wash, Statewide Home Remodeling, Spectrum Electric and Citrus Sarasota ($0).

## Optimization opportunities (fleet)

New negatives, deduped against live lists, enabled keywords and converting 90-day terms, by account: Rover Jupiter (bridges, lots of love, hemangiosarcoma, sematary, dog cemetery, monarch pet, faithful companion, twin oaks, petsmart, slipped disc), Aqua Coat (fresh finish, gulfstream, aquacal, aqua cal, next level pools, gilleys, mr pool, holloway, luv tile, aquabella, pinch a penny, epoxy on the live campaign), M&S (masci, cobblestone, hexpave, pervious, james asphalt, allison asphalt, whitehurst), Rover Reno (cemetery, hamster, passed away, peaceful crossings), Herrell (leak detectors, pipeline dredge, flo by moen, ge gas water heater), Precision GPR (sunshine dig, subsite, diggers hotline, ontario, ultrasonic, topographic, intertek), All Phase (stone mart, oxygen pools, paradise pools, love tile, pool solutions, fibertech, all season pools, pool perfection, florida stucco, pebbletec), Florida Sealcoating (lewis property, streamline paving, parking lot pros, superior roadway, asphalt team, james asphalt; dmi on the two service campaigns), Progetto (sunburst, chrisdowa), Patio Style (synergy), ProShield (nothing in the way, excessive closing force, loud noise, makes a noise), REK Marketing (photographer, photographers, realtor, realtors, bands, salon, onassis). Withdrawn this week: Precision GPR gprs, Florida Sealcoating all asphalt, Scootz competitor names, Rover Reno humane society.

Negatives to remove: Herrell "harrell" broad (blocks a converting brand misspelling). Confirm with Tom: Scootz wheelchair set.

New keywords to add: none recommended this week. The converting terms that are not yet keywords are brand misspellings (Herrell) or conquest terms that already match through phrase keywords (Rover Reno, Scootz).

Bid and budget adjustments, all contract items or confirm-first: Progetto to about $49 a day for the rest of December; Rover Jupiter budgets to about $82 a day (100 percent of $2,500) or a recorded OK for $110; All Phase to about $33 a day or a recorded OK for $40; M&S to about $39 a day or a recorded OK for $49; Patio Style January budgets ($66 a day suggested Dec 14); Herrell PMax once the scope is answered; ProShield agreed figure for the $103 a day now in force. Nothing on performance grounds clears a gate this week except Scootz, where the recommendation is to change nothing.

Competitive read (rank-lost share as the proxy): Quality Paralegal loses 70 percent to rank on both main campaigns at a $27 target and still converts at $28, so the target is doing its job; Herrell Search loses 68 percent at a $20 ceiling and converts at $122 to $170, which is a landing page and QS story (eight QS 3 keywords, two QS 1) before it is a bid story; Progetto loses 45 to 65 percent on every campaign with 73 percent of spend on QS 1 to 3 keywords, same story; M&S loses 52 to 59 percent on Manual CPC at $12 a click. Budget-capped accounts that convert well: Scootz (78 percent lost to budget at $44), Affordable Critter (33 percent at $18), Patio Style Outdoor Kitchens (81 percent at $7 a day).

## Prioritized weekly action plan

Nothing below was executed. Greenlight items are inside the standing scope of negatives and ad coverage and passed the verified-break test or the dedupe; confirm-first items touch budgets, bidding, conversion settings or client intent. All change lists are addressed to Tom.

1. **American Impact, today.** Confirm whether the two unlinked accounts are still REK clients. If yes, request new manager links; if no, remove them from the protocol and the budgets page.
2. **Progetto Shades, today.** Trigger test "Contact" and "Progetto Contact (offline)". Cut to about $49 a day for the rest of December or get the client's OK for about $3,000. Then sunburst and chrisdowa, the (858) and YouTube actions, two RSAs.
3. **Herrell Plumbing, today (contract).** Say whether the $1,000 covers the pay-per-lead PMax campaign. Then the four product negatives, remove "harrell", six RSAs.
4. **Precision GPR, today (contract).** Spend is running $95 a day against $84 of budgets and the month projects past the $2,500 hard max with CPA up. Decide whether to hold the budgets or let December run. Do not add the gprs negatives. Then the seven engineering and dig-line negatives and the call action cleanup.
5. **All Phase, today (contract).** December projects to 113 percent and the budgets allow 122 percent. Trim to about $33 a day or record the client's OK. Then "Contact Form" and the ten competitor negatives.
6. **ProShield, this week.** Write the Known account context entry and the budgets-page row for the $103 a day now in force. Confirm the Dec 16 doubling was intended. Four DIY negatives, six RSAs, the "AI-qualified call leads" action.
7. **Rover Veterinary Care, this week.** Budgets to about $82 a day or a recorded OK for $110. The ten negatives, the POOR Competitors RSA, two second RSAs.
8. **Scootz, this week.** Keep the no-target setting. Confirm the wheelchair negatives are intended. Six RSAs.
9. **Patio Style, this week.** Directions action to primary (open since Sep 28). January budgets: the client needs to choose between $17 a day (26 percent) and $66 a day (100 percent). "synergy" negative, six RSAs, three paused ad groups. Tom and Navdeep should agree who sets budgets here.
10. **M&S Asphalt, this week.** Budgets to about $39 or a recorded OK. Fix the two call action categories and the duplicate "Calls from ads". Seven negatives, seven RSAs.
11. **Rover Reno, this week.** Website call action to primary. Four negatives, the POOR Competitors RSA, seven RSAs. Humane society negative withdrawn.
12. **Aqua Coat, this week.** Twelve competitor and brand negatives on the live campaign (not the master list). Two paused ad groups.
13. **Florida Sealcoating, this week.** Six competitor negatives plus "dmi" on the service campaigns; two RSAs; two paused ad groups; the pending RSA review; test the 1-8-333-PAVEIT action.
14. **Quality Paralegal, this week.** POOR Spanish RSA, five second RSAs. Confirm-first on denuncia and cargos.
15. **Keegan Construction, before Dec 24.** Confirm the LSA weekly budget against the $1,500 combined plan ($81 a day in the API). The bathroom and kitchen search campaigns are due this week per the agreement and are not built. Before any search campaign is enabled: cut or rebuild the inherited $130 a day campaign, include "Submit lead form (3)", demote one of the two "Calls from ads" actions.
16. **REK Marketing, Tom's call.** Trigger test the Philadelphia form and call actions. Seven vertical negatives.
17. **The Counseling Group and Affordable Critter.** No action needed beyond the standing confirm-first on faith-specific queries (Counseling) and the $15 a day client ask (Critter).
18. **Scope and housekeeping for Tom:** Citrus Sanford (two REK logins now edit it); target CPAs for the seven accounts Tom manages so gate 1 can run; remove the Manoj Standard-access note from the protocol; note the change_status budget-row caveat in the protocol.

Fleet-level: ten of the sixteen scored accounts still have at least one enabled ad group with a single RSA (Dec 14: nine of fifteen, ProShield added one). All ad groups are single-RSA in Herrell, Rover Reno, Quality Paralegal, REK Marketing and ProShield. All Phase, Aqua Coat, The Counseling Group, Precision GPR and Affordable Critter are fully covered.

## Not enough data yet (fleet)

Every item here failed a gate this run. Gate 1 (zero conversions) could not run anywhere because no account has a target CPA on file; the click counts are against the gate's click threshold at each account's own 90-day rate.

| Account | Item | Status | Needed |
|---|---|---|---|
| Progetto Shades | two weeks at zero conversions | 0 on 299 clicks, p = 0.06 at the account rate | below 0.05; trigger test instead |
| Progetto Shades | desktop versus mobile | 3 of 124 against 15 of 1,753, p = 0.11 at alpha 0.017 | gate 2; withdrawn |
| Progetto Shades | 37 zero-conversion keywords, any bid or budget change | largest 184 clicks; 18 conv in 90 days | 321 clicks each plus a target CPA; 30 conv |
| Herrell Plumbing | "plumber near me" QS 1; "water heater installation"; Search CPA | 32 clicks; 50 clicks; 9 conv | 38 clicks plus a target CPA; a target CPA; 30 conv |
| ProShield | everything performance-related | 28 clicks, 2 conv | 2,495 clicks at the account rate; weeks of data |
| M&S Asphalt | "driveway paving companies" in Orlando Metro; any CPA call | 12 clicks; 18 conv | 35 clicks; 30 conv |
| Rover Reno | "in home euthanasia", "lap of love" exact, "same day at home euthanasia"; live-campaign CPA | 26, 23, 20 clicks; 19 conv | 59 clicks; 30 conv |
| Rover Veterinary Care | "dog euthanasia" phrase, "pet cremation near me", "pet crematorium" | 10, 21, 11 clicks | 39 clicks plus a target CPA |
| Precision GPR | "Ground Penetrating Radar" exact, "gpr surveys", "concrete x ray" | 26, 15, 6 clicks | 31 clicks plus a target CPA |
| Patio Style | "outdoor kitchen design" exact, "outdoor fire pit" | 6 clicks (paused group) | 135 clicks plus a target CPA |
| Scootz | "disney scooter rental", "foldable scooter rental orlando", "disney world electric scooter rental" | 76, 55, 43 clicks (two converted once) | 93 clicks plus a target CPA |
| Florida Sealcoating | 11 zero-conversion keywords | 24 clicks at most | 44 clicks plus a target CPA |
| All Phase | "pool remodeling services", "pool tile replacement"; this week's 4 after 0 | 6 and 12 clicks; below the trend gate | 28 clicks; nothing, do not act |
| Quality Paralegal | Immigration Document Prep; "paralegal services near me" exact | 2 conv in 90 days; 11 clicks | 30 conv; 27 clicks |
| The Counseling Group | 9 zero-conversion keywords; any CPA call | 42 clicks at most; 6 conv | 216 clicks; 30 conv |
| Aqua Coat | this week's zero | 0 on 18 clicks, normal variation | nothing; do not act |
| REK Marketing | any keyword judgement | 107 clicks on Philadelphia in 90 days | 730 clicks; tag test first |

## Rotation

Deep-dived this run: Progetto Shades, Herrell Plumbing, ProShield, M&S Asphalt, Rover Reno, Quality Paralegal, Aqua Coat, Affordable Critter. Due next week (Dec 28): Rover Veterinary Care, Patio Style, Precision GPR, All Phase, REK Marketing. The week after: Florida Sealcoating, Scootz, The Counseling Group.

## Housekeeping for the protocol

- American Impact (974-265-3397) and its LSA account are no longer under the MCC. Once Tom confirms the status, remove the Known account context lines, the budgets-table row and the attribution-switch mention.
- ProShield needs a Known account context entry (REK launch Dec 14, Tom manages, Repair campaign $98 a day since Dec 16 via a Google recommendation, Brand $5, LSA live) and a budgets-page row.
- Keegan: record the LSA weekly budget Tom intends; the API shows $81 a day since Dec 15.
- The Manoj Standard-access note on Precision GPR can be removed; his login is off the account and off the MCC, and no change of his appears after Dec 10.
- Audit hygiene: change_status CAMPAIGN_BUDGET and CUSTOMER_ASSET "CHANGED" rows without a change_event appeared fleet-wide on Dec 16, 18, 20 and 21 with no value changes. Read a change_status budget row as an Editor edit only when the value differs from the previous report.
- API v26 no longer carries customer.conversion_tracking_setting.enhanced_conversions_for_leads_enabled. The new effective_enablement_setting field reads OFF for Rover Jupiter, Herrell, The Counseling Group, both Citrus accounts, Jupiter Boat Supply, All Phase Jacksonville and Byers Fence, and ON everywhere else. It is most likely the enhanced conversions switch; confirm in the UI for The Counseling Group (must stay OFF) before relying on it.
- Target CPAs: still none on file for any account. Gate 1 cannot run without one.
- Dedupe rule reminder: three Dec 14 negatives failed the converting-terms test this week (Precision GPR gprs, Florida Sealcoating all asphalt, Scootz competitor names). Run the 90-day converting-terms check on every proposed negative before it reaches a change list, including the ones carried from a previous report.

## Data notes

- Account discovery returned 33 client accounts; the Dec 14 list had 35. The two missing accounts are both American Impact and both links are INACTIVE in customer_client_link.
- Search-term tables use Google's visible terms only. Confirmed waste is a floor.
- Quality Score is reported only for keywords with enough recent impressions; "n/a" was treated as unknown.
- Change history was pulled from Nov 22 (the API allows 30 days). Conversion action edits and shared-list keyword edits are not included.
- Enhanced conversions: see housekeeping. The old field is gone from API v26; the figures above come from the replacement field and are labelled "reads".
- The BigQuery budgets table was unreachable from this session; the agreed figures are the protocol's Dec 14 copy.
- The credential file was written with mode 600, read only by the google-ads client, and deleted before this report was committed. No value from it appears anywhere in the session output.
