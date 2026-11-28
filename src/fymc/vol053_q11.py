from __future__ import annotations

CHAPTER_11 = {'id': 'Q11',
 'chapter_id': 'Q11',
 'chapter_number': 11,
 'question_number': 11,
 'slug': 'ahcccs-and-payer-enrollment-getting-registered-credentialed-and-paid',
 'question_prompt': "How do you enroll, credential, and bill in a state Medicaid program like Arizona's "
                    'AHCCCS, and what oversight and onboarding requirements come with it?',
 'kicker': 'Q11 / THE BIG MONEY PLAYBOOKS',
 'title': 'AHCCCS and Payer Enrollment: Getting Registered, Credentialed, and Paid in State Medicaid',
 'subtitle': 'AHCCCS program structure and managed care history, Medicaid eligibility categories and ALTCS '
             'long-term care benefits, online application steps, billing resources for new providers, '
             'electronic visit verification provider training, Rural Health Transformation Program '
             'subrecipient onboarding, legislative overhaul proposals and fraud oversight, provider '
             'credentialing and enrollment with Medicare, Medicaid, commercial plans and MCOs including '
             'Wellpoint/Amerigroup, and advanced credentialing practice',
 'layout_template': 'chapter_opener',
 'reading_time_minutes': 15,
 'executive_summary': 'Across these operators the sequence is non-negotiable: enroll with the base state '
                      'Medicaid plan first, then chase managed care contracts. Jennifer Blevins-Smith '
                      'calls base Medicaid the foundation and warns Oregon MCOs are divided by county. '
                      'eClinicAssist and Yenia Servin separate enrollment from credentialing, pushing NPI, '
                      'CAQH attestation and PECOS hygiene before a claim goes out. Jessica Emich times '
                      'Missouri end to end: enrollment once ran about two weeks and now takes about 4 to '
                      'six weeks, follow up after 48 hours, and plan credentialing runs 45 to 60 business '
                      'days. Arizona sets the table with more than 104,000 registered providers and 15 '
                      'contracted health plans, while legislators and the Attorney General fight publicly '
                      'over whether the fraud controls actually work. [Missouri Coalition for Oral Health '
                      '— Yyp3otbmq6s @ 00:19:17] [Missouri Coalition for Oral Health — Yyp3otbmq6s @ '
                      '00:29:45] [AHCCCSgov — Gi260_sG0XI @ 00:01:02]',
 'key_metrics': [{'label': 'Federal clinic or group application fee',
                  'metric': 'Federal clinic or group application fee',
                  'value': '$79',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jessica Emich states the CMS clinic and group application fee charged at '
                             'submission, paid again at the five-year revalidation and waivable when the '
                             'entity already holds a Medicare identification number.',
                  'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:09:44]'},
                 {'label': 'Current state Medicaid enrollment turnaround',
                  'metric': 'Current state Medicaid enrollment turnaround',
                  'value': 'about 4 to six weeks',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Emich reports the enrollment queue was once down to about two weeks and is '
                             'currently taking about 4 to six weeks, with offices told to follow up after '
                             'about 48 hours.',
                  'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]'},
                 {'label': 'Managed care plan credentialing clock',
                  'metric': 'Managed care plan credentialing clock',
                  'value': '45 to 60 business days',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Emich's measured window for plan-side credentialing once a complete file "
                             'reaches the managed care organization, separate from the state enrollment '
                             'queue.',
                  'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:29:45]'},
                 {'label': 'AHCCCS autoverification floor for the payment differential',
                  'metric': 'AHCCCS autoverification floor for the payment differential',
                  'value': '85% minimum autoverification',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The EVV program lead states providers qualify on February and March '
                             'performance and must maintain the 85% monthly average April through '
                             'September 2026 to keep the differential.',
                  'source': '[AHCCCSgov — LZWkqqNTWdI @ 00:18:08]'}],
 'sections': [{'number': 1,
               'title': 'The Practitioner Consensus: State Medicaid ID First, Managed Care Paper Second',
               'paragraphs': ['Every practitioner teaching enrollment states the same ordering rule, and '
                              'they state it bluntly. Jennifer Blevins-Smith of Integral Clinic Solutions '
                              'tells providers that "you first have to get Contracting credentialed with '
                              "the base State Medicaid plan and then you build from there it's like "
                              'setting that Foundation," and she adds that there may be exceptions but she '
                              'has never personally run across them [Navigating the Business of Medicine — '
                              'g28M6JO-FIk @ 00:04:22]. eClinicAssist states the same gate in a single '
                              'line: Medicaid managed care plans need you enrolled with the state first '
                              '[eClinicAssist — PZXhZaZojZs @ 00:01:02]. Jessica Emich, the dental '
                              'Medicaid facilitator for the Missouri Coalition for Oral Health, '
                              'operationalizes it: a Medicaid identification number has to exist before an '
                              'MCO enrollment can be processed, and the managed care only path is a paper '
                              'application she does not recommend because it forces the provider to '
                              're-enroll later and take a new identification number [Missouri Coalition '
                              'for Oral Health — Yyp3otbmq6s @ 00:02:13]. Blevins-Smith is equally direct '
                              'about the consequence of skipping the base step: holding a state Medicaid '
                              'contract does not mean you are automatically contracted and credentialed '
                              'with that insurer\'s MCO plan, and until the MCO paper exists "you cannot '
                              'Bill those community care plans" [Navigating the Business of Medicine — '
                              'g28M6JO-FIk @ 00:04:00].',
                              'The second agreement is vocabulary, and the speakers insist money rides on '
                              'it. Yenia Servin, a CPMS PSC with over 24 years of experience working '
                              'enrollment files, states flatly that credentialing is not the same as '
                              'enrollment, and that the two words describe two different queues with two '
                              'different owners [Conference Panel — JAdTMp04Otw @ 00:05:23]. On the '
                              'government side the distinction gets sharper: with Medicare "they don\'t '
                              'call it credentialing they call it enrollment," because "there\'s no real '
                              'Contracting with Medicare" and "there\'s no Contracting because there\'s no '
                              'negotiating" against a fee schedule that gets published twice a year '
                              '[Navigating the Business of Medicine — 9tVWn4LOHdM @ 00:08:10]. Jessica '
                              'Emich splits her state the same way: MO HealthNet is enrollment, where the '
                              'rates are already set and nothing is negotiable, while managed care is '
                              'credentialing, where rate negotiation is genuinely on the table [Missouri '
                              'Coalition for Oral Health — Yyp3otbmq6s @ 00:01:59]. She then hands '
                              'providers the floor they can argue from, telling them the managed care '
                              'plans are required to pay at least that amount, which converts the '
                              'distinction into a negotiating position rather than a filing trivia '
                              'question [Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:31:48].',
                              'Arizona is where that sequence meets volume. AHCCCS reports more than '
                              '104,000 health care providers registered with the program and, under its '
                              'managed care model, 15 contracted health plans receiving capitated payments '
                              'and carrying responsibility for delivering integrated health care to '
                              'members [AHCCCSgov — Gi260_sG0XI @ 00:01:02]. Integration matters for '
                              'enrollment strategy, because the agency states that ninety-nine percent of '
                              'members are enrolled in integrated plans that provide all physical and '
                              'behavioral health services in a single network of providers, which means '
                              'one contract failure can shut an operator out of both service lines at once '
                              '[AHCCCSgov — Gi260_sG0XI @ 00:02:51]. Insurdinary sizes the member base the '
                              'same direction, describing comprehensive coverage extended to over two and '
                              "a half million Arizonans, about a third of the state's population, which is "
                              'the demand pool a newly enrolled provider is lining up to serve '
                              '[Insurdinary — -bZ_Suv9o1w @ 00:00:18]. On the member side the clock is '
                              'published: most applicants receive a response within forty-five days, with '
                              'special cases like pregnancy or hospitalization receiving a faster '
                              'response, and Community Assistors exist to help people through the online, '
                              'mail or fax application [Insurdinary — -bZ_Suv9o1w @ 00:00:55].'],
               'table': {'caption': 'Baseline prerequisites the practitioners agree on, from identifiers '
                                    'through the state Medicaid file to managed care paper [eClinicAssist '
                                    '— PZXhZaZojZs @ 00:01:02]',
                         'headers': ['Prerequisite Stage',
                                     'What Practitioners Say It Requires',
                                     'Figure, Timing or Condition Stated',
                                     'Expert Source'],
                         'rows': [['Base state Medicaid contract and credentialing',
                                   'Get contracted and credentialed with the base state plan before '
                                   'building anything on top of it',
                                   'Treated as the foundation step, with no exception the speaker has '
                                   'personally run across',
                                   '[Navigating the Business of Medicine — g28M6JO-FIk @ 00:04:22]'],
                                  ['State Medicaid identification number',
                                   'Secure the state Medicaid identification number before any managed '
                                   'care enrollment is processed',
                                   'Managed care only paper path forces re-enrollment and issuance of a '
                                   'new identification number',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:02:13]'],
                                  ['Provider and group identifiers',
                                   'Every practitioner needs a type one number and the group entity gets a '
                                   'type two number',
                                   'Both identifiers are issued free of charge through the national '
                                   'enumerator system',
                                   '[eClinicAssist — PZXhZaZojZs @ 00:00:00]'],
                                  ['Credentialing profile and attestation',
                                   'Maintain the profile that most commercial plans pull your provider '
                                   'data from',
                                   'Re-attest about every 120 days so the file stays usable for committee '
                                   'review',
                                   '[eClinicAssist — PZXhZaZojZs @ 00:00:20]'],
                                  ['Medicare enrollment applications',
                                   'File the individual application for practitioners and the group '
                                   'application for entities',
                                   'Then plan to revalidate about every five years to keep the enrollment '
                                   'alive',
                                   '[eClinicAssist — PZXhZaZojZs @ 00:00:41]'],
                                  ['Arizona billing guidance library',
                                   'Pull the fee-for-service manual and the tribal manual before writing a '
                                   'single claim',
                                   'Over 900 pages of billing guidance sit across the two manuals combined',
                                   '[AHCCCSgov — INRHjNu3V3A @ 00:00:18]']]},
               'pull_quote': '"you first have to get Contracting credentialed with the base State Medicaid '
                             'plan and then you build from there it\'s like setting that Foundation" '
                             '[Navigating the Business of Medicine — g28M6JO-FIk @ 00:04:22]'},
              {'number': 2,
               'title': 'Exact Street Mechanics, Tools & Numbers: Forms, Fees, Clocks and the AHCCCS '
                        'Payment Levers',
               'paragraphs': ["Emich's Missouri walkthrough is the most form-level map on offer, and the "
                              'first trap is navigation: the enrollment application does not sit behind '
                              'the obvious Register button, it lives on the emomed site under External '
                              'Links, which is where she sends every new office [Missouri Coalition for '
                              'Oral Health — Yyp3otbmq6s @ 00:03:05]. The fee gate comes next. CMS charges '
                              'a $79 clinic or group application fee, that same fee is paid again at the '
                              'five-year revalidation, and it is waivable when the entity already holds a '
                              'Medicare identification number [Missouri Coalition for Oral Health — '
                              'Yyp3otbmq6s @ 00:09:44]. The closing step is physical paper: a fax packet '
                              'of the signature page, a license or Social Security card, the business '
                              'organization structure form, and a voided check or bank letter, and she '
                              'warns the signature needs to be an actual signature, not a stamp [Missouri '
                              'Coalition for Oral Health — Yyp3otbmq6s @ 00:17:30]. Servin adds the '
                              'banking detail that kills otherwise clean files: the electronic funds '
                              "transfer information must match exactly as what is listed on that entity's "
                              'IRS letter, and the authorized official has to be listed correctly '
                              '[Conference Panel — JAdTMp04Otw @ 00:01:47].',
                              'The clocks are where the practitioners get specific, and where they admit '
                              'the numbers moved against them. Emich says Missouri enrollment was once '
                              'down to about two weeks and is currently taking about 4 to six weeks, she '
                              'tells offices to give it about 48 hours, a day or two, and then follow up, '
                              'and she flags the hard gate that reviewers cannot start reviewing the '
                              'application until they have that signature page with the PIN number on it '
                              '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]. Plan-side '
                              'credentialing is a different animal, running 45 to 60 business days by her '
                              'count, which is the window a practice has to fund out of pocket or bill '
                              'elsewhere [Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:29:45]. '
                              'MediBillMD puts hard freshness rules around the same files: verifications '
                              'must be no older than 120 days when the credentials committee votes, '
                              'correction requests have to be answered within 14 days, and expired '
                              'attestations cannot be used for review [MediBillMD — lqeRgshbrWc @ '
                              '00:02:00]. eClinicAssist sets the maintenance beat that prevents all of it, '
                              'telling practices to re-attest about every 120 days and to expect '
                              'recredentialing about every three years [eClinicAssist — PZXhZaZojZs @ '
                              '00:00:20].',
                              'Arizona then layers its own payment levers on top of plain enrollment. The '
                              'AHCCCS electronic visit verification team describes a 2% differential '
                              'adjusted payment that applies to all services billed under the provider '
                              'identification number, whether or not the individual service is an EVV '
                              'service, which turns visit data hygiene into a revenue question for the '
                              'entire book [AHCCCSgov — LZWkqqNTWdI @ 00:17:03]. The qualification math is '
                              'published: providers qualify at 85% minimum autoverification for February '
                              'and March, must maintain that 85% monthly average April through September '
                              '2026, and the payment then attaches to dates of service beginning 10/1/2026 '
                              '[AHCCCSgov — LZWkqqNTWdI @ 00:18:08]. On the claim-construction side, '
                              'AHCCCS teaches providers to work the master PDF of the billing manual '
                              'directly, hitting Ctrl+F on the keyboard as a shortcut to type in whatever '
                              'term they need and surface every instance of it, rather than scrolling '
                              'chapter by chapter [AHCCCSgov — INRHjNu3V3A @ 00:01:28]. For tribal and 638 '
                              'operators the relevant book is the separate IHS tribal provider billing '
                              'manual covering the all-inclusive rate, and that manual includes 20 '
                              'chapters of information [AHCCCSgov — INRHjNu3V3A @ 00:01:59].'],
               'table': {'caption': 'Street-level fees, filing steps and payment thresholds as the '
                                    'practitioners state them [Missouri Coalition for Oral Health — '
                                    'Yyp3otbmq6s @ 00:09:44]',
                         'headers': ['Mechanic or Lever',
                                     'Exact Execution Step',
                                     'Figure, Fee or Deadline Stated',
                                     'Expert Source'],
                         'rows': [['Clinic and group enrollment application',
                                   'Open the portal external links area and select the clinic or group '
                                   'application form',
                                   'Application 50 covers the clinic or group, and provider plus place of '
                                   'service both enroll',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:05:16]'],
                                  ['Federal application fee',
                                   'Pay the clinic and group application fee at filing and again at the '
                                   'revalidation cycle',
                                   '$79 fee, repaid at the five-year revalidation, waivable with a '
                                   'Medicare identification',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:09:44]'],
                                  ['State enrollment turnaround and follow-up',
                                   'Submit the file, then call the enrollment unit once the first review '
                                   'window opens',
                                   'Was about two weeks, currently about 4 to six weeks, follow up after '
                                   'about 48 hours',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]'],
                                  ['Managed care credentialing cycle',
                                   'Hand the plan a complete file and expect a committee cycle rather than '
                                   'a same-week answer',
                                   "Plan credentialing takes 45 to 60 business days by the facilitator's "
                                   'own count',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:29:45]'],
                                  ['Differential adjusted payment lever',
                                   'Keep visit verification clean on every visit billed under that '
                                   'provider identification',
                                   'A 2% differential adjusted payment applies to all services under the '
                                   'provider identification',
                                   '[AHCCCSgov — LZWkqqNTWdI @ 00:17:03]'],
                                  ['Autoverification qualification threshold',
                                   'Qualify on February and March performance, then hold the monthly '
                                   'average all year',
                                   '85% minimum autoverification held April through September 2026 for '
                                   'dates of service 10/1/2026',
                                   '[AHCCCSgov — LZWkqqNTWdI @ 00:18:08]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Portal-Level Tricks the Facilitators Actually Use',
                           'body': "Jessica Emich's follow-up rhythm is simple and she repeats it to every "
                                   'office: submit the file, give it about 48 hours, a day or two, and '
                                   'then follow up, because the enrollment unit is currently running about '
                                   '4 to six weeks [Missouri Coalition for Oral Health — Yyp3otbmq6s @ '
                                   '00:19:17].',
                           'items': ['Save often so the system issues a PIN, then copy that PIN into Word '
                                     'so a zero is never read as the letter O [Missouri Coalition for Oral '
                                     'Health — Yyp3otbmq6s @ 00:12:12].',
                                     'Grant each plan its own credentialing profile access explicitly, '
                                     'because access you gave other payers does not carry over [MediBillMD '
                                     '— lqeRgshbrWc @ 00:00:38].',
                                     'Open the master PDF of the billing manual and hit Ctrl+F to surface '
                                     'every instance of a topic such as transportation [AHCCCSgov — '
                                     'INRHjNu3V3A @ 00:01:28].',
                                     "When you cannot find a payer's front door, search the words provider "
                                     'enrollment plus the payer or state name [Navigating the Business of '
                                     'Medicine — 9tVWn4LOHdM @ 00:04:49].']},
               'sop_steps': [{'step': 1,
                              'title': 'Stand up identifiers and the document vault',
                              'action': 'Pull the individual and group identifiers, then assemble the '
                                        'credentialing packet with expiration alerts.',
                              'detail': 'Every provider needs a type one number and the group gets a type '
                                        'two, both free from the national enumerator [eClinicAssist — '
                                        'PZXhZaZojZs @ 00:00:00]; stack state license, DEA, board '
                                        'certification, malpractice coverage, CV and W-9, and re-attest '
                                        'the credentialing profile about every 120 days [eClinicAssist — '
                                        'PZXhZaZojZs @ 00:00:20].'},
                             {'step': 2,
                              'title': 'Enroll with the base state plan before touching any MCO',
                              'action': 'File the base state Medicaid contracting and credentialing '
                                        'package first and get the identification number issued.',
                              'detail': 'Blevins-Smith frames the base state plan as the foundation you '
                                        'build everything else on [Navigating the Business of Medicine — '
                                        'g28M6JO-FIk @ 00:04:22], and Emich confirms the Medicaid '
                                        'identification number must exist before any managed care '
                                        'enrollment can be processed [Missouri Coalition for Oral Health — '
                                        'Yyp3otbmq6s @ 00:02:13].'},
                             {'step': 3,
                              'title': 'Clear the fee and signature gates',
                              'action': 'Pay the application fee, fax the wet-signature packet, and '
                                        'confirm the banking record matches the entity letter.',
                              'detail': 'Budget the $79 clinic or group application fee, which repeats at '
                                        'the five-year revalidation and is waivable with a Medicare '
                                        'identification [Missouri Coalition for Oral Health — Yyp3otbmq6s '
                                        '@ 00:09:44], then fax the signature page, license or Social '
                                        'Security card, business organization structure form and voided '
                                        'check or bank letter with an actual signature rather than a stamp '
                                        '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:17:30].'},
                             {'step': 4,
                              'title': 'Work the plan contracts and hold the Arizona payment levers',
                              'action': 'Queue every managed care application and protect the visit '
                                        'verification performance that carries the payment differential.',
                              'detail': 'Expect plan credentialing to run 45 to 60 business days once the '
                                        'file lands [Missouri Coalition for Oral Health — Yyp3otbmq6s @ '
                                        '00:29:45], and hold 85% minimum autoverification for February and '
                                        'March, maintained monthly April through September 2026, so the '
                                        'payment attaches to dates of service beginning 10/1/2026 '
                                        '[AHCCCSgov — LZWkqqNTWdI @ 00:18:08].'}],
               'pull_quote': '"they cannot start reviewing your application until they have that signature '
                             'page with the pin number on it" [Missouri Coalition for Oral Health — '
                             'Yyp3otbmq6s @ 00:19:34]'},
              {'heading': 'Section 3: Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Nothing divides these operators faster than vocabulary, and the vocabulary '
                              'decides who owns the work inside a clinic. Yenia Servin draws the hard line '
                              'for group enrollment teams, stating flatly that credentialing is not the '
                              "same as enrollment, and telling operators to confirm a payer's own usage by "
                              'talking to that payer directly instead of guessing from a website '
                              '[Conference Panel — JAdTMp04Otw @ 00:05:23]. The Navigating the Business of '
                              'Medicine instructor collapses that same distinction on the federal side, '
                              'noting that with Medicare they do not call it credentialing, they call it '
                              'enrollment, and that there is no real contracting with Medicare because '
                              'there is nothing to negotiate [Navigating the Business of Medicine — '
                              '9tVWn4LOHdM @ 00:08:10]. Jessica Emich splits the question by payer layer '
                              'for dental groups instead: MO HealthNet is enrollment, where the state '
                              'publishes the rate, while managed care is credentialing, which is where '
                              'rate negotiation actually happens [Missouri Coalition for Oral Health — '
                              'Yyp3otbmq6s @ 00:01:59]. eClinicAssist sequences it mechanically across '
                              'commercial and Medicaid managed care alike, teaching that each plan '
                              'credentials you first and then offers a contract [eClinicAssist — '
                              'PZXhZaZojZs @ 00:01:22]. Operators who send the wrong artifact to the wrong '
                              'layer burn calendar time with nothing moving and no one to call.',
                              'The sequencing fight is sharper and costs real money. Jennifer '
                              'Blevins-Smith of Integral Clinic Solutions treats the base state plan as '
                              'bedrock: you first get contracting credentialed with the base state '
                              'Medicaid plan and then you build from there, like setting that foundation, '
                              'and while she concedes there may be some exceptions, she has never run '
                              'across them personally [Navigating the Business of Medicine — g28M6JO-FIk @ '
                              '00:04:22]. Her warning to owners is blunt, because holding a state Medicaid '
                              'number does not mean you are automatically contracted and credentialed with '
                              "that same carrier's managed care plan, and until that second step closes "
                              'you cannot bill those community care plans [Navigating the Business of '
                              'Medicine — g28M6JO-FIk @ 00:03:22]. eClinicAssist states the identical rule '
                              'as a flat prerequisite: Medicaid managed care plans need you enrolled with '
                              'the state first [eClinicAssist — PZXhZaZojZs @ 00:01:02]. Jessica Emich is '
                              'the dissent, reporting that a managed-care-only route genuinely exists on '
                              'paper in her state but refusing to recommend it, because taking it forces '
                              'the practice to re-enroll later and accept a new identification number '
                              '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:02:30]. The '
                              'disagreement is about damage, not doctrine: the shortcut buys earlier plan '
                              'access and repays it in duplicated paperwork.',
                              'Timelines and leverage are where published guidance and lived experience '
                              'diverge hardest, and the speakers quote very different clocks. Emich says '
                              'her dental enrollees once had state enrollment down to about two weeks, '
                              'that it is currently taking about 4 to six weeks, and that the right habit '
                              'is to give it about 48 hours, a day or two, and then follow up by phone '
                              '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]. The managed '
                              'care layer runs on a completely separate calendar, which she budgets at 45 '
                              'to 60 business days before a plan votes [Missouri Coalition for Oral Health '
                              '— Yyp3otbmq6s @ 00:29:45]. On the member side, Insurdinary reports most '
                              'applicants receive a response within forty-five days, with special cases '
                              'like pregnancy or hospitalization receiving a faster response, which sets '
                              'the enrollment pipeline a practice can actually count on [Insurdinary — '
                              '-bZ_Suv9o1w @ 00:00:55]. Geography then decides whether a panel is even '
                              'reachable: Blevins-Smith describes managed care organizations divided by '
                              'county, so an out-of-county contract requires proving a specialty shortage '
                              'or sitting on a two-county boundary [Navigating the Business of Medicine — '
                              'g28M6JO-FIk @ 00:02:05]. Two operators quoting the same payer can therefore '
                              'be both right and months apart.'],
               'key_metrics': [{'label': 'State Medicaid enrollment turnaround quoted today',
                                'metric': 'State Medicaid enrollment turnaround quoted today',
                                'value': 'about 4 to six weeks',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Emich says the same pipeline was once down to about two weeks, '
                                           'and advises a follow-up call after about 48 hours, a day or '
                                           'two.',
                                'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]'},
                               {'label': 'Managed care credentialing window after state enrollment',
                                'metric': 'Managed care credentialing window after state enrollment',
                                'value': '45 to 60 business days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The plan layer runs on its own calendar once the state '
                                           'identification number exists.',
                                'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:29:45]'},
                               {'label': 'Clinic and group application fee at enrollment',
                                'metric': 'Clinic and group application fee at enrollment',
                                'value': '$79',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Emich reports the fee is repaid again at revalidation and can '
                                           'be waived when a Medicare identification number already '
                                           'exists.',
                                'source': '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:09:44]'},
                               {'label': 'Member application response window',
                                'metric': 'Member application response window',
                                'value': 'within forty-five days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Insurdinary reports faster handling for pregnancy or '
                                           'hospitalization cases.',
                                'source': '[Insurdinary — -bZ_Suv9o1w @ 00:00:55]'}],
               'table': {'caption': 'Side-by-side playbooks where the speakers openly diverge, set against '
                                    'a managed care market where 15 contracted health plans receive '
                                    'capitated payments [AHCCCSgov — Gi260_sG0XI @ 00:01:22].',
                         'headers': ['Contested Decision',
                                     'Playbook A As Taught',
                                     'Playbook B As Taught',
                                     'Expert Source'],
                         'rows': [['Naming the gateway before you staff the function',
                                   'Treat credentialing and enrollment as two separate workstreams with '
                                   'separate owners',
                                   'Call it enrollment on the federal side, where there is no contracting '
                                   'and no negotiating',
                                   '[Conference Panel — JAdTMp04Otw @ 00:05:23]; [Navigating the Business '
                                   'of Medicine — 9tVWn4LOHdM @ 00:07:49]'],
                                  ['Order of operations into managed care plans',
                                   'Base state Medicaid plan first, then build every plan contract from '
                                   'that foundation',
                                   'A paper managed-care-only route exists but forces later re-enrollment '
                                   'and a new identification number',
                                   '[Navigating the Business of Medicine — g28M6JO-FIk @ 00:04:22]; '
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:02:30]'],
                                  ['Realistic clock you quote to ownership',
                                   'State enrollment currently about 4 to six weeks, once down to about '
                                   'two weeks',
                                   'Plan credentialing budgeted separately at 45 to 60 business days '
                                   'before a vote',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:17]; '
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:29:45]'],
                                  ['Where payers actually pull your credentialing data',
                                   'Keep the central profile current and re-attest every 120 days so '
                                   'commercial plans can pull',
                                   'Each plan needs its own access grant, because access you gave other '
                                   'payers does not carry over',
                                   '[eClinicAssist — PZXhZaZojZs @ 00:00:20]; [MediBillMD — lqeRgshbrWc @ '
                                   '00:00:38]'],
                                  ['Rate leverage once the panel finally opens',
                                   'Federal side offers no contracting and no negotiating against the '
                                   'published schedule',
                                   'Managed care plans are required to pay at least the state amount, so '
                                   'negotiate upward from it',
                                   '[Navigating the Business of Medicine — 9tVWn4LOHdM @ 00:07:49]; '
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:31:48]'],
                                  ['Getting onto a geographically closed panel',
                                   'County-divided plans require proving a specialty shortage or a '
                                   'two-county boundary position',
                                   'Bordering-state providers can be treated as in-state providers for '
                                   'enrollment purposes',
                                   '[Navigating the Business of Medicine — g28M6JO-FIk @ 00:02:05]; '
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:23:10]']]}},
              {'heading': 'Section 4: Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ["Arizona's newest payment trap is arithmetic, not paperwork. The AHCCCS "
                              'electronic visit verification lead walks providers through a differential '
                              'adjusted payment worth 2% paid on all services billed under the provider '
                              'identification number, whether or not the service itself is '
                              'verification-eligible [AHCCCSgov — LZWkqqNTWdI @ 00:17:03]. Qualification '
                              'is a measured threshold rather than an application: hit a minimum 85% '
                              'autoverification rate for February and March, then hold an 85% monthly '
                              'average from April through September 2026, and the payment attaches to '
                              'later dates of service [AHCCCSgov — LZWkqqNTWdI @ 00:18:08]. The reversal '
                              'clause is where agencies lose revenue they already modeled, because if you '
                              'do not maintain that 85% monthly average and you are in January of 27 when '
                              'you drop below it, that is the last month you are paid [AHCCCSgov — '
                              'LZWkqqNTWdI @ 00:19:41]. The opposite result draws fire too: perfect scores '
                              'get investigated, since the program lead says it is impossible unless maybe '
                              'you serve like two members to be 100% all the time, given the nature of '
                              'service delivery and everyday things that happen [AHCCCSgov — LZWkqqNTWdI @ '
                              '00:21:31]. Agencies treating the differential as found money rather than a '
                              'monthly operating metric lose it mid-cycle.',
                              'The grant layer runs on rules that punish ordinary billing habits. The '
                              'rural health onboarding team separates the two revenue logics outright, '
                              'warning subrecipients that managing a federal grant is different from '
                              'billing Medicaid and that the habits transfer badly [AHCCCSgov — '
                              'OPaWYoWNA5w @ 00:09:55]. The first trap is optimism about approvals, '
                              'because the most important thing the program officers repeat is that '
                              'submitting a request is not approval, and spend committed before written '
                              'approval arrives is spend the organization eats [AHCCCSgov — OPaWYoWNA5w @ '
                              '00:21:11]. The second trap is the one clinic and tribal operators walk into '
                              'fastest, which is stacking award dollars on top of billable encounters when '
                              'the standing rule is that these funds should not duplicate charges already '
                              'reimbursable through Medicaid [AHCCCSgov — OPaWYoWNA5w @ 00:26:17]. The '
                              'third is reporting blindness downstream: any subcontracts that are more '
                              'than $30,000 do need to be included in downstream reporting, so a clinic '
                              'handing work to a staffing or technology partner inherits a disclosure '
                              'obligation it never priced into the budget [AHCCCSgov — OPaWYoWNA5w @ '
                              '00:35:29]. These are reimbursement awards, so every control failure '
                              'surfaces first as a cash gap, not a letter.',
                              'Then come the mundane killers that stall files nobody is watching. On the '
                              'member application, a single data-entry slip is terminal rather than '
                              'correctable, because adding an extra zero to your income will trigger an '
                              'automatic denial, right alongside incorrect birth dates and misspelled '
                              'names [GardenShop.Pro — UPE5Sr7xSE4 @ 00:03:05]. On the provider side, '
                              "Jessica Emich's hardest-won lesson is that reviewers cannot start reviewing "
                              'your application until they have that signature page with the PIN number on '
                              'it, so a packet sitting in a fax queue without that page is not pending, it '
                              'is invisible [Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:34]. '
                              'Response windows get brutal once a file is live, and attorney Emily Kyle '
                              'reports the long-term care agency generally gives a whopping 10 days to '
                              'respond to their request for information, which is exactly why she treats '
                              'the financial power of attorney as the document that keeps a case breathing '
                              '[Mushkatel, Gobbato, & Kile, P.L.L.C. — rNhJfMjwiV8 @ 00:51:17]. The '
                              "enforcement weather is live as well, with the Attorney General's office "
                              'reporting it has indicted 140 people and is actively working with the FBI '
                              'on every Medicaid fraud complaint that comes in [Arizona’s Family (3TV / '
                              'CBS 5) — 8NQDphNLNQ8 @ 00:01:34].'],
               'key_metrics': [{'label': 'Differential adjusted payment on provider identification '
                                         'services',
                                'metric': 'Differential adjusted payment on provider identification '
                                          'services',
                                'value': '2%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Paid across all services under the provider identification '
                                           'number, verification-eligible or not.',
                                'source': '[AHCCCSgov — LZWkqqNTWdI @ 00:17:03]'},
                               {'label': 'Autoverification floor to qualify and keep the payment',
                                'metric': 'Autoverification floor to qualify and keep the payment',
                                'value': '85%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Measured for February and March to qualify, then held as a '
                                           'monthly average thereafter.',
                                'source': '[AHCCCSgov — LZWkqqNTWdI @ 00:18:08]'},
                               {'label': 'Subcontract threshold triggering downstream reporting',
                                'metric': 'Subcontract threshold triggering downstream reporting',
                                'value': '$30,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Any subcontract above that amount must be captured in the '
                                           "subrecipient's downstream reporting.",
                                'source': '[AHCCCSgov — OPaWYoWNA5w @ 00:35:29]'},
                               {'label': 'Medicaid fraud defendants indicted by the Attorney General',
                                'metric': 'Medicaid fraud defendants indicted by the Attorney General',
                                'value': '140 people',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Reported alongside active FBI coordination on every incoming '
                                           'fraud complaint.',
                                'source': '[Arizona’s Family (3TV / CBS 5) — 8NQDphNLNQ8 @ 00:01:34]'}],
               'table': {'caption': 'Failure modes the speakers reported firsthand, mapped across programs '
                                    'whose requirements vary depending on the program [AHCCCSgov — '
                                    'EA7pPNLeO1w @ 00:00:36].',
                         'headers': ['Failure Mode',
                                     'Reported Consequence',
                                     'Counter-Move Taught',
                                     'Expert Source'],
                         'rows': [['Falling below the autoverification floor mid-year',
                                   'Drop below that 85% average in January of 27 and that is the last paid '
                                   'month',
                                   'Pull the visit verification summary report monthly and read the '
                                   'verified bucket columns',
                                   '[AHCCCSgov — LZWkqqNTWdI @ 00:19:41]; [AHCCCSgov — LZWkqqNTWdI @ '
                                   '00:13:45]'],
                                  ['Billing the wrong plan after you already qualified',
                                   'Incorrect managed care billing can forfeit the differential payment '
                                   'outright',
                                   'No sign-up exists; the state qualifies providers and instructs the '
                                   'plans directly',
                                   '[AHCCCSgov — LZWkqqNTWdI @ 00:30:40]; [AHCCCSgov — LZWkqqNTWdI @ '
                                   '00:30:20]'],
                                  ['Treating a submitted grant request as a decision',
                                   'Spend committed ahead of written approval becomes an unallowable cost',
                                   'Hold all capital purchases for written pre-approval even when they sit '
                                   'in the budget',
                                   '[AHCCCSgov — OPaWYoWNA5w @ 00:21:11]; [AHCCCSgov — OPaWYoWNA5w @ '
                                   '00:48:07]'],
                                  ['Stacking award dollars onto billable encounters',
                                   'Funds must not duplicate charges already reimbursable through Medicaid',
                                   'Split the billable encounter from the grant-funded build before '
                                   'invoicing either one',
                                   '[AHCCCSgov — OPaWYoWNA5w @ 00:26:17]'],
                                  ['Packet faxed without the signed page attached',
                                   'Reviewers cannot start the review until the signature page with the '
                                   'PIN arrives',
                                   'Use an actual signature rather than a stamp, then follow up within a '
                                   'day or two',
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:19:34]; '
                                   '[Missouri Coalition for Oral Health — Yyp3otbmq6s @ 00:16:26]'],
                                  ['Enforcement blowback landing on legitimate operators',
                                   'Program changes forced many providers to close small businesses, '
                                   'leaving care gaps',
                                   'Track the oversight hearings and the bills being considered to tighten '
                                   'program oversight',
                                   '[Arizona’s Family (3TV / CBS 5) — J5zt3kqydD8 @ 00:02:09]; [Arizona’s '
                                   'Family (3TV / CBS 5) — 8NQDphNLNQ8 @ 00:02:13]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Checks Before You Send The Next Invoice',
                           'body': 'The speakers test the same four conditions before a dollar moves, and '
                                   'the blunt version is that you have to have data in the system in order '
                                   'to get paid [AHCCCSgov — LZWkqqNTWdI @ 00:46:12]. [MediBillMD — '
                                   'lqeRgshbrWc @ 00:02:00]',
                           'items': ['Confirm verification data exists for every visit you intend to bill, '
                                     'including paper timesheets from no-signal areas that still must be '
                                     'entered [AHCCCSgov — LZWkqqNTWdI @ 00:46:12].',
                                     'Confirm entered times match the exact time the person started and '
                                     'ended the visit, not what the schedule said [AHCCCSgov — LZWkqqNTWdI '
                                     '@ 00:33:20].',
                                     'Confirm every subcontract more than $30,000 is captured in '
                                     'downstream reporting before the reimbursement request goes in '
                                     '[AHCCCSgov — OPaWYoWNA5w @ 00:35:29].',
                                     'Confirm budget movement stays inside the 10% standard the program '
                                     'follows, or secure a formal modification first [AHCCCSgov — '
                                     'OPaWYoWNA5w @ 00:59:11].']}}],
 'pull_quote': 'Yes, because you have to have data in the EVV system in order to get paid. [AHCCCSgov — '
               'LZWkqqNTWdI @ 00:46:12]',
 'diagram_id': 'diag-06',
 'action_checklist': ['Open the billing manuals from the Resources menu and hit Ctrl+F in the master PDF '
                      'to search every chapter for your service line [AHCCCSgov — INRHjNu3V3A @ 00:01:28].',
                      'Secure a type one individual number for every provider and a type two for the '
                      'group, both free from the national registry [eClinicAssist — PZXhZaZojZs @ '
                      '00:00:00].',
                      'Get contracting credentialed with the base state Medicaid plan first, then build '
                      'managed care contracts from that foundation [Navigating the Business of Medicine — '
                      'g28M6JO-FIk @ 00:04:22].',
                      'Answer any correction requests within 14 days and keep verifications no older than '
                      '120 days when the credentials committee votes [MediBillMD — lqeRgshbrWc @ '
                      '00:02:00].',
                      'Send the signature page carrying the PIN number immediately, because reviewers '
                      'cannot start reviewing the application without it [Missouri Coalition for Oral '
                      'Health — Yyp3otbmq6s @ 00:19:34].',
                      'Hold a minimum 85% autoverification rate for February and March to qualify for the '
                      'payment differential [AHCCCSgov — LZWkqqNTWdI @ 00:18:08].'],
 'statutory_citations': [{'title': 'AHCCCSgov — AHCCCS Provider Training 20260212 180352UTC Meeting '
                                   'Recording [00:19:41]',
                          'url': 'https://www.youtube.com/watch?v=LZWkqqNTWdI&t=1181s',
                          'relevance': 'Primary practitioner testimony on the 85% monthly autoverification '
                                       'average that keeps the 2% differential adjusted payment alive.'},
                         {'title': 'AHCCCSgov — AHCCCS Rural Health Transformation Program (RHTP) '
                                   'Subrecipient Onboarding Session – November 2026 [00:21:11]',
                          'url': 'https://www.youtube.com/watch?v=OPaWYoWNA5w&t=1271s',
                          'relevance': 'Primary practitioner testimony on why submitting a request is not '
                                       'approval under a reimbursement-based award.'},
                         {'title': 'Missouri Coalition for Oral Health — MO Medicaid: Credentialing  101 '
                                   '[00:29:45]',
                          'url': 'https://www.youtube.com/watch?v=Yyp3otbmq6s&t=1785s',
                          'relevance': 'Primary practitioner testimony on managed care credentialing '
                                       'running 45 to 60 business days after state enrollment.'},
                         {'title': 'Navigating the Business of Medicine — Medicaid Credentialing & MCO '
                                   'Plans: What You Need to Know [00:04:22]',
                          'url': 'https://www.youtube.com/watch?v=g28M6JO-FIk&t=262s',
                          'relevance': 'Primary practitioner testimony on sequencing base state Medicaid '
                                       'enrollment before any managed care contract.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Gi260_sG0XI',
                       'title': 'AHCCCS 101',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'More than 104,000 health care providers are registered with access.',
                       'tip': 'More than 104,000 health care providers are registered with access.',
                       'timestamp': 62,
                       'timestamp_seconds': 62,
                       'timestamp_label': '[00:01:02]',
                       'url': 'https://www.youtube.com/watch?v=Gi260_sG0XI&t=62s',
                       'markdown': '[00:01:02](https://www.youtube.com/watch?v=Gi260_sG0XI&t=62s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Gi260_sG0XI',
                       'title': 'AHCCCS 101',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'Under the managed care model 15 contracted health plans receive capitated '
                               'payments and are responsible for the delivery of integrated health care to '
                               'members.',
                       'tip': 'Under the managed care model 15 contracted health plans receive capitated '
                              'payments and are responsible for the delivery of integrated health care to '
                              'members.',
                       'timestamp': 82,
                       'timestamp_seconds': 82,
                       'timestamp_label': '[00:01:22]',
                       'url': 'https://www.youtube.com/watch?v=Gi260_sG0XI&t=82s',
                       'markdown': '[00:01:22](https://www.youtube.com/watch?v=Gi260_sG0XI&t=82s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EA7pPNLeO1w',
                       'title': 'AHCCCS Explains... Medicaid Eligibilty',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': "Adults ages 19-64 may qualify for AHCCCS services if they don't fall into "
                               'one of our other adult programs.',
                       'tip': "Adults ages 19-64 may qualify for AHCCCS services if they don't fall into "
                              'one of our other adult programs.',
                       'timestamp': 57,
                       'timestamp_seconds': 57,
                       'timestamp_label': '[00:00:57]',
                       'url': 'https://www.youtube.com/watch?v=EA7pPNLeO1w&t=57s',
                       'markdown': '[00:00:57](https://www.youtube.com/watch?v=EA7pPNLeO1w&t=57s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OPaWYoWNA5w',
                       'title': 'AHCCCS Rural Health Transformation Program (RHTP) Subrecipient Onboarding '
                                'Session – November 2026',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'The most important thing here is submitting a request is not approval.',
                       'tip': 'The most important thing here is submitting a request is not approval.',
                       'timestamp': 1271,
                       'timestamp_seconds': 1271,
                       'timestamp_label': '[00:21:11]',
                       'url': 'https://www.youtube.com/watch?v=OPaWYoWNA5w&t=1271s',
                       'markdown': '[00:21:11](https://www.youtube.com/watch?v=OPaWYoWNA5w&t=1271s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OPaWYoWNA5w',
                       'title': 'AHCCCS Rural Health Transformation Program (RHTP) Subrecipient Onboarding '
                                'Session – November 2026',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'For example, any subcontracts that are more than $30,000 do need to be '
                               'included in downstream reporting.',
                       'tip': 'For example, any subcontracts that are more than $30,000 do need to be '
                              'included in downstream reporting.',
                       'timestamp': 2129,
                       'timestamp_seconds': 2129,
                       'timestamp_label': '[00:35:29]',
                       'url': 'https://www.youtube.com/watch?v=OPaWYoWNA5w&t=2129s',
                       'markdown': '[00:35:29](https://www.youtube.com/watch?v=OPaWYoWNA5w&t=2129s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OPaWYoWNA5w',
                       'title': 'AHCCCS Rural Health Transformation Program (RHTP) Subrecipient Onboarding '
                                'Session – November 2026',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'However, managing a federal grant is different from billing Medicaid.',
                       'tip': 'However, managing a federal grant is different from billing Medicaid.',
                       'timestamp': 595,
                       'timestamp_seconds': 595,
                       'timestamp_label': '[00:09:55]',
                       'url': 'https://www.youtube.com/watch?v=OPaWYoWNA5w&t=595s',
                       'markdown': '[00:09:55](https://www.youtube.com/watch?v=OPaWYoWNA5w&t=595s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LZWkqqNTWdI',
                       'title': 'AHCCCS Provider Training 20260212 180352UTC Meeting Recording',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': "If you do not maintain that 85% monthly average, so you're in January of "
                               "27 and you drop below that 85% average, that's the last month.",
                       'tip': "If you do not maintain that 85% monthly average, so you're in January of 27 "
                              "and you drop below that 85% average, that's the last month.",
                       'timestamp': 1181,
                       'timestamp_seconds': 1181,
                       'timestamp_label': '[00:19:41]',
                       'url': 'https://www.youtube.com/watch?v=LZWkqqNTWdI&t=1181s',
                       'markdown': '[00:19:41](https://www.youtube.com/watch?v=LZWkqqNTWdI&t=1181s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LZWkqqNTWdI',
                       'title': 'AHCCCS Provider Training 20260212 180352UTC Meeting Recording',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': 'Yes, because you have to have data in the EVV system in order to get paid.',
                       'tip': 'Yes, because you have to have data in the EVV system in order to get paid.',
                       'timestamp': 2772,
                       'timestamp_seconds': 2772,
                       'timestamp_label': '[00:46:12]',
                       'url': 'https://www.youtube.com/watch?v=LZWkqqNTWdI&t=2772s',
                       'markdown': '[00:46:12](https://www.youtube.com/watch?v=LZWkqqNTWdI&t=2772s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LZWkqqNTWdI',
                       'title': 'AHCCCS Provider Training 20260212 180352UTC Meeting Recording',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': "So, we need to be careful that we're not just adjusting to what the "
                               "schedule is, that we're adjusting to the exact time that the person "
                               'started and ended the visit.',
                       'tip': "So, we need to be careful that we're not just adjusting to what the "
                              "schedule is, that we're adjusting to the exact time that the person started "
                              'and ended the visit.',
                       'timestamp': 2000,
                       'timestamp_seconds': 2000,
                       'timestamp_label': '[00:33:20]',
                       'url': 'https://www.youtube.com/watch?v=LZWkqqNTWdI&t=2000s',
                       'markdown': '[00:33:20](https://www.youtube.com/watch?v=LZWkqqNTWdI&t=2000s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rNhJfMjwiV8',
                       'title': 'Arizona Medicaid: ALTCS Benefits Explained - Mushkatel, Gobbato, & Kile',
                       'channel': 'Mushkatel, Gobbato, & Kile, P.L.L.C.',
                       'author': 'Mushkatel, Gobbato, & Kile, P.L.L.C.',
                       'text': 'Altex generally gives us a whopping 10 days to respond to their request '
                               'for information.',
                       'tip': 'Altex generally gives us a whopping 10 days to respond to their request for '
                              'information.',
                       'timestamp': 3077,
                       'timestamp_seconds': 3077,
                       'timestamp_label': '[00:51:17]',
                       'url': 'https://www.youtube.com/watch?v=rNhJfMjwiV8&t=3077s',
                       'markdown': '[00:51:17](https://www.youtube.com/watch?v=rNhJfMjwiV8&t=3077s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'INRHjNu3V3A',
                       'title': 'BIlling Resources for New Providers',
                       'channel': 'AHCCCSgov',
                       'author': 'AHCCCSgov',
                       'text': "Between the two manuals there's over 900 pages of billing guidance.",
                       'tip': "Between the two manuals there's over 900 pages of billing guidance.",
                       'timestamp': 18,
                       'timestamp_seconds': 18,
                       'timestamp_label': '[00:00:18]',
                       'url': 'https://www.youtube.com/watch?v=INRHjNu3V3A&t=18s',
                       'markdown': '[00:00:18](https://www.youtube.com/watch?v=INRHjNu3V3A&t=18s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-bZ_Suv9o1w',
                       'title': 'How to Navigate Arizona Medicaid Like a Pro',
                       'channel': 'Insurdinary',
                       'author': 'Insurdinary',
                       'text': 'Most applicants receive a response within forty-five days, with special '
                               'cases like pregnancy or hospitalization receiving a faster response.',
                       'tip': 'Most applicants receive a response within forty-five days, with special '
                              'cases like pregnancy or hospitalization receiving a faster response.',
                       'timestamp': 55,
                       'timestamp_seconds': 55,
                       'timestamp_label': '[00:00:55]',
                       'url': 'https://www.youtube.com/watch?v=-bZ_Suv9o1w&t=55s',
                       'markdown': '[00:00:55](https://www.youtube.com/watch?v=-bZ_Suv9o1w&t=55s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'J5zt3kqydD8',
                       'title': "GOP senator explains her bill to overhaul Arizona's Medicaid system",
                       'channel': 'Arizona’s Family (3TV / CBS 5)',
                       'author': 'Arizona’s Family (3TV / CBS 5)',
                       'text': 'That has forced many providers to close their small businesses leaving '
                               'gaps and care for vulnerable people.',
                       'tip': 'That has forced many providers to close their small businesses leaving gaps '
                              'and care for vulnerable people.',
                       'timestamp': 129,
                       'timestamp_seconds': 129,
                       'timestamp_label': '[00:02:09]',
                       'url': 'https://www.youtube.com/watch?v=J5zt3kqydD8&t=129s',
                       'markdown': '[00:02:09](https://www.youtube.com/watch?v=J5zt3kqydD8&t=129s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8NQDphNLNQ8',
                       'title': 'Lawmakers demand action on Arizona Medicaid fraud; AG pushes back',
                       'channel': 'Arizona’s Family (3TV / CBS 5)',
                       'author': 'Arizona’s Family (3TV / CBS 5)',
                       'text': 'She said her office has indicted 140 people and is actively working with '
                               'the FBI to investigate every Medicaid fraud complaint that comes in.',
                       'tip': 'She said her office has indicted 140 people and is actively working with '
                              'the FBI to investigate every Medicaid fraud complaint that comes in.',
                       'timestamp': 94,
                       'timestamp_seconds': 94,
                       'timestamp_label': '[00:01:34]',
                       'url': 'https://www.youtube.com/watch?v=8NQDphNLNQ8&t=94s',
                       'markdown': '[00:01:34](https://www.youtube.com/watch?v=8NQDphNLNQ8&t=94s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UPE5Sr7xSE4',
                       'title': 'How to apply for Medicaid online in Arizona',
                       'channel': 'GardenShop.Pro',
                       'author': 'GardenShop.Pro',
                       'text': 'Adding an extra zero to your income, for example, will trigger an '
                               'automatic denial.',
                       'tip': 'Adding an extra zero to your income, for example, will trigger an automatic '
                              'denial.',
                       'timestamp': 185,
                       'timestamp_seconds': 185,
                       'timestamp_label': '[00:03:05]',
                       'url': 'https://www.youtube.com/watch?v=UPE5Sr7xSE4&t=185s',
                       'markdown': '[00:03:05](https://www.youtube.com/watch?v=UPE5Sr7xSE4&t=185s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g28M6JO-FIk',
                       'title': 'Medicaid Credentialing & MCO Plans: What You Need to Know',
                       'channel': 'Navigating the Business of Medicine',
                       'author': 'Navigating the Business of Medicine',
                       'text': 'You first have to get contracting credentialed with the base state '
                               "Medicaid plan and then you build from there, it's like setting that "
                               'foundation.',
                       'tip': 'You first have to get contracting credentialed with the base state Medicaid '
                              "plan and then you build from there, it's like setting that foundation.",
                       'timestamp': 262,
                       'timestamp_seconds': 262,
                       'timestamp_label': '[00:04:22]',
                       'url': 'https://www.youtube.com/watch?v=g28M6JO-FIk&t=262s',
                       'markdown': '[00:04:22](https://www.youtube.com/watch?v=g28M6JO-FIk&t=262s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9tVWn4LOHdM',
                       'title': 'Credentialing with Medicare & Medicaid: Enrollment Simplified for '
                                'Providers',
                       'channel': 'Navigating the Business of Medicine',
                       'author': 'Navigating the Business of Medicine',
                       'text': "They don't call it credentialing, they call it enrollment.",
                       'tip': "They don't call it credentialing, they call it enrollment.",
                       'timestamp': 490,
                       'timestamp_seconds': 490,
                       'timestamp_label': '[00:08:10]',
                       'url': 'https://www.youtube.com/watch?v=9tVWn4LOHdM&t=490s',
                       'markdown': '[00:08:10](https://www.youtube.com/watch?v=9tVWn4LOHdM&t=490s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PZXhZaZojZs',
                       'title': 'How to Get Credentialed with Medicare, Medicaid & Commercial Insurance | '
                                'eCA',
                       'channel': 'eClinicAssist',
                       'author': 'eClinicAssist',
                       'text': 'Most commercial plans pull your data from it, so re-attest every 120 days.',
                       'tip': 'Most commercial plans pull your data from it, so re-attest every 120 days.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=PZXhZaZojZs&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=PZXhZaZojZs&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lqeRgshbrWc',
                       'title': 'Wellpoint Credentialing Guide: How to Join the Wellpoint (Amerigroup) '
                                'Network',
                       'channel': 'MediBillMD',
                       'author': 'MediBillMD',
                       'text': 'Verifications must be no older than 120 days when the credentials '
                               'committee votes.',
                       'tip': 'Verifications must be no older than 120 days when the credentials committee '
                              'votes.',
                       'timestamp': 120,
                       'timestamp_seconds': 120,
                       'timestamp_label': '[00:02:00]',
                       'url': 'https://www.youtube.com/watch?v=lqeRgshbrWc&t=120s',
                       'markdown': '[00:02:00](https://www.youtube.com/watch?v=lqeRgshbrWc&t=120s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JAdTMp04Otw',
                       'title': 'Credentialing 102 and 103: Detailed Guide to Provider Enrollment and '
                                'Advanced Credentialing for 2025',
                       'channel': 'Conference Panel',
                       'author': 'Conference Panel',
                       'text': 'Credentialing is not the same as enrollment.',
                       'tip': 'Credentialing is not the same as enrollment.',
                       'timestamp': 323,
                       'timestamp_seconds': 323,
                       'timestamp_label': '[00:05:23]',
                       'url': 'https://www.youtube.com/watch?v=JAdTMp04Otw&t=323s',
                       'markdown': '[00:05:23](https://www.youtube.com/watch?v=JAdTMp04Otw&t=323s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Yyp3otbmq6s',
                       'title': 'MO Medicaid: Credentialing  101',
                       'channel': 'Missouri Coalition for Oral Health',
                       'author': 'Missouri Coalition for Oral Health',
                       'text': 'Their credentialing takes 45 to 60 business days.',
                       'tip': 'Their credentialing takes 45 to 60 business days.',
                       'timestamp': 1785,
                       'timestamp_seconds': 1785,
                       'timestamp_label': '[00:29:45]',
                       'url': 'https://www.youtube.com/watch?v=Yyp3otbmq6s&t=1785s',
                       'markdown': '[00:29:45](https://www.youtube.com/watch?v=Yyp3otbmq6s&t=1785s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'}]}
