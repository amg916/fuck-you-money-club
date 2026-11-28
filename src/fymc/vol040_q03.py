from __future__ import annotations

CHAPTER_3 = {'id': 'Q3',
 'chapter_id': 'Q3',
 'chapter_number': 3,
 'question_number': 3,
 'slug': 'stop-loss-specific-aggregate-contract-traps',
 'question_prompt': 'How does stop-loss insurance protect a self-funded plan, and what contract terms '
                    'decide whether a catastrophic claim actually gets reimbursed?',
 'kicker': 'Q3 / THE BIG MONEY PLAYBOOKS',
 'title': 'Stop-Loss Insurance: Specific, Aggregate, and the Contract Traps',
 'subtitle': 'Specific vs. aggregate coverage, aggregate corridors, aggregating specific deductibles, '
             'lasers, MGUs, reimbursement mechanics, filing stop-loss claims, and who pays the '
             'million-dollar claim',
 'layout_template': 'financial_analysis',
 'reading_time_minutes': 15,
 'executive_summary': 'Stop-loss practitioners agree on the foundation: it is a reimbursement contract '
                      'owned by the self-funded employer, split into specific coverage for catastrophic '
                      'individual claims and aggregate coverage capping total plan spend. Spencer, Pete '
                      'Dorne, and the Self-Funded Sketchbook put 80 to 90% of premium into the specific '
                      'layer, while aggregate is cheap sleep insurance built on expected claims plus a 25% '
                      'corridor that pays out for under 3% of groups. The street mechanics turn on '
                      'numbers: a $600,000 laser on a $150,000 spec quietly adds $450,000 of exposure, a '
                      '$50,000 ag spec trades roughly dollar for dollar against premium, and unbundled PBM '
                      'and TPA reporting can hide a breached deductible entirely. The fault lines run '
                      'between carrier laser leverage and ag-spec counter-moves, paying for experience '
                      'refunds versus taking a premium cut, and who files claims when BUCA ASO setups '
                      'never send them.',
 'key_metrics': [{'label': 'Share of Stop-Loss Premium Going to Specific Coverage',
                  'metric': 'Share of Stop-Loss Premium Going to Specific Coverage',
                  'value': '85 to 90% of premium',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Pete Dorne and Spencer Smith explain most premium funds the specific layer '
                             'because individual catastrophic claims are the least predictable risk the '
                             'carrier underwrites.',
                  'source': 'ParetoHealth ([4VhWXTCGo74 @ 00:01:52])'},
                 {'label': 'Typical Aggregate Corridor Over Expected Claims',
                  'metric': 'Typical Aggregate Corridor Over Expected Claims',
                  'value': '25% buffer ($1M expected becomes $1.25M attachment point)',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Spencer calls 25% the most common corridor for self-funded groups, with 20% '
                             'and 15% corridors seen and 10% corridors on level-funded contracts.',
                  'source': 'Self-Funded ([Dy4S9Ie5mEM @ 00:01:15])'},
                 {'label': 'Frequency of Aggregate Claims',
                  'metric': 'Frequency of Aggregate Claims',
                  'value': 'Less than 3% of self-funded groups',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Pete Dorne reports aggregate hits are rare because carriers build attachment '
                             'points conservatively and do not want to underwrite an aggregate claim.',
                  'source': 'ParetoHealth ([4VhWXTCGo74 @ 00:08:54])'},
                 {'label': 'Large Claim Severity Growth in One Policy Year',
                  'metric': 'Large Claim Severity Growth in One Policy Year',
                  'value': '45% increase in million-dollar-plus claims',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'A ParetoHealth stop-loss carrier partner saw large claim size and severity '
                             'jump 45% in a single year, with former $250,000 claims now running $500,000 '
                             'to $600,000.',
                  'source': 'ParetoHealth ([4VhWXTCGo74 @ 00:02:21])'}],
 'sections': [{'heading': '1. The Practitioner Consensus',
               'paragraphs': ['Every practitioner who walks through stop-loss starts in the same place: it '
                              'is a reimbursement contract bought by the self-funded employer, not by '
                              'employees, and it comes in two layers that usually get bought together. '
                              'Spencer of Self-Funded frames self-funding as the employer saying it will '
                              'absorb and manage the risk itself, then buying specific and aggregate '
                              'coverage to mitigate and predict that risk, noting that outside true jumbo '
                              'employers the vast majority purchase both together [4cndcrJWUGg @ '
                              '00:01:29]. Self Insured Reporting states flatly that stop-loss covers the '
                              'employer rather than the employees, with specific protecting against any '
                              'single large claimant and aggregate capping the total claims the employer '
                              'pays in a period [HuaDk3XBOrc @ 00:00:39]. Andrew and Don of This STUFF is '
                              'complicated call reimbursement the universal truth from which everything '
                              'else flows, because claims lag of 30 to 45 days, sometimes multiple months, '
                              'means a claim has to be paid, measured, and processed before anyone can be '
                              'repaid [q36fieahkDs @ 00:01:33]. Pete Dorne and Spencer Smith at '
                              'ParetoHealth reinforce it: the employer owns the risk and writes the check, '
                              'and the carrier reimburses the dollars above the deductible after the fact, '
                              'which is why advance funding gets treated as a separate enhancement rather '
                              'than the default [4VhWXTCGo74 @ 00:01:24].',
                              'On where the money goes, the numbers line up across speakers. Spencer puts '
                              '80 to 85% of stop-loss premium on the specific layer because the '
                              'underwriter is trying to predict the wildly unpredictable individual '
                              'catastrophic claim, and notes the contracts theoretically carry an '
                              'unlimited maximum, so a $20 million claim still gets picked up above the '
                              'deductible [4cndcrJWUGg @ 00:03:19]. In the Self-Funded Sketchbook the '
                              'figure climbs to 85 to 90% or more depending on group size and deductible, '
                              'with specific described as low frequency, high severity risk: a hemophiliac '
                              'joining the plan or a premature baby parked in the NICU for three or four '
                              'weeks [adwLQHPv5YI @ 00:02:21]. Pete Dorne confirms 85 to 90%, and adds the '
                              "reason it is getting worse: one of ParetoHealth's stop-loss carrier "
                              'partners saw a 45% increase in the size and severity of large claims, '
                              'million-dollar-plus, in a single policy year, with claims that ran $250,000 '
                              'five years ago now landing at $500,000 or $600,000 [4VhWXTCGo74 @ '
                              '00:02:06]. Tyler Dutchover lands on the same logic in plain English: '
                              'because nobody can predict a three-month NICU stay or a coronary bypass, '
                              'specific is the more expensive of the two coverages [b2StkpG4yOY @ '
                              '00:02:34].',
                              'Aggregate gets the opposite treatment: cheap, predictable, and rarely '
                              'triggered. Spencer calls it sleep insurance, built by taking expected '
                              'claims of $1 million and adding a typical 25% buffer to set a $1.25 million '
                              'attachment point, with a hit on maybe two to three percent of contracts and '
                              'coverage usually capped around $1 million, though some BUCAs offer '
                              'unlimited [4cndcrJWUGg @ 00:05:27]. Pete Dorne derives the attachment point '
                              'the same way, prior-year net claims plus trend plus a 25% aggregate '
                              'corridor that sets the maximum not-to-exceed bucket on small claims, places '
                              'expected claims at roughly 80% of attachment, and puts aggregate hits at '
                              "less than 3% of all self-funded groups [4VhWXTCGo74 @ 00:08:54]. Spencer's "
                              'corridor episode adds the kill shot on why it is cheap: with a 25% corridor '
                              'the underwriter has to mispredict by 25% before aggregate pays, which takes '
                              'bad data, a mistake, a genuinely terrible claims year, or an underwriter '
                              'getting too aggressive on the attachment to win the business [Dy4S9Ie5mEM @ '
                              '00:05:16]. Tyler Dutchover runs it at 125% of expected claims, sometimes '
                              'slightly higher, and positions aggregate as protection from death from a '
                              'million cuts across the whole workforce rather than one catastrophic '
                              'claimant [b2StkpG4yOY @ 00:03:37].'],
               'table': {'caption': 'Where the stop-loss practitioners agree on structure, pricing, and '
                                    'purpose',
                         'headers': ['Consensus Point',
                                     'What the Practitioners Agree On',
                                     'Operator Takeaway',
                                     'Expert Source'],
                         'rows': [['Stop-loss works as a pure reimbursement contract',
                                   'Employer pays claims first; carrier repays eligible dollars above the '
                                   'deductible later',
                                   'Budget cash to front claims before any carrier check arrives',
                                   'This STUFF is complicated ([q36fieahkDs @ 00:01:33])'],
                                  ['The policy protects the employer, not employees',
                                   'Specific covers single large claimants; aggregate caps total plan '
                                   'claims for the period',
                                   'Treat stop-loss as balance-sheet protection for the plan sponsor '
                                   'itself',
                                   'Self Insured Reporting ([HuaDk3XBOrc @ 00:00:39])'],
                                  ['Specific and aggregate get bought together by most groups',
                                   'Outside true jumbo employers, most buyers carry both coverages on one '
                                   'contract',
                                   'Default to quoting both layers unless the group is truly jumbo',
                                   'Self-Funded ([4cndcrJWUGg @ 00:01:29])'],
                                  ['Specific coverage absorbs the bulk of premium spend',
                                   'Roughly 85 to 90 percent of premium funds the specific layer',
                                   'Negotiate hardest on the specific deductible, since that is where '
                                   'dollars sit',
                                   'ParetoHealth ([4VhWXTCGo74 @ 00:01:52])'],
                                  ['Large claim severity is climbing fast right now',
                                   'One carrier partner saw large claims grow 45 percent in one policy '
                                   'year',
                                   'Expect former $250,000 claims to land at $500,000 to $600,000 now',
                                   'ParetoHealth ([4VhWXTCGo74 @ 00:02:21])'],
                                  ['Aggregate is cheap sleep insurance that rarely pays',
                                   'Attachment equals expected claims plus roughly a 25 percent corridor, '
                                   'rarely breached',
                                   'Buy aggregate for worst-case certainty, not because you expect to '
                                   'collect',
                                   'Self-Funded ([Dy4S9Ie5mEM @ 00:04:40])'],
                                  ['Nearly every self-funded group carries specific coverage',
                                   '95 percent plus carry specific until roughly 5,000 to 10,000 lives',
                                   'Only massive cash-rich employers seriously evaluate dropping stop-loss '
                                   'altogether',
                                   'Self-Funded ([adwLQHPv5YI @ 00:03:12])']]}},
              {'heading': '2. Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["Run the math the way the practitioners do. Tyler Dutchover's model: a "
                              '150-person group expecting $1.5 million in claims sets a $75,000 specific '
                              'attachment; the instant one person hits $75,001 the carrier pays 100% of '
                              'the rest, so a $1 million NICU baby costs the employer $75,000 and the '
                              "carrier reimburses $925,000 [b2StkpG4yOY @ 00:01:26]. The group's aggregate "
                              'cap at 125% lands at $1.87 million; in a brutal year that hits $2.5 '
                              'million, the carrier covers the final $630,000, and the critical '
                              'interaction is that the $75,000 the employer paid on the NICU claim counts '
                              'toward the aggregate limit while the $925,000 the carrier paid does not '
                              "[b2StkpG4yOY @ 00:04:05]. Spencer's base case is identical in structure: a "
                              '$100,000 specific deductible, a $125,000 claimant, a $25,000 reimbursement, '
                              'and claims can be medical only, Rx only, or combined across the policy '
                              'period [4cndcrJWUGg @ 00:02:45]. Pete Dorne adds the monthly reality '
                              'underneath it: the TPA bills the employer every month, the employer funds '
                              'whatever utilization came in, and those swings, the EKG effect, are the '
                              "employer's to carry unless year-end claims clear the attachment point or "
                              'the group bought an aggregate accommodation [4VhWXTCGo74 @ 00:07:45].',
                              "Lasers are where a clean-looking renewal hides the real bill. Spencer's "
                              'illustration: everyone on the plan carries a $100,000 spec, but one known '
                              'high-cost claimant gets a $250,000 laser, so the employer now owns another '
                              '$150,000 of risk on that person alone, and on a $300,000 claim the carrier '
                              'reimburses only $50,000 [hiWm3Y4k6SI @ 00:03:17]. Carriers do it because a '
                              'predictable claimant, say someone on a $20,000-a-month drug, would breach '
                              'the deductible with not enough premium in the case to stay profitable, and '
                              'in extreme cases they exclude the person entirely [hiWm3Y4k6SI @ 00:05:25]. '
                              'Ralph Weber of Benefit Whisperer shows the trap at renewal: premium moves '
                              'from $84,000 to $89,000, a single-digit increase nobody has seen in years, '
                              'but a $600,000 laser on one claimant against a $150,000 spec means a '
                              '$500,000 claim leaves the employer an extra $350,000, and up to $450,000 of '
                              "added exposure if it passes $600,000 [6E1eObzSNLc @ 00:01:05]. Spencer's "
                              'counter-move from the ag spec episode: when a small laser sits close to the '
                              'spec, like $125,000 over a $100,000 deductible, offer a $50,000 ag spec in '
                              'exchange for dropping it, and the carrier will often accept [VatFfWseBbI @ '
                              '00:07:34].',
                              'The ag spec is the most aggressive premium play taught. Spencer credits '
                              'Scott Campbell of AmWINS with the gift-card analogy: add a $50,000 '
                              'aggregating specific deductible and the carrier most often cuts premium by '
                              '$50,000, but that money can only be spent on the shared layer of claims '
                              'sitting above the regular spec [VatFfWseBbI @ 00:01:42]. The bucket math: '
                              'claimants run $25,000 and $10,000 over a $100,000 spec, filling $35,000; a '
                              'third claimant $45,000 over contributes only the $15,000 needed to fill the '
                              '$50,000 bucket, and the remaining $30,000 spills to the carrier for '
                              'reimbursement, with one person able to blow through both layers alone '
                              "[VatFfWseBbI @ 00:05:04]. Spencer's pitch is heads you win, tails you break "
                              'even: no spec claims means $50,000 saved, a full bucket means $50,000 paid '
                              'against a $50,000 premium cut, and it beats an experience refund that '
                              'charges roughly 5% for a chance at 10% back [VatFfWseBbI @ 00:08:18]. Once '
                              'reimbursements are flowing, Andrew and Don put carrier turnaround at 10 to '
                              '12 business days about 90% of the time after submission, stretching to 15 '
                              'to 20 business days at year end when filings pile up [q36fieahkDs @ '
                              '00:04:47].'],
               'table': {'caption': 'Stop-loss street mechanics with the exact numbers practitioners use',
                         'headers': ['Mechanic', 'Exact Numbers Taught', 'How to Execute', 'Expert Source'],
                         'rows': [['Specific deductible reimbursement math on one claimant',
                                   '$100,000 spec, $125,000 claimant, $25,000 reimbursed by the carrier',
                                   'Employer funds every dollar to the threshold; carrier pays everything '
                                   'above it',
                                   'Self-Funded ([4cndcrJWUGg @ 00:02:45])'],
                                  ['Specific and aggregate working together in one year',
                                   '$75,000 spec, $1.87 million aggregate cap, $630,000 aggregate '
                                   'reimbursement',
                                   'Count only employer-paid spec dollars toward the aggregate limit, '
                                   'never carrier dollars',
                                   'Tyler Dutchover ([b2StkpG4yOY @ 00:04:05])'],
                                  ['Laser exposure hidden inside a cheap renewal',
                                   '$600,000 laser over $150,000 spec equals up to $450,000 added exposure',
                                   'Read the renewal contract line by line, not just the premium change',
                                   'Benefit Whisperer ([6E1eObzSNLc @ 00:01:05])'],
                                  ['Aggregating specific deductible traded against premium',
                                   '$50,000 ag spec usually trades for roughly a $50,000 premium reduction',
                                   'Use it to win premium back or to negotiate a near-spec laser away',
                                   'Self-Funded ([VatFfWseBbI @ 00:07:48])'],
                                  ['Unbundled medical and Rx reporting to the carrier',
                                   '$10,000 medical plus $100,000 Rx breaches a $100,000 spec unseen',
                                   'Aggregate PBM and TPA reports before sending them to the stop-loss '
                                   'carrier',
                                   'Self-Funded ([AM2DB13I88c @ 00:05:52])'],
                                  ['Carrier reimbursement turnaround after claim submission',
                                   '10 to 12 business days most of the time; 15 to 20 at year end',
                                   'Plan cash flow around the year-end slowdown in carrier claim '
                                   'processing',
                                   'This STUFF is complicated ([q36fieahkDs @ 00:05:03])'],
                                  ['Stop-loss MGU economics and risk position',
                                   'MGU takes little or no risk and keeps a percentage of premium',
                                   'Know who carries the risk: reinsurers, the paper carrier, or the MGU',
                                   'Self-Funded ([J8culIBQaww @ 00:01:45])']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Stop-Loss Moves the Practitioners Actually Use',
                           'body': 'These are the specific plays that separate a group that collects every '
                                   'reimbursement dollar from one that eats a laser or a missed filing.',
                           'items': ['If a BUCA is ASO only with a third-party stop-loss carrier, assume '
                                     'claims are not being sent; Spencer fielded broker calls at Sun Life '
                                     'about a $300,000 claim the carrier had never received [Self-Funded — '
                                     'AM2DB13I88c @ 00:02:56].',
                                     'Never accept a near-spec laser at face value: offer a $50,000 ag '
                                     'spec in exchange for dropping a $125,000 laser on a $100,000 spec, '
                                     'which carriers often accept when it is that close [Self-Funded — '
                                     'VatFfWseBbI @ 00:07:48].',
                                     'Look for plan mirroring language in the stop-loss contract so '
                                     'whatever the plan document covers is covered by the contract, and '
                                     'lean on plan document amendments for extra protection [This STUFF is '
                                     'complicated — q36fieahkDs @ 00:03:37].',
                                     'Compare a self-funded attachment point to a fully insured renewal '
                                     'delayed 12 months, the 30 to 35% hit after a bad claims year, not to '
                                     "today's renewal [ParetoHealth — 4VhWXTCGo74 @ 00:10:01]."]},
               'sop_steps': [{'step': 1,
                              'title': 'Set the specific deductible and aggregate corridor',
                              'action': 'Choose the per-person corporate deductible and confirm the '
                                        'corridor and monthly aggregate factor before the policy period '
                                        'starts.',
                              'detail': 'Budget monthly somewhere between expected claims and maximum '
                                        'liability, using the monthly aggregate factor that flexes with '
                                        'headcount, and confirm whether the corridor is 25%, 20%, 15%, or '
                                        'a 10% level-funded corridor [Self-Funded — Dy4S9Ie5mEM @ '
                                        '00:02:07].'},
                             {'step': 2,
                              'title': 'Audit the renewal for lasers before signing',
                              'action': 'Pull the stop-loss contract and check every named laser against '
                                        'the standard specific deductible.',
                              'detail': "Ralph Weber's workflow: go to whatsinyourcontract.com, pick "
                                        'administrative services agreement, PBM, or stop-loss from the '
                                        'drop-down, upload the file, enter an email, and run check my '
                                        'contract before you renew [Benefit Whisperer — 6E1eObzSNLc @ '
                                        '00:01:28].'},
                             {'step': 3,
                              'title': 'Assign exactly one claim filer up front',
                              'action': 'Decide whether the TPA, the broker team, or a GA files stop-loss '
                                        'claims, and lock it in at setup.',
                              'detail': 'Get a monthly data dump, file feed, or reporting portal access '
                                        'from the administrator, and pick one entity so there is no '
                                        'duplicate filing, no reporting disconnect, and no finger-pointing '
                                        'later [Self-Funded — AM2DB13I88c @ 00:04:01].'},
                             {'step': 4,
                              'title': 'Merge medical and Rx and track every claim to payment',
                              'action': 'Make sure the carrier receives both medical and PBM claim '
                                        'reports, then monitor each filing through reimbursement.',
                              'detail': 'Read your reports, know when a claim is going to be filed and '
                                        'when it has been filed, and understand what eligibility and plan '
                                        'document steps the carrier needs to release the money [This STUFF '
                                        'is complicated — q36fieahkDs @ 00:07:39].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Every practitioner agrees specific coverage absorbs most of the premium, '
                              'but the split they quote differs. Spencer of Self-Funded puts roughly 80 to '
                              '85% of stop-loss premium on the spec side because the carrier is trying to '
                              'predict the wildly unpredictable individual catastrophic claim [4cndcrJWUGg '
                              '@ 00:03:19]. Pete Dorne of ParetoHealth answers 85 to 90% when asked the '
                              'same question on the ParetoHealth channel, confirming spec is where the '
                              'real dollars sit [4VhWXTCGo74 @ 00:01:52]. The corridor is where playbooks '
                              'diverge most. Spencer calls a 25% buffer the most common self-funded '
                              'corridor, yet reports 20% and 15% corridors in the market and 10% corridors '
                              'on level funded contracts, which means the underwriter only has to miss by '
                              'that smaller margin before aggregate pays [Dy4S9Ie5mEM @ 00:04:18]. Tyler '
                              'Dutchover models the aggregate attachment at 125% of expected claims, '
                              'sometimes slightly higher, so a 150-person group expecting 1.5 million in '
                              'claims carries a $1.87 million aggregate cap, and a brutal $2.5 million year '
                              'triggers a 630,000 aggregate payout [b2StkpG4yOY @ 00:03:37]. The operator '
                              'takeaway: corridor width is a quoted variable, not a constant, and a '
                              'tighter corridor moves the point where the cheap aggregate layer actually '
                              'starts paying money back to the employer.',
                              'The cash-flow playbook splits between pure reimbursement and advance '
                              'funding. Andrew Kikenbball of This STUFF is complicated calls the '
                              'reimbursement structure the universal truth everything else flows from, '
                              'since a claim has to be filed, adjudicated and paid, with claims lag '
                              'running 30 to 45 days and sometimes multiple months [q36fieahkDs @ '
                              '00:01:33]. Lauren at Roundstone Insurance pitches the opposite experience: '
                              'on a million-dollar claim against a 100,000 deductible, the employer pays '
                              'the first 100,000 and does not have to pay and wait to be reimbursed, '
                              'because the captive can advance it for groups that are not comfortable '
                              'putting the cash out, which matters for the 50 to 300 employee sweet spot '
                              'Roundstone targets [FPn0kt8qe6U @ 00:06:14]. The Benefits Group describes '
                              'stop-loss the same way for level funded and self-funded plans, saying the '
                              'carrier advances money into the claims account so a million-dollar claim '
                              'never drains it past the 50,000 specific deductible [7-gc1zHvZbc @ '
                              '00:01:34]. PeopleKeep draws the hard line on who should skip the model: a '
                              'mostly older or family-heavy workforce runs a higher claim frequency, and '
                              'that employer may decide waiting for reimbursements is not worth the '
                              'initial expensive claim payouts and look at alternatives to self-insured '
                              'plans [87JIyLFot-o @ 00:03:19].',
                              "On lasers, two Self-Funded playbooks compete. Spencer's baseline is "
                              'straight negotiation: get the carrier to pull the laser back, or if they '
                              'dig in, extract some premium to offset it, and treat it as part of the '
                              'game, since anyone self-funded long enough has likely had a laser imposed '
                              "or at least proposed on a quote [hiWm3Y4k6SI @ 00:04:54]. Spencer's "
                              'preferred counter is the ag spec swap. With a 100k spec and a 125,000 '
                              'laser, the move is to throw on a 50k ag spec, take the 50,000 premium cut, '
                              'and drop the laser; when the numbers are that close the stop-loss carrier '
                              'often accepts, though not every underwriter will agree [VatFfWseBbI @ '
                              '00:07:34]. Spencer then attacks the experience refund directly: a carrier '
                              'offering a possible 10% dividend for good claims experience will charge '
                              'around 5% for it, so why pay five percent to potentially get ten back when '
                              'an ag spec lowers premium without charging for the privilege [VatFfWseBbI @ '
                              '00:08:18]. Roundstone runs a different reward model, redistributing unused '
                              'premium at the captive layer, and Lauren describes the best part of account '
                              'management as calling a group or broker to say a percentage of premium is '
                              'coming back [FPn0kt8qe6U @ 00:09:29]. One camp banks the upside as a lower '
                              'premium up front; the other pays it out after the year closes.'],
               'table': {'caption': 'Competing stop-loss playbooks reported by practitioners',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Width of the aggregate corridor buffer',
                                   'A 25% buffer on expected claims is the most common self-funded '
                                   'corridor',
                                   '20% and 15% corridors appear, and level funded contracts run 10% '
                                   'corridors',
                                   'Self-Funded ([Dy4S9Ie5mEM @ 00:04:18]); Tyler Dutchover ([b2StkpG4yOY '
                                   '@ 00:03:37])'],
                                  ['Share of stop-loss premium going to spec',
                                   'Spencer pegs roughly 80 to 85% of premium on specific coverage',
                                   'Pete Dorne and the Sketchbook put it at 85 to 90% or more',
                                   'Self-Funded ([4cndcrJWUGg @ 00:03:19]); ParetoHealth ([4VhWXTCGo74 @ '
                                   '00:01:52])'],
                                  ['Ceiling on aggregate protection above attachment',
                                   'About a million dollars is the default aggregate cap most employers '
                                   'carry',
                                   'Some BUCAs offer unlimited aggregate, or employers can buy more '
                                   'protection',
                                   'Self-Funded ([4cndcrJWUGg @ 00:06:02]); ParetoHealth ([4VhWXTCGo74 @ '
                                   '00:08:26])'],
                                  ['Cash flow when a catastrophic claim lands',
                                   'Pure reimbursement: employer pays first and waits through 30 to 45 '
                                   'days of lag',
                                   'Captive or carrier advances funds so the employer never fronts the '
                                   'full cash',
                                   'This STUFF is complicated ([q36fieahkDs @ 00:01:50]); Roundstone '
                                   'Insurance ([FPn0kt8qe6U @ 00:06:14])'],
                                  ['Who actually holds the stop-loss risk',
                                   "Direct writing carriers and BUCAs usually keep the lion's portion of "
                                   'the risk',
                                   'An MGU takes little or no risk, lays it off to reinsurers, keeps a '
                                   'premium percentage',
                                   'Self-Funded ([J8culIBQaww @ 00:01:00]); Self-Funded ([J8culIBQaww @ '
                                   '00:01:45])'],
                                  ['Responding to a laser on renewal',
                                   'Negotiate the laser back, or extract premium from the carrier to '
                                   'offset it',
                                   'Add a 50k ag spec in exchange for dropping a laser that sits close to '
                                   'spec',
                                   'Self-Funded ([hiWm3Y4k6SI @ 00:04:54]); Self-Funded ([VatFfWseBbI @ '
                                   '00:07:34])'],
                                  ['Getting paid back for a good claims year',
                                   'Experience refund that costs around 5% for a possible 10% return of '
                                   'premium',
                                   'Ag spec premium cut up front, or a captive redistributing unused '
                                   'premium afterward',
                                   'Self-Funded ([VatFfWseBbI @ 00:08:18]); Roundstone Insurance '
                                   '([FPn0kt8qe6U @ 00:09:29])']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive trap reported is the laser buried inside a renewal that '
                              'looks friendly. Ralph Weber of Benefit Whisperer walks through a stop-loss '
                              'renewal moving from 84 to 89,000, a single digit increase nobody has seen '
                              'in years, with one word hidden in the contract: a 600,000 laser on one '
                              'identified claimant against a 150,000 specific deductible [6E1eObzSNLc @ '
                              '00:00:29]. If that claimant runs 500,000 in eligible claims, the policy '
                              'never kicks in and the employer is on the hook for an extra 350,000; once '
                              'claims pass 600,000, the extra exposure reaches 450,000 [6E1eObzSNLc @ '
                              '00:01:05]. Spencer of Self-Funded explains the mechanics behind it: a '
                              'claimant who is sick or projected to be sick represents known risk the '
                              'carrier cannot absorb and still stay profitable, so that person gets a 250k '
                              'spec while everyone else sits at 100k, leaving the employer funding another '
                              '150,000 of risk tied to a single name [hiWm3Y4k6SI @ 00:03:17]. The worst '
                              'version is an outright exclusion, rare but used when someone poses millions '
                              'of dollars of risk to the plan and no premium load could absorb it, at '
                              'which point the carrier carves that person out of coverage entirely '
                              '[hiWm3Y4k6SI @ 00:05:25]. Every laser moves dollars back onto the employer, '
                              'never the other way.',
                              'Claims filing is where brokers get burned. Spencer of Self-Funded reports '
                              'seeing a really big errors-and-omissions claim when someone at a broker '
                              'shop dropped the ball and did not file a stop-loss claim in a timely '
                              'manner, handing the carrier an opportunity to deny it [AM2DB13I88c @ '
                              '00:01:10]. The root cause is structural: with a BUCA ASO and a third-party '
                              'stop-loss carrier, the ASO overwhelmingly is not sending claims to the '
                              "carrier, and from Spencer's time at Sun Life, brokers would call demanding "
                              'a 300,000 reimbursement only for underwriting and the claims department to '
                              'respond, what claim [AM2DB13I88c @ 00:02:56]. Unbundled PBM setups add a '
                              'second blind spot: a member with 10,000 in medical and 100,000 in '
                              'prescription claims totals 110,000 against a 100k spec, but if only the '
                              'medical reporting package reaches the carrier, nobody, including the '
                              'broker, knows a stop-loss claim exists [AM2DB13I88c @ 00:05:35]. Don '
                              'McCully of This STUFF is complicated puts a number on the pattern, saying '
                              'that when they entered the space nine out of 10 E&O claims came from '
                              'stop-loss, and pointing out that stop-loss is filed as a property and '
                              'casualty product rather than accident and health [q36fieahkDs @ 00:02:25]. '
                              'The exposure lands on whoever was supposed to be watching the feeds.',
                              'Contract wording and plan documents create the quieter losses. Andrew '
                              'Kikenbball and Don McCully warn that the stop-loss contract does not always '
                              'say what it means because reimbursement runs off the plan document, a '
                              'separate contract, so operators should hunt for plan document amendments '
                              'and a plan mirroring clause stating whatever is in the document is in the '
                              'contract [q36fieahkDs @ 00:03:23]. PeopleKeep adds that a stop-loss carrier '
                              'may have policies that refuse reimbursement for certain claims, and a '
                              'misunderstanding can produce significant liability, so the document needs '
                              'to be examined with the insurer or broker before the plan period begins '
                              '[87JIyLFot-o @ 00:01:46]. On the aggregate side, Spencer flags that a 25% '
                              'miss usually means bad data, an outright mistake, a genuinely bad claims '
                              'year, or an underwriter getting way too aggressive on the attachment point '
                              "to win the business [Dy4S9Ie5mEM @ 00:05:34]. Roundstone's claims team "
                              'shows what unreviewed payment costs: a long hospitalization billed '
                              'intermittently and then billed again for the entire stay put about a '
                              'million dollars in front of them twice, and Lauren admits they would not '
                              'have believed it a couple of years earlier without seeing it firsthand '
                              '[FPn0kt8qe6U @ 00:22:30]. Somebody has to read the bills, not just pay '
                              'them.'],
               'table': {'caption': 'Firsthand stop-loss traps and the dollars at stake',
                         'headers': ['Trap',
                                     'What Happened Or Was Measured',
                                     'Economics Check',
                                     'Expert Source'],
                         'rows': [['Laser buried inside a quiet renewal',
                                   'An 84k to 89k renewal hid a 600k laser on one claimant against 150k '
                                   'spec',
                                   'Up to 450,000 of extra employer exposure riding on one person',
                                   'Benefit Whisperer ([6E1eObzSNLc @ 00:01:05])'],
                                  ['Named-claimant laser at 250k versus 100k spec',
                                   'Known high-risk claimant gets a unique deductible the carrier will not '
                                   'absorb',
                                   'Employer funds an extra 150,000 of risk on that one claimant',
                                   'Self-Funded ([hiWm3Y4k6SI @ 00:03:17])'],
                                  ['BUCA ASO never forwards claims to the carrier',
                                   'Brokers chased an unreimbursed 300,000 claim the Sun Life team never '
                                   'received',
                                   'Missed timely filing opens a denial and broker E&O exposure',
                                   'Self-Funded ([AM2DB13I88c @ 00:02:56])'],
                                  ['Medical and Rx reports never get combined',
                                   '10,000 medical plus 100,000 Rx equals 110,000 against a 100k spec',
                                   'The 10,000 stop-loss claim stays invisible unless reports are '
                                   'aggregated',
                                   'Self-Funded ([AM2DB13I88c @ 00:05:35])'],
                                  ['Large claim severity outrunning old assumptions',
                                   'One carrier partner saw a 45% jump in large claim size and severity in '
                                   'one year',
                                   'Claims that ran 250,000 five years ago now land at 500,000 to 600,000',
                                   'ParetoHealth ([4VhWXTCGo74 @ 00:02:06])'],
                                  ['Duplicate hospital billing on a long stay',
                                   'Provider billed intermittently, then billed the entire stay again at '
                                   'discharge',
                                   'About a million dollars was filed twice and caught before payment',
                                   'Roundstone Insurance ([FPn0kt8qe6U @ 00:22:30])'],
                                  ['Slow reimbursement turnaround at year end',
                                   'Roughly 90% of submitted claims get reimbursed in 10 to 12 business '
                                   'days',
                                   'Year-end filing volume stretches turnaround to 15 to 20 business days',
                                   'This STUFF is complicated ([q36fieahkDs @ 00:04:47])']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Stop-Loss Contract & Claims Filing Gate',
                           'body': 'Clear these four practitioner-reported failure points before binding '
                                   'or renewing any stop-loss contract.',
                           'items': ['Search every renewal for a laser and price the named-claimant gap '
                                     'against the spec deductible; a 600k laser over a 150k spec meant up '
                                     'to 450k of extra exposure [Benefit Whisperer — 6E1eObzSNLc @ '
                                     '00:01:05].',
                                     'Name one filer of stop-loss claims up front, whether TPA, GA or '
                                     'broker team, because a BUCA ASO paired with a third-party carrier '
                                     'overwhelmingly is not sending claims [Self-Funded — AM2DB13I88c @ '
                                     '00:02:36].',
                                     'In unbundled PBM arrangements, confirm the stop-loss carrier '
                                     'receives both medical and Rx claims from their corresponding sources '
                                     'so split claims are not missed [Self-Funded — AM2DB13I88c @ '
                                     '00:06:19].',
                                     'Confirm plan document amendments and a plan mirroring clause so '
                                     'whatever the plan document covers is reimbursable under the '
                                     'stop-loss contract [This STUFF is complicated — q36fieahkDs @ '
                                     '00:03:37].']}}],
 'pull_quote': '"Heads you win, tails you break even, this is why I really really like ag specs." — '
               'attributed to Self-Funded (VatFfWseBbI @ 00:06:26).',
 'diagram_id': 'diag-03',
 'action_checklist': ['Before renewing, upload the administrative services agreement, PBM and stop-loss '
                      'contracts to whatsinyourcontract.com and review the results [Benefit Whisperer — '
                      '6E1eObzSNLc @ 00:01:28].',
                      'Counter a laser that sits close to the spec deductible by offering a 50k ag spec in '
                      'exchange for a premium cut and dropping the laser [Self-Funded — VatFfWseBbI @ '
                      '00:07:34].',
                      'Get a monthly data dump, file feed or reporting portal access from the BUCA so the '
                      'broker team can forward claims to the stop-loss carrier [Self-Funded — AM2DB13I88c '
                      '@ 00:03:33].',
                      'Compare the self-funded attachment point to a fully insured renewal one year in '
                      'arrears, the 30 to 35% renewal after a bad claims year, not the current renewal '
                      '[ParetoHealth — 4VhWXTCGo74 @ 00:09:33].',
                      'Read the reports: know when a claim is going to be filed, when it has been filed, '
                      'and what steps remain to get the reimbursement [This STUFF is complicated — '
                      'q36fieahkDs @ 00:07:39].',
                      'Compare every high-cost drug to average wholesale price and negotiate with the '
                      'provider when pricing runs too high [Roundstone Insurance — FPn0kt8qe6U @ '
                      '00:23:22].'],
 'statutory_citations': [{'title': 'Self-Funded — Episode 20.  Filing Stop Loss Claims [00:02:56]',
                          'url': 'https://www.youtube.com/watch?v=AM2DB13I88c&t=176s',
                          'relevance': 'Primary practitioner testimony on BUCA ASO claims never reaching '
                                       'third-party stop-loss carriers and the resulting E&O exposure.'},
                         {'title': 'Benefit Whisperer — Stop-Loss Laser Explained: The $450,000 Hidden '
                                   'Risk in Your Renewal [00:00:47]',
                          'url': 'https://www.youtube.com/watch?v=6E1eObzSNLc&t=47s',
                          'relevance': 'Primary practitioner testimony on a 600,000 laser hidden in a '
                                       'single digit stop-loss renewal.'},
                         {'title': 'ParetoHealth — Specific vs. Aggregate Stop-Loss [00:06:12]',
                          'url': 'https://www.youtube.com/watch?v=4VhWXTCGo74&t=372s',
                          'relevance': 'Primary practitioner testimony on deriving the aggregate '
                                       'attachment point with trend and a 25% corridor.'},
                         {'title': 'This STUFF is complicated — This STUFF Is Complicated. Episode : Stop '
                                   'Loss is a reimbursement. [00:02:25]',
                          'url': 'https://www.youtube.com/watch?v=q36fieahkDs&t=145s',
                          'relevance': 'Primary practitioner testimony on stop-loss driving nine out of 10 '
                                       'E&O claims and plan mirroring protection.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '4cndcrJWUGg',
                       'title': 'Episode 1. Stop Loss Insurance Explained',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': "This is really cheap, it's often called sleep insurance because it's "
                               'really inexpensive, and this is highly predictable to a stop-loss '
                               'underwriter.',
                       'tip': "This is really cheap, it's often called sleep insurance because it's really "
                              'inexpensive, and this is highly predictable to a stop-loss underwriter.',
                       'timestamp': 327,
                       'timestamp_seconds': 327,
                       'timestamp_label': '[00:05:27]',
                       'url': 'https://www.youtube.com/watch?v=4cndcrJWUGg&t=327s',
                       'markdown': '[00:05:27](https://www.youtube.com/watch?v=4cndcrJWUGg&t=327s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HuaDk3XBOrc',
                       'title': 'What is STOP-LOSS INSURANCE? | In less than 3 Minutes',
                       'channel': 'Self Insured Reporting',
                       'author': 'Self Insured Reporting',
                       'text': 'Stop-loss is provided on a reimbursement basis, so the first step is for '
                               'the employer to pay the claims, and specific claims are submitted and '
                               'processed as soon as the deductible is met.',
                       'tip': 'Stop-loss is provided on a reimbursement basis, so the first step is for '
                              'the employer to pay the claims, and specific claims are submitted and '
                              'processed as soon as the deductible is met.',
                       'timestamp': 154,
                       'timestamp_seconds': 154,
                       'timestamp_label': '[00:02:34]',
                       'url': 'https://www.youtube.com/watch?v=HuaDk3XBOrc&t=154s',
                       'markdown': '[00:02:34](https://www.youtube.com/watch?v=HuaDk3XBOrc&t=154s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'adwLQHPv5YI',
                       'title': 'Specific Stop-Loss Insurance EXPLAINED | The Self-Funded Sketchbook',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': 'Almost every self-funded employer until you get into maybe the 5,000 or '
                               '10,000 life range is going to purchase specific stop-loss.',
                       'tip': 'Almost every self-funded employer until you get into maybe the 5,000 or '
                              '10,000 life range is going to purchase specific stop-loss.',
                       'timestamp': 174,
                       'timestamp_seconds': 174,
                       'timestamp_label': '[00:02:54]',
                       'url': 'https://www.youtube.com/watch?v=adwLQHPv5YI&t=174s',
                       'markdown': '[00:02:54](https://www.youtube.com/watch?v=adwLQHPv5YI&t=174s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4VhWXTCGo74',
                       'title': 'Specific vs. Aggregate Stop-Loss',
                       'channel': 'ParetoHealth',
                       'author': 'ParetoHealth',
                       'text': 'The volatility of large claims in our market today is out of control, and '
                               'one of our carrier partners on the stop-loss side saw a 45% increase on '
                               'the size and severity of large claims last year.',
                       'tip': 'The volatility of large claims in our market today is out of control, and '
                              'one of our carrier partners on the stop-loss side saw a 45% increase on the '
                              'size and severity of large claims last year.',
                       'timestamp': 126,
                       'timestamp_seconds': 126,
                       'timestamp_label': '[00:02:06]',
                       'url': 'https://www.youtube.com/watch?v=4VhWXTCGo74&t=126s',
                       'markdown': '[00:02:06](https://www.youtube.com/watch?v=4VhWXTCGo74&t=126s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hiWm3Y4k6SI',
                       'title': 'Episode 3. Stop Loss Lasers',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': "There's a lot of negotiations that can go around this; you can get them to "
                               "pull that laser back, or maybe they're gonna dig in but they'll give you "
                               'some premium to offset some of that.',
                       'tip': "There's a lot of negotiations that can go around this; you can get them to "
                              "pull that laser back, or maybe they're gonna dig in but they'll give you "
                              'some premium to offset some of that.',
                       'timestamp': 294,
                       'timestamp_seconds': 294,
                       'timestamp_label': '[00:04:54]',
                       'url': 'https://www.youtube.com/watch?v=hiWm3Y4k6SI&t=294s',
                       'markdown': '[00:04:54](https://www.youtube.com/watch?v=hiWm3Y4k6SI&t=294s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VatFfWseBbI',
                       'title': 'Episode 6. Stop Loss Aggregating Specific Deductibles',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': 'Heads you win, tails you break even, this is why I really really like ag '
                               'specs.',
                       'tip': 'Heads you win, tails you break even, this is why I really really like ag '
                              'specs.',
                       'timestamp': 386,
                       'timestamp_seconds': 386,
                       'timestamp_label': '[00:06:26]',
                       'url': 'https://www.youtube.com/watch?v=VatFfWseBbI&t=386s',
                       'markdown': '[00:06:26](https://www.youtube.com/watch?v=VatFfWseBbI&t=386s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'b2StkpG4yOY',
                       'title': 'What is Stop Loss Insurance? Explained in plain English',
                       'channel': 'Tyler Dutchover',
                       'author': 'Tyler Dutchover',
                       'text': 'Your aggregate attachment point, the absolute most your company will pay '
                               "for everyone's medical bills combined for the whole year, is usually set "
                               'at 125% of your expected claims, sometimes slightly higher.',
                       'tip': 'Your aggregate attachment point, the absolute most your company will pay '
                              "for everyone's medical bills combined for the whole year, is usually set at "
                              '125% of your expected claims, sometimes slightly higher.',
                       'timestamp': 217,
                       'timestamp_seconds': 217,
                       'timestamp_label': '[00:03:37]',
                       'url': 'https://www.youtube.com/watch?v=b2StkpG4yOY&t=217s',
                       'markdown': '[00:03:37](https://www.youtube.com/watch?v=b2StkpG4yOY&t=217s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Dy4S9Ie5mEM',
                       'title': 'Episode 2. Stop Loss Aggregate Corridor Explained',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': 'You could theoretically see where they get way too aggressive on that '
                               'attachment point calculation in order to win the business, and that does '
                               'happen.',
                       'tip': 'You could theoretically see where they get way too aggressive on that '
                              'attachment point calculation in order to win the business, and that does '
                              'happen.',
                       'timestamp': 334,
                       'timestamp_seconds': 334,
                       'timestamp_label': '[00:05:34]',
                       'url': 'https://www.youtube.com/watch?v=Dy4S9Ie5mEM&t=334s',
                       'markdown': '[00:05:34](https://www.youtube.com/watch?v=Dy4S9Ie5mEM&t=334s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6E1eObzSNLc',
                       'title': 'Stop-Loss Laser Explained: The $450,000 Hidden Risk in Your Renewal',
                       'channel': 'Benefit Whisperer',
                       'author': 'Benefit Whisperer',
                       'text': "If that person has 500,000 in eligible claims, you're on the hook for an "
                               'extra 350,000, and total, you could be on the hook for 450 if it exceeds '
                               '600,000.',
                       'tip': "If that person has 500,000 in eligible claims, you're on the hook for an "
                              'extra 350,000, and total, you could be on the hook for 450 if it exceeds '
                              '600,000.',
                       'timestamp': 65,
                       'timestamp_seconds': 65,
                       'timestamp_label': '[00:01:05]',
                       'url': 'https://www.youtube.com/watch?v=6E1eObzSNLc&t=65s',
                       'markdown': '[00:01:05](https://www.youtube.com/watch?v=6E1eObzSNLc&t=65s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '87JIyLFot-o',
                       'title': 'What is stop-loss insurance?',
                       'channel': 'PeopleKeep',
                       'author': 'PeopleKeep',
                       'text': "A stop-loss carrier may have policies that don't allow reimbursement for "
                               'certain claims, and a misunderstanding can result in significant '
                               'liability.',
                       'tip': "A stop-loss carrier may have policies that don't allow reimbursement for "
                              'certain claims, and a misunderstanding can result in significant liability.',
                       'timestamp': 106,
                       'timestamp_seconds': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=87JIyLFot-o&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=87JIyLFot-o&t=106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'J8culIBQaww',
                       'title': 'What is a Stop Loss MGU?',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': "Most direct writing carriers usually take on the lion's portion of the "
                               'risk, versus an MGU who typically takes very little or no risk.',
                       'tip': "Most direct writing carriers usually take on the lion's portion of the "
                              'risk, versus an MGU who typically takes very little or no risk.',
                       'timestamp': 60,
                       'timestamp_seconds': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=J8culIBQaww&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=J8culIBQaww&t=60s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AM2DB13I88c',
                       'title': 'Episode 20.  Filing Stop Loss Claims',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': "I can't tell you how many times when I was at Sun Life I'd have a broker "
                               'call asking why we have not reimbursed this 300,000 claim, and our claims '
                               'department would say, what claim.',
                       'tip': "I can't tell you how many times when I was at Sun Life I'd have a broker "
                              'call asking why we have not reimbursed this 300,000 claim, and our claims '
                              'department would say, what claim.',
                       'timestamp': 176,
                       'timestamp_seconds': 176,
                       'timestamp_label': '[00:02:56]',
                       'url': 'https://www.youtube.com/watch?v=AM2DB13I88c&t=176s',
                       'markdown': '[00:02:56](https://www.youtube.com/watch?v=AM2DB13I88c&t=176s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AM2DB13I88c',
                       'title': 'Episode 20.  Filing Stop Loss Claims',
                       'channel': 'Self-Funded',
                       'author': 'Self-Funded',
                       'text': 'Somebody has ten thousand dollars in medical claims but a hundred thousand '
                               "dollars of prescription claims, and if you're only getting the medical "
                               "claims reporting package over to the stop-loss carrier, they're going to "
                               "have no idea there's a stop-loss claim.",
                       'tip': 'Somebody has ten thousand dollars in medical claims but a hundred thousand '
                              "dollars of prescription claims, and if you're only getting the medical "
                              "claims reporting package over to the stop-loss carrier, they're going to "
                              "have no idea there's a stop-loss claim.",
                       'timestamp': 335,
                       'timestamp_seconds': 335,
                       'timestamp_label': '[00:05:35]',
                       'url': 'https://www.youtube.com/watch?v=AM2DB13I88c&t=335s',
                       'markdown': '[00:05:35](https://www.youtube.com/watch?v=AM2DB13I88c&t=335s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'q36fieahkDs',
                       'title': 'This STUFF Is Complicated. Episode : Stop Loss is a reimbursement.',
                       'channel': 'This STUFF is complicated',
                       'author': 'This STUFF is complicated',
                       'text': 'When I got in the space, nine out of 10 E&O claims came from stop-loss.',
                       'tip': 'When I got in the space, nine out of 10 E&O claims came from stop-loss.',
                       'timestamp': 145,
                       'timestamp_seconds': 145,
                       'timestamp_label': '[00:02:25]',
                       'url': 'https://www.youtube.com/watch?v=q36fieahkDs&t=145s',
                       'markdown': '[00:02:25](https://www.youtube.com/watch?v=q36fieahkDs&t=145s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FPn0kt8qe6U',
                       'title': 'Self-Funding’s Safety Net: Stop-Loss Explained',
                       'channel': 'Roundstone Insurance',
                       'author': 'Roundstone Insurance',
                       'text': "We're going to save about a million dollars; about a million dollars was "
                               'filed to us twice.',
                       'tip': "We're going to save about a million dollars; about a million dollars was "
                              'filed to us twice.',
                       'timestamp': 1350,
                       'timestamp_seconds': 1350,
                       'timestamp_label': '[00:22:30]',
                       'url': 'https://www.youtube.com/watch?v=FPn0kt8qe6U&t=1350s',
                       'markdown': '[00:22:30](https://www.youtube.com/watch?v=FPn0kt8qe6U&t=1350s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7-gc1zHvZbc',
                       'title': 'Video Series #9   Stop Loss - Who Pays the Million-Dollar Claim',
                       'channel': 'The Benefits Group',
                       'author': 'The Benefits Group',
                       'text': "We're paying the claims and then a large claim comes through, and stop "
                               'loss will advance money to that claims account.',
                       'tip': "We're paying the claims and then a large claim comes through, and stop loss "
                              'will advance money to that claims account.',
                       'timestamp': 64,
                       'timestamp_seconds': 64,
                       'timestamp_label': '[00:01:04]',
                       'url': 'https://www.youtube.com/watch?v=7-gc1zHvZbc&t=64s',
                       'markdown': '[00:01:04](https://www.youtube.com/watch?v=7-gc1zHvZbc&t=64s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DHZSiVqJxkY',
                       'title': 'Stop Loss Reinsurance Introductory Course | Learn the Basics of Stop Loss '
                                'Reinsurance',
                       'channel': 'Underwrite University',
                       'author': 'Underwrite University',
                       'text': 'The reinsurer might cover up to 90% of losses over the attachment point '
                               'but only up to a maximum of 150% of premiums.',
                       'tip': 'The reinsurer might cover up to 90% of losses over the attachment point but '
                              'only up to a maximum of 150% of premiums.',
                       'timestamp': 106,
                       'timestamp_seconds': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=DHZSiVqJxkY&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=DHZSiVqJxkY&t=106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'}]}
