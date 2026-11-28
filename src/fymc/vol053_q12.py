from __future__ import annotations

CHAPTER_12 = {'id': 'Q12',
 'chapter_id': 'Q12',
 'chapter_number': 12,
 'question_number': 12,
 'slug': 'rcm-end-to-end-payer-mix-denials-telehealth-reimbursement',
 'question_prompt': 'What is the full revenue cycle from patient access to payment, how is it different '
                    'from medical billing, and how do telehealth rules and enrollment delays affect cash '
                    'flow?',
 'kicker': 'Q12 / THE BIG MONEY PLAYBOOKS',
 'title': 'Revenue Cycle Management End to End: Payer Mix, Denials, and Telehealth Reimbursement',
 'subtitle': 'Patients, providers and payers in the US system, the RCM loop from registration to posting, '
             'medical billing versus revenue cycle management, payer mix economics, RCM software versus '
             'billing software, building RCM automation around the realities of tribal health, telehealth '
             'reimbursement basics and billing updates, telemedicine fraud exposure, and why provider '
             'enrollment takes months',
 'layout_template': 'action_worksheet_summary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on a single claim: the revenue cycle starts before the '
                      'patient arrives and ends only when the balance hits zero, so front-desk eligibility '
                      "work, not back-office billing, decides whether claims get paid. Carmen Lovato's "
                      'tribal health clinic shows the mechanics in production, with a rules engine '
                      'resolving around 75% of claims automatically, leaving roughly 25% for humans to '
                      'touch, and date-of-service-to-claim-out compressed to 30 days. Dr. Eric Bricker '
                      'pushes back on the whole frame: payer mix outranks cycle execution, since '
                      'commercial contracts average 254% of Medicare while Medicaid lands near 70%. '
                      'Telehealth adds its own layer, where a permanent list of roughly 100 service codes '
                      'expanded to 240 service codes under emergency policy, and credentialing, modifiers '
                      'and fraud screening decide who actually collects. [Healthcare NOW Radio — '
                      'yT0H5h-3Qsc @ 00:08:39] [AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU '
                      '@ 00:03:05] [Center for Connected Health Policy — J_Fr-eMtv20 @ 00:04:54]',
 'key_metrics': [{'label': 'Rules-engine auto-resolution rate on claims',
                  'metric': 'Rules-engine auto-resolution rate on claims',
                  'value': 'around 75% of the claims, with around 25% left to touch',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Host Jenna Hagen states most organizations average around 25% that they have '
                             'to touch while the rules engine is generally resolving and automatically '
                             'fixing around 75% of the claims for an organization, discussed over Carmen '
                             "Lovato's tribal health build",
                  'source': '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:08:39]'},
                 {'label': 'Date of service to claim out the door',
                  'metric': 'Date of service to claim out the door',
                  'value': '30 days',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Carmen Lovato reports her tribal health organization was previously months '
                             'behind on timely filing and now runs 30 days from the data service to the '
                             'time the claim goes out the door',
                  'source': '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:09:11]'},
                 {'label': 'Commercial reimbursement versus traditional Medicare',
                  'metric': 'Commercial reimbursement versus traditional Medicare',
                  'value': '254% of Medicare on average',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Dr. Eric Bricker cites the most recent RAND study average for commercial '
                             'employer-sponsored rates against traditional Medicare set at 100%, with '
                             'Medicare Advantage around 90% and Medicaid at like 70% of Medicare',
                  'source': '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ 00:03:05]'},
                 {'label': 'Cost to rework a single denied claim',
                  'metric': 'Cost to rework a single denied claim',
                  'value': 'about $25 to $117 per claim',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Lindsay Bennett cites change healthcare on rework cost per claim, alongside '
                             'health systems spending about 20 billion dollars each year to fight denials '
                             'and 15% denied by commercial insurers even when pre-authorized',
                  'source': '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:07:19]'}],
 'sections': [{'heading': 'The Practitioner Consensus',
               'paragraphs': ['The cycle does not open with a claim. Staffingly fixes the front boundary '
                              'at the moment a patient schedules an appointment and runs it to the time '
                              'the final payment is made, warning that without an efficient process '
                              'providers risk delays, claim denials and lost revenue, and that a '
                              'well-managed process prevents revenue leakage so the practice does not '
                              'leave money on the table [Staffingly, Inc — 9C2mvCHxjt0 @ 00:00:19]. '
                              'WillMedX maps the identical span as a loop with three major parts, the '
                              "complete life cycle of a patient's account from the moment they schedule an "
                              'appointment to the moment the practice receives the final payment [WillMedX '
                              'Healthcare IT Partners — C6SoWSDtmxU @ 00:00:16]. Lindsay Bennett draws the '
                              "back edge harder: the cycle closes only when the patient's balance reaches "
                              'zero, either because it was paid in full or because it was written off, and '
                              'she counts all the clinical, administrative, financial and compliance '
                              'actions needed to receive payment inside that definition [Modern Healthcare '
                              'Finance & RCM — _tuqdnltINg @ 00:00:16]. Medical Billing Simplified lands '
                              'in the same place: not just sending a bill at the end, but a comprehensive '
                              'system that starts the very first moment a patient calls to schedule and '
                              'concludes only when the final payment has been received and properly '
                              'recorded [Medical Billing Simplified — jKoh1mhCZ-4 @ 00:02:40]. Different '
                              'operators, one shared boundary, with billing occupying only the tail.',
                              'Verification is where agreement is tightest. WillMedX puts scheduling, '
                              'patient registration, collecting their information and, crucially, '
                              'verifying insurance benefit to understand their coverage before the patient '
                              'walks in the door, then names it outright as the first defense against the '
                              'claim denial [WillMedX Healthcare IT Partners — C6SoWSDtmxU @ 00:00:48]. '
                              "Emmanuel's time-of-service block adds the cash side: verify the insurance "
                              'information already provided, collect copays, deductible and past-due '
                              'balances at check-in, check the patient out, book the follow-up appointment '
                              'and create future recalls [stalwarthealthcare — LOgSniNbVC4 @ 00:02:47]. '
                              'Medical Billing Simplified names the exact failure when that discipline '
                              'slips, calling the most prevalent mistake treating revenue cycle management '
                              'as exclusively a back office job, where a receptionist who fails to scan a '
                              'new insurance card or a physician who forgets to document a specific '
                              'procedure produces incomplete information, chased details, a delayed claim '
                              'and increased denial chance [Medical Billing Simplified — jKoh1mhCZ-4 @ '
                              '00:08:20]. Jasmine at Inlera University carries ownership furthest: the '
                              'front desk and clinical staff are all a part of the revenue cycle, they may '
                              'not know or identify with their part, but they are absolutely a part of it, '
                              'even though scheduling typically does not involve a medical biller [Inlera '
                              'University — pXp2l5Mh_4k @ 00:03:30].',
                              "Payers are not neutral counterparties in this telling. Primerli's primer "
                              'states payers are incentivized to pay only what is required and nothing '
                              'more, that they demand concrete, detailed documentation, and that any '
                              'mistake or missing data can be a reason to deny or delay payment, with the '
                              'documenting and accounting work consuming significant effort from highly '
                              'paid clinical and administrative staff in an already labor-constrained shop '
                              "[Primerli — ncSDlo_6W10 @ 00:02:05]. JobRath's breakdown of payer duties "
                              'lists verifying patient eligibility and coverage, approving or denying '
                              'prior authorizations, processing and reviewing claims, paying providers for '
                              'covered services within a contracted time frame and issuing EOBs or '
                              'electronic remittance advices, concluding that their actions directly '
                              "affect a provider's cash flow [JobRath — OS-ytFSnOnA @ 00:08:13]. Lindsay "
                              'Bennett prices the resulting fight: revenue cycle management is a 172 '
                              'billion industry with a projected annual growth rate of 10.1%, denials are '
                              'increasing per 82% of health system CFOs, health systems spend about 20 '
                              'billion dollars each year to fight denials, 15% are denied by commercial '
                              'insurers even when they were pre-authorized, and rework costs about $25 to '
                              '$117 per claim [Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:06:58]. '
                              'Medical Billing Simplified gives the clinic-floor version: a stack of claim '
                              'denials weeks later, payments delayed sometimes for months [Medical Billing '
                              'Simplified — jKoh1mhCZ-4 @ 00:00:16].'],
               'table': {'caption': 'Stage-by-stage agreement on what the cycle actually does, from first '
                                    'contact to the balance reaching zero [Modern Healthcare Finance & RCM '
                                    '— _tuqdnltINg @ 00:00:16]',
                         'headers': ['Cycle Stage',
                                     'What Practitioners Agree Happens',
                                     'Stated Payoff Or Risk At That Stage',
                                     'Expert Source'],
                         'rows': [['Scheduling, registration and payment responsibility capture',
                                   'Collect patient basic information, insurance details and payment '
                                   'responsibilities at the point of scheduling',
                                   'Confirm coverage before services are provided so denials never reach '
                                   'the back end',
                                   '[Staffingly, Inc — 9C2mvCHxjt0 @ 00:01:05]'],
                                  ['Benefit verification before the patient walks in',
                                   'Verify insurance benefit to understand their coverage as part of the '
                                   'front-end process',
                                   'Named explicitly as the first defense against the claim denial',
                                   '[WillMedX Healthcare IT Partners — C6SoWSDtmxU @ 00:00:48]'],
                                  ['Mid-cycle service documentation and coding',
                                   'Charges captured through clinical documentation and translated onto '
                                   'the claim form',
                                   'Called the midcycle, where accuracy decides whether reimbursement is '
                                   'timely and accurate',
                                   '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:01:59]'],
                                  ['Claim scrubbing and clearinghouse submission',
                                   'Billing team generates and submits the claim directly or through a '
                                   'clearinghouse to the insurer',
                                   'The clearinghouse scrubs the claim for errors before sending it to the '
                                   'insurer',
                                   '[Medical Billing Simplified — jKoh1mhCZ-4 @ 00:06:28]'],
                                  ['Denial management instead of silent write-offs',
                                   'Investigate the reason for each denial, whether coding error, '
                                   'eligibility problem or missing information',
                                   'Proactive management is essential for recovering revenue that would '
                                   'otherwise be lost',
                                   '[Medical Billing Simplified — jKoh1mhCZ-4 @ 00:07:14]'],
                                  ['Accounts receivable follow-up on the clock',
                                   'Work claims sitting unpaid at 30, 40, 60 and 90 days rather than '
                                   'waiting on the payer',
                                   'Benchmark is all claims adjudicated by the payer between 30 to 35 days '
                                   'at the latest',
                                   '[stalwarthealthcare — LOgSniNbVC4 @ 00:06:49]']]}},
              {'heading': 'Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Carmen Lovato ran the build inside a 638 tribal organization, roughly five '
                              'years overseeing the business office for Santo Domingo Health Center under '
                              'Kewa Pueblo Health Corporation [Healthcare NOW Radio — yT0H5h-3Qsc @ '
                              '00:01:25]. The pain points were specific: multiple providers and visits in '
                              'one day generated duplicate encounters while state Medicaid OMB rules allow '
                              'billing only one visit per location, and claims died on denials because the '
                              'wrong insurance was attached to the encounter, or there was no insurance '
                              'attached when there should have been [Healthcare NOW Radio — yT0H5h-3Qsc @ '
                              '00:02:26]. Part of the fix was a dummy insurance called IHS eligible that '
                              'automatically writes off and adjusts those claims, paired with a rule that '
                              'flags IHS-eligible attachments so staff can verify and override the rule to '
                              'pass the claim through RCX [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:06:37]. '
                              "The host's benchmark for the resulting throughput is that most "
                              'organizations average around 25% that they have to touch, with the rules '
                              'engine generally resolving and automatically fixing around 75% of the '
                              "claims [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:08:39]. Lovato's "
                              'before-and-after is the headline: previously months behind on timely '
                              'filing, now 30 days from the data service to the claim going out the door '
                              '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:09:11].',
                              "Telehealth pays on code-level specifics. Katie Cook's New York walkthrough "
                              'confirms store-and-forward here means provider to provider only and not '
                              'patient to provider, with reimbursement made to the consulting distant-site '
                              'practitioner at a rate of 75 percent of the Medicaid fee for the service '
                              'provided, an improvement from 50 percent previously [Adirondack Health '
                              'Institute — CWiPNS39qI0 @ 00:13:49]. Remote patient monitoring bills CPT '
                              '99091, where a fee of $48 per month will be paid, up from $32, and to bill '
                              'it a minimum of 30 minutes per month must be spent collecting and '
                              "interpreting the member's data, once per member per month [Adirondack "
                              'Health Institute — CWiPNS39qI0 @ 00:15:24]. On the Medicare side she pegs '
                              'telestroke rates from $101 for G0425 up to $213 for G0508 covering 60 '
                              'minutes of critical care, the Q3014 code for 2019 at twenty six dollars and '
                              'fifteen cents, 99454 at 64 to 69 dollars per patient per month and 99457 at '
                              '52 to 54 dollars per patient per month [Adirondack Health Institute — '
                              'CWiPNS39qI0 @ 00:29:44]. Cheryl Skiffington teaches the same code one rate '
                              'cycle earlier: Q3014 is the telehealth originating site facility fee, '
                              'Medicare increases the allowable rate every year, and in calendar year 2016 '
                              'the amount is twenty-five dollars and ten cents or eighty percent of the '
                              'actual charge [Northwest Regional Telehealth Resource Center — 6gjayCBGMHM '
                              '@ 00:19:55].',
                              'Two gates sit outside the cycle itself. Netix frames enrollment as a '
                              'revenue problem, not a paperwork problem, because until the payer says yes '
                              'you cannot bill for a single visit, and the posted clocks are Medicare 60 '
                              'to 90 days, Medicaid 60 to 180, commercial payers 60 to 120, run off a '
                              'tracker carrying submission date, confirmation number, status and effective '
                              'date [Netix Medical Billing — qvunNnHJFIc @ 00:01:38]. The second gate is '
                              "payer mix. Dr. Eric Bricker's split puts traditional Medicare at about 20% "
                              'of hospital revenue and Medicare Advantage at about another 20%, so about '
                              "40% of a hospital system's revenue comes from Medicare, with commercial "
                              'also near 40%, Medicaid about 10%, ACA about 5% and self-pay about 5% '
                              '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ 00:01:19]. '
                              'Rates then diverge violently against traditional Medicare set at 100%: '
                              'Medicare Advantage around 90%, commercial at 254% on the most recent RAND '
                              'study, and Medicaid only coming in at like 70% of Medicare [AHealthcareZ - '
                              'Healthcare Finance Explained — R34JZgVrWYU @ 00:03:05]. The telehealth '
                              'money also attracts predators: investigators found nationally 4.5 billion '
                              'dollars in taxpayer money already pocketed in fraudulent telehealth '
                              'schemes, with the tell being a provider record showing 23 hours a day doing '
                              'eight appointments an hour and not even taking a break [KSL News Utah — '
                              'WZYORLz9wQI @ 00:00:53].'],
               'table': {'caption': 'Code-level levers, rates and enrollment clocks exactly as the '
                                    'practitioners quoted them [Adirondack Health Institute — CWiPNS39qI0 '
                                    '@ 00:29:04]',
                         'headers': ['Lever Or Code',
                                     'Exact Mechanic Taught By The Speaker',
                                     'Stated Number, Rate Or Limit',
                                     'Expert Source'],
                         'rows': [['Q3014 originating site facility fee for 2019',
                                   'Billed by the patient-site clinic that hosts the telehealth encounter '
                                   'for the distant provider',
                                   'Reimbursement rate quoted at twenty six dollars and fifteen cents',
                                   '[Adirondack Health Institute — CWiPNS39qI0 @ 00:29:04]'],
                                  ['Store-and-forward consult, provider to provider only',
                                   'Consulting distant-site practitioner reviews the transmitted material '
                                   'and renders the opinion',
                                   'Paid at 75 percent of the Medicaid fee, up from 50 percent previously',
                                   '[Adirondack Health Institute — CWiPNS39qI0 @ 00:13:49]'],
                                  ['CPT 99091 remote patient monitoring',
                                   'Staff collect and interpret member data, billed once per member per '
                                   'month',
                                   'A fee of $48 per month, up from $32, requiring minimum 30 minutes '
                                   'monthly',
                                   '[Adirondack Health Institute — CWiPNS39qI0 @ 00:15:24]'],
                                  ['G2012 virtual check-in code',
                                   'Synchronous real-time patient-initiated check-in with no frequency '
                                   'limit stated by the speaker',
                                   'Fifteen dollars per visit for a check-in lasting 5 to 10 minutes',
                                   '[Adirondack Health Institute — CWiPNS39qI0 @ 00:46:40]'],
                                  ['T1014 transmission code billing ceiling',
                                   'One unit equals one minute and both originating and distant site may '
                                   'bill it',
                                   'Maximum of 90 minutes per day, same recipient and same provider',
                                   '[Northwest Regional Telehealth Resource Center — 6gjayCBGMHM @ '
                                   '00:21:54]'],
                                  ['Payer enrollment clock before any claim can go out',
                                   'Application prepared and submitted, then the payer called every week '
                                   'until it loads',
                                   'Medicare 60 to 90 days, Medicaid 60 to 180, commercial payers 60 to '
                                   '120',
                                   '[Netix Medical Billing — qvunNnHJFIc @ 00:01:38]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Moves The Speakers Actually Run',
                           'body': "Carmen Lovato's team lets clean encounters pass straight through the "
                                   'rules engine, works the coding queue daily, and bills the worked '
                                   'claims out at the end of the evening [Healthcare NOW Radio — '
                                   'yT0H5h-3Qsc @ 00:08:08].',
                           'items': ['Build a dummy insurance called IHS eligible that automatically '
                                     'writes off and adjusts the claim, plus a rule flagging IHS-eligible '
                                     'attachments so staff verify and override the rule to pass it through '
                                     'RCX [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:06:37].',
                                     'Pick which automation parts stay on: turn on E&M code reordering and '
                                     'automatic diagnosis reordering, and let a still-missing diagnosis '
                                     'stop the claim for a manual fix [Healthcare NOW Radio — yT0H5h-3Qsc '
                                     '@ 00:10:47].',
                                     'Keep modifier discipline straight: GT is for live interactive and GQ '
                                     'is for store and forward [Northwest Regional Telehealth Resource '
                                     'Center — 6gjayCBGMHM @ 00:17:54], while neither Q3014 nor T1014 '
                                     'takes GT or GQ [Northwest Regional Telehealth Resource Center — '
                                     '6gjayCBGMHM @ 00:22:19].',
                                     'Do not let an enrollment sit in a drawer: call the payer every '
                                     'single week until it is loaded and log submission date, confirmation '
                                     'number, status and effective date [Netix Medical Billing — '
                                     'qvunNnHJFIc @ 00:01:19].']},
               'sop_steps': [{'step': 1,
                              'title': 'Clear the enrollment gate before a single visit is billed',
                              'action': 'Submit credentialing, enrollment and contracting packets, then '
                                        'chase the payer queue weekly.',
                              'detail': 'Credentialing is the committee verifying education, license and '
                                        'history while enrollment is the payer approving you and setting '
                                        'your effective date, and the posted waits run Medicare 60 to 90 '
                                        'days, Medicaid 60 to 180, commercial payers 60 to 120 [Netix '
                                        'Medical Billing — qvunNnHJFIc @ 00:01:38].'},
                             {'step': 2,
                              'title': 'Verify coverage and sequence the payers at the front end',
                              'action': 'Check active coverage, identify pre-authorization requirements '
                                        'and set coordination of benefits order.',
                              'detail': 'Lindsay Bennett defines coordination of benefits as the '
                                        'sequencing of payers if the patient has more than one payer '
                                        '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:01:15], and '
                                        'Staffingly places insurance verification right after registration '
                                        'to confirm coverage before services are provided [Staffingly, Inc '
                                        '— 9C2mvCHxjt0 @ 00:01:05].'},
                             {'step': 3,
                              'title': 'Push every encounter through a rules engine before submission',
                              'action': 'Let clean encounters auto-resolve and route only flagged claims '
                                        'to a human coding queue.',
                              'detail': 'The stated throughput is that most organizations average around '
                                        '25% that they have to touch, with the rules engine generally '
                                        'resolving and automatically fixing around 75% of the claims for '
                                        'an organization [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:08:39].'},
                             {'step': 4,
                              'title': 'Work AR against a payment benchmark and keep collections last',
                              'action': 'Follow up aged claims on schedule, then treat agency placement as '
                                        'a final move only.',
                              'detail': "Emmanuel's benchmark is all claims adjudicated by the payer "
                                        'between 30 to 35 days at the latest, with most of his payers '
                                        'paying between approximately 23 to 25 days [stalwarthealthcare — '
                                        'LOgSniNbVC4 @ 00:06:49], and he calls transferring to a '
                                        'collection agency the last resort because it effectively '
                                        'dismisses the patient [stalwarthealthcare — LOgSniNbVC4 @ '
                                        '00:08:12].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ["Dr. Eric Bricker's thesis cuts against every process-improvement pitch in "
                              'revenue cycle: he argues the payer mix is of much greater importance than '
                              'the revenue cycle itself, because the proportion of patients carrying each '
                              'category of insurance sets the ceiling on collections before a single claim '
                              'is scrubbed [AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                              '00:08:01]. His rate stack explains why: commercial employer-sponsored plans '
                              'average 254% of traditional Medicare in the most recent RAND study, with '
                              'some services reaching 3, 4, 500% of Medicare, and employers reimbursing '
                              'way more than the government does [AHealthcareZ - Healthcare Finance '
                              'Explained — R34JZgVrWYU @ 00:03:05], while Medicaid comes in at only like '
                              '70% of Medicare and self-pay aggregates near 20% because many uninsured '
                              'patients pay zero [AHealthcareZ - Healthcare Finance Explained — '
                              'R34JZgVrWYU @ 00:03:56]. His proof case is the Garland, Texas hospital that '
                              'was shut down in a city of over 200,000 people, versus Frisco, Texas, the '
                              'same size, where the payer mix is very good and three hospitals operate '
                              '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ 00:07:13]. '
                              'Staffingly places the emphasis in the opposite spot, teaching that a '
                              'well-managed RCM process prevents revenue leakage so the practice will not '
                              'leave money on the table [Staffingly, Inc — 9C2mvCHxjt0 @ 00:00:50].',
                              'Scope ownership is the second live argument. Marty at OSP tells micro and '
                              'small practices that the best solution is usually not the most complex '
                              'platform, since billing software that processes claims, posts payments and '
                              'produces basic reporting reduces manual work without overwhelming the team, '
                              'and the heavier platform value only shows up when you need eligibility '
                              'issues identified before the visit, coding and documentation problems '
                              'flagged before submission, payer responses tracked after the claim is sent, '
                              'and leaders shown where revenue is getting delayed [OSP — NiQ2OUd9Q4M @ '
                              '00:03:01]. He flips the recommendation the moment denials, eligibility '
                              'checks, payer calls or AR follow-up start eating staff hours, and again for '
                              'mid-market multilocation groups juggling multiple specialties, different '
                              'payer rules, distributed staff and inconsistent workflows [OSP — '
                              'NiQ2OUd9Q4M @ 00:03:36]. Jasmine at Inlera University draws the boundary by '
                              'role rather than by software: the front desk and clinical staff may not '
                              'know or identify with their part in the revenue cycle, but they are '
                              'absolutely a part of it, even though scheduling and the clinical visit '
                              'typically do not involve a medical biller [Inlera University — pXp2l5Mh_4k '
                              '@ 00:03:30]. Medical Billing Simplified lands on the same fault line from '
                              'the failure side, naming the most prevalent mistake as treating revenue '
                              'cycle management as exclusively a back office job [Medical Billing '
                              'Simplified — jKoh1mhCZ-4 @ 00:08:20].',
                              'Telehealth payment playbooks diverge by layer. CCHP teaches the federal '
                              'baseline first: permanent Medicare policy restricts reimbursement to only '
                              'eight distinct provider types including physicians and nurse practitioners, '
                              'lists only approximately 100 different types of services when there are '
                              'thousands of potential codes, was expanded to 240 service codes under '
                              'COVID-19 policy, bars the patient from being in their home under permanent '
                              'policy with a few exceptions, and treats asynchronous store and forward as '
                              'reimbursable only if it is in Hawaii or Alaska [Center for Connected Health '
                              'Policy — J_Fr-eMtv20 @ 00:04:54]. Katie Cook runs the state-Medicaid '
                              'playbook instead, reporting store-and-forward paid to the consulting '
                              'distant site practitioner at 75 percent of the Medicaid fee, an improvement '
                              'from 50 percent previously [Adirondack Health Institute — CWiPNS39qI0 @ '
                              '00:13:49], and the Q3014 reimbursement rate for 2019 set at twenty six '
                              'dollars and fifteen cents [Adirondack Health Institute — CWiPNS39qI0 @ '
                              "00:29:04]. Cheryl Skiffington's earlier Medicare figure for the same "
                              'originating site facility fee was twenty-five dollars and ten cents in '
                              'calendar year 2016, or eighty percent of the actual charge, with Medicaid '
                              'coverage present across Idaho, Montana, Oregon, Washington and Wyoming in '
                              'her region [Northwest Regional Telehealth Resource Center — 6gjayCBGMHM @ '
                              '00:19:55].'],
               'key_metrics': [{'label': 'Commercial rate versus traditional Medicare',
                                'metric': 'Commercial rate versus traditional Medicare',
                                'value': '254% average, with some services at 3, 4, 500% of Medicare',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Bricker's rate stack showing why employer-sponsored volume "
                                           'drives the mix math.',
                                'source': '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                                          '00:03:05]'},
                               {'label': 'Medicaid rate versus Medicare',
                                'metric': 'Medicaid rate versus Medicare',
                                'value': 'like 70% of Medicare',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The reason heavy Medicaid districts cannot carry a hospital on '
                                           'process discipline alone.',
                                'source': '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                                          '00:03:56]'},
                               {'label': 'Medicare telehealth service codes under COVID-19 policy',
                                'metric': 'Medicare telehealth service codes under COVID-19 policy',
                                'value': '240 service codes',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'CCHP contrast against the permanent list of only approximately '
                                           '100 service types.',
                                'source': '[Center for Connected Health Policy — J_Fr-eMtv20 @ 00:04:54]'}],
               'table': {'caption': 'Side-by-side playbook splits taught on camera, anchored on Bricker '
                                    'ranking payer mix above process [AHealthcareZ - Healthcare Finance '
                                    'Explained — R34JZgVrWYU @ 00:08:01].',
                         'headers': ['Contested Decision',
                                     'Position Taken On Camera',
                                     'Stated Rationale Or Number',
                                     'Expert Source'],
                         'rows': [['Ranking the biggest lever in healthcare collections',
                                   'Payer mix is of much greater importance than the revenue cycle itself',
                                   'HCA selectively locates where employer-sponsored insurance is dense '
                                   'and definitely skips Garland, Texas',
                                   '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                                   '00:08:34]'],
                                  ['Rate spread that drives the payer mix math',
                                   'Commercial averages 254% of traditional Medicare in the most recent '
                                   'RAND study',
                                   'Some services land at 3, 4, 500% of Medicare because employers '
                                   'reimburse way more than government',
                                   '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                                   '00:03:05]'],
                                  ['Originating site facility fee priced for Q3014',
                                   'Twenty-five dollars and ten cents in calendar year 2016, or eighty '
                                   'percent of the actual charge',
                                   'Medicaid telemedicine coverage exists across Idaho, Montana, Oregon, '
                                   'Washington and Wyoming in her region',
                                   '[Northwest Regional Telehealth Resource Center — 6gjayCBGMHM @ '
                                   '00:19:55]'],
                                  ['Same originating site code, later year, New York view',
                                   'Q3014 reimbursement rate for 2019 set at twenty six dollars and '
                                   'fifteen cents',
                                   'She prices it beside remote monitoring setup codes so budgets reflect '
                                   'the actual code stack',
                                   '[Adirondack Health Institute — CWiPNS39qI0 @ 00:29:04]'],
                                  ['Tooling choice for small versus multilocation practices',
                                   'The best solution is usually not the most complex platform for a micro '
                                   'practice',
                                   'Escalate to connected revenue cycle workflows once denials, '
                                   'eligibility checks and payer calls consume staff time',
                                   '[OSP — NiQ2OUd9Q4M @ 00:03:01]'],
                                  ['How much of the claim file a machine should resolve',
                                   'Most organizations average around 25% of claims that they have to '
                                   'touch',
                                   'The rules engine is generally resolving and automatically fixing '
                                   'around 75% of the claims for an organization',
                                   '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:08:39]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Lindsay Bennett prices the denial war directly: revenue cycle management is '
                              'a 172 billion industry with a projected annual growth rate of 10.1%, '
                              'denials are increasing per 82% of health system CFOs, health systems are '
                              'spending about 20 billion dollars each year to fight denials, and 15% of '
                              'claims are denied by commercial insurers even when they were pre-authorized '
                              '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:06:58]. Rework is not '
                              'free either, costing on average about $25 to $117 per claim according to '
                              'change healthcare, which is why she calls billing a high-stakes job with a '
                              "big impact on an organization's finances [Modern Healthcare Finance & RCM — "
                              '_tuqdnltINg @ 00:07:19]. The clinic-floor version of the same math: dozens '
                              'of patients seen on a busy Tuesday, then weeks later a stack of claim '
                              'denials, each one a puzzle of confusing codes and vague reasons, with '
                              'payments delayed sometimes for months into a cash flow crunch that '
                              'threatens the ability to pay staff, order supplies and keep the lights on '
                              '[Medical Billing Simplified — jKoh1mhCZ-4 @ 00:00:16]. Primerli names the '
                              'mechanism: payers are incentivized to pay only what is required and nothing '
                              'more, they demand concrete, detailed documentation, and any mistake or '
                              'missing data can be a reason to deny or delay payment [Primerli — '
                              'ncSDlo_6W10 @ 00:02:05].',
                              "Enrollment lag is the trap that silently zeroes a new provider's output. "
                              'Netix reports Medicare taking 60 to 90 days, Medicaid 60 to 180 and '
                              'commercial payers 60 to 120, run through six steps from documents to '
                              'effective date with a dated status update on every file every week and a '
                              'tracker carrying submission date, confirmation number, status and effective '
                              'date so nothing sits in a drawer, after which EFT is set and clean claims '
                              'go out and get paid [Netix Medical Billing — qvunNnHJFIc @ 00:01:38]. Their '
                              'counter-tactic against queue rot is blunt: prepare and submit the '
                              'application, then call the payer every single week until it is loaded, so '
                              'the practice always knows what is pending and who owns the next step [Netix '
                              "Medical Billing — qvunNnHJFIc @ 00:01:19]. Carmen Lovato's tribal business "
                              'office was months behind on timely filing before the rules build, and now '
                              'runs 30 days from the time they have the data service to the time the claim '
                              'goes out the door, a vast improvement for a tribal health organization '
                              '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:09:11]. Emmanuel sets the AR '
                              'discipline: work claims at 30, 40, 60 and 90 days unpaid, benchmark all '
                              'claims adjudicated by the payer between 30 to 35 days at the latest, while '
                              'most of his payers pay approximately about 23 to 25 days '
                              '[stalwarthealthcare — LOgSniNbVC4 @ 00:06:49].',
                              "The enforcement trap sits squarely on the telehealth side. KSL's Matt "
                              'Gephardt reports that LexisNexis Risk Solutions found nationally 4.5 '
                              'billion dollars in taxpayer money has already been pocketed in fraudulent '
                              'telehealth schemes, after Medicaid and Medicare moved from reimbursing many '
                              'tests and procedures for in-person visits only to accepting telehealth '
                              'visits, which created a huge opportunity for fraudulent activity [KSL News '
                              "Utah — WZYORLz9wQI @ 00:00:53]. Haywood Talcove's detection heuristic is a "
                              'billing record showing that person working 23 hours a day doing eight '
                              'appointments an hour and not even taking a break, built on stolen '
                              'identities of providers and patients, living and deceased; patients swept '
                              'in can face denials of benefits and what he calls medicaid prison because '
                              'it will appear they are getting services inappropriately, and the '
                              'consumer-side hook is a contact-tracing phone call routing victims to a '
                              'telehealth provider who then asks for a credit card number and other '
                              'personal information [KSL News Utah — WZYORLz9wQI @ 00:01:34]. '
                              "Operationally, Cheryl Skiffington's hard rule is that you do always have to "
                              'have a patient in the encounter [Northwest Regional Telehealth Resource '
                              'Center — 6gjayCBGMHM @ 00:04:09], and Bob Wolverton strongly recommends '
                              'against using the free Skype because it appears that it is not HIPAA '
                              'compatible [Northwest Regional Telehealth Resource Center — 6gjayCBGMHM @ '
                              '00:30:46].'],
               'key_metrics': [{'label': 'Average cost to rework a single claim',
                                'metric': 'Average cost to rework a single claim',
                                'value': '$25 to $117 per claim',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Bennett's cited change healthcare figure behind the "
                                           'denial-prevention business case.',
                                'source': '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:07:19]'},
                               {'label': 'Fraudulent telehealth dollars already pocketed nationally',
                                'metric': 'Fraudulent telehealth dollars already pocketed nationally',
                                'value': '4.5 billion dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'LexisNexis Risk Solutions review of Medicaid billing records '
                                           'reported by KSL.',
                                'source': '[KSL News Utah — WZYORLz9wQI @ 00:00:53]'},
                               {'label': 'Medicaid enrollment turnaround before billing is possible',
                                'metric': 'Medicaid enrollment turnaround before billing is possible',
                                'value': '60 to 180 days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Netix timeline set beside Medicare at 60 to 90 days and '
                                           'commercial at 60 to 120.',
                                'source': '[Netix Medical Billing — qvunNnHJFIc @ 00:01:38]'}],
               'table': {'caption': 'Failure modes and economics checks reported firsthand, anchored on '
                                    'rework costing about $25 to $117 per claim [Modern Healthcare Finance '
                                    '& RCM — _tuqdnltINg @ 00:07:19].',
                         'headers': ['Failure Mode',
                                     'Firsthand Consequence Reported',
                                     'Operator Economics Check',
                                     'Expert Source'],
                         'rows': [['Enrollment application stalls inside a payer queue',
                                   'Six steps from documents to effective date stretch out with no dated '
                                   'weekly status',
                                   'Budget Medicare 60 to 90 days, Medicaid 60 to 180, commercial payers '
                                   '60 to 120',
                                   '[Netix Medical Billing — qvunNnHJFIc @ 00:01:38]'],
                                  ['Wrong or missing insurance attached to the encounter',
                                   'Denials arrived because no insurance was attached when insurance '
                                   'should have been attached',
                                   'Verify and correct coverage on the encounter before the claim leaves '
                                   'the building',
                                   '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:02:46]'],
                                  ['Duplicate encounters from multiple providers in one day',
                                   'State Medicaid rules permit billing only one visit per location for '
                                   'that patient',
                                   'Build a custom duplicate-encounter rule per location before anything '
                                   'is submitted',
                                   '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:02:26]'],
                                  ['Treating prior authorization as a payment commitment',
                                   '15% of claims are denied by commercial insurers even when they were '
                                   'pre-authorized',
                                   'Health systems carry about 20 billion dollars each year fighting those '
                                   'denials',
                                   '[Modern Healthcare Finance & RCM — _tuqdnltINg @ 00:06:58]'],
                                  ['Stolen-identity telehealth billing after reimbursement rules loosened',
                                   'Nationally 4.5 billion dollars in taxpayer money has already been '
                                   'pocketed in fraudulent schemes',
                                   'Analyze your own billing records for impossible provider schedules '
                                   'before investigators do',
                                   '[KSL News Utah — WZYORLz9wQI @ 00:00:53]'],
                                  ['Pushing patient balances to a collection agency too early',
                                   'Transferring to a collection agency is the last resort and effectively '
                                   'dismisses that patient',
                                   'The US system is competitive, so the patient can simply take care '
                                   'elsewhere',
                                   '[stalwarthealthcare — LOgSniNbVC4 @ 00:08:12]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Checks The Speakers Paid For In Cash',
                           'body': 'Before you scale claim volume across a 638 clinic or an MSO book, '
                                   'clear these four checks the practitioners learned the hard way, '
                                   'because non-compliance means an organization can be shut down and '
                                   'fined millions of dollars [Modern Healthcare Finance & RCM — '
                                   '_tuqdnltINg @ 00:04:09]. [Healthcare NOW Radio — yT0H5h-3Qsc @ '
                                   '00:02:26]',
                           'items': ['Confirm the payer said yes and set an effective date before you '
                                     "count a provider's visits as billable, since Medicare runs 60 to 90 "
                                     'days, Medicaid 60 to 180 and commercial payers 60 to 120 [Netix '
                                     'Medical Billing — qvunNnHJFIc @ 00:01:38].',
                                     'Prove the correct insurance is attached to every encounter, because '
                                     'denials came from the wrong insurance or no insurance being attached '
                                     'when insurance should have been attached [Healthcare NOW Radio — '
                                     'yT0H5h-3Qsc @ 00:02:46].',
                                     'Keep a patient in every telehealth encounter, because you do always '
                                     'have to have a patient in the encounter for the service to be '
                                     'billable [Northwest Regional Telehealth Resource Center — '
                                     '6gjayCBGMHM @ 00:04:09].',
                                     'Stop treating prior authorization as settled money, since 15% of '
                                     'claims are denied by commercial insurers even when they were '
                                     'pre-authorized and health systems spend about 20 billion dollars '
                                     'each year fighting denials [Modern Healthcare Finance & RCM — '
                                     '_tuqdnltINg @ 00:06:58].']}}],
 'pull_quote': 'The payer mix is much of much greater importance than the revenue cycle itself '
               '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ 00:08:01].',
 'diagram_id': 'diag-08',
 'action_checklist': ['Map your pain points, then review the standard-rules spreadsheet with the rules '
                      'team specialty by specialty and have them help build your custom rules [Healthcare '
                      'NOW Radio — yT0H5h-3Qsc @ 00:14:50].',
                      'Hold the clean-claim target at 30 days from the time you have the data service to '
                      'the time the claim goes out the door [Healthcare NOW Radio — yT0H5h-3Qsc @ '
                      '00:09:11].',
                      'Track every enrollment file with submission date, confirmation number, status and '
                      'effective date, budgeting Medicare 60 to 90 days, Medicaid 60 to 180 and commercial '
                      'payers 60 to 120 [Netix Medical Billing — qvunNnHJFIc @ 00:01:38].',
                      'Price the telehealth code stack before launch, starting with the Q3014 '
                      'reimbursement rate for 2019 at twenty six dollars and fifteen cents [Adirondack '
                      'Health Institute — CWiPNS39qI0 @ 00:29:04].',
                      'Run AR follow-up on claims at 30, 40, 60 and 90 days, benchmarking adjudication '
                      'between 30 to 35 days at the latest while watching whether payers actually pay in '
                      'approximately 23 to 25 days [stalwarthealthcare — LOgSniNbVC4 @ 00:06:49].',
                      'Screen provider billing patterns for impossible schedules such as a person working '
                      '23 hours a day doing eight appointments an hour without a break [KSL News Utah — '
                      'WZYORLz9wQI @ 00:01:34].'],
 'statutory_citations': [{'title': 'AHealthcareZ - Healthcare Finance Explained — Healthcare Revenue '
                                   'Cycle: Payer Mix Explained [00:08:01]',
                          'url': 'https://www.youtube.com/watch?v=R34JZgVrWYU&t=481s',
                          'relevance': 'Primary practitioner testimony on payer mix outranking revenue '
                                       'cycle execution.'},
                         {'title': 'Healthcare NOW Radio — In Practice: Building RCM Automation Around the '
                                   'Realities of Tribal Health with Carmen Lovato [00:08:39]',
                          'url': 'https://www.youtube.com/watch?v=yT0H5h-3Qsc&t=519s',
                          'relevance': 'Primary practitioner testimony on rules-engine automation inside a '
                                       '638 tribal health organization.'},
                         {'title': 'Center for Connected Health Policy — CCHP Animated Video on Telehealth '
                                   'Reimbursement Basics [00:04:54]',
                          'url': 'https://www.youtube.com/watch?v=J_Fr-eMtv20&t=294s',
                          'relevance': 'Primary practitioner testimony on Medicare provider, service, '
                                       'location and modality limits for telehealth pay.'},
                         {'title': 'Netix Medical Billing — Medical Credentialing Explained: Why '
                                   'Enrollment Takes Months [00:01:38]',
                          'url': 'https://www.youtube.com/watch?v=qvunNnHJFIc&t=98s',
                          'relevance': 'Primary practitioner testimony on enrollment timelines gating all '
                                       'billable activity.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'pXp2l5Mh_4k',
                       'title': "Medical Billing vs. Revenue Cycle Management: What's the Difference?",
                       'channel': 'Inlera University',
                       'author': 'Inlera University',
                       'text': 'Now little bit of a disclaimer, most people do not use the terms in the '
                               'right way.',
                       'tip': 'Now little bit of a disclaimer, most people do not use the terms in the '
                              'right way.',
                       'timestamp': 48,
                       'timestamp_seconds': 48,
                       'timestamp_label': '[00:00:48]',
                       'url': 'https://www.youtube.com/watch?v=pXp2l5Mh_4k&t=48s',
                       'markdown': '[00:00:48](https://www.youtube.com/watch?v=pXp2l5Mh_4k&t=48s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'pXp2l5Mh_4k',
                       'title': "Medical Billing vs. Revenue Cycle Management: What's the Difference?",
                       'channel': 'Inlera University',
                       'author': 'Inlera University',
                       'text': 'So the front desk, clinical staff are all a part of the revenue cycle, '
                               'they may not know or identify with their part in the revenue cycle but '
                               'they are absolutely a part of the revenue cycle.',
                       'tip': 'So the front desk, clinical staff are all a part of the revenue cycle, they '
                              'may not know or identify with their part in the revenue cycle but they are '
                              'absolutely a part of the revenue cycle.',
                       'timestamp': 210,
                       'timestamp_seconds': 210,
                       'timestamp_label': '[00:03:30]',
                       'url': 'https://www.youtube.com/watch?v=pXp2l5Mh_4k&t=210s',
                       'markdown': '[00:03:30](https://www.youtube.com/watch?v=pXp2l5Mh_4k&t=210s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ncSDlo_6W10',
                       'title': 'Healthcare Revenue Cycle Management - Introduction',
                       'channel': 'Primerli',
                       'author': 'Primerli',
                       'text': 'Payers demand concrete, detailed documentation and any mistake or missing '
                               'data can be a reason to deny or delay payment.',
                       'tip': 'Payers demand concrete, detailed documentation and any mistake or missing '
                              'data can be a reason to deny or delay payment.',
                       'timestamp': 125,
                       'timestamp_seconds': 125,
                       'timestamp_label': '[00:02:05]',
                       'url': 'https://www.youtube.com/watch?v=ncSDlo_6W10&t=125s',
                       'markdown': '[00:02:05](https://www.youtube.com/watch?v=ncSDlo_6W10&t=125s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9C2mvCHxjt0',
                       'title': 'What is Revenue Cycle Management (RCM) in Healthcare?',
                       'channel': 'Staffingly, Inc',
                       'author': 'Staffingly, Inc',
                       'text': 'If the claim is denied, denial management kicks in, this is where you '
                               'review, correct and resubmit denied claims to ensure no revenue is lost.',
                       'tip': 'If the claim is denied, denial management kicks in, this is where you '
                              'review, correct and resubmit denied claims to ensure no revenue is lost.',
                       'timestamp': 82,
                       'timestamp_seconds': 82,
                       'timestamp_label': '[00:01:22]',
                       'url': 'https://www.youtube.com/watch?v=9C2mvCHxjt0&t=82s',
                       'markdown': '[00:01:22](https://www.youtube.com/watch?v=9C2mvCHxjt0&t=82s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9C2mvCHxjt0',
                       'title': 'What is Revenue Cycle Management (RCM) in Healthcare?',
                       'channel': 'Staffingly, Inc',
                       'author': 'Staffingly, Inc',
                       'text': 'A well-managed RCM process prevents revenue leakage which means your '
                               "practice won't leave money on the table.",
                       'tip': 'A well-managed RCM process prevents revenue leakage which means your '
                              "practice won't leave money on the table.",
                       'timestamp': 50,
                       'timestamp_seconds': 50,
                       'timestamp_label': '[00:00:50]',
                       'url': 'https://www.youtube.com/watch?v=9C2mvCHxjt0&t=50s',
                       'markdown': '[00:00:50](https://www.youtube.com/watch?v=9C2mvCHxjt0&t=50s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LOgSniNbVC4',
                       'title': 'Mastering Revenue Cycle Management Basics for Success, RCM 101',
                       'channel': 'stalwarthealthcare',
                       'author': 'stalwarthealthcare',
                       'text': "The standard benchmark for instance for me, it's for all claims to be "
                               'adjudicated by the payer between 30 to 35 days at the latest.',
                       'tip': "The standard benchmark for instance for me, it's for all claims to be "
                              'adjudicated by the payer between 30 to 35 days at the latest.',
                       'timestamp': 409,
                       'timestamp_seconds': 409,
                       'timestamp_label': '[00:06:49]',
                       'url': 'https://www.youtube.com/watch?v=LOgSniNbVC4&t=409s',
                       'markdown': '[00:06:49](https://www.youtube.com/watch?v=LOgSniNbVC4&t=409s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LOgSniNbVC4',
                       'title': 'Mastering Revenue Cycle Management Basics for Success, RCM 101',
                       'channel': 'stalwarthealthcare',
                       'author': 'stalwarthealthcare',
                       'text': "Transferring collection agency, it's the last resort.",
                       'tip': "Transferring collection agency, it's the last resort.",
                       'timestamp': 492,
                       'timestamp_seconds': 492,
                       'timestamp_label': '[00:08:12]',
                       'url': 'https://www.youtube.com/watch?v=LOgSniNbVC4&t=492s',
                       'markdown': '[00:08:12](https://www.youtube.com/watch?v=LOgSniNbVC4&t=492s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'R34JZgVrWYU',
                       'title': 'Healthcare Revenue Cycle: Payer Mix Explained',
                       'channel': 'AHealthcareZ - Healthcare Finance Explained',
                       'author': 'AHealthcareZ - Healthcare Finance Explained',
                       'text': 'The payer mix is much of much greater importance than the revenue cycle '
                               'itself.',
                       'tip': 'The payer mix is much of much greater importance than the revenue cycle '
                              'itself.',
                       'timestamp': 481,
                       'timestamp_seconds': 481,
                       'timestamp_label': '[00:08:01]',
                       'url': 'https://www.youtube.com/watch?v=R34JZgVrWYU&t=481s',
                       'markdown': '[00:08:01](https://www.youtube.com/watch?v=R34JZgVrWYU&t=481s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'R34JZgVrWYU',
                       'title': 'Healthcare Revenue Cycle: Payer Mix Explained',
                       'channel': 'AHealthcareZ - Healthcare Finance Explained',
                       'author': 'AHealthcareZ - Healthcare Finance Explained',
                       'text': 'Medicaid is only coming in at like 70% of Medicare.',
                       'tip': 'Medicaid is only coming in at like 70% of Medicare.',
                       'timestamp': 236,
                       'timestamp_seconds': 236,
                       'timestamp_label': '[00:03:56]',
                       'url': 'https://www.youtube.com/watch?v=R34JZgVrWYU&t=236s',
                       'markdown': '[00:03:56](https://www.youtube.com/watch?v=R34JZgVrWYU&t=236s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yT0H5h-3Qsc',
                       'title': 'In Practice: Building RCM Automation Around the Realities of Tribal '
                                'Health with Carmen Lovato',
                       'channel': 'Healthcare NOW Radio',
                       'author': 'Healthcare NOW Radio',
                       'text': 'So, the rules engine is generally resolving and automatically fixing '
                               'around 75% of the claims for an organization.',
                       'tip': 'So, the rules engine is generally resolving and automatically fixing around '
                              '75% of the claims for an organization.',
                       'timestamp': 519,
                       'timestamp_seconds': 519,
                       'timestamp_label': '[00:08:39]',
                       'url': 'https://www.youtube.com/watch?v=yT0H5h-3Qsc&t=519s',
                       'markdown': '[00:08:39](https://www.youtube.com/watch?v=yT0H5h-3Qsc&t=519s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yT0H5h-3Qsc',
                       'title': 'In Practice: Building RCM Automation Around the Realities of Tribal '
                                'Health with Carmen Lovato',
                       'channel': 'Healthcare NOW Radio',
                       'author': 'Healthcare NOW Radio',
                       'text': "So, we're looking at 30 days from the time they have the data service to "
                               'the time our claim goes out the door, which is a vast improvement for us '
                               'as a tribal health organization.',
                       'tip': "So, we're looking at 30 days from the time they have the data service to "
                              'the time our claim goes out the door, which is a vast improvement for us as '
                              'a tribal health organization.',
                       'timestamp': 551,
                       'timestamp_seconds': 551,
                       'timestamp_label': '[00:09:11]',
                       'url': 'https://www.youtube.com/watch?v=yT0H5h-3Qsc&t=551s',
                       'markdown': '[00:09:11](https://www.youtube.com/watch?v=yT0H5h-3Qsc&t=551s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'NiQ2OUd9Q4M',
                       'title': 'RCM Software vs Medical Billing Software: What Healthcare Providers '
                                'Actually Need',
                       'channel': 'OSP',
                       'author': 'OSP',
                       'text': 'The main difference is scope.',
                       'tip': 'The main difference is scope.',
                       'timestamp': 106,
                       'timestamp_seconds': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=NiQ2OUd9Q4M&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=NiQ2OUd9Q4M&t=106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'C6SoWSDtmxU',
                       'title': 'Medical Billing Explained | Revenue Cycle Management (RCM Loop) for '
                                'Beginners | Part 1 | WillMedX',
                       'channel': 'WillMedX Healthcare IT Partners',
                       'author': 'WillMedX Healthcare IT Partners',
                       'text': "It's our first defense against the claim denial.",
                       'tip': "It's our first defense against the claim denial.",
                       'timestamp': 48,
                       'timestamp_seconds': 48,
                       'timestamp_label': '[00:00:48]',
                       'url': 'https://www.youtube.com/watch?v=C6SoWSDtmxU&t=48s',
                       'markdown': '[00:00:48](https://www.youtube.com/watch?v=C6SoWSDtmxU&t=48s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_tuqdnltINg',
                       'title': 'Healthcare Finance: The Entire Revenue Cycle Explained in Under 10 Min.',
                       'channel': 'Modern Healthcare Finance & RCM',
                       'author': 'Modern Healthcare Finance & RCM',
                       'text': 'Health systems are spending about 20 billion dollars each year to fight '
                               'denials and a high percentage of claims, 15% are denied by commercial '
                               'insurers even when they were pre-authorized.',
                       'tip': 'Health systems are spending about 20 billion dollars each year to fight '
                              'denials and a high percentage of claims, 15% are denied by commercial '
                              'insurers even when they were pre-authorized.',
                       'timestamp': 418,
                       'timestamp_seconds': 418,
                       'timestamp_label': '[00:06:58]',
                       'url': 'https://www.youtube.com/watch?v=_tuqdnltINg&t=418s',
                       'markdown': '[00:06:58](https://www.youtube.com/watch?v=_tuqdnltINg&t=418s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_tuqdnltINg',
                       'title': 'Healthcare Finance: The Entire Revenue Cycle Explained in Under 10 Min.',
                       'channel': 'Modern Healthcare Finance & RCM',
                       'author': 'Modern Healthcare Finance & RCM',
                       'text': 'It can cost on average about $25 to $117 per claim according to change '
                               'healthcare.',
                       'tip': 'It can cost on average about $25 to $117 per claim according to change '
                              'healthcare.',
                       'timestamp': 439,
                       'timestamp_seconds': 439,
                       'timestamp_label': '[00:07:19]',
                       'url': 'https://www.youtube.com/watch?v=_tuqdnltINg&t=439s',
                       'markdown': '[00:07:19](https://www.youtube.com/watch?v=_tuqdnltINg&t=439s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jKoh1mhCZ-4',
                       'title': 'What is Revenue Cycle Management in Healthcare? | Medical Billing '
                                'Explained',
                       'channel': 'Medical Billing Simplified',
                       'author': 'Medical Billing Simplified',
                       'text': 'One of the most prevalent mistakes is treating revenue cycle management as '
                               'exclusively a back office job.',
                       'tip': 'One of the most prevalent mistakes is treating revenue cycle management as '
                              'exclusively a back office job.',
                       'timestamp': 500,
                       'timestamp_seconds': 500,
                       'timestamp_label': '[00:08:20]',
                       'url': 'https://www.youtube.com/watch?v=jKoh1mhCZ-4&t=500s',
                       'markdown': '[00:08:20](https://www.youtube.com/watch?v=jKoh1mhCZ-4&t=500s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OS-ytFSnOnA',
                       'title': 'Video-2 - How does the US Healthcare System work? Patients, Providers & '
                                'Payers Explained for RCM',
                       'channel': 'JobRath',
                       'author': 'JobRath',
                       'text': "Their actions directly affect a provider's cash flow.",
                       'tip': "Their actions directly affect a provider's cash flow.",
                       'timestamp': 493,
                       'timestamp_seconds': 493,
                       'timestamp_label': '[00:08:13]',
                       'url': 'https://www.youtube.com/watch?v=OS-ytFSnOnA&t=493s',
                       'markdown': '[00:08:13](https://www.youtube.com/watch?v=OS-ytFSnOnA&t=493s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'J_Fr-eMtv20',
                       'title': 'CCHP Animated Video on Telehealth Reimbursement Basics',
                       'channel': 'Center for Connected Health Policy',
                       'author': 'Center for Connected Health Policy',
                       'text': 'As of September 2020, 50 states and DC reimbursed for live video, 17 '
                               'states reimbursed for store and forward and 22 states reimburse for remote '
                               'patient monitoring.',
                       'tip': 'As of September 2020, 50 states and DC reimbursed for live video, 17 states '
                              'reimbursed for store and forward and 22 states reimburse for remote patient '
                              'monitoring.',
                       'timestamp': 404,
                       'timestamp_seconds': 404,
                       'timestamp_label': '[00:06:44]',
                       'url': 'https://www.youtube.com/watch?v=J_Fr-eMtv20&t=404s',
                       'markdown': '[00:06:44](https://www.youtube.com/watch?v=J_Fr-eMtv20&t=404s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CWiPNS39qI0',
                       'title': 'Telehealth Billing and Reimbursement: How Do I Get Paid in 2019',
                       'channel': 'Adirondack Health Institute',
                       'author': 'Adirondack Health Institute',
                       'text': 'Reimbursement will be made to the consulting distant site practitioner at '
                               'a rate of 75 percent of the Medicaid fee for the service provided, this is '
                               'an improvement from 50 percent previously.',
                       'tip': 'Reimbursement will be made to the consulting distant site practitioner at a '
                              'rate of 75 percent of the Medicaid fee for the service provided, this is an '
                              'improvement from 50 percent previously.',
                       'timestamp': 829,
                       'timestamp_seconds': 829,
                       'timestamp_label': '[00:13:49]',
                       'url': 'https://www.youtube.com/watch?v=CWiPNS39qI0&t=829s',
                       'markdown': '[00:13:49](https://www.youtube.com/watch?v=CWiPNS39qI0&t=829s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CWiPNS39qI0',
                       'title': 'Telehealth Billing and Reimbursement: How Do I Get Paid in 2019',
                       'channel': 'Adirondack Health Institute',
                       'author': 'Adirondack Health Institute',
                       'text': 'The Q3014 code for 2019, that reimbursement rate will be twenty six '
                               'dollars and fifteen cents.',
                       'tip': 'The Q3014 code for 2019, that reimbursement rate will be twenty six dollars '
                              'and fifteen cents.',
                       'timestamp': 1744,
                       'timestamp_seconds': 1744,
                       'timestamp_label': '[00:29:04]',
                       'url': 'https://www.youtube.com/watch?v=CWiPNS39qI0&t=1744s',
                       'markdown': '[00:29:04](https://www.youtube.com/watch?v=CWiPNS39qI0&t=1744s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6gjayCBGMHM',
                       'title': 'Telemedicine Reimbursement',
                       'channel': 'Northwest Regional Telehealth Resource Center',
                       'author': 'Northwest Regional Telehealth Resource Center',
                       'text': 'Q3014 is a telehealth originating site facility fee and every year '
                               'Medicare increases the allowable rate and currently in calendar year 2016 '
                               'the amount is twenty-five dollars and ten cents or eighty percent of the '
                               'actual charge.',
                       'tip': 'Q3014 is a telehealth originating site facility fee and every year Medicare '
                              'increases the allowable rate and currently in calendar year 2016 the amount '
                              'is twenty-five dollars and ten cents or eighty percent of the actual '
                              'charge.',
                       'timestamp': 1195,
                       'timestamp_seconds': 1195,
                       'timestamp_label': '[00:19:55]',
                       'url': 'https://www.youtube.com/watch?v=6gjayCBGMHM&t=1195s',
                       'markdown': '[00:19:55](https://www.youtube.com/watch?v=6gjayCBGMHM&t=1195s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6gjayCBGMHM',
                       'title': 'Telemedicine Reimbursement',
                       'channel': 'Northwest Regional Telehealth Resource Center',
                       'author': 'Northwest Regional Telehealth Resource Center',
                       'text': 'We at NRTRC strongly recommend against using the free Skype because it '
                               'appears that it is not HIPAA compatible.',
                       'tip': 'We at NRTRC strongly recommend against using the free Skype because it '
                              'appears that it is not HIPAA compatible.',
                       'timestamp': 1846,
                       'timestamp_seconds': 1846,
                       'timestamp_label': '[00:30:46]',
                       'url': 'https://www.youtube.com/watch?v=6gjayCBGMHM&t=1846s',
                       'markdown': '[00:30:46](https://www.youtube.com/watch?v=6gjayCBGMHM&t=1846s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WZYORLz9wQI',
                       'title': 'How changes in Medicaid reimbursements has opened the gates to telehealth '
                                'fraud',
                       'channel': 'KSL News Utah',
                       'author': 'KSL News Utah',
                       'text': 'They found nationally 4.5 billion dollars in taxpayer money has already '
                               'been pocketed in fraudulent telehealth schemes.',
                       'tip': 'They found nationally 4.5 billion dollars in taxpayer money has already '
                              'been pocketed in fraudulent telehealth schemes.',
                       'timestamp': 53,
                       'timestamp_seconds': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=WZYORLz9wQI&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=WZYORLz9wQI&t=53s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WZYORLz9wQI',
                       'title': 'How changes in Medicaid reimbursements has opened the gates to telehealth '
                                'fraud',
                       'channel': 'KSL News Utah',
                       'author': 'KSL News Utah',
                       'text': 'That person is working 23 hours a day doing eight appointments an hour and '
                               'not even taking a break.',
                       'tip': 'That person is working 23 hours a day doing eight appointments an hour and '
                              'not even taking a break.',
                       'timestamp': 94,
                       'timestamp_seconds': 94,
                       'timestamp_label': '[00:01:34]',
                       'url': 'https://www.youtube.com/watch?v=WZYORLz9wQI&t=94s',
                       'markdown': '[00:01:34](https://www.youtube.com/watch?v=WZYORLz9wQI&t=94s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'qvunNnHJFIc',
                       'title': 'Medical Credentialing Explained: Why Enrollment Takes Months | Netix '
                                'Medical Billing',
                       'channel': 'Netix Medical Billing',
                       'author': 'Netix Medical Billing',
                       'text': 'Medicare takes 60 to 90 days, Medicaid 60 to 180, commercial payers 60 to '
                               '120.',
                       'tip': 'Medicare takes 60 to 90 days, Medicaid 60 to 180, commercial payers 60 to '
                              '120.',
                       'timestamp': 98,
                       'timestamp_seconds': 98,
                       'timestamp_label': '[00:01:38]',
                       'url': 'https://www.youtube.com/watch?v=qvunNnHJFIc&t=98s',
                       'markdown': '[00:01:38](https://www.youtube.com/watch?v=qvunNnHJFIc&t=98s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'qvunNnHJFIc',
                       'title': 'Medical Credentialing Explained: Why Enrollment Takes Months | Netix '
                                'Medical Billing',
                       'channel': 'Netix Medical Billing',
                       'author': 'Netix Medical Billing',
                       'text': 'Then we call the payer every single week until it is loaded.',
                       'tip': 'Then we call the payer every single week until it is loaded.',
                       'timestamp': 79,
                       'timestamp_seconds': 79,
                       'timestamp_label': '[00:01:19]',
                       'url': 'https://www.youtube.com/watch?v=qvunNnHJFIc&t=79s',
                       'markdown': '[00:01:19](https://www.youtube.com/watch?v=qvunNnHJFIc&t=79s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'}]}
