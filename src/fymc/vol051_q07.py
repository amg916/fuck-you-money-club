from __future__ import annotations

CHAPTER_7 = {'id': 'Q7',
 'chapter_id': 'Q7',
 'chapter_number': 7,
 'question_number': 7,
 'slug': 'nacha-risk-rules-fraud-monitoring-ach-audits',
 'question_prompt': 'What do the NACHA risk-management and 2026 rule changes require from originators, '
                    'third-party senders, ODFIs and RDFIs — and how do I survive an audit or bank-partner '
                    'exam?',
 'kicker': 'Q7 / THE BIG MONEY PLAYBOOKS',
 'title': 'NACHA Risk Rules, Fraud Monitoring, and ACH Audits',
 'subtitle': 'The 2026 operating rules and new risk-management requirements, ODFI and third-party sender '
             'fraud monitoring obligations, RDFI credit monitoring, return-rate thresholds and '
             'unauthorized debit signals, how banks detect ACH problems early, identifying third-party '
             'sender relationships, handling origination exceptions, the new NACHA audit process and '
             'document requests, employer-side compliance and Bank Secrecy Act touchpoints, '
             'future-proofing ACH programs, and validating fintech CDD records under bank-partner '
             'enforcement',
 'layout_template': 'thirty_day_roadmap',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners across ODFI, RDFI, third-party sender and vendor seats converge on '
                      'one point: the 2026 Nacha risk package forces every non-consumer participant into '
                      'documented, risk-based fraud monitoring on both credits and debits, with Phase 1 '
                      'landing March 20, 2026 for originators and third parties that moved 6 million or '
                      'more ACH origination transactions in 2023 and Phase 2 sweeping in everyone else. '
                      'Amy Morris frames it as a comprehensive package covering every participant except '
                      'consumers; Sally at Saltmarsh insists the rule is risk-based not volume-based and '
                      "that monitoring may run post-processing; Unit21's Alex Favrosovich argues doing "
                      'nothing is no longer an option. Where they split: real-time interdiction versus '
                      'once-a-day batch review, buy-new-tooling versus core system reports, and who '
                      'actually enforces penalties [Accelitas — FpDSFaYxA5c @ 00:09:10] [Saltmarsh — '
                      'nIJATPCu0TA @ 00:15:50] [Unit21 — vAolEJccMSc @ 00:09:04].',
 'key_metrics': [{'label': 'Phase 1 origination volume trigger',
                  'metric': 'Phase 1 origination volume trigger',
                  'value': '6 million or more ACH origination transactions in 2023',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Amy Morris sets the March 20, 2026 phase one population as all ODFIs plus '
                             'large originators, third-party senders and third-party service providers at '
                             'that 2023 volume, with phase two on June 22 for everybody else regardless of '
                             'volume.',
                  'source': '[Accelitas — FpDSFaYxA5c @ 00:09:10]'},
                 {'label': 'RDFI receipt volume trigger',
                  'metric': 'RDFI receipt volume trigger',
                  'value': 'over 10 million transactions in 2023',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Payments Professor states RDFIs above that 2023 receipt count must stand up '
                             'fraud detection processes in phase one alongside the big ODFIs and corporate '
                             'credit unions.',
                  'source': '[Payments Professor — hgm0c_D3TME @ 00:03:22]'},
                 {'label': 'New-account inbound credit flag',
                  'metric': 'New-account inbound credit flag',
                  'value': 'opened in the last 30 days receiving more than $10,000',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Unit21's RDFI walkthrough flags any account opened in the last 30 days that "
                             'receives more than $10,000, especially when the memo fuzzy-matches the word '
                             'payroll.',
                  'source': '[Unit21 — nr1QUTq9Tyk @ 00:00:41]'},
                 {'label': 'Audit response window extension',
                  'metric': 'Audit response window extension',
                  'value': '10 days boosted up to 30',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Sean Carter contrasts the old manual formal audit letter requiring a 10-day '
                             'response against the new risk management portal process, which Nacha is '
                             'boosting to 30.',
                  'source': '[NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ 00:01:30]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every seat at the table agrees the 2026 package is not a bolt-on; it is a '
                              'continuation of the risk management framework born in 2022 and built on '
                              'three pillars — better communication, reduced fraud incidence, easier '
                              'recovery [Accelitas — FpDSFaYxA5c @ 00:02:34]. Amy Morris of Nacha calls it '
                              '"a very comprehensive package that really covers every participant in the '
                              'network um except for consumers honestly" [Accelitas — FpDSFaYxA5c @ '
                              '00:07:08], and Payments Professor echoes that the rules "set a basic level '
                              'of payment monitoring for all the a network players except of course for '
                              'regular consumers" who only monitor their own accounts [Payments Professor '
                              "— hgm0c_D3TME @ 00:00:22]. Unit21's Alex Favrosovich describes the same "
                              'architecture as two dates and two rule sets: fraud monitoring rules for all '
                              'non-consumer originators and third parties, plus ACH credit monitoring '
                              'rules for RDFIs [Unit21 — vAolEJccMSc @ 00:06:31]. The consensus '
                              'prerequisite is written, risk-based processes and procedures reasonably '
                              'intended to identify entries suspected of being unauthorized or authorized '
                              'under false pretenses, covering debits, credits, corporate and consumer '
                              'alike [Accelitas — FpDSFaYxA5c @ 00:10:30]. Regions Bank restates the '
                              'identical obligation for ACH clients and originators as well as '
                              'institutions [Regions Bank — LbWVVdqyOoE @ 00:00:44].',
                              'The second consensus point is that scope follows role, not size. Morris is '
                              'blunt that the requirement applies whether you are initiating five or 5 '
                              "million transactions [Accelitas — FpDSFaYxA5c @ 00:13:33], and Saltmarsh's "
                              'Sally compresses it to a slogan: "So this rule is riskbased not '
                              'volumebased" [Saltmarsh — nIJATPCu0TA @ 00:15:50]. Both also agree on what '
                              'the rules do not demand. Regions Bank states there is no requirement to '
                              'screen every ACH entry individually and screening need not be performed in '
                              'advance of processing each entry [Regions Bank — LbWVVdqyOoE @ 00:01:08]. '
                              'Sally repeats it — "Nacha is not asking you to monitor monitor monitor '
                              'every single entry pre-processing" — and confirms monitoring may occur '
                              'post-processing [Saltmarsh — nIJATPCu0TA @ 00:15:26]. Favrosovich adds that '
                              'ODFI payroll and online-purchase origination monitoring need not be real '
                              'time and can run on outbound batches once a day [Unit21 — vAolEJccMSc @ '
                              '00:28:17]. What is unacceptable, per Regions Bank, is having no risk-based '
                              'monitoring at all, which exposes the entity to a rules violation and '
                              'penalties including significant fines [Regions Bank — LbWVVdqyOoE @ '
                              '00:01:08].',
                              'Third, everyone agrees the enforcement path runs through banks, not a '
                              'government agency. Asure Software states flatly that Nacha is not an '
                              'enforcement agency and the operating rules are enforced by the banks, '
                              '"because the banks are the ones who are on the hook at the end of the day '
                              'for actually executing on those files" [Asure Software — yOoTHW7FMUs @ '
                              '00:02:05], and that it is the banks that kick you off the system, not the '
                              'Department of Labor, EEOC or FBI [Asure Software — yOoTHW7FMUs @ 00:03:49]. '
                              'Morris at Nacha confirms the practical mechanism — enforcement comes from '
                              'your ODFI [Accelitas — FpDSFaYxA5c @ 00:24:32] — and in the Modern Treasury '
                              'panel tells non-FIs directly: "if you are not a financial institution and '
                              'you have questions about enforcement penalties things of that nature you '
                              'need to be speaking to your odfis" [Modern Treasury — 7a1hzPng5yU @ '
                              "00:14:44]. BankerTraining's Shelley Simpson closes the loop from the "
                              'origination side: the ODFI bears full responsibility for all entries it '
                              'originates, on its own behalf or on behalf of other companies, and "if '
                              'anything goes wrong it\'s going to be on the odfi" [BankerTraining — '
                              '3bXs12RjaMo @ 00:04:39].'],
               'table': {'caption': 'Consensus baseline obligations and effective dates as spoken by the '
                                    'practitioners [Accelitas — FpDSFaYxA5c @ 00:09:10]',
                         'headers': ['Obligation',
                                     'Who It Binds',
                                     'Date or Threshold Spoken',
                                     'Expert Source'],
                         'rows': [['Risk-based processes to identify unauthorized or false-pretense '
                                   'entries',
                                   'All ODFIs plus large originators, third-party senders, third-party '
                                   'service providers',
                                   'Phase one March 20, 2026 at 6 million or more 2023 origination '
                                   'transactions',
                                   '[Accelitas — FpDSFaYxA5c @ 00:09:10]'],
                                  ['Same fraud detection obligation extended with no volume floor',
                                   'Everybody else in the network regardless of origination volume',
                                   'Phase two June 22, 2026 per Amy Morris of Nacha',
                                   '[Accelitas — FpDSFaYxA5c @ 00:10:11]'],
                                  ['RDFI inbound ACH credit monitoring, a clear role for the first time',
                                   'Receiving institutions above the stated 2023 receipt count',
                                   'RDFIs with over 10 million transactions in 2023 in phase one',
                                   '[Payments Professor — hgm0c_D3TME @ 00:03:22]'],
                                  ['Company entry description must carry the word payroll on wage batches',
                                   'ACH originators and third party senders sending PPD credit payroll',
                                   'Effective March 20th, 2026 for all payroll credit batches',
                                   '[Regions Bank — LbWVVdqyOoE @ 00:01:27]'],
                                  ['Company entry description must carry the word purchase',
                                   'ACH clients whose batch includes e-commerce purchases',
                                   'Effective March 20th, 2026 on e-commerce consumer debit batches',
                                   '[Regions Bank — LbWVVdqyOoE @ 00:01:46]'],
                                  ['Annual risk assessment and audit to evidence rules compliance',
                                   'Participants whose banks demand the assessment and audit file',
                                   'Required every year, enforced by banks rather than any agency',
                                   '[Asure Software — yOoTHW7FMUs @ 00:01:43]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['On the origination side, Unit21 teaches rule construction starting with the '
                              'monitored party: pick sender for origination-side fraud, receiver for RDFI '
                              'inbound work [Unit21 — HSqRsIj7igk @ 00:00:43]. The flagship bust-out rule '
                              'is stated numerically — "Here we detect account age is under 30 days, '
                              '$10,000 or more in debits, and at least two transactions" [Unit21 — '
                              'HSqRsIj7igk @ 00:01:04] — then layered with customer risk ratings so '
                              'high-risk originators get tighter thresholds, fewer debits, lower limits '
                              'and faster alerts, with an explicit warning to avoid alert fatigue [Unit21 '
                              '— HSqRsIj7igk @ 00:01:25]. The live demo mirrors this on the RDFI side: a '
                              'rule named high dollar or count of payroll using account tenure newer than '
                              '30 days AND total ACH credit sum greater than 10,000 OR more than two ACH '
                              'credits [Unit21 — vAolEJccMSc @ 00:34:48], with the plain-English gloss '
                              '"So, this is saying anything newer than 30 days we want to take a look at" '
                              '[Unit21 — vAolEJccMSc @ 00:35:05]. Jay Get It supplies the triage '
                              'arithmetic for alert review: one failure is noise, ten similar failures '
                              'across new accounts is a pattern [Jay Get It — ycsuynuNxpQ @ 00:02:27].',
                              'RDFI inbound mechanics are published with hard numbers. Unit21 flags any '
                              'account opened in the last 30 days that receives more than $10,000, '
                              'especially payroll, and fuzzy-matches transaction memos for the word '
                              'payroll [Unit21 — nr1QUTq9Tyk @ 00:00:41]; detects accounts with more than '
                              'six micro deposits within 30 days as an attempt to link three plus external '
                              'accounts, called a common tactic in mule networks [Unit21 — nr1QUTq9Tyk @ '
                              '00:01:03]; and alerts when an inactive account with no activity in 90 days '
                              'receives more than $5,000 in a 24-hour period [Unit21 — nr1QUTq9Tyk @ '
                              '00:01:21]. Favrosovich pushes further into typology: new-account policy '
                              'windows of first 7 days, 30 days or 90 days, dormancy defined at 3, 6 or 9 '
                              'months, and a worked example where an account dormant 6 months then takes a '
                              '$50,000 ACH deposit is a red flag to investigate and contact both customer '
                              'and ODFI [Unit21 — vAolEJccMSc @ 00:15:38]. His payroll cadence math '
                              'expects two payroll credits per month when paid every two weeks, making six '
                              'payroll transactions worth looking at [Unit21 — vAolEJccMSc @ 00:44:06].',
                              'Mule and BEC detection get their own numbers and return-code tactics. '
                              'Favrosovich defines the mule account as a pipe: payroll normally funds '
                              'mortgage, rent, car payments, groceries and credit cards, so 80% or 90% '
                              'moving out within 24 or 40 hours, or a $20,000 credit without a payroll '
                              'code moving fast, is probably mule activity [Unit21 — vAolEJccMSc @ '
                              '00:46:21]. Morris supplies originator-side red flags: an example where $1 '
                              'million from 50,000 transactions was exceeded, and the same name appearing '
                              '50 times with different account numbers [Accelitas — FpDSFaYxA5c @ '
                              '00:22:04]. Her overpayment heuristic is memorable — "If somebody owes me '
                              '$50, why should I accept a payment from them for a million?" [Accelitas — '
                              'FpDSFaYxA5c @ 00:22:59] — and on an R17 return she says cut it off '
                              'immediately [Accelitas — FpDSFaYxA5c @ 00:22:41]. Payments Professor '
                              'documents the recovery clock: the RDFI must promptly return unauthorized '
                              'debits by the opening of the sixth banking day after reviewing the written '
                              'statement of unauthorized debit [Payments Professor — AcgZSaNwPnc @ '
                              '00:09:27]. On the audit rail, Sean Carter notes the portal process moves '
                              'the response window from 10 days up to 30 [NEACH - Your Trusted Resource in '
                              'Payments — P0ZXmCkguX8 @ 00:01:30].'],
               'table': {'caption': 'Named detection rules, thresholds and tooling exactly as taught by '
                                    'the practitioners [Unit21 — nr1QUTq9Tyk @ 00:01:03]',
                         'headers': ['Mechanic',
                                     'Exact Threshold or Tool Spoken',
                                     'Stated Purpose',
                                     'Expert Source'],
                         'rows': [['Sender-side bust-out rule for brand-new originators',
                                   'Account age under 30 days, $10,000 or more in debits, at least two '
                                   'transactions',
                                   'Catch large debits sent right after onboarding before funds move',
                                   '[Unit21 — HSqRsIj7igk @ 00:01:04]'],
                                  ['Micro-deposit abuse rule on the receiving side',
                                   'More than six micro deposits within 30 days signaling three plus '
                                   'external links',
                                   'Surface external account linking described as common mule network '
                                   'tactic',
                                   '[Unit21 — nr1QUTq9Tyk @ 00:01:03]'],
                                  ['Dormant account reactivation alert',
                                   'No activity in 90 days then more than $5,000 in a 24-hour period',
                                   'Dormant accounts suddenly receiving large credits can indicate fraud',
                                   '[Unit21 — nr1QUTq9Tyk @ 00:01:21]'],
                                  ['Dormancy plus high-dollar deposit triage',
                                   'Dormant 6 months followed by a $50,000 ACH deposit',
                                   'Investigate, contact the customer and contact the ODFI directly',
                                   '[Unit21 — vAolEJccMSc @ 00:15:38]'],
                                  ['Fraud consortium counterparty lookup',
                                   'More than 80 financial institutions covering 30% of the US adult '
                                   'population',
                                   'Query whether a counterparty account was previously involved in ACH '
                                   'fraud',
                                   '[Unit21 — vAolEJccMSc @ 00:29:14]'],
                                  ['Low-cost monitoring stack without new procurement',
                                   'Velocity and anomaly reports built off the core system, even '
                                   'Excel-based',
                                   'Stand up documented monitoring without buying a whole new system',
                                   '[Saltmarsh — nIJATPCu0TA @ 00:19:54]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Shortcuts the Speakers Actually Use',
                           'body': 'These are the specific moves the practitioners named when asked how to '
                                   'get monitoring, descriptors and audits standing up fast, including '
                                   "Sally's point that Nacha is not asking you to buy a whole new system "
                                   "[Saltmarsh — nIJATPCu0TA @ 00:24:42] and Favrosovich's reminder that "
                                   'only full amounts can be returned [Unit21 — vAolEJccMSc @ 00:24:13].',
                           'items': ['Skip re-executing every ACH agreement: Sally says rely on a '
                                     'modification clause and issue an addendum or ACH rule supplement '
                                     'instead, keeping proof of delivery, email logs and portal '
                                     'confirmations [Saltmarsh — nIJATPCu0TA @ 00:06:17].',
                                     'Automate the descriptor instead of policing it: updated templates '
                                     'and auto-populating descriptors plus an exception report flagging '
                                     'batches missing payroll, since the ODFI does not have to police it '
                                     'but must educate [Saltmarsh — nIJATPCu0TA @ 00:08:49].',
                                     'Run thresholds in validation first: Unit21 shows projected alert '
                                     'volumes, impacted entities and realistic thresholds before going '
                                     'live, asking "Can your team handle the operational load?" [Unit21 — '
                                     'HSqRsIj7igk @ 00:02:05].',
                                     'Hit the help path immediately on an audit request: Carter says the '
                                     '"ask Nacha" button goes to compliance staff and advises hitting it '
                                     'right away [NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 '
                                     '@ 00:04:32].']},
               'sop_steps': [{'step': 1,
                              'title': 'Fix the paper before the code',
                              'action': 'Push an addendum to originators, third-party senders and service '
                                        'providers rather than chasing fresh signatures.',
                              'detail': 'Sally routes updates to originators, third-party senders and '
                                        'service providers off a modification clause and keeps proof of '
                                        'delivery [Saltmarsh — nIJATPCu0TA @ 00:06:58], while Asure '
                                        'stresses the origination agreement plus an ACH authorization form '
                                        'permitting the payroll vendor to debit the account [Asure '
                                        'Software — glRpBPjtH8I @ 00:00:38].'},
                             {'step': 2,
                              'title': 'Build the sender-side and receiver-side rules',
                              'action': 'Pick the monitored entity, set the numeric thresholds, then layer '
                                        'customer risk rating.',
                              'detail': 'Choose sender for origination-side fraud and receiver for inbound '
                                        'credits, then detect account age under 30 days with $10,000 or '
                                        'more in debits and at least two transactions [Unit21 — '
                                        'HSqRsIj7igk @ 00:01:04], with the RDFI mirror flagging accounts '
                                        'opened in the last 30 days receiving more than $10,000 [Unit21 — '
                                        'nr1QUTq9Tyk @ 00:00:41].'},
                             {'step': 3,
                              'title': 'Wire the return and recovery levers',
                              'action': 'Decide in advance when you fire R17, request R06, or use the '
                                        'funds availability exception.',
                              'detail': 'Nacha encourages the R17 code for fraud and false-pretense '
                                        'returns and the ODFI may request funds back at any time using R06 '
                                        '[Unit21 — vAolEJccMSc @ 00:13:00], and when using the extra '
                                        'investigation time you must inform the ODFI [Payments Professor — '
                                        'AcgZSaNwPnc @ 00:06:45].'},
                             {'step': 4,
                              'title': 'Rehearse the audit and bank the evidence',
                              'action': 'Run a mock audit, then store written logs, screenshots and report '
                                        'samples.',
                              'detail': 'Sally schedules a mock audit in January or February and warns the '
                                        'common failure is good processes with a lack of evidence '
                                        '[Saltmarsh — nIJATPCu0TA @ 00:43:13], while Simpson sets the '
                                        'annual ACH audit under Appendix 8 of the Nacha Rules and extends '
                                        'it to policies, OFAC and business continuity [BankerTraining — '
                                        '3bXs12RjaMo @ 00:05:21].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split across these practitioners is whether fraud monitoring '
                              'has to happen before the file leaves. Unit21 builds its whole ODFI pitch on '
                              'pre-release interception, arguing the 2026 changes require real-time '
                              'oversight of outbound transactions so payroll redirection, BEC fraud and '
                              'synthetic accounts are caught "before the funds move" [Unit21 — HSqRsIj7igk '
                              "@ 00:00:21]. Saltmarsh's Sally flatly rejects that reading of the mandate: "
                              '"Nacha is not asking you to monitor monitor monitor every single entry '
                              'pre-processing" and tells institutions monitoring may occur post-processing '
                              '[Saltmarsh — nIJATPCu0TA @ 00:15:26]. Regions Bank lands on the same side, '
                              'stating there is no requirement to screen every ACH entry individually and '
                              'that screening need not be performed in advance of processing each entry '
                              '[Regions Bank — LbWVVdqyOoE @ 00:01:08]. Alex Favrosovich of Unit21, '
                              'speaking for the vendor, concedes the point on the origination side — ODFI '
                              'payroll and online-purchase monitoring need not be real time and can run on '
                              'outbound batches, for example once a day [Unit21 — vAolEJccMSc @ 00:28:17]. '
                              'Amy Morris of Nacha reconciles the tension with the operational consequence '
                              'rather than the letter of the rule: the rules do not require real-time '
                              'identification, "but if you\'re not identifying in real time, then you\'re '
                              'never going to be able to stop something before it is processed" [Accelitas '
                              '— FpDSFaYxA5c @ 00:45:50].',
                              'The second fault line is tooling: buy a platform, or build reports off what '
                              'you already own. Sally is blunt that "Notch is not asking you to buy a '
                              'whole new system" and points institutions to reports built on their core '
                              'system if that makes life easier, naming Verafin, AFS and NICE only as '
                              'examples while explicitly saying "I\'m not endorsing" [Saltmarsh — '
                              'nIJATPCu0TA @ 00:24:42]. She goes further, accepting velocity and anomaly '
                              'reports that are Excel-based [Saltmarsh — nIJATPCu0TA @ 00:19:54]. Unit21 '
                              'markets the opposite posture — no code required, a checkbox to define the '
                              'RDFI versus ODFI side, and "No engineering needed, fast deployment, and '
                              'full control in the hands of your compliance teams" [Unit21 — nr1QUTq9Tyk @ '
                              '00:01:41]. Favrosovich is careful to flag his own interest: "I\'m not here '
                              'to represent Nacha in any way, shape or form" and "at the end of the day '
                              'I\'m a vendor in the space" [Unit21 — vAolEJccMSc @ 00:11:40]. Eric '
                              'Greenstein at Modern Treasury argues the integrated path exists because '
                              'customers were "stitching together two three four even ten different '
                              'systems" [Modern Treasury — 7a1hzPng5yU @ 00:28:33], while George Reminick '
                              'at Settle frames buy-versus-build as the hardest part — a resource '
                              'constraint against funds and employee bandwidth [Modern Treasury — '
                              '7a1hzPng5yU @ 00:40:26].',
                              'Practitioners also diverge on how far the account-validation and '
                              'name-matching obligation actually reaches. Amy Morris draws a hard line in '
                              'the Accelitas session: account validation is specifically required for WEB '
                              'debits but is not called out in this rule, and the 2026 package is a '
                              'risk-based evaluation, "not the same commercially reasonable approach that '
                              'we took with web debits a couple years back" [Accelitas — FpDSFaYxA5c @ '
                              '00:35:22]. Favrosovich confirms there is no Nacha requirement to match '
                              'credit name to account name — the requirement is only to identify fraud or '
                              'false pretense — yet he still treats a name mismatch between account holder '
                              'and payee as a big indicator of payroll fraud [Unit21 — vAolEJccMSc @ '
                              '00:43:26]. Sally pushes account ownership validation before debits as a '
                              "control anyway, while warning Nacha isn't defining commercially reasonable "
                              'in detail [Saltmarsh — nIJATPCu0TA @ 00:25:04]. Morris elsewhere treats '
                              'validation as a best practice beyond the WEB-debit rule, noting corporate '
                              'solutions are "not quite as robust but they\'re starting to catch up," with '
                              'the minimum requirement being that the account is valid and able to accept '
                              'ACH [Modern Treasury — 7a1hzPng5yU @ 00:51:38]. James Cook at Accelitas '
                              'adds that six popular bank account validation solutions exist, nobody uses '
                              'all six, and there is no silver bullet [Accelitas — FpDSFaYxA5c @ '
                              '00:33:41].'],
               'table': {'caption': 'Side-by-side practitioner positions on timing, tooling and validation '
                                    'scope [Saltmarsh — nIJATPCu0TA @ 00:15:26]',
                         'headers': ['Contested Question', 'Position A', 'Position B', 'Expert Source'],
                         'rows': [['Must screening happen before the file releases?',
                                   'Unit21 sells real-time oversight of outbound entries to stop funds '
                                   'before they move',
                                   'Regions Bank says no requirement to screen every entry individually or '
                                   'in advance of processing',
                                   '[Unit21 — HSqRsIj7igk @ 00:00:21] / [Regions Bank — LbWVVdqyOoE @ '
                                   '00:01:08]'],
                                  ['Does compliance require buying new software?',
                                   'Sally at Saltmarsh says Notch is not asking you to buy a whole new '
                                   'system, use core reports',
                                   'Unit21 positions no-code deployment with full control in compliance '
                                   'team hands',
                                   '[Saltmarsh — nIJATPCu0TA @ 00:24:42] / [Unit21 — nr1QUTq9Tyk @ '
                                   '00:01:41]'],
                                  ['Is account validation part of this rule set?',
                                   'Amy Morris: validation is required for WEB debits but not called out '
                                   'in this rule',
                                   'Morris also calls validation a best practice beyond the WEB-debit rule '
                                   'for corporates',
                                   '[Accelitas — FpDSFaYxA5c @ 00:23:32] / [Modern Treasury — 7a1hzPng5yU '
                                   '@ 00:51:38]'],
                                  ['Who actually enforces the operating rules?',
                                   'Asure says Nacha is not an enforcement agency, the banks enforce and '
                                   'kick you off',
                                   'Morris routes it through the ODFI relationship and the ACH origination '
                                   'contract',
                                   '[Asure Software — yOoTHW7FMUs @ 00:02:05] / [Modern Treasury — '
                                   '7a1hzPng5yU @ 00:14:44]'],
                                  ['Do existing client agreements need re-execution?',
                                   'Sally leans on a modification clause and issues an addendum or ACH '
                                   'rule supplement instead',
                                   'Asure says employers get asked for a new ACH authorization form and '
                                   'should act timely',
                                   '[Saltmarsh — nIJATPCu0TA @ 00:06:17] / [Asure Software — glRpBPjtH8I @ '
                                   '00:00:57]'],
                                  ['How aggressive should RDFIs be with returns?',
                                   'Favrosovich: if you have a lot of doubt, send it back, only full '
                                   'amounts can be returned',
                                   'Payments Professor stresses R17 use is totally optional and watch for '
                                   'false positives',
                                   '[Unit21 — vAolEJccMSc @ 00:24:13] / [Payments Professor — AcgZSaNwPnc '
                                   '@ 00:01:37]']]},
               'key_metrics': [{'label': 'Phase one origination volume trigger',
                                'metric': 'Phase one origination volume trigger',
                                'value': '6 million or more ACH origination transactions in 2023',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Amy Morris set the March 20, 2026 phase one scope for ODFIs '
                                           'plus large originators, third-party senders and service '
                                           'providers.',
                                'source': '[Accelitas — FpDSFaYxA5c @ 00:09:10]'},
                               {'label': 'RDFI phase one receipt threshold',
                                'metric': 'RDFI phase one receipt threshold',
                                'value': 'over 10 million transactions in 2023',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Payments Professor separates the RDFI trigger from the '
                                           'origination-side trigger in phase one.',
                                'source': '[Payments Professor — hgm0c_D3TME @ 00:03:22]'},
                               {'label': 'Poll confidence on 2026 readiness',
                                'metric': 'Poll confidence on 2026 readiness',
                                'value': '65% somewhat confident',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Unit21's live audience poll on being NACHA-compliant by the "
                                           '2026 deadlines.',
                                'source': '[Unit21 — vAolEJccMSc @ 00:04:40]'},
                               {'label': 'Program review cadence',
                                'metric': 'Program review cadence',
                                'value': 'at minimum annually',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Amy Morris on how often risk-based processes and procedures '
                                           'must be refreshed.',
                                'source': '[Accelitas — FpDSFaYxA5c @ 00:16:06]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The worst loss described by any of these practitioners came through a '
                              'nested third party. Amy Morris walked a payroll case where a non-ACH '
                              'funding file was altered so the offset routed to a personal account, and '
                              'unfunded payroll went out "to the tune of you know tens of millions of '
                              'dollars" because due diligence and change controls were missing [Modern '
                              "Treasury — 7a1hzPng5yU @ 00:20:27]. Asure's team reports the market "
                              'reaction: nesting is a lot of work for banks and "most of the bigger banks '
                              "are saying we don't want to play that game we're not going to have nested "
                              'third party sender relationships," with contracts being reassigned and new '
                              'ACH authorization agreements signed to eliminate the middleman [Asure '
                              'Software — glRpBPjtH8I @ 00:02:55]. Morris also describes vendor '
                              'impersonation at two adjacent county school systems, where a fraudster read '
                              'public vendor contracts, claimed banking information had changed, and '
                              'redirected future invoices [Modern Treasury — 7a1hzPng5yU @ 00:18:42]. '
                              'Reminick adds the structural trap for newer shops: "startups really are '
                              'more of a prime target for fraudsters because the investment in compliance '
                              'is not nearly as robust as something like a citibank," with account '
                              'takeovers passing automated KYC and using cloned websites [Modern Treasury '
                              '— 7a1hzPng5yU @ 00:49:15].',
                              'Audit exposure is the second failure cluster, and it is mostly documentary. '
                              'Sean Carter of NEACH reports a rules and operations bulletin released '
                              'September 11th on penalties for not having an audit, and that lacking one '
                              'is willful disregard of the rules that "can carry a major fine" [NEACH - '
                              'Your Trusted Resource in Payments — P0ZXmCkguX8 @ 00:02:20]. He also flags '
                              'the response-window trap: the old manual letter gave 10 days, the new '
                              'portal process moves that to 30, but a sampling of institutions still get '
                              'manual letters and still owe a 10-day response [NEACH - Your Trusted '
                              'Resource in Payments — P0ZXmCkguX8 @ 00:05:23]. Shelley Simpson of EPCOR '
                              'lists what her auditors actually find: procedures inconsistent with the ACH '
                              'management policy, originators whose exposure-limit review dates fell '
                              "outside the institution's own prescribed time frame, and an origination "
                              'agreement promising approved standard entry class codes in Section 33 where '
                              'that part was never included, confusing originators [BankerTraining — '
                              '3bXs12RjaMo @ 00:07:00]. Sally names the single most common defect in her '
                              'mock audits — good processes with a lack of evidence — and prescribes '
                              'written logs, screenshots and report samples [Saltmarsh — nIJATPCu0TA @ '
                              '00:43:13].',
                              'The economics check cuts both ways. James Cook cites a five times '
                              'multiplier attributed to LexisNexis, where a $100,000 transaction costs a '
                              'half million to recover [Accelitas — FpDSFaYxA5c @ 00:33:11], and recovery '
                              'itself is weak: reversals cover processing errors only, and an ODFI request '
                              'for return is something the RDFI is not mandated to honor, for instance if '
                              'the funds are gone [Accelitas — FpDSFaYxA5c @ 00:48:31]. Against that, '
                              'alert volume is the operational bottleneck — Unit21 warns against alert '
                              'fatigue and asks directly, "Can your team handle the operational load?", '
                              'recommending validation mode to see projected alert volumes and impacted '
                              'entities before going live [Unit21 — HSqRsIj7igk @ 00:02:05]. Favrosovich '
                              'prices the downside of inaction as regulatory fine and enforcement, losing '
                              'the right to use ACH, increased fraud, and reputational and commercial '
                              'damage that is very hard to rebuild [Unit21 — vAolEJccMSc @ 00:30:58]. '
                              'Warren Zafrin attacks the sampling economics directly: traditional hand '
                              'testing takes four to six weeks and touches only a small sample of records, '
                              'versus under four minutes across the full population [Warren Zafrin — '
                              'janbBMYMO2Y @ 00:00:00].'],
               'table': {'caption': 'Firsthand failure modes, the trap that caused them, and the '
                                    'practitioner fix [Modern Treasury — 7a1hzPng5yU @ 00:20:27]',
                         'headers': ['Failure Mode',
                                     'What Went Wrong',
                                     'Reported Fix or Consequence',
                                     'Expert Source'],
                         'rows': [['Nested third-party payroll blowout',
                                   'Non-ACH funding file altered to route the offset to a personal account',
                                   'Unfunded payroll went out to the tune of tens of millions of dollars '
                                   'from missing change controls',
                                   '[Modern Treasury — 7a1hzPng5yU @ 00:20:27]'],
                                  ['Vendor impersonation on public contracts',
                                   'Fraudster read published vendor contracts at two adjacent county '
                                   'school systems',
                                   'Claimed banking info changed and redirected future invoices to the new '
                                   'account',
                                   '[Modern Treasury — 7a1hzPng5yU @ 00:18:42]'],
                                  ['Missing annual ACH audit',
                                   'Bulletin released September 11th set penalties for not having an audit '
                                   'performed',
                                   'Treated as willful disregard of the rules and can carry a major fine',
                                   '[NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ 00:02:20]'],
                                  ['Stale exposure limit reviews',
                                   'Policy required annual review of originator exposure limits but dates '
                                   'slipped',
                                   "Some originators had review dates outside the institution's own "
                                   'prescribed time frame',
                                   '[BankerTraining — 3bXs12RjaMo @ 00:07:16]'],
                                  ['Broken agreement cross-references',
                                   'Agreement said approved standard entry class codes were covered in '
                                   'Section 33',
                                   'That part of the agreement was never included, which confused '
                                   'originators',
                                   '[BankerTraining — 3bXs12RjaMo @ 00:07:37]'],
                                  ['Recovery assumed but unavailable',
                                   'Reversals only cover processing errors and request for return is '
                                   'discretionary',
                                   'RDFI is not mandated to honor the request, for example if the funds '
                                   'are already gone',
                                   '[Accelitas — FpDSFaYxA5c @ 00:48:31]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Pitfalls Named by the Practitioners Themselves',
                           'body': 'Every gate below is a mistake these speakers watched happen, not a '
                                   "hypothetical: Sally's auditors keep finding good processes with a lack "
                                   'of evidence behind them [Saltmarsh — nIJATPCu0TA @ 00:43:13], and '
                                   'Favrosovich\'s bottom line is that "doing nothing is not an option '
                                   'anymore" [Unit21 — vAolEJccMSc @ 00:09:04].',
                           'items': ['Do not assume a request for return gets honored — the RDFI is not '
                                     'mandated to honor it, for example if the funds are gone [Accelitas — '
                                     'FpDSFaYxA5c @ 00:48:31].',
                                     'Do not ignore the authorization paperwork your payroll vendor sends; '
                                     'Asure warns "of course those are not you know not requests that you '
                                     'want to ignore" [Asure Software — glRpBPjtH8I @ 00:03:44].',
                                     'Do not over-tune thresholds without a dry run — Unit21 asks "Can '
                                     'your team handle the operational load?" before rules go live [Unit21 '
                                     '— HSqRsIj7igk @ 00:02:05].',
                                     'Do not assume the electronic 30-day window applies to you; a '
                                     'sampling of institutions still get manual letters with a 10-day '
                                     'response [NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ '
                                     '00:05:23].']},
               'key_metrics': [{'label': 'Fraud recovery cost multiplier',
                                'metric': 'Fraud recovery cost multiplier',
                                'value': 'five times — a $100,000 transaction costs a half million to '
                                         'recover',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'James Cook of Accelitas citing a LexisNexis multiplier while '
                                           'arguing for layered validation.',
                                'source': '[Accelitas — FpDSFaYxA5c @ 00:33:11]'},
                               {'label': 'Audit response window shift',
                                'metric': 'Audit response window shift',
                                'value': 'normally 10 days, boosted up to 30',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Sean Carter of NEACH on the move from the manual formal letter '
                                           'to the risk management portal.',
                                'source': '[NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ '
                                          '00:01:30]'},
                               {'label': 'Hand-testing assessment duration',
                                'metric': 'Hand-testing assessment duration',
                                'value': 'four to six weeks on a small sample',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Warren Zafrin's baseline for traditional independent "
                                           'compliance testing before automation.',
                                'source': '[Warren Zafrin — janbBMYMO2Y @ 00:00:00]'},
                               {'label': 'Unauthorized consumer debit return deadline',
                                'metric': 'Unauthorized consumer debit return deadline',
                                'value': 'by the opening of the sixth banking day after review',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Payments Professor on the RDFI's mandatory return timing once "
                                           'the written statement is reviewed.',
                                'source': '[Payments Professor — hgm0c_D3TME @ 00:02:23]'}]}],
 'pull_quote': '"So if anything goes wrong it\'s going to be on the ODFI, and of course one way to manage '
               'that risk for the ODFI is to perform an annual ACH audit." [BankerTraining — 3bXs12RjaMo @ '
               '00:04:39]',
 'diagram_id': 'diag-01',
 'action_checklist': ['Check your 2023 origination count against the 6 million or more trigger to know '
                      'whether you sit in the March 20, 2026 phase one group or the June 22 group '
                      '[Accelitas — FpDSFaYxA5c @ 00:09:10].',
                      'Auto-populate the company entry description so every wage or compensation batch '
                      'carries "payroll" beginning March 20th of 2026, and build an exception report '
                      'flagging batches missing it [Saltmarsh — nIJATPCu0TA @ 00:08:03].',
                      'Stand up RDFI credit rules on the overlooked inbound side: flag any account opened '
                      "in the last 30 days that receives more than $10,000, especially if it's payroll "
                      '[Unit21 — nr1QUTq9Tyk @ 00:00:41].',
                      'Add a dormancy rule — alert when an inactive account with no activity in 90 days '
                      'receives more than $5,000 in a 24-hour period [Unit21 — nr1QUTq9Tyk @ 00:01:21].',
                      'Run a mock audit in January or February and budget runway, because even small '
                      'institutions need several months [Saltmarsh — nIJATPCu0TA @ 00:41:35].',
                      'Log into the Nacha risk management portal, declare third-party and direct access '
                      'status, and hit the "ask Nacha" button right away when the scenario tool is unclear '
                      '[NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ 00:04:32].'],
 'statutory_citations': [{'title': 'Accelitas — [Webinar with Nacha] Future Proofing ACH Payments '
                                   '[00:09:10]',
                          'url': 'https://www.youtube.com/watch?v=FpDSFaYxA5c&t=550s',
                          'relevance': 'Primary practitioner testimony on the March 20, 2026 and June 22, '
                                       '2026 phase dates and the 6 million transaction origination '
                                       'threshold.'},
                         {'title': 'NEACH - Your Trusted Resource in Payments — New Nacha ACH Audit '
                                   'Process: What Financial Institutions & Third-Party Senders Must Know '
                                   '[00:01:30]',
                          'url': 'https://www.youtube.com/watch?v=P0ZXmCkguX8&t=90s',
                          'relevance': 'Primary practitioner testimony on the portal-based audit request '
                                       'process and the shift from a 10-day to a 30-day response window.'},
                         {'title': 'Unit21 — NACHA 2026 Operating Rules: What You Need to Know Now | '
                                   'Unit21 [00:09:04]',
                          'url': 'https://www.youtube.com/watch?v=vAolEJccMSc&t=544s',
                          'relevance': 'Primary practitioner testimony on risk-based procedures, R17 and '
                                       'R06 return tactics, and the cost of inaction.'},
                         {'title': 'Modern Treasury — Modern Treasury x Nacha Webinar: Mitigating Fraud '
                                   'and Risk on the ACH Network [00:20:27]',
                          'url': 'https://www.youtube.com/watch?v=7a1hzPng5yU&t=1227s',
                          'relevance': 'Primary practitioner testimony on the nested third-party payroll '
                                       'loss and where enforcement authority actually flows.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'HSqRsIj7igk',
                       'title': 'ODFIs & TPSs Compliance Made Easy: Master the 2026 NACHA Rule Changes '
                                'with Unit21',
                       'channel': 'Unit21',
                       'author': 'Unit21',
                       'text': 'Here we detect account age is under 30 days, $10,000 or more in debits, '
                               'and at least two transactions.',
                       'tip': 'Here we detect account age is under 30 days, $10,000 or more in debits, and '
                              'at least two transactions.',
                       'timestamp': 64,
                       'timestamp_seconds': 64,
                       'timestamp_label': '[00:01:04]',
                       'url': 'https://www.youtube.com/watch?v=HSqRsIj7igk&t=64s',
                       'markdown': '[00:01:04](https://www.youtube.com/watch?v=HSqRsIj7igk&t=64s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HSqRsIj7igk',
                       'title': 'ODFIs & TPSs Compliance Made Easy: Master the 2026 NACHA Rule Changes '
                                'with Unit21',
                       'channel': 'Unit21',
                       'author': 'Unit21',
                       'text': 'Can your team handle the operational load?',
                       'tip': 'Can your team handle the operational load?',
                       'timestamp': 125,
                       'timestamp_seconds': 125,
                       'timestamp_label': '[00:02:05]',
                       'url': 'https://www.youtube.com/watch?v=HSqRsIj7igk&t=125s',
                       'markdown': '[00:02:05](https://www.youtube.com/watch?v=HSqRsIj7igk&t=125s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CAHJVzrQRsA',
                       'title': 'NACHA 2026 ACH Fraud Rules - What Banks and Fin Tech Must Get Right',
                       'channel': 'Conference Panel',
                       'author': 'Conference Panel',
                       'text': 'You know, first off, all of these changes were made with fraud in mind.',
                       'tip': 'You know, first off, all of these changes were made with fraud in mind.',
                       'timestamp': 282,
                       'timestamp_seconds': 282,
                       'timestamp_label': '[00:04:42]',
                       'url': 'https://www.youtube.com/watch?v=CAHJVzrQRsA&t=282s',
                       'markdown': '[00:04:42](https://www.youtube.com/watch?v=CAHJVzrQRsA&t=282s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ycsuynuNxpQ',
                       'title': 'ACH Fraud Monitoring: How Banks Track Return Rates, Unauthorized Debits & '
                                'Risk Signals (NACHA)',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': "Banks don't separate these cleanly — they look at the outcomes, not the "
                               'excuses.',
                       'tip': "Banks don't separate these cleanly — they look at the outcomes, not the "
                              'excuses.',
                       'timestamp': 79,
                       'timestamp_seconds': 79,
                       'timestamp_label': '[00:01:19]',
                       'url': 'https://www.youtube.com/watch?v=ycsuynuNxpQ&t=79s',
                       'markdown': '[00:01:19](https://www.youtube.com/watch?v=ycsuynuNxpQ&t=79s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ycsuynuNxpQ',
                       'title': 'ACH Fraud Monitoring: How Banks Track Return Rates, Unauthorized Debits & '
                                'Risk Signals (NACHA)',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'Waiting for confirmation often makes things worse.',
                       'tip': 'Waiting for confirmation often makes things worse.',
                       'timestamp': 226,
                       'timestamp_seconds': 226,
                       'timestamp_label': '[00:03:46]',
                       'url': 'https://www.youtube.com/watch?v=ycsuynuNxpQ&t=226s',
                       'markdown': '[00:03:46](https://www.youtube.com/watch?v=ycsuynuNxpQ&t=226s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'P0ZXmCkguX8',
                       'title': 'New Nacha ACH Audit Process: What Financial Institutions & Third-Party '
                                'Senders Must Know',
                       'channel': 'NEACH - Your Trusted Resource in Payments',
                       'author': 'NEACH - Your Trusted Resource in Payments',
                       'text': 'Normally you have 10 days. Notch is going to boost that up to 30.',
                       'tip': 'Normally you have 10 days. Notch is going to boost that up to 30.',
                       'timestamp': 90,
                       'timestamp_seconds': 90,
                       'timestamp_label': '[00:01:30]',
                       'url': 'https://www.youtube.com/watch?v=P0ZXmCkguX8&t=90s',
                       'markdown': '[00:01:30](https://www.youtube.com/watch?v=P0ZXmCkguX8&t=90s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'P0ZXmCkguX8',
                       'title': 'New Nacha ACH Audit Process: What Financial Institutions & Third-Party '
                                'Senders Must Know',
                       'channel': 'NEACH - Your Trusted Resource in Payments',
                       'author': 'NEACH - Your Trusted Resource in Payments',
                       'text': "It's not too late this year to get them done.",
                       'tip': "It's not too late this year to get them done.",
                       'timestamp': 194,
                       'timestamp_seconds': 194,
                       'timestamp_label': '[00:03:14]',
                       'url': 'https://www.youtube.com/watch?v=P0ZXmCkguX8&t=194s',
                       'markdown': '[00:03:14](https://www.youtube.com/watch?v=P0ZXmCkguX8&t=194s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'glRpBPjtH8I',
                       'title': 'Navigating NACHA Compliance: What Employers Need to Know',
                       'channel': 'Asure Software',
                       'author': 'Asure Software',
                       'text': "Most of the bigger banks are saying we don't want to play that game, we're "
                               'not going to have nested third party sender relationships.',
                       'tip': "Most of the bigger banks are saying we don't want to play that game, we're "
                              'not going to have nested third party sender relationships.',
                       'timestamp': 175,
                       'timestamp_seconds': 175,
                       'timestamp_label': '[00:02:55]',
                       'url': 'https://www.youtube.com/watch?v=glRpBPjtH8I&t=175s',
                       'markdown': '[00:02:55](https://www.youtube.com/watch?v=glRpBPjtH8I&t=175s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nr1QUTq9Tyk',
                       'title': 'RDFI Compliance Made Easy: Master the 2026 NACHA Rule Changes with Unit21',
                       'channel': 'Unit21',
                       'author': 'Unit21',
                       'text': 'This rule flags any account opened in the last 30 days that receives more '
                               "than $10,000, especially if it's payroll.",
                       'tip': 'This rule flags any account opened in the last 30 days that receives more '
                              "than $10,000, especially if it's payroll.",
                       'timestamp': 41,
                       'timestamp_seconds': 41,
                       'timestamp_label': '[00:00:41]',
                       'url': 'https://www.youtube.com/watch?v=nr1QUTq9Tyk&t=41s',
                       'markdown': '[00:00:41](https://www.youtube.com/watch?v=nr1QUTq9Tyk&t=41s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nr1QUTq9Tyk',
                       'title': 'RDFI Compliance Made Easy: Master the 2026 NACHA Rule Changes with Unit21',
                       'channel': 'Unit21',
                       'author': 'Unit21',
                       'text': 'Dormant accounts suddenly receiving large credits can also indicate fraud.',
                       'tip': 'Dormant accounts suddenly receiving large credits can also indicate fraud.',
                       'timestamp': 81,
                       'timestamp_seconds': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=nr1QUTq9Tyk&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=nr1QUTq9Tyk&t=81s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AcgZSaNwPnc',
                       'title': 'How will these new ACH Risk Management Rules impact the industry?',
                       'channel': 'Payments Professor',
                       'author': 'Payments Professor',
                       'text': 'I encourage use of it where appropriate, of course.',
                       'tip': 'I encourage use of it where appropriate, of course.',
                       'timestamp': 97,
                       'timestamp_seconds': 97,
                       'timestamp_label': '[00:01:37]',
                       'url': 'https://www.youtube.com/watch?v=AcgZSaNwPnc&t=97s',
                       'markdown': '[00:01:37](https://www.youtube.com/watch?v=AcgZSaNwPnc&t=97s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AcgZSaNwPnc',
                       'title': 'How will these new ACH Risk Management Rules impact the industry?',
                       'channel': 'Payments Professor',
                       'author': 'Payments Professor',
                       'text': "It's all about quick action to stop fraud in its tracks.",
                       'tip': "It's all about quick action to stop fraud in its tracks.",
                       'timestamp': 589,
                       'timestamp_seconds': 589,
                       'timestamp_label': '[00:09:49]',
                       'url': 'https://www.youtube.com/watch?v=AcgZSaNwPnc&t=589s',
                       'markdown': '[00:09:49](https://www.youtube.com/watch?v=AcgZSaNwPnc&t=589s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FpDSFaYxA5c',
                       'title': '[Webinar with Nacha] Future Proofing ACH Payments',
                       'channel': 'Accelitas',
                       'author': 'Accelitas',
                       'text': 'This is definitely not a set it and forget it type of approach here, '
                               'right?',
                       'tip': 'This is definitely not a set it and forget it type of approach here, right?',
                       'timestamp': 2278,
                       'timestamp_seconds': 2278,
                       'timestamp_label': '[00:37:58]',
                       'url': 'https://www.youtube.com/watch?v=FpDSFaYxA5c&t=2278s',
                       'markdown': '[00:37:58](https://www.youtube.com/watch?v=FpDSFaYxA5c&t=2278s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FpDSFaYxA5c',
                       'title': '[Webinar with Nacha] Future Proofing ACH Payments',
                       'channel': 'Accelitas',
                       'author': 'Accelitas',
                       'text': "We don't want, you know, the whack-a-mole of where I'm just going to pop "
                               'up here and there wherever I can find a hole in our risk management.',
                       'tip': "We don't want, you know, the whack-a-mole of where I'm just going to pop up "
                              'here and there wherever I can find a hole in our risk management.',
                       'timestamp': 774,
                       'timestamp_seconds': 774,
                       'timestamp_label': '[00:12:54]',
                       'url': 'https://www.youtube.com/watch?v=FpDSFaYxA5c&t=774s',
                       'markdown': '[00:12:54](https://www.youtube.com/watch?v=FpDSFaYxA5c&t=774s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LbWVVdqyOoE',
                       'title': 'Nacha Operating Rules Changes Coming in 2026 | Regions Bank',
                       'channel': 'Regions Bank',
                       'author': 'Regions Bank',
                       'text': 'However, the new rules clearly stipulate that failure to have some type of '
                               'risk based monitoring in place is unacceptable.',
                       'tip': 'However, the new rules clearly stipulate that failure to have some type of '
                              'risk based monitoring in place is unacceptable.',
                       'timestamp': 68,
                       'timestamp_seconds': 68,
                       'timestamp_label': '[00:01:08]',
                       'url': 'https://www.youtube.com/watch?v=LbWVVdqyOoE&t=68s',
                       'markdown': '[00:01:08](https://www.youtube.com/watch?v=LbWVVdqyOoE&t=68s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nIJATPCu0TA',
                       'title': 'Staying on Target: 2026 Nacha Rule Updates',
                       'channel': 'Saltmarsh',
                       'author': 'Saltmarsh',
                       'text': 'So this rule is risk based, not volume based.',
                       'tip': 'So this rule is risk based, not volume based.',
                       'timestamp': 950,
                       'timestamp_seconds': 950,
                       'timestamp_label': '[00:15:50]',
                       'url': 'https://www.youtube.com/watch?v=nIJATPCu0TA&t=950s',
                       'markdown': '[00:15:50](https://www.youtube.com/watch?v=nIJATPCu0TA&t=950s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nIJATPCu0TA',
                       'title': 'Staying on Target: 2026 Nacha Rule Updates',
                       'channel': 'Saltmarsh',
                       'author': 'Saltmarsh',
                       'text': 'So Notch is not asking you to buy a whole new system.',
                       'tip': 'So Notch is not asking you to buy a whole new system.',
                       'timestamp': 1482,
                       'timestamp_seconds': 1482,
                       'timestamp_label': '[00:24:42]',
                       'url': 'https://www.youtube.com/watch?v=nIJATPCu0TA&t=1482s',
                       'markdown': '[00:24:42](https://www.youtube.com/watch?v=nIJATPCu0TA&t=1482s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7a1hzPng5yU',
                       'title': 'Modern Treasury x Nacha Webinar: Mitigating Fraud and Risk on the ACH '
                                'Network',
                       'channel': 'Modern Treasury',
                       'author': 'Modern Treasury',
                       'text': 'So if you are not a financial institution and you have questions about '
                               'enforcement penalties, things of that nature, you need to be speaking to '
                               'your ODFIs.',
                       'tip': 'So if you are not a financial institution and you have questions about '
                              'enforcement penalties, things of that nature, you need to be speaking to '
                              'your ODFIs.',
                       'timestamp': 884,
                       'timestamp_seconds': 884,
                       'timestamp_label': '[00:14:44]',
                       'url': 'https://www.youtube.com/watch?v=7a1hzPng5yU&t=884s',
                       'markdown': '[00:14:44](https://www.youtube.com/watch?v=7a1hzPng5yU&t=884s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hgm0c_D3TME',
                       'title': "Introduction to Nacha's New Risk Management Rules",
                       'channel': 'Payments Professor',
                       'author': 'Payments Professor',
                       'text': "We'll also see that RDFI with over 10 million transactions in 2023 must "
                               'also set up similar fraud detection processes.',
                       'tip': "We'll also see that RDFI with over 10 million transactions in 2023 must "
                              'also set up similar fraud detection processes.',
                       'timestamp': 202,
                       'timestamp_seconds': 202,
                       'timestamp_label': '[00:03:22]',
                       'url': 'https://www.youtube.com/watch?v=hgm0c_D3TME&t=202s',
                       'markdown': '[00:03:22](https://www.youtube.com/watch?v=hgm0c_D3TME&t=202s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vAolEJccMSc',
                       'title': 'NACHA 2026 Operating Rules: What You Need to Know Now | Unit21',
                       'channel': 'Unit21',
                       'author': 'Unit21',
                       'text': 'And I think if you take one thing away from this webinar, is that doing '
                               'nothing is not an option anymore.',
                       'tip': 'And I think if you take one thing away from this webinar, is that doing '
                              'nothing is not an option anymore.',
                       'timestamp': 544,
                       'timestamp_seconds': 544,
                       'timestamp_label': '[00:09:04]',
                       'url': 'https://www.youtube.com/watch?v=vAolEJccMSc&t=544s',
                       'markdown': '[00:09:04](https://www.youtube.com/watch?v=vAolEJccMSc&t=544s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yOoTHW7FMUs',
                       'title': 'Understanding the ACH Network and Compliance Changes',
                       'channel': 'Asure Software',
                       'author': 'Asure Software',
                       'text': "They're not operating rules are actually enforced by the banks, because "
                               'the banks are the ones who are on the hook at the end of the day for '
                               'actually executing on those files.',
                       'tip': "They're not operating rules are actually enforced by the banks, because the "
                              'banks are the ones who are on the hook at the end of the day for actually '
                              'executing on those files.',
                       'timestamp': 125,
                       'timestamp_seconds': 125,
                       'timestamp_label': '[00:02:05]',
                       'url': 'https://www.youtube.com/watch?v=yOoTHW7FMUs&t=125s',
                       'markdown': '[00:02:05](https://www.youtube.com/watch?v=yOoTHW7FMUs&t=125s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3bXs12RjaMo',
                       'title': 'Handling ACH Origination Exception Issues',
                       'channel': 'BankerTraining',
                       'author': 'BankerTraining',
                       'text': "So if anything goes wrong it's going to be on the ODFI, and of course one "
                               'way to manage that risk for the ODFI is to perform an annual ACH audit.',
                       'tip': "So if anything goes wrong it's going to be on the ODFI, and of course one "
                              'way to manage that risk for the ODFI is to perform an annual ACH audit.',
                       'timestamp': 279,
                       'timestamp_seconds': 279,
                       'timestamp_label': '[00:04:39]',
                       'url': 'https://www.youtube.com/watch?v=3bXs12RjaMo&t=279s',
                       'markdown': '[00:04:39](https://www.youtube.com/watch?v=3bXs12RjaMo&t=279s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'janbBMYMO2Y',
                       'title': 'OCC BaaS Enforcement: Validate 100% of FinTech CDD Records',
                       'channel': 'Warren Zafrin',
                       'author': 'Warren Zafrin',
                       'text': 'When your consulting team runs an independent compliance assessment, '
                               'traditional testing takes four to six weeks by hand and only touches a '
                               'small sample of records.',
                       'tip': 'When your consulting team runs an independent compliance assessment, '
                              'traditional testing takes four to six weeks by hand and only touches a '
                              'small sample of records.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=janbBMYMO2Y&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=janbBMYMO2Y&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'}]}
