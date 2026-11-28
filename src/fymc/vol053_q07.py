from __future__ import annotations

CHAPTER_7 = {'id': 'Q7',
 'chapter_id': 'Q7',
 'chapter_number': 7,
 'question_number': 7,
 'slug': 'rebate-model-mfp-overlap-duplicate-discount-prevention',
 'question_prompt': 'How should a covered entity prepare for the 340B rebate model and Maximum Fair Price '
                    'overlap while preventing Medicaid duplicate discounts on clinic-administered drugs?',
 'kicker': 'Q7 / THE BIG MONEY PLAYBOOKS',
 'title': 'The Rebate Model, MFP Overlap, and Duplicate Discount Prevention',
 'subtitle': 'Approved rebate plans and what happens next, MFP and 340B compliance interaction, rebate '
             'pilot litigation and pause, monthly regulatory news and manufacturer actions, Medicaid '
             'carve-in versus carve-out and state registration, clinic-administered drug documentation and '
             'rebate adaptations, duplicate discount prevention in mixed-use operations, claims capture, '
             'and expense reduction',
 'layout_template': 'thirty_day_roadmap',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one hard fact: the upfront 340B discount is being '
                      'replaced, drug by drug, with a rebate-after-the-fact model that forces covered '
                      'entities to buy at WAC and wait for a check. Katie Lee traces the HRSA pilot from '
                      'its August 1st, 2025 introduction through the December 29th Maine injunction and '
                      "HRSA's December 31st hold, and calls the pause temporary. Anthony Velasquez and "
                      "Lynn Eschenbacher dissect the 64-page notice, HRSA's $34,320 annual covered-entity "
                      'cost estimate, and the 5% denial threshold that can remove a manufacturer. Julie '
                      'Crozier and Amanda Gaddy map the 340B-versus-MFP collision, the 45-day submission '
                      'window, and clawbacks on overpaid rebates. Melissa Bruce and FQHC 340B '
                      'practitioners split on manual versus automated duplicate-discount controls, with '
                      "Bruce reporting nine months to automate a single entity [Katy's 340B Compass — "
                      'LO-OebLQGKs @ 00:08:33], [PharmaForce — kGjQsQtwaho @ 00:11:00], [340B Health — '
                      'x3UKobRcuBU @ 00:20:27]. [PharmaForce — kGjQsQtwaho @ 00:14:27] [DiversifyRx | Dr. '
                      'Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ 00:00:57]',
 'key_metrics': [{'label': "HRSA's annual covered-entity cost estimate for rebate-model compliance",
                  'metric': "HRSA's annual covered-entity cost estimate for rebate-model compliance",
                  'value': '$34,320',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Lynn Eschenbacher reads HRSA's projection of annual covered-entity spend to "
                             "operate under the rebate model; Velasquez responds 'Yeah, no way.'",
                  'source': '[PharmaForce — kGjQsQtwaho @ 00:11:00]'},
                 {'label': 'Share of HRSA-audited entities with duplicate discount findings since 2015',
                  'metric': 'Share of HRSA-audited entities with duplicate discount findings since 2015',
                  'value': '15 to 20%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Melissa Bruce of UNC Health cites the consistent trend of duplicate discount '
                             'findings in HRSA audits as the reason the covered entity owns the control.',
                  'source': '[340B Health — x3UKobRcuBU @ 00:14:11]'},
                 {'label': 'Average reimbursement drop on MFP-priced drugs after January 1st',
                  'metric': 'Average reimbursement drop on MFP-priced drugs after January 1st',
                  'value': 'about 60% lower',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Katie Lee measures how far Maximum Fair Price reimbursement fell versus what '
                             'those same drugs were reimbursed at before January 1st.',
                  'source': "[Katy's 340B Compass — LO-OebLQGKs @ 00:11:44]"},
                 {'label': 'Claim submission window to earn a 340B rebate under the pilot',
                  'metric': 'Claim submission window to earn a 340B rebate under the pilot',
                  'value': '45 days',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Julie Crozier of Secure 340B states the covered entity has this long to '
                             'submit claims or the rebate is forfeited entirely.',
                  'source': '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                            '00:19:08]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The agreement across every operator in this space starts with a single '
                              'structural inversion: the discount that arrived upfront for three decades '
                              'now arrives as a rebate check, and the covered entity floats the cash. '
                              'Jason Mills frames the origin precisely — the statute "doesn\'t '
                              'specifically spell out how those discounts from the 34B program are '
                              'supposed to be recognized," and the program was built on "legislature that '
                              'came out of the \'90s" where entities "just had to say, \'Hey, we\'re '
                              'eligible for a discount\'" [QuicksortRx — fNzQVszwrsE @ 00:01:16]. '
                              'Manufacturers attacked that posture, proposed rebate recognition, and lost '
                              'in court only because they "didn\'t go through HERSA" — the door stayed '
                              'open so long as the model "just has to come from Hersa\'s office" '
                              '[QuicksortRx — fNzQVszwrsE @ 00:02:07]. Katie Lee describes the operational '
                              'consequence bluntly: drugs in scope "will no longer be available at 340B '
                              'pricing in any setting for any payer," and entities "will have to buy those '
                              'drugs at wholesale acquisition cost and then submit prescription and '
                              'medical claims data to a third party, which we all know is Beacon" [Katy\'s '
                              '340B Compass — LO-OebLQGKs @ 00:18:09]. Lynn Eschenbacher calls the '
                              'resulting replenishment float "an enormous burden of work that that we\'ve '
                              'never had to do before" [PharmaForce — kGjQsQtwaho @ 00:12:14].',
                              'Second point of consensus: the scope is narrow today and escalates on a '
                              'published ramp. Mills corrects the interviewer\'s number — "Well, it was '
                              '10. So, they chose 10 drugs" — and notes those 10 were "already chosen from '
                              'the Inflation Reduction Act," selected for "a massive amount of uh fills, '
                              'huge volume, a ton of spend" with "no competitors, no generics" '
                              '[QuicksortRx — fNzQVszwrsE @ 00:02:20], [QuicksortRx — fNzQVszwrsE @ '
                              '00:05:31]. He then maps the escalation: those 10 drugs carry "400 NDC\'s" '
                              'at a new price point, and "2027, 15 more drugs," then "By the way, 2028, 15 '
                              'more drugs are going to be added" [QuicksortRx — fNzQVszwrsE @ 00:19:12]. '
                              'Velasquez and Eschenbacher confirm the same jump from the 2026 list to the '
                              '2026-plus-2027 list, "another 15 products," with advance notice stretched '
                              'from 60 to 90 calendar days and package-or-unit choice collapsed to '
                              'unit-level only [PharmaForce — kGjQsQtwaho @ 00:17:38], [PharmaForce — '
                              'kGjQsQtwaho @ 00:18:16]. Lisa Faast dates the revised pilot at January 1, '
                              '2027 with 10 manufacturers and 21 products including Eliquis, Jardiance, '
                              'Farxiga and Januvia [DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — '
                              'EY5ev5GBroI @ 00:00:37].',
                              'Third, and the point nobody disputes: duplicate discount liability sits on '
                              'the covered entity, and it is the single most audited failure. Melissa '
                              'Bruce states the doctrine — "that responsibility lies within that covered '
                              'entity and not necessarily with the manufacturer or with the State Medicaid '
                              'agency" — and measures the damage: "since 2015 it was very consistent Trend '
                              'that 15 to 20% of entities that were audited by hersa had duplicate '
                              'discount findings" [340B Health — x3UKobRcuBU @ 00:04:29], [340B Health — '
                              'x3UKobRcuBU @ 00:14:11]. The FQHC 340B team defines the trigger as a 340B '
                              'discount taken on a clinic-administered or pharmacy-dispensed drug while '
                              'Medicaid fee-for-service also sought a rebate, and splits the duty by payer '
                              'type: "so fee for service the obligation is on the covered entity or the '
                              'health center to prevent it with Managed Care the obligation is on the '
                              'state to prevent it" [FQHC 340B — nkof2ouFBvo @ 00:06:36]. Felicity '
                              'Homestead names the most common correctable error — PPS-billing health '
                              'centers answering "no" to the Medicaid carve-in question when OPA expects '
                              '"yes," because "what the question is asking is are you using 340b '
                              'medications when you\'re billing Medicaid" [FQHC 340B — f0rwQqc8qzg @ '
                              '00:05:03].'],
               'table': {'caption': 'Baseline prerequisites multiple practitioners agree must exist before '
                                    'touching rebate-model or MFP workflows [340B Health — x3UKobRcuBU @ '
                                    '00:07:09], [FQHC 340B — nkof2ouFBvo @ 00:01:55]',
                         'headers': ['Prerequisite',
                                     'What the practitioner requires',
                                     'Stated consequence of skipping it',
                                     'Expert Source'],
                         'rows': [['Medicaid exclusion file on every 340B ID',
                                   'File must exist for each 340B identifier and child sites from two to '
                                   '100 must operationalize identically, with OPAIS mirroring real '
                                   'operations',
                                   'Manufacturer believes you carve in while you carve out, which is '
                                   'itself a duplicate discount',
                                   '[340B Health — x3UKobRcuBU @ 00:07:09]'],
                                  ['Correct carve-in answer and Medicaid billing numbers on OPAIS',
                                   'Answer the carve-in question correctly and list billing numbers for '
                                   'each state billed, verifying at least a couple times a year if not '
                                   'each quarter',
                                   'Wrong numbers yield at minimum an inaccurate database finding, worst '
                                   'case duplicate discount plus repayment',
                                   '[FQHC 340B — nkof2ouFBvo @ 00:05:11]'],
                                  ['Carve-in versus carve-out decided area by area',
                                   'Know the posture per setting because an entity may carve in just '
                                   'clinics while carving out the entity-owned pharmacy or the opposite',
                                   'Entities wrongly assume not billing Medicaid for the drug exempts them '
                                   'from carving in',
                                   '[FQHC 340B — zUF7U5khw-A @ 00:00:57]'],
                                  ['Auditable clinic-administered drug records',
                                   'Track date dispensed, quantity dispensed, drug dispensed and who '
                                   'ordered it, reconciled at month end to each order at a patient level',
                                   'Biggest issue seen in external audits is failure to maintain auditable '
                                   'procurement-to-dispensation records',
                                   '[FQHC 340B — f0rwQqc8qzg @ 00:01:49]'],
                                  ['Beacon registration and claim submission capability',
                                   'Covered entities must register with Beacon and actually submit claims; '
                                   'pharmacies register with MTF and should also register with Beacon',
                                   'Covered entities that do not register and submit simply lose the '
                                   'rebate',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   '00:17:28]'],
                                  ['Cross-functional governance team convened early',
                                   'Convene pharmacy, operations, finance and legal counsel because if you '
                                   'have seen one covered entity you have seen one covered entity',
                                   'High-level guidance misapplied to a unique entity structure produces '
                                   'the wrong carve decision',
                                   "[Katy's 340B Compass — LO-OebLQGKs @ 00:02:35]"]]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The execution mechanics start with the formula and the clock. Velasquez and '
                              'Eschenbacher state the rebate equals WAC minus the 340B ceiling price, with '
                              'the Beacon channel management website functioning as the source of truth '
                              'including ceiling prices, and transition support running a 15-day grace '
                              'period covering up to two replenished packages [PharmaForce — kGjQsQtwaho @ '
                              '00:19:11], [PharmaForce — kGjQsQtwaho @ 00:18:53]. Julie Crozier adds the '
                              'hard deadline — "They have 45 days to submit these claims in order to to '
                              'receive the rebate" — and the forfeiture rule that a covered entity '
                              'starting February 20 loses every prior claim [DiversifyRx | Dr. Lisa Faast '
                              '- The Pharmacy Badass — EY5ev5GBroI @ 00:19:08]. Lisa Faast times the back '
                              'end at 45 days to submit and 10 days for the manufacturer to pay '
                              '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                              '00:00:57], while Eschenbacher calls that 10-day payment window '
                              'unprecedented across 7,000-plus covered entities [PharmaForce — kGjQsQtwaho '
                              "@ 00:13:11]. America's Essential Hospitals pushed back directly: CEO "
                              'Jennifer Dubilis wrote HRSA administrator Thomas Engels on December 1st '
                              'asking to extend the initial 45-day claim submission window to 90 days '
                              '[340B Report — 3xP3K2VJvYM @ 00:06:17].',
                              'The MFP overlap is where the money actually leaks. Crozier establishes the '
                              'hierarchy: the 340B rebate equals WAC minus 340B and applies across all '
                              'payers, while MFP is Medicare only, so on Medicare top-10 claims "your your '
                              'hospital or clinic partner will get their 340B rebate instead of you '
                              'getting your MFP rebate" [DiversifyRx | Dr. Lisa Faast - The Pharmacy '
                              'Badass — EY5ev5GBroI @ 00:04:03]. She walks the clawback arithmetic exactly '
                              'as the vendor specs read: receive $200 of MFP, and "if your next rebate on '
                              'that on that NDC is $300, they will only send you 100 because they deducted '
                              'the 200 that they quote overpaid you" [DiversifyRx | Dr. Lisa Faast - The '
                              'Pharmacy Badass — EY5ev5GBroI @ 00:11:05]. Velasquez describes the same '
                              'true-up from the covered-entity side — MFP paid via claim adjudication to '
                              'the dispensing pharmacy, the 340B rebate submitted to the covered entity, '
                              'and later 340B identification reducing the next rebate [PharmaForce — '
                              "kGjQsQtwaho @ 00:49:06]. Ted Slafsky's team reports the statutory ceiling "
                              'on stacking: "under the IRA drug makers must offer covered entities the '
                              'lower of the MFP or the 340B ceiling price but not both," with 36 of 89 '
                              'active NDC formulations, about 41%, appearing to have 340B ceiling prices '
                              'below MFP [340B Report — 3xP3K2VJvYM @ 00:14:08], [340B Report — '
                              '3xP3K2VJvYM @ 00:14:27].',
                              'Carve strategy is where practitioners get tactical rather than theoretical. '
                              'Crozier\'s rule is explicit: "But carving everything out is never the first '
                              'option, in my opinion," and the lowest-hanging fruit is carving out '
                              'Medicare top-10 claims only [DiversifyRx | Dr. Lisa Faast - The Pharmacy '
                              'Badass — EY5ev5GBroI @ 00:21:34]. Katie Lee gives two executable options — '
                              'decline MFP rebates on 340B scripts, which requires MTF plus Beacon MFP '
                              'portal access on terms she calls "not great," or exclude MFP-eligible '
                              'scripts from accumulation — and warns that vendors exclude by drug OR '
                              'payer, not payer AND drug, forcing a weekly manual report reversed ahead of '
                              'replenishment because "you need to be ahead of the replenishment" [Katy\'s '
                              "340B Compass — LO-OebLQGKs @ 00:25:41], [Katy's 340B Compass — LO-OebLQGKs "
                              '@ 00:29:55]. Velasquez attacks the blunt instrument directly: TPAs "that '
                              'are going to block globally all IRA NDCs" is "not the right approach" '
                              "[PharmaForce — kGjQsQtwaho @ 00:30:22]. Melissa Bruce's automated build is "
                              'the opposite of blunt — she used the TPA dispensation file, worked with the '
                              'director of revenue cycle, assembled a carve-out list of out-of-state '
                              'Medicaid and third-party billing-service payer names, and "decided we '
                              'wanted to block those list of payers from flowing to the TPA so you know '
                              'stopped 340b accumulations" [340B Health — x3UKobRcuBU @ 00:12:32].'],
               'table': {'caption': 'Street-level unit economics and configuration numbers the speakers '
                                    'actually quoted for rebate-model and MFP execution [PharmaForce — '
                                    'kGjQsQtwaho @ 00:42:05], [DiversifyRx | Dr. Lisa Faast - The Pharmacy '
                                    'Badass — EY5ev5GBroI @ 00:29:39]',
                         'headers': ['Mechanic',
                                     'Exact figure or configuration stated',
                                     'Operator consequence described',
                                     'Expert Source'],
                         'rows': [['Share of total sales exposed by the 2026 drug list',
                                   'About 5.5% of the total sales, which Eschenbacher notes does not '
                                   'one-to-one equate to the dollar impact',
                                   'Sizes the exposure envelope before finance commits float dollars to '
                                   'replenishment',
                                   '[PharmaForce — kGjQsQtwaho @ 00:42:05]'],
                                  ['Claim rejection band modeled under the rebate workflow',
                                   'The model assumes 5 to 15% rejected, with MFP reductions described in '
                                   'the same window as 5 10%',
                                   'Rejection volume drives how many dollars never convert into a rebate '
                                   'check',
                                   '[PharmaForce — kGjQsQtwaho @ 00:43:40]'],
                                  ['Observed MFP claim denial rate reported by operators',
                                   'Some folks are reporting up to 10% or more of those claims being '
                                   'denied',
                                   'Denials concentrate the cash-flow gap the covered entity has to carry',
                                   '[PharmaForce — kGjQsQtwaho @ 00:14:27]'],
                                  ['Denial percentage that can remove a manufacturer',
                                   'Language about a significant percentage of denial above 5% that could '
                                   'trigger the manufacturer being removed',
                                   'Gives covered entities a documented escalation lever against a '
                                   'non-paying manufacturer',
                                   '[PharmaForce — kGjQsQtwaho @ 00:15:58]'],
                                  ['WAC-decline loss on December dispense, January replenish',
                                   'Dispense an item with a WAC of 600 in December replenished in January '
                                   'at 300, a $300 loss',
                                   'Forces clearing accumulators before 2026 and checking will-call '
                                   'inventory',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   '00:29:39]'],
                                  ['Percent-of-paid dispensing fee collapse under MFP',
                                   'A percent-of-paid fee becomes 20% of $150 instead of 20% of the prior '
                                   '$500 paid amount',
                                   'Amanda Gaddy shows contract-pharmacy fee revenue shrinking on the same '
                                   'script',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   '00:24:10]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the operators actually do before January, not after',
                           'body': 'These are the pre-crisis moves the speakers name explicitly: Felicity '
                                   "Homestead's free account-discovery pull, Katie Lee's weekly reversal "
                                   'report ahead of replenishment, and the FQHC 340B rule to decide your '
                                   'tipping point before you are in crisis mode [FQHC 340B — f0rwQqc8qzg @ '
                                   "00:05:37], [Katy's 340B Compass — LO-OebLQGKs @ 00:29:55], [FQHC 340B "
                                   '— sPHigZVKP0M @ 00:11:09].',
                           'items': ['Run a historical purchase account on 340bpvp.com to surface every '
                                     'order placed on 340B clinic accounts leadership did not know '
                                     'existed, then confirm utilizations are consistent with purchases — '
                                     'the free Apexus tool exists so you are not surprised in a HRSA audit '
                                     '[FQHC 340B — f0rwQqc8qzg @ 00:05:37].',
                                     'Pull a wholesaler purchase order history for the past 12 months, '
                                     'request the 340B price paid versus the WAC cost, and cross-reference '
                                     'to units — Michael Gonzalez cut health centers from 150 NDCs to 20 '
                                     'that provide most of the 340B benefit and exposed NDCs where the '
                                     'entity was losing money [FQHC 340B — f0rwQqc8qzg @ 00:03:03].',
                                     'Start your clinic-administered carve-in list with J-code injectables '
                                     'because they are trackable and reportable, then pare down — the '
                                     'common formulary is LARCs, long-acting injectable antipsychotics, '
                                     'HIV treatment and prevention, and substance use treatment drugs '
                                     '[FQHC 340B — sPHigZVKP0M @ 00:09:24].',
                                     'Configure the pharmacy software to add Medicaid modifiers '
                                     'automatically by claim rules and omit them on retail claims instead '
                                     'of relying on per-claim manual entry and staff training, which keeps '
                                     'workflow interruption minimal [FQHC 340B — nkof2ouFBvo @ '
                                     '00:03:53].']},
               'sop_steps': [{'step': 1,
                              'title': 'Fix the Medicaid posture and the exclusion file first',
                              'action': 'Confirm carve-in answer, billing numbers, and exclusion file '
                                        'status per 340B ID and per setting before touching rebate '
                                        'workflows.',
                              'detail': 'Answer the OPAIS carve-in question correctly and list Medicaid '
                                        'billing numbers for each state billed, verifying at least a '
                                        'couple times a year if not each quarter, and keep a written '
                                        'policy on handling 340B/Medicaid claims so the Medicaid exclusion '
                                        'file always reflects your true billing status [FQHC 340B — '
                                        'nkof2ouFBvo @ 00:01:55], [FQHC 340B — zUF7U5khw-A @ 00:02:09].'},
                             {'step': 2,
                              'title': 'Size the exposure drug by drug, NDC by NDC',
                              'action': 'Enumerate every strength and presentation of the in-scope drugs '
                                        'and apply rebate exposure logic to current pricing.',
                              'detail': 'Jason Mills identified the 10 listed medications, broke out every '
                                        'strength and presentation because each presentation has its own '
                                        'NDC, pulled the NDC list from the HRSA website, applied rebate '
                                        'model exposure logic, and produced a report using current WAC and '
                                        '340B numbers showing the amount the hospital will be expected to '
                                        'incur while waiting for the next check [QuicksortRx — fNzQVszwrsE '
                                        '@ 00:10:54], [QuicksortRx — fNzQVszwrsE @ 00:13:09].'},
                             {'step': 3,
                              'title': 'Choose the narrowest carve, not the global block',
                              'action': 'Carve out Medicare top-10 claims only rather than blocking all '
                                        'in-scope NDCs for all payers.',
                              'detail': "Julie Crozier's position is that carving everything out is never "
                                        'the first option and the lowest-hanging fruit is carving out '
                                        'Medicare top-10 claims only, while Velasquez warns that '
                                        'third-party administrators planning to block globally all IRA '
                                        'NDCs is not the right approach [DiversifyRx | Dr. Lisa Faast - '
                                        'The Pharmacy Badass — EY5ev5GBroI @ 00:21:34], [PharmaForce — '
                                        'kGjQsQtwaho @ 00:30:22].'},
                             {'step': 4,
                              'title': 'Build the weekly reversal loop and the automated payer block',
                              'action': 'Run a manual exclusion report weekly and reverse before '
                                        'replenishment, then automate payer blocking at the TPA feed.',
                              'detail': 'Katie Lee runs a weekly manual report and reverses claims because '
                                        'vendors exclude by drug OR payer rather than payer AND drug, and '
                                        'you need to be ahead of the replenishment; Melissa Bruce '
                                        'automated the equivalent by using the TPA dispensation file with '
                                        'the director of revenue cycle to block a list of payers from '
                                        "flowing to the TPA and stop 340B accumulations [Katy's 340B "
                                        'Compass — LO-OebLQGKs @ 00:29:55], [340B Health — x3UKobRcuBU @ '
                                        '00:12:32].'}]},
              {'title': 'Where Practitioners Disagree & Alternative Playbooks',
               'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split among operators is how wide to swing the carve-out '
                              'hammer when both rebate streams land on the same molecule. Julie Crozier '
                              'and Amanda Gaddy of Secure 340B teach the narrow cut first, pointing '
                              'independents toward Medicare top-10 claims as the lowest-hanging fruit, and '
                              'Crozier states flatly that carving everything out is never the first option '
                              'in her opinion [DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — '
                              'EY5ev5GBroI @ 00:21:34]. Katie Lee of Virtue 340B runs the opposite math: '
                              'once reimbursement on the negotiated list landed about 60% lower than those '
                              'drugs were reimbursed at before January 1st, she tells entities it is '
                              "probably best to just carve those out of the 340B program [Katy's 340B "
                              'Compass — LO-OebLQGKs @ 00:11:44]. Anthony Velasquez sits between them, '
                              'reporting that some third-party administrators intend to block all IRA NDCs '
                              'globally and saying plainly that this is not the right approach '
                              '[PharmaForce — kGjQsQtwaho @ 00:30:22]. Melissa Bruce of UNC Health treats '
                              'a total carve-out as a temporary instrument rather than a destination, a '
                              'deliberate trade of program savings for program compliance while automated '
                              'payer blocking gets built [340B Health — x3UKobRcuBU @ 00:10:36]. The '
                              'practical dividing line here is vendor capability, not doctrine.',
                              'Fee renegotiation is where these practitioners openly refuse to agree with '
                              'each other. Amanda Gaddy shows independents that percent-of-paid contracts '
                              'now sit on a collapsed base, since a claim paid $500 in December pays MFP '
                              'at 150, and 20% of paid moves down with it [DiversifyRx | Dr. Lisa Faast - '
                              'The Pharmacy Badass — EY5ev5GBroI @ 00:24:25]. Pressed for the number '
                              'owners should demand, she declines to give one, because nobody can see the '
                              'WAC or the 340B price yet and whenever the WAC comes down the 340B price '
                              'goes up; Julie Crozier agrees, saying she is hesitant to recommend a '
                              'dispense fee renegotiation at this point [DiversifyRx | Dr. Lisa Faast - '
                              'The Pharmacy Badass — EY5ev5GBroI @ 00:31:58]. Velasquez attacks the same '
                              'problem from the covered entity side, insisting there is no standard for '
                              'what a fair dispensing fee is and that the only defensible move is '
                              'computing a true net profit per pharmacy holistically [PharmaForce — '
                              'hrsyJGd0IEk @ 00:12:08]. He discovered about 50% of the 35 contract '
                              'pharmacies in his own network were not truly profitable and were adding '
                              'compliance risk to the covered entity without the reward to go with it '
                              '[PharmaForce — hrsyJGd0IEk @ 00:04:13].',
                              'Whether any of this actually goes live is the second live argument. A '
                              'PharmaForce audience split 48% probably but expect changes, 20% yes '
                              'absolutely, and 16% it will not happen, and Lynn Eschenbacher called the '
                              'optimism wishful thinking [PharmaForce — kGjQsQtwaho @ 00:03:02]. Jason '
                              'Mills puts the odds at almost certainly, then undercuts the design itself: '
                              'this is not a true pilot, because the selected products are used almost '
                              'exclusively in the retail and specialty outpatient space rather than '
                              'infusion or inpatient settings [QuicksortRx — fNzQVszwrsE @ 00:05:14]. He '
                              'also stresses the operative word, voluntary, noting there is nothing '
                              'compelling the manufacturers of these 10 drugs to actually produce a pilot '
                              'program [QuicksortRx — fNzQVszwrsE @ 00:14:58]. Katie Lee refuses to let '
                              'anyone read the litigation hold as a reprieve, telling entities this is a '
                              'pause and it is temporary, and that build work should continue through it '
                              "[Katy's 340B Compass — LO-OebLQGKs @ 00:33:26]. None of them argue the "
                              'mechanics are settled. The fault line is operational: staff and integrate '
                              'now against a model that may be revised, or hold spend until the appeal '
                              'resolves and risk being the entity that cannot submit on day one.'],
               'key_metrics': [{'label': 'MFP reimbursement drop versus pre-January rates',
                                'metric': 'MFP reimbursement drop versus pre-January rates',
                                'value': 'about 60% lower',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Katie Lee's reason some entities carve the negotiated drugs "
                                           'out of 340B entirely instead of chasing the rebate.',
                                'source': "[Katy's 340B Compass — LO-OebLQGKs @ 00:11:44]"},
                               {'label': 'In-scope NDC formulations with 340B ceiling below MFP',
                                'metric': 'In-scope NDC formulations with 340B ceiling below MFP',
                                'value': '36 of 89 NDC formulations, about 41%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': '340B Report editors on why the lower-of comparison, not a '
                                           'blanket carve-out, drives the decision.',
                                'source': '[340B Report — 3xP3K2VJvYM @ 00:14:27]'},
                               {'label': 'Minimum net savings floor per contract pharmacy',
                                'metric': 'Minimum net savings floor per contract pharmacy',
                                'value': '$2,500',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Velasquez's committee-approved threshold an individual "
                                           'contract pharmacy had to project before staying in the '
                                           'network.',
                                'source': '[PharmaForce — hrsyJGd0IEk @ 00:06:04]'}],
               'sop_steps': [{'step': 'Map where the two discounts collide',
                              'detail': 'Pull the negotiated-drug NDC list and confirm there is no 340B '
                                        'price in the catalog for any NDC of those drugs, because WAC is '
                                        'what loads at Cardinal, AmerisourceBergen and McKesson '
                                        '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI '
                                        '@ 00:04:25].'},
                             {'step': 'Take the narrow carve-out first',
                              'detail': 'Start by carving out Medicare top-10 claims only, then confirm '
                                        'the TPA can actually carve out by NDC and by payer, plus '
                                        'reconciliation and impact analyses [DiversifyRx | Dr. Lisa Faast '
                                        '- The Pharmacy Badass — EY5ev5GBroI @ 00:22:15].'},
                             {'step': 'Price the exposure before it hits the ledger',
                              'detail': 'Apply rebate model exposure logic to every strength and '
                                        'presentation NDC, then use current WAC and 340B numbers to size '
                                        'the funds to hold in arrears [QuicksortRx — fNzQVszwrsE @ '
                                        '00:13:25].'},
                             {'step': 'Set the clinic-administered tipping point in advance',
                              'detail': 'Begin with the J-code injectables because they are trackable '
                                        '[FQHC 340B — sPHigZVKP0M @ 00:09:24], and decide the '
                                        'build-versus-buy tipping point before you are in crisis mode '
                                        '[FQHC 340B — sPHigZVKP0M @ 00:11:09].'}],
               'table': {'caption': 'Side-by-side playbooks where these operators take opposite routes on '
                                    'the same overlap problem [DiversifyRx | Dr. Lisa Faast - The Pharmacy '
                                    'Badass — EY5ev5GBroI @ 00:21:34]',
                         'headers': ['Decision Point',
                                     'Playbook A As Taught',
                                     'Playbook B Counter-Approach',
                                     'Reported Trade-Off',
                                     'Expert Source'],
                         'rows': [['Breadth of the 340B carve-out',
                                   'Carve out Medicare top-10 claims only as the first move',
                                   'Carve the negotiated drugs out of the 340B program entirely',
                                   'Keeps non-Medicare value in play versus killing overlap exposure '
                                   'immediately',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   "00:21:34] and [Katy's 340B Compass — LO-OebLQGKs @ 00:12:54]"],
                                  ['Third-party administrator blocking logic',
                                   'Block all IRA NDCs globally across the entire program',
                                   'Keep drug plus payer logic so eligible claims still accumulate',
                                   'Velasquez reports global blocking is not the right approach for '
                                   'entities',
                                   '[PharmaForce — kGjQsQtwaho @ 00:30:22]'],
                                  ['Timing of dispensing fee renegotiation',
                                   'Renegotiate percent-of-paid fees now before the paid base collapses',
                                   'Wait until real WAC and 340B prices are actually visible',
                                   'Gaddy notes whenever the WAC comes down, the 340B price goes up',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   '00:31:58]'],
                                  ['Clinic-administered purchasing posture',
                                   'Buy clinic-administered drugs outside 340B and avoid the tracking '
                                   'build',
                                   'Keep trackable J-code injectables on 340B and pare the rest',
                                   'Sometimes it is not worth the savings if it is only a dollar per '
                                   'bottle',
                                   '[FQHC 340B — sPHigZVKP0M @ 00:06:48]'],
                                  ['Duplicate discount prevention method',
                                   'Manual cadence checks run by the Excel-savvy staff who get promoted',
                                   'Automated payer blocking inside the TPA dispensation feed',
                                   'Weekly manual review becomes cumbersome; one entity took 9 months to '
                                   'automate',
                                   '[340B Health — x3UKobRcuBU @ 00:20:27]'],
                                  ['Medicaid carve-in answer on OPAIS',
                                   'Answer no because PPS bundles the drug inside the visit payment',
                                   'Answer yes because 340B medications are used when billing Medicaid',
                                   'The Office of Pharmacy Affairs expects yes; the wrong answer is easily '
                                   'corrected',
                                   '[FQHC 340B — f0rwQqc8qzg @ 00:05:03]']]}},
              {'title': 'Firsthand Failure Modes, Traps & Economics Checks',
               'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The audit record is unambiguous about where entities actually fail. Melissa '
                              'Bruce reports that since 2015 it was a very consistent trend that 15 to 20% '
                              'of entities audited by HRSA had duplicate discount findings [340B Health — '
                              'x3UKobRcuBU @ 00:14:11]. Her definition of the trap is mechanical rather '
                              'than moral: if you are carving out but the manufacturer thinks you are '
                              'carving in, that is a duplicate discount regardless of intent [340B Health '
                              '— x3UKobRcuBU @ 00:10:06]. The health center version of the failure starts '
                              'upstream of the pharmacy entirely, because if the wrong Medicaid billing '
                              'numbers are listed you will at minimum get an inaccurate database finding, '
                              'and the worst case runs through a duplicate discount, a corrective action '
                              'plan, and repayment to manufacturers or the state Medicaid agency [FQHC '
                              '340B — nkof2ouFBvo @ 00:05:11]. Entities also assume that not billing '
                              'Medicaid for the drug exempts them, when the operating rule is that if your '
                              'entity chooses to use 340B drugs for Medicaid fee-for-service patients, you '
                              'must carve in, which is why compliance, billing and pharmacy teams have to '
                              'work the same list together [FQHC 340B — zUF7U5khw-A @ 00:01:15]. The '
                              'finding lands on the entity, not the vendor.',
                              'The economics checks these practitioners run on the rebate model are '
                              'unsentimental. HRSA projected covered entities will spend annually $34,320 '
                              "to operate it, Velasquez's answer was a flat 'Yeah, no way,' and entity "
                              'comments described needing one to two FTEs, system integrations and '
                              'manufacturer-specific formats before a single dollar comes back, on top of '
                              'fronting the replenishment cost themselves [PharmaForce — kGjQsQtwaho @ '
                              '00:11:00]. Denial exposure compounds that spend, with some folks reporting '
                              'up to 10% or more of those claims being denied, which converts an expected '
                              'discount into a receivable of unknown age [PharmaForce — kGjQsQtwaho @ '
                              '00:14:27]. The only counterweight Eschenbacher finds in the notice is '
                              'language tying a significant percentage of denial above 5% to a '
                              'manufacturer being removed from the model [PharmaForce — kGjQsQtwaho @ '
                              "00:15:58]. Crozier's clawback walkthrough shows the same drain on the "
                              'pharmacy side: take $200 of MFP, and when the next rebate on that NDC is '
                              '$300 they send only 100, because they deducted the 200 they say they '
                              'overpaid you [DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — '
                              'EY5ev5GBroI @ 00:11:05]. Both numbers belong in the model before anyone '
                              'signs a replenishment plan.',
                              'Documentation is where clinic-administered 340B quietly dies. Logan, a '
                              'pharmacy services consultant with over 13 years of pharmacy experience, '
                              'says FQHC medical records are not up to the task and that the methods '
                              'actually in use, paper logs, Excel spreadsheets, or purchasing additional '
                              'software, earn one verdict: none of this is truly ideal for the task [FQHC '
                              '340B — f0rwQqc8qzg @ 00:07:23]. The stakes are not confined to the clinic, '
                              'because if an entity does not submit those claims it may be at risk of '
                              'losing its 340B pricing not only for clinic-administered drugs, but '
                              'entity-owned pharmacy drugs and contract pharmacy drugs [FQHC 340B — '
                              'sPHigZVKP0M @ 00:04:46]. Reactive formulary churn is its own failure mode, '
                              'with organizations changing formulary for the rebate model and then '
                              'flipping back when it was withdrawn, which is neither sustainable nor good '
                              'for patients [FQHC 340B — sPHigZVKP0M @ 00:10:16]. Every automation carries '
                              "a maintenance tax too, which is why Bruce's verdict after building payer "
                              'blocking is that it is not a set it and forget it process, maintenance is '
                              'key [340B Health — x3UKobRcuBU @ 00:18:28]. Operators who skip that tax '
                              'inherit the finding later.'],
               'key_metrics': [{'label': 'HRSA-audited entities with duplicate discount findings',
                                'metric': 'HRSA-audited entities with duplicate discount findings',
                                'value': '15 to 20%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Bruce's consistent trend since 2015 across entities audited by "
                                           'HRSA.',
                                'source': '[340B Health — x3UKobRcuBU @ 00:14:11]'},
                               {'label': 'HRSA projected annual covered entity cost to run the model',
                                'metric': 'HRSA projected annual covered entity cost to run the model',
                                'value': '$34,320',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The projection Velasquez rejected outright while entities '
                                           'described needing one to two FTEs.',
                                'source': '[PharmaForce — kGjQsQtwaho @ 00:11:00]'},
                               {'label': 'Reported denial rate on submitted claims',
                                'metric': 'Reported denial rate on submitted claims',
                                'value': 'up to 10% or more',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Eschenbacher on what operators are seeing already, before '
                                           'rebate volume scales.',
                                'source': '[PharmaForce — kGjQsQtwaho @ 00:14:27]'},
                               {'label': 'Time to automate duplicate discount prevention at one entity',
                                'metric': 'Time to automate duplicate discount prevention at one entity',
                                'value': '9 months',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Bruce's own build timeline for a single covered entity inside "
                                           'a 10-entity system.',
                                'source': '[340B Health — x3UKobRcuBU @ 00:20:27]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Gates Before The First Rebate Claim Leaves Your Building',
                           'body': 'These are the four places practitioners say programs break, and each '
                                   'one has to be cleared ahead of the replenishment cycle rather than '
                                   "after it [Katy's 340B Compass — LO-OebLQGKs @ 00:29:55]. [340B Health "
                                   '— x3UKobRcuBU @ 00:20:27]',
                           'items': ['There is currently no automated mechanism to flag 340B status to '
                                     'prevent the MFP rebates, so the weekly manual report and the '
                                     "reversal have to exist as a named job [Katy's 340B Compass — "
                                     'LO-OebLQGKs @ 00:26:56].',
                                     'Register and submit inside the window: entities have 45 days to '
                                     'submit these claims to receive the rebate, and a covered entity that '
                                     'starts on February 20 forfeits everything written before it '
                                     '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                     '00:19:08].',
                                     'Budget for rejection, because some folks are reporting up to 10% or '
                                     'more of those claims being denied and the cash was already fronted '
                                     'at WAC [PharmaForce — kGjQsQtwaho @ 00:14:27].',
                                     'Keep updated carve-out lists with the contract pharmacies and the '
                                     'TPA, run internal audits across pharmacy, billing and TPA systems, '
                                     'and make sure the Medicaid exclusion file always reflects your true '
                                     'billing status [FQHC 340B — zUF7U5khw-A @ 00:02:09].']},
               'table': {'caption': 'Firsthand failure modes and the economics check each practitioner ran '
                                    'afterward [PharmaForce — hrsyJGd0IEk @ 00:18:19]',
                         'headers': ['Failure Mode',
                                     'What Broke In Practice',
                                     'Economics Or Audit Check Applied',
                                     'Expert Source'],
                         'rows': [['Unknown third-party administrator fee stack',
                                   'More than 50 percent of the time customers cannot say what they pay '
                                   'their TPA',
                                   'Hold a working session to establish the true fees of the 340B program',
                                   '[PharmaForce — hrsyJGd0IEk @ 00:07:05]'],
                                  ['WAC pricing loaded onto a 340B contract',
                                   'Wholesalers were overcharging and covered entities were quietly '
                                   'overpaying invoices',
                                   'Sample invoices before payment; exposure reached hundreds of thousands '
                                   'of dollars',
                                   '[PharmaForce — hrsyJGd0IEk @ 00:18:19]'],
                                  ['Year-end WAC to replenishment price inversion',
                                   'Item dispensed at a WAC of 600 in December was replenished in January '
                                   'at 300',
                                   'Clear accumulators early and order the top 10 straight onto the 340B '
                                   'account',
                                   '[DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ '
                                   '00:29:39]'],
                                  ['Scripts walking to blocked outside pharmacies',
                                   '432 blocked scripts equaled $58,881 of lost revenue and only a 13% '
                                   'capture rate',
                                   'Call the patient, offer the in-house fill with delivery, then stock '
                                   'and refill it',
                                   '[Scribe - X — B7J9gCj8ZHk @ 00:28:54]'],
                                  ['MFP paid first, 340B identified later',
                                   'The dispensing pharmacy already took MFP through claim adjudication',
                                   'A true-up reduces the next 340B rebate on that same NDC',
                                   '[PharmaForce — kGjQsQtwaho @ 00:49:27]'],
                                  ['Managed care treated like fee-for-service',
                                   'Entities applied the fee-for-service exclusion file logic to numerous '
                                   'PBM plans',
                                   'Review 100% of contract pharmacy claims monthly for Medicaid '
                                   'fee-for-service and MCO',
                                   '[FQHC 340B — nkof2ouFBvo @ 00:08:47]']]}}],
 'pull_quote': "This is a pause. This is temporary. [Katy's 340B Compass — LO-OebLQGKs @ 00:33:26]",
 'diagram_id': 'diag-01',
 'action_checklist': ['Work with the wholesaler for a purchase order history covering the past 12 months '
                      '[FQHC 340B — f0rwQqc8qzg @ 00:02:32], then cut the clinic-administered list from '
                      '150 NDCs down to the 20 that provide most of the 340B benefit [FQHC 340B — '
                      'f0rwQqc8qzg @ 00:03:03].',
                      'Review 100% of contract pharmacy claims monthly for Medicaid fee-for-service and '
                      'MCO, reverse the hits with the TPA, and block those plans going forward [FQHC 340B '
                      '— nkof2ouFBvo @ 00:08:47].',
                      'Verify the OPAIS carve-in answer and the Medicaid billing numbers at least a couple '
                      'times a year, if not each quarter, so the database matches how you actually bill '
                      '[FQHC 340B — nkof2ouFBvo @ 00:01:55].',
                      'Register the covered entity with Beacon and submit claims inside the 45 days '
                      'allowed, because a late start forfeits the earlier claims entirely [DiversifyRx | '
                      'Dr. Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ 00:19:08].',
                      'Run rebate model exposure logic across every presentation NDC, use current WAC and '
                      '340B numbers to size the funds to hold in arrears, and take that figure to '
                      'financial leadership [QuicksortRx — fNzQVszwrsE @ 00:13:25].',
                      'Build the weekly manual report of MFP-eligible scripts and reverse them ahead of '
                      "the replenishment, since there is no automated 340B flag to lean on [Katy's 340B "
                      'Compass — LO-OebLQGKs @ 00:29:37].'],
 'statutory_citations': [{'title': "Katy's 340B Compass — Ep 11 - MFP + 340B Compliance in 2026: Duplicate "
                                   'Discount Risk, Rebate Pilot Pause & What’s Next [00:26:56]',
                          'url': 'https://www.youtube.com/watch?v=LO-OebLQGKs&t=1616s',
                          'relevance': 'Primary practitioner testimony on the absence of any automated '
                                       'mechanism to flag 340B status and prevent MFP rebate overlap.'},
                         {'title': '340B Health — How To Prevent 340B Duplicate Discounts [00:14:11]',
                          'url': 'https://www.youtube.com/watch?v=x3UKobRcuBU&t=851s',
                          'relevance': 'Primary practitioner testimony on the consistent share of '
                                       'HRSA-audited entities carrying duplicate discount findings.'},
                         {'title': 'PharmaForce — The 340B Rebate Model Is Officially Moving Forward. What '
                                   'Happens Next? [00:11:00]',
                          'url': 'https://www.youtube.com/watch?v=kGjQsQtwaho&t=660s',
                          'relevance': 'Primary practitioner testimony on the projected annual covered '
                                       'entity cost of operating the rebate model and the staffing reality '
                                       'behind it.'},
                         {'title': 'DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — 340B and MFP '
                                   'Rebates Explained for Independent Pharmacies | Independent Pharmacy '
                                   'Owners [00:11:05]',
                          'url': 'https://www.youtube.com/watch?v=EY5ev5GBroI&t=665s',
                          'relevance': 'Primary practitioner testimony on MFP clawback mechanics when a '
                                       '340B rebate follows an MFP payment on the same NDC.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'hrsyJGd0IEk',
                       'title': '340B Webinar - Reduce Your 340B Program Expenses in 30 Minutes',
                       'channel': 'PharmaForce',
                       'author': 'PharmaForce',
                       'text': 'it was twenty five hundred dollars the individual contract Pharmacy had to '
                               'uh project a net savings a true net profit of twenty five hundred dollars '
                               'or over.',
                       'tip': 'it was twenty five hundred dollars the individual contract Pharmacy had to '
                              'uh project a net savings a true net profit of twenty five hundred dollars '
                              'or over.',
                       'timestamp': 364,
                       'timestamp_seconds': 364,
                       'timestamp_label': '[00:06:04]',
                       'url': 'https://www.youtube.com/watch?v=hrsyJGd0IEk&t=364s',
                       'markdown': '[00:06:04](https://www.youtube.com/watch?v=hrsyJGd0IEk&t=364s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hrsyJGd0IEk',
                       'title': '340B Webinar - Reduce Your 340B Program Expenses in 30 Minutes',
                       'channel': 'PharmaForce',
                       'author': 'PharmaForce',
                       'text': 'that can lead to hundreds of thousands of dollars of purchasing um uh '
                               'inappropriately more expensive than than you were entitled to.',
                       'tip': 'that can lead to hundreds of thousands of dollars of purchasing um uh '
                              'inappropriately more expensive than than you were entitled to.',
                       'timestamp': 1099,
                       'timestamp_seconds': 1099,
                       'timestamp_label': '[00:18:19]',
                       'url': 'https://www.youtube.com/watch?v=hrsyJGd0IEk&t=1099s',
                       'markdown': '[00:18:19](https://www.youtube.com/watch?v=hrsyJGd0IEk&t=1099s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EY5ev5GBroI',
                       'title': '340B and MFP Rebates Explained for Independent Pharmacies | Independent '
                                'Pharmacy Owners',
                       'channel': 'DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass',
                       'author': 'DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass',
                       'text': 'But carving everything out is never the first option, in my opinion.',
                       'tip': 'But carving everything out is never the first option, in my opinion.',
                       'timestamp': 1294,
                       'timestamp_seconds': 1294,
                       'timestamp_label': '[00:21:34]',
                       'url': 'https://www.youtube.com/watch?v=EY5ev5GBroI&t=1294s',
                       'markdown': '[00:21:34](https://www.youtube.com/watch?v=EY5ev5GBroI&t=1294s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EY5ev5GBroI',
                       'title': '340B and MFP Rebates Explained for Independent Pharmacies | Independent '
                                'Pharmacy Owners',
                       'channel': 'DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass',
                       'author': 'DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass',
                       'text': "What they'll do is, if your next rebate on that on that NDC is $300, they "
                               'will only send you 100 because they deducted the 200 that they quote '
                               'overpaid you.',
                       'tip': "What they'll do is, if your next rebate on that on that NDC is $300, they "
                              'will only send you 100 because they deducted the 200 that they quote '
                              'overpaid you.',
                       'timestamp': 665,
                       'timestamp_seconds': 665,
                       'timestamp_label': '[00:11:05]',
                       'url': 'https://www.youtube.com/watch?v=EY5ev5GBroI&t=665s',
                       'markdown': '[00:11:05](https://www.youtube.com/watch?v=EY5ev5GBroI&t=665s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kGjQsQtwaho',
                       'title': 'The 340B Rebate Model Is Officially Moving Forward. What Happens Next?',
                       'channel': 'PharmaForce',
                       'author': 'PharmaForce',
                       'text': 'But HERSA says their projections is that they estimate covered entities '
                               'will spend annually $34,320.',
                       'tip': 'But HERSA says their projections is that they estimate covered entities '
                              'will spend annually $34,320.',
                       'timestamp': 660,
                       'timestamp_seconds': 660,
                       'timestamp_label': '[00:11:00]',
                       'url': 'https://www.youtube.com/watch?v=kGjQsQtwaho&t=660s',
                       'markdown': '[00:11:00](https://www.youtube.com/watch?v=kGjQsQtwaho&t=660s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kGjQsQtwaho',
                       'title': 'The 340B Rebate Model Is Officially Moving Forward. What Happens Next?',
                       'channel': 'PharmaForce',
                       'author': 'PharmaForce',
                       'text': "But there's also this language about a percentage of denial that if HERSA "
                               'finds that a manufacturer is leading to a significant percentage of denial '
                               'above 5% that it could trigger the manufacturer being removed um which '
                               'which is really interesting.',
                       'tip': "But there's also this language about a percentage of denial that if HERSA "
                              'finds that a manufacturer is leading to a significant percentage of denial '
                              'above 5% that it could trigger the manufacturer being removed um which '
                              'which is really interesting.',
                       'timestamp': 958,
                       'timestamp_seconds': 958,
                       'timestamp_label': '[00:15:58]',
                       'url': 'https://www.youtube.com/watch?v=kGjQsQtwaho&t=958s',
                       'markdown': '[00:15:58](https://www.youtube.com/watch?v=kGjQsQtwaho&t=958s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'B7J9gCj8ZHk',
                       'title': '340B: What FQHCs Leave on the Table and How to Capture It | Scribe-X Live '
                                'Webinar Series',
                       'channel': 'Scribe - X',
                       'author': 'Scribe - X',
                       'text': 'But I would say anything over 40% is healthy.',
                       'tip': 'But I would say anything over 40% is healthy.',
                       'timestamp': 1849,
                       'timestamp_seconds': 1849,
                       'timestamp_label': '[00:30:49]',
                       'url': 'https://www.youtube.com/watch?v=B7J9gCj8ZHk&t=1849s',
                       'markdown': '[00:30:49](https://www.youtube.com/watch?v=B7J9gCj8ZHk&t=1849s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'f0rwQqc8qzg',
                       'title': 'Three Things To Consider When Administering 340B Clinic-Administered '
                                'Drugs',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': "and so we've we've helped several Health Centers bring that list down from "
                               "150 ndc's to 20 that make sense and provide most of the 340b benefit.",
                       'tip': "and so we've we've helped several Health Centers bring that list down from "
                              "150 ndc's to 20 that make sense and provide most of the 340b benefit.",
                       'timestamp': 183,
                       'timestamp_seconds': 183,
                       'timestamp_label': '[00:03:03]',
                       'url': 'https://www.youtube.com/watch?v=f0rwQqc8qzg&t=183s',
                       'markdown': '[00:03:03](https://www.youtube.com/watch?v=f0rwQqc8qzg&t=183s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'sPHigZVKP0M',
                       'title': 'How Health Centers Document Clinic Administered Drugs and Potential '
                                'Rebate Adaptations',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': "If they don't submit those claims, they may be at risk of losing their "
                               '340B pricing, not only for clinic-administered drugs, but entity-owned '
                               'pharmacy drugs, contract pharmacy drugs.',
                       'tip': "If they don't submit those claims, they may be at risk of losing their 340B "
                              'pricing, not only for clinic-administered drugs, but entity-owned pharmacy '
                              'drugs, contract pharmacy drugs.',
                       'timestamp': 286,
                       'timestamp_seconds': 286,
                       'timestamp_label': '[00:04:46]',
                       'url': 'https://www.youtube.com/watch?v=sPHigZVKP0M&t=286s',
                       'markdown': '[00:04:46](https://www.youtube.com/watch?v=sPHigZVKP0M&t=286s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'zUF7U5khw-A',
                       'title': '340B and Medicaid: What FQHCs Need to Know to Stay Compliant',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'However, if your entity chooses to use 34B drugs for Medicaid fee for '
                               'service patients, you must carve in.',
                       'tip': 'However, if your entity chooses to use 34B drugs for Medicaid fee for '
                              'service patients, you must carve in.',
                       'timestamp': 75,
                       'timestamp_seconds': 75,
                       'timestamp_label': '[00:01:15]',
                       'url': 'https://www.youtube.com/watch?v=zUF7U5khw-A&t=75s',
                       'markdown': '[00:01:15](https://www.youtube.com/watch?v=zUF7U5khw-A&t=75s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eR74a6iZvtQ',
                       'title': 'May 340B Program News & Regulatory Updates 2026',
                       'channel': '340B Program',
                       'author': '340B Program',
                       'text': 'This is the May 340B program news and regulatory update for 2026.',
                       'tip': 'This is the May 340B program news and regulatory update for 2026.',
                       'timestamp': 30,
                       'timestamp_seconds': 30,
                       'timestamp_label': '[00:00:30]',
                       'url': 'https://www.youtube.com/watch?v=eR74a6iZvtQ&t=30s',
                       'markdown': '[00:00:30](https://www.youtube.com/watch?v=eR74a6iZvtQ&t=30s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3pNyiuwM5L8',
                       'title': 'January 340B Program News & Regulatory Updates 2026',
                       'channel': '340B Program',
                       'author': '340B Program',
                       'text': 'This is the January 340B program news and regulatory update for 2026.',
                       'tip': 'This is the January 340B program news and regulatory update for 2026.',
                       'timestamp': 25,
                       'timestamp_seconds': 25,
                       'timestamp_label': '[00:00:25]',
                       'url': 'https://www.youtube.com/watch?v=3pNyiuwM5L8&t=25s',
                       'markdown': '[00:00:25](https://www.youtube.com/watch?v=3pNyiuwM5L8&t=25s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'd-c_RGchYw8',
                       'title': 'Episode 48: Approved 340B Rebate Plans, PhRMA’s New CEO, Child Site '
                                'Litigation and State Updates',
                       'channel': '340B Report',
                       'author': '340B Report',
                       'text': 'This episode covers approved 340B rebate plans, child site litigation, and '
                               'state updates.',
                       'tip': 'This episode covers approved 340B rebate plans, child site litigation, and '
                              'state updates.',
                       'timestamp': 60,
                       'timestamp_seconds': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=d-c_RGchYw8&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=d-c_RGchYw8&t=60s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HsOnHUPlWl4',
                       'title': 'The Mistake That Breaks 340B Compliance: Duplicate Discount Prevention | '
                                'Vinson Tran',
                       'channel': '340B Pulse by NorthArc Health',
                       'author': '340B Pulse by NorthArc Health',
                       'text': 'Duplicate discount prevention is the mistake that breaks 340B compliance.',
                       'tip': 'Duplicate discount prevention is the mistake that breaks 340B compliance.',
                       'timestamp': 120,
                       'timestamp_seconds': 120,
                       'timestamp_label': '[00:02:00]',
                       'url': 'https://www.youtube.com/watch?v=HsOnHUPlWl4&t=120s',
                       'markdown': '[00:02:00](https://www.youtube.com/watch?v=HsOnHUPlWl4&t=120s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LO-OebLQGKs',
                       'title': 'Ep 11 - MFP + 340B Compliance in 2026: Duplicate Discount Risk, Rebate '
                                'Pilot Pause & What’s Next',
                       'channel': "Katy's 340B Compass",
                       'author': "Katy's 340B Compass",
                       'text': "And on average, it's about 60% lower than those drugs were reimbursed at, "
                               'you know, before January 1st.',
                       'tip': "And on average, it's about 60% lower than those drugs were reimbursed at, "
                              'you know, before January 1st.',
                       'timestamp': 704,
                       'timestamp_seconds': 704,
                       'timestamp_label': '[00:11:44]',
                       'url': 'https://www.youtube.com/watch?v=LO-OebLQGKs&t=704s',
                       'markdown': '[00:11:44](https://www.youtube.com/watch?v=LO-OebLQGKs&t=704s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LO-OebLQGKs',
                       'title': 'Ep 11 - MFP + 340B Compliance in 2026: Duplicate Discount Risk, Rebate '
                                'Pilot Pause & What’s Next',
                       'channel': "Katy's 340B Compass",
                       'author': "Katy's 340B Compass",
                       'text': 'But currently there is no automated mechanism to flag 34B status to '
                               'prevent the MFP rebates.',
                       'tip': 'But currently there is no automated mechanism to flag 34B status to prevent '
                              'the MFP rebates.',
                       'timestamp': 1616,
                       'timestamp_seconds': 1616,
                       'timestamp_label': '[00:26:56]',
                       'url': 'https://www.youtube.com/watch?v=LO-OebLQGKs&t=1616s',
                       'markdown': '[00:26:56](https://www.youtube.com/watch?v=LO-OebLQGKs&t=1616s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'x3UKobRcuBU',
                       'title': 'How To Prevent 340B Duplicate Discounts',
                       'channel': '340B Health',
                       'author': '340B Health',
                       'text': 'since 2015 it was very consistent Trend that 15 to 20% of entities that '
                               'were audited by hersa had duplicate discount findings.',
                       'tip': 'since 2015 it was very consistent Trend that 15 to 20% of entities that '
                              'were audited by hersa had duplicate discount findings.',
                       'timestamp': 851,
                       'timestamp_seconds': 851,
                       'timestamp_label': '[00:14:11]',
                       'url': 'https://www.youtube.com/watch?v=x3UKobRcuBU&t=851s',
                       'markdown': '[00:14:11](https://www.youtube.com/watch?v=x3UKobRcuBU&t=851s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nkof2ouFBvo',
                       'title': 'Medicaid Requirements & 340B Compliance: How Do They Work',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'monthly we work with our contract pharmacies to review 100% of contract '
                               'Pharmacy claims for Medicaid fee for service and MCO.',
                       'tip': 'monthly we work with our contract pharmacies to review 100% of contract '
                              'Pharmacy claims for Medicaid fee for service and MCO.',
                       'timestamp': 527,
                       'timestamp_seconds': 527,
                       'timestamp_label': '[00:08:47]',
                       'url': 'https://www.youtube.com/watch?v=nkof2ouFBvo&t=527s',
                       'markdown': '[00:08:47](https://www.youtube.com/watch?v=nkof2ouFBvo&t=527s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3xP3K2VJvYM',
                       'title': 'Episode 30: Hospital 340B Rebate Pilot Lawsuit, HRSA Webinar Issues, Key '
                                'CMS Policy Updates',
                       'channel': '340B Report',
                       'author': '340B Report',
                       'text': 'Uh and this is noteworthy because under the IRA drug makers must offer '
                               'covered entities the lower of the MFP or the 340B ceiling price but not '
                               'both.',
                       'tip': 'Uh and this is noteworthy because under the IRA drug makers must offer '
                              'covered entities the lower of the MFP or the 340B ceiling price but not '
                              'both.',
                       'timestamp': 848,
                       'timestamp_seconds': 848,
                       'timestamp_label': '[00:14:08]',
                       'url': 'https://www.youtube.com/watch?v=3xP3K2VJvYM&t=848s',
                       'markdown': '[00:14:08](https://www.youtube.com/watch?v=3xP3K2VJvYM&t=848s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fNzQVszwrsE',
                       'title': 'HRSA’s New 340B Rebate Model: What Every Hospital Pharmacist Needs to '
                                'Know (with Jason Mills)',
                       'channel': 'QuicksortRx',
                       'author': 'QuicksortRx',
                       'text': "There's nothing compelling the manufacturers of these 10 drugs to actually "
                               'produce a pilot program.',
                       'tip': "There's nothing compelling the manufacturers of these 10 drugs to actually "
                              'produce a pilot program.',
                       'timestamp': 898,
                       'timestamp_seconds': 898,
                       'timestamp_label': '[00:14:58]',
                       'url': 'https://www.youtube.com/watch?v=fNzQVszwrsE&t=898s',
                       'markdown': '[00:14:58](https://www.youtube.com/watch?v=fNzQVszwrsE&t=898s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'}]}
