from __future__ import annotations

CHAPTER_4 = {'id': 'Q4',
 'chapter_id': 'Q4',
 'chapter_number': 4,
 'question_number': 4,
 'slug': 'medicaid-financing-reform-payer-rules-operator-must-live-with',
 'question_prompt': 'How is Medicaid financed and governed state by state, and what do OBBBA reform, work '
                    'requirements, hospital payment mechanics, HCC coding, interoperability rules, and MCO '
                    "expectations mean for a provider's revenue?",
 'kicker': 'Q4 / THE BIG MONEY PLAYBOOKS',
 'title': 'Medicaid Financing, Reform, and Payer Rules the Operator Has to Live With',
 'subtitle': 'State-by-state Medicaid billing rules, hospital payment and financing, OBBBA Medicaid reform '
             'impact, work requirements and medically frail litigation, provider reimbursement for skilled '
             'care, home care and MCO compliance expectations, CMS-0057-F prior authorization '
             'implementation, CMS-HCC risk adjustment, ACCESS model and community health integration, '
             'caregiver training services, Medicaid–public health partnerships, provider training '
             'certification, mobile dental delivery, and resident rights',
 'layout_template': 'comparison_matrix',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners across revenue cycle, state Medicaid, and facility operations '
                      'converge on one point: Medicaid is fifty-plus payer regimes, not one, and the '
                      "operator's margin lives or dies on eligibility verification, payer-of-last-resort "
                      'sequencing, and plan-level credentialing. Health Weave RCM teaches that eligibility '
                      'shifts month to month and that a managed care claim sent to the state is a routine '
                      'self-inflicted denial. Honest Healthcare puts hard numbers on the rate gap, '
                      "reporting Medicaid paying $239 a day against Medicare's $600 to $800. Withum's "
                      'Cathy Birjeri frames HR1 as bigger than a cut, with retroactive eligibility windows '
                      'shrinking in January 2027. Where they split: Itiliti projects 85 to 90% automated '
                      'prior-auth approval, while HCSC\'s Cara Weman calls end-to-end testing "pretty '
                      'uneven right now." [Honest Healthcare — HfjMGN21B5s @ 00:01:09] [Garfunkel Wild, '
                      'P.C. — 5WbbPl2USok @ 00:09:57] [WEDI: Workgroup for Electronic Data Interchange — '
                      'D093nShjQGY @ 00:57:38]',
 'key_metrics': [{'label': 'Medicaid Skilled Nursing Per-Diem Rate',
                  'metric': 'Medicaid Skilled Nursing Per-Diem Rate',
                  'value': '239 dollars a day regardless of condition',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Honest Healthcare contrasts this flat daily Medicaid payment against '
                             'Medicare paying between 600 and 800 per day depending on condition for the '
                             'same skilled nursing resident.',
                  'source': '[Honest Healthcare — HfjMGN21B5s @ 00:01:09]'},
                 {'label': 'Retroactive Eligibility Window For Expansion Adults',
                  'metric': 'Retroactive Eligibility Window For Expansion Adults',
                  'value': '1 month beginning January 2027, down from up to 3 months',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Cathy Birjeri of Withum Healthcare Advisory Services walks through the HR1 '
                             'retroactive coverage change and notes most other populations drop to 2 '
                             'months.',
                  'source': '[Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:09:57]'},
                 {'label': 'Prior Authorization Decision Clock',
                  'metric': 'Prior Authorization Decision Clock',
                  'value': 'seven calendar days standard, 72 hours expedited',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'CMS speakers on the WEDI program state the CMS-0057-F decision timeframes '
                             'and stress these are calendar days and hours, not business days.',
                  'source': '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ 00:17:13]'},
                 {'label': 'Medicaid And CHIP Enrollment Base',
                  'metric': 'Medicaid And CHIP Enrollment Base',
                  'value': '86 million Medicaid plus 7 million CHIP, 93 million total, about 42 million '
                           'children',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Tom Richards of Johns Hopkins sizes the claims population the operator is '
                             'billing against during the N3C CMS Medicaid training.',
                  'source': '[N3C — dVCl8UAWpnY @ 00:04:36]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator-facing speaker starts from the same premise: there is no '
                              'single Medicaid. Health Weave RCM opens by stating flatly that Medicare has '
                              'one national rule set while Medicaid rules, forms, deadlines, and insurers '
                              'change at state lines, and that "the first rule of Medicaid billing is '
                              'always check your own state\'s rules" [Health Weave RCM LLC — ucD70GHiufk @ '
                              '00:00:56]. That is not an abstraction. Tom Richards, who has spent 15 years '
                              'with EHR data, mainly Epic, describes CHIP as a program where each state '
                              'sets its own eligibility even though the claim structure is identical, and '
                              'sizes the field at about 86 million Medicaid enrollees as of end of January '
                              'plus 7 million additional children in CHIP programs, 93 million total, of '
                              'which about 42 million are children [N3C — dVCl8UAWpnY @ 00:04:36]. Michael '
                              'Lunzer of Itiliti Health puts the same fragmentation in policy terms, '
                              'noting state Medicaid guidelines sit inside thousand-page provider manuals '
                              'that often lack procedure codes entirely [WEDI: Workgroup for Electronic '
                              'Data Interchange — D093nShjQGY @ 00:43:35]. The consensus baseline '
                              'prerequisite is therefore a state-specific rule map before a single claim '
                              'moves, because the rulebook an operator memorizes in one state is actively '
                              'wrong in the next. [Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:01:53]',
                              'The second agreement point is that eligibility is a moving target and '
                              'verification is an operating discipline, not a front-desk formality. Health '
                              'Weave RCM warns that eligibility can change month to month and that '
                              '"verification is never a one-time event," then prescribes checking active '
                              'status on the date of service at every visit, identifying the plan, asking '
                              'about other insurance, confirming prior auth, and using the correct ID '
                              '[Health Weave RCM LLC — ucD70GHiufk @ 00:02:12]. Cathy Birjeri, a principal '
                              'at Withum with roughly 15 years of hospital revenue cycle leadership, '
                              'arrives at the same conclusion from the policy side, telling operators that '
                              '"providers need to prepare for both actual loss of eligibility and '
                              'administrative churn among patients who may still qualify for Medicaid" and '
                              'recommending eligibility checks at scheduling, near date of service, at '
                              'registration, and at claim submission [Garfunkel Wild, P.C. — 5WbbPl2USok @ '
                              '00:09:02]. Richards supplies the mechanism: churn is high because most '
                              'recipients are non-disabled working adults with fluctuating income and '
                              'multiple part-time jobs, and he has seen states notify people and give them '
                              '10 days to resolve the issue [N3C — dVCl8UAWpnY @ 00:09:37]. Four-touch '
                              'verification is the consensus answer to a population that falls off and '
                              'back on the rolls constantly. [Garfunkel Wild, P.C. — 5WbbPl2USok @ '
                              '00:01:53]',
                              'Third, the speakers agree the payment itself is structurally short and the '
                              'operator must plan around that gap rather than appeal it away. Honest '
                              'Healthcare reports that Medicare typically pays between 600 and 800 per day '
                              'depending on condition as a fairly reasonable all-inclusive rate, while '
                              'Medicaid pays only 239 dollars a day regardless of condition, and quotes '
                              'the American Healthcare Association position that "medicaid has not covered '
                              'the actual cost of care for decades" [Honest Healthcare — HfjMGN21B5s @ '
                              "00:01:09]. Health Weave RCM closes the loop on the operator's side of that "
                              "math: providers who accept Medicaid generally must accept Medicaid's "
                              'payment as payment in full, cannot balance-bill the patient, and may '
                              'collect only small allowed copays — summarized as "Medicaid pays less, but '
                              'protects the patient" [Health Weave RCM LLC — ucD70GHiufk @ 00:03:42]. '
                              'Honest Healthcare adds that even before the COVID-19 crisis many skilled '
                              'nursing facilities were struggling to break even or operating at a loss, '
                              'and that a greater Medicaid majority has historically correlated with lower '
                              'staffing capacity [Honest Healthcare — HfjMGN21B5s @ 00:02:10]. The agreed '
                              'prerequisite is payer-mix modeling before capacity commitments.'],
               'table': {'caption': 'Consensus baseline rules multiple practitioners say an operator must '
                                    'internalize before billing Medicaid [Health Weave RCM LLC — '
                                    'ucD70GHiufk @ 00:00:56]',
                         'headers': ['Consensus Rule',
                                     'What The Speaker Actually Said',
                                     'Operator Consequence If Ignored',
                                     'Expert Source'],
                         'rows': [['State-by-state rulebook, never one national rule',
                                   'Medicare has one national rule set while Medicaid rules, forms, '
                                   'deadlines and insurers change at state lines',
                                   'Clean claims in one state become denials after a border crossing or '
                                   'new site',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:00:00]'],
                                  ['Managed care claims go to the plan, not the state',
                                   "Sending a managed care patient's claim to the state is described as a "
                                   'common mistake',
                                   'Wrong-payer denials pile up where most members sit in managed care',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:02:32]'],
                                  ['Enrollment and plan credentialing are two separate steps',
                                   'Enroll with state Medicaid, then credential separately with each '
                                   'managed care plan',
                                   'Rendering services out of network with no payable pathway at all',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:03:08]'],
                                  ['Payer of last resort sequencing',
                                   'Bill the other payer first, wait for remittance, then send Medicaid '
                                   "the claim plus the other payer's payment and adjustments",
                                   'Billing Medicaid first produces a denial on an otherwise valid claim',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:05:12]'],
                                  ['Rate is flat and below cost in skilled nursing',
                                   'Medicaid pays only 239 dollars a day regardless of condition against '
                                   'Medicare at between 600 and 800',
                                   'Acuity-heavy Medicaid census absorbs unpaid services directly into '
                                   'facility margin',
                                   '[Honest Healthcare — HfjMGN21B5s @ 00:01:09]'],
                                  ['Claims data is trustworthy where money is attached',
                                   'If it is important to get paid then it is going to be accurate and on '
                                   'the claim, trusted almost as a gold standard',
                                   'Operators second-guess reliable reimbursement data while trusting '
                                   'weaker clinical fields',
                                   '[N3C — dVCl8UAWpnY @ 00:22:10]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The dual-eligible write-off is the clearest piece of street arithmetic any '
                              'speaker walks through end to end. Health Weave RCM takes a case where '
                              'Medicare approved $150, Medicare pays 80% equal to $120, leaving $30 '
                              "coinsurance, while Medicaid's own rate for the service is $110; because the "
                              'Medicare payment already exceeds the Medicaid rate, Medicaid pays zero, the '
                              '$30 is written off, and the patient owes nothing [Health Weave RCM LLC — '
                              'ucD70GHiufk @ 00:06:07]. The same lesson establishes that for dual '
                              'eligibles "Medicare is always billed first and Medicaid second," and that '
                              'Medicare Savings Program enrollees cannot be billed for Medicare cost '
                              'sharing at all [Health Weave RCM LLC — ucD70GHiufk @ 00:05:48]. On the '
                              'facility side Honest Healthcare describes the identical squeeze in '
                              'operating terms: providers historically offset Medicaid deficits with a mix '
                              'of private pay and Medicare, but private-insurance residents are '
                              'increasingly few and Medicare covers only short-term stays, so for Medicaid '
                              'patients many services are simply not paid for [Honest Healthcare — '
                              'HfjMGN21B5s @ 00:01:42]. The mechanic is to book the write-off at '
                              'adjudication rather than chase it through appeals.',
                              'Fee-schedule arbitrage between overlapping care-management codes is where '
                              'ThoroughCare does the sharpest unit economics. Dan prices Community Health '
                              'Integration at G0019 with a national average of $79.25 for a 60-minute code '
                              'performed by certified or trained auxiliary personnel including a community '
                              'health worker, plus add-on G0022 at $49.45 for each additional 30 minutes, '
                              'and notes they "did not see anything in the rules that indicate a limit" '
                              '[Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ 00:02:58]. Then '
                              'he kills his own enthusiasm with the comparison: 20-minute CCM pays $62.69, '
                              'so spending the same 60 minutes in CCM yields $157.57 versus $79.25 for '
                              'CHI, which he calls a very big limitation in 2024 because almost everything '
                              'on the CHI activity list can be done under CCM [Care Coordination Software '
                              'by ThoroughCare — 8Iu3vBwyH-w @ 00:03:37]. The 2025 Caregiver Training '
                              'Services math runs the other direction: $32 for a half-hour discussion that '
                              'practitioners currently do already and "get $0 for it," overage paid per '
                              'each additional 15 minutes, and face-to-face group caregiver training at '
                              '743 per person in the group [Care Coordination Software by ThoroughCare — '
                              'yh0JhCE28zM @ 00:01:48].',
                              'On the payer-interface side, Itiliti Health supplies the digitization '
                              "playbook and the automation numbers. Keith Brick's justification for "
                              'networks is blunt — "for every hour it takes to make one connection, '
                              "that's 250 years of full-time IT resources if we were trying to connect "
                              'every payer with every provider" — and his build list is a coverage '
                              'requirements library, a policy and questionnaire library, a rules engine, '
                              'and clinical review tools, upgraded by January of next year [WEDI: '
                              'Workgroup for Electronic Data Interchange — D093nShjQGY @ 00:29:12]. '
                              'Michael Lunzer reports commercial payers typically carry 300 to 600 medical '
                              'policies with the actual guideline buried within 10 to 50 pages of medical '
                              'policy, that Texas has 19 managed care organizations all referencing the '
                              'same Medicaid policies so duplicated digitization is a shame, and that the '
                              'entire provider manual must be updated each month regardless of change '
                              '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ 00:51:41]. '
                              'His payoff claim: roughly 50% of prior auths are automatable pre-DTR, and '
                              '"we anticipate that when we get to the policy questionnaires we\'re going '
                              'to see an approval rate of 85 to 90%" before any utilization manager or AI '
                              'tool touches it [WEDI: Workgroup for Electronic Data Interchange — '
                              'D093nShjQGY @ 00:57:38]. [WEDI: Workgroup for Electronic Data Interchange — '
                              'D093nShjQGY @ 00:41:02]'],
               'table': {'caption': 'Codes, rates and build thresholds the speakers quoted with specific '
                                    'figures [Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ '
                                    '00:03:19]',
                         'headers': ['Mechanic',
                                     'Exact Figure As Spoken',
                                     'How The Speaker Uses It',
                                     'Expert Source'],
                         'rows': [['CHI bundled payment and add-on',
                                   'G0019 national average $79.25 for 60 minutes, G0022 $49.45 per '
                                   'additional 30',
                                   "Two numbers to remember when planning next year's care management "
                                   'staffing',
                                   '[Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ 00:03:19]'],
                                  ['CCM versus CHI hour-for-hour comparison',
                                   '20-minute CCM pays $62.69 and the same 60 minutes in CCM yields '
                                   '$157.57',
                                   'Redirect auxiliary staff time to CCM because the activity lists '
                                   'overlap',
                                   '[Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ 00:03:37]'],
                                  ['Caregiver Training Services pricing',
                                   '$32 for a half-hour discussion, 743 per person in a face-to-face group',
                                   'Bill work practitioners already perform for $0 and multiply it per '
                                   'attendee',
                                   '[Care Coordination Software by ThoroughCare — yh0JhCE28zM @ 00:01:48]'],
                                  ['ACCESS Model co-management payment',
                                   'CMPs paid $30 per service subject to geographic adjustments, plus $10 '
                                   'onboarding with the AC modifier',
                                   'Requires minimum five minutes of clinician time and a received care '
                                   'update',
                                   '[CMSHHSgov — I2Jpg5mx6LE @ 00:21:56]'],
                                  ['Prior auth automation yield after digitization',
                                   'About 50% automatable pre-DTR, 85 to 90% approval once policy '
                                   'questionnaires exist',
                                   'Justifies standing up the policy and questionnaire library before '
                                   'buying UM or AI tooling',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '00:57:19]'],
                                  ['Connection math driving network adoption',
                                   "For every hour it takes to make one connection, that's 250 years of "
                                   'full-time IT resources',
                                   'Routes CRD traffic through a CMS-aligned network instead of '
                                   'point-to-point payer builds',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '00:29:12]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Street Moves The Speakers Actually Run',
                           'body': 'The highest-yield plays are unglamorous: a one-page cheat sheet per '
                                   'payer, documenting every eligibility check with date, source and '
                                   'result, and tracking denials by plan to fix the process rather than '
                                   'just resubmit [Health Weave RCM LLC — ucD70GHiufk @ 00:09:41]. '
                                   "Itiliti's parallel move is to pull Medicaid policies out of "
                                   'thousand-page manuals into discrete searchable subsections linked to '
                                   'procedure codes [WEDI: Workgroup for Electronic Data Interchange — '
                                   'D093nShjQGY @ 00:47:40].',
                           'items': ['Keep clearinghouse acceptance reports and payer acknowledgements as '
                                     'timely-filing proof, because "a late appeal is often an automatic '
                                     'loss" [Health Weave RCM LLC — ucD70GHiufk @ 00:08:44].',
                                     'Have patients bring the Medicaid card plus all other insurance cards '
                                     'every single visit, and check retroactive coverage for pre-approval '
                                     'dates [Health Weave RCM LLC — ucD70GHiufk @ 00:10:18].',
                                     'Run paper testing before connectivity exists — "you do not have to '
                                     'have your APIs up and be fully connected to be able to start quote '
                                     'unquote testing" [WEDI: Workgroup for Electronic Data Interchange — '
                                     'D093nShjQGY @ 01:24:30].',
                                     'Build an executive dashboard by entity, service, payer and '
                                     'population with a 2-year look-back and concurrent comparison '
                                     'beginning January 2027 instead of looking back 6 or 9 months '
                                     '[Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:20:15].']},
               'sop_steps': [{'step': 1,
                              'title': 'Separate state enrollment from plan credentialing',
                              'action': 'Enroll with the state Medicaid program, then credential '
                                        'individually with every managed care plan you intend to bill.',
                              'detail': 'Health Weave RCM treats plan credentialing as a distinct second '
                                        'step with its own networks, prior auth rules, and filing '
                                        'deadlines, and notes that in Florida most Medicaid members sit in '
                                        'managed care [Health Weave RCM LLC — ucD70GHiufk @ 00:03:08].'},
                             {'step': 2,
                              'title': 'Run the six-point verification at four touchpoints',
                              'action': 'Confirm active status on the date of service, identify the plan, '
                                        'ask about other insurance, confirm coverage and prior auth, use '
                                        'the correct ID, and check retroactive coverage.',
                              'detail': 'Birjeri layers the same checks at scheduling, near date of '
                                        'service, registration, and claim submission, with batch '
                                        'eligibility automation in 2027 [Garfunkel Wild, P.C. — '
                                        '5WbbPl2USok @ 00:21:12].'},
                             {'step': 3,
                              'title': 'Sequence the payers and book the write-off immediately',
                              'action': 'Bill the primary payer, wait for remittance, then submit Medicaid '
                                        "with the other payer's payment and adjustments attached.",
                              'detail': 'On the worked dual-eligible case Medicare approved $150 and paid '
                                        '80% equal to $120 against a Medicaid rate of $110, so Medicaid '
                                        'pays zero and the $30 coinsurance is written off with nothing '
                                        'owed by the patient [Health Weave RCM LLC — ucD70GHiufk @ '
                                        '00:06:26].'},
                             {'step': 4,
                              'title': 'Digitize policy before buying automation',
                              'action': 'Extract guidelines into discrete subsections tied to procedure '
                                        'codes, attach FHIR questionnaires, and drive a rules engine off '
                                        'codable concepts.',
                              'detail': 'Brick specifies questionnaires carrying clinical query language '
                                        'for auto-fill and a rules engine using SNOMED codes and LOINC '
                                        'codes, with the goal of an immediate response and no phone call, '
                                        'fax, or paper to hit the 72-hour turnaround [WEDI: Workgroup for '
                                        'Electronic Data Interchange — D093nShjQGY @ 00:36:02].'}]},
              {'heading': 'Section 3: Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is whether Medicaid should be run as its own distinct '
                              'lane or merged into one payer-agnostic workflow. Cara Weman of HCSC rejects '
                              'the divergence premise outright, arguing commercial and Medicaid are not '
                              'pulling apart because it is the same providers holding multiple contracts, '
                              'and that the real nuances are group accounts, ASO benefit configurations, '
                              'referrals and carveouts [WEDI: Workgroup for Electronic Data Interchange — '
                              'D093nShjQGY @ 01:07:43]. Utah\'s Malathi Subaya answered plainly, "I fully '
                              'agree with what Cara just said" [WEDI: Workgroup for Electronic Data '
                              'Interchange — D093nShjQGY @ 01:09:03]. Against that, the Health Weave RCM '
                              'instructor teaches the opposite habit: the first rule of Medicaid billing '
                              "is always check your own state's rules, because Medicaid in Florida is not "
                              'identical to Medicaid in another state, and sending a managed care '
                              "patient's claim to the state is a common mistake [Health Weave RCM LLC — "
                              'ucD70GHiufk @ 00:00:56], [Health Weave RCM LLC — ucD70GHiufk @ 00:02:32]. '
                              'Weman also refuses the word friction, insisting commercial adds complexity '
                              'rather than friction while bringing the larger network, because "nobody '
                              'benefits from this if nobody uses this" [WEDI: Workgroup for Electronic '
                              'Data Interchange — D093nShjQGY @ 01:13:45]. Two defensible playbooks sit '
                              'underneath: one consistent channel across every contract, or a one-page '
                              'cheat sheet per payer with eligibility checked at every visit.',
                              'Digitization scope is the second fault line. Michael Lunzer of Itiliti '
                              'Health says commercial payers typically carry 300 to 600 medical policies '
                              'with the actual guideline buried within the 10 to 50 pages of medical '
                              'policy, while state Medicaid guidelines sit in thousand-page provider '
                              'manuals that often lack procedure codes entirely [WEDI: Workgroup for '
                              'Electronic Data Interchange — D093nShjQGY @ 00:41:02], [WEDI: Workgroup for '
                              'Electronic Data Interchange — D093nShjQGY @ 00:43:35]. His alternative is '
                              'centralization: Texas has 19 managed care organizations all referencing the '
                              'same Medicaid policies, so duplicated digitization is a shame and states '
                              'should build the FHIR questionnaires once and let the MCOs absorb them '
                              '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ 00:51:41]. '
                              "Mississippi's Chris Smith went the opposite direction and centralized the "
                              'plumbing instead of the policy, breaking down silos into one operational '
                              'data store so that all transactions flow through the state whether managed '
                              'care or the fee-for-service vendor, purely for vendor accountability and '
                              '"no more fingerpointing" [WEDI: Workgroup for Electronic Data Interchange — '
                              'D093nShjQGY @ 01:10:52], [WEDI: Workgroup for Electronic Data Interchange — '
                              "D093nShjQGY @ 01:11:28]. Subaya's counter-tactic is deliberate deferral, "
                              'prioritizing foundational time-bound core APIs and warning of version '
                              'fatigue because "if we try to chase every update we\'ll probably never '
                              'cross the finish line" [WEDI: Workgroup for Electronic Data Interchange — '
                              'D093nShjQGY @ 01:04:28].',
                              "Program-level economics produce the third disagreement. ThoroughCare's Dan "
                              'runs the comparison directly and lands against the new social-determinants '
                              'code: 60 minutes of CHI pays a national average of $79.25, and if you spent '
                              'the same 60 minutes in CCM you would get $157.57, which in his opinion '
                              'makes it a very big limitation because almost everything on the CHI list '
                              'can be done under CCM [Care Coordination Software by ThoroughCare — '
                              '8Iu3vBwyH-w @ 00:02:16], [Care Coordination Software by ThoroughCare — '
                              '8Iu3vBwyH-w @ 00:03:37], [Care Coordination Software by ThoroughCare — '
                              '8Iu3vBwyH-w @ 00:04:02]. The same team endorses caregiver training on the '
                              'same arithmetic logic, since practitioners already do the work and get $0 '
                              'for it, and $32 for a half an hour discussion beats zero [Care Coordination '
                              'Software by ThoroughCare — yh0JhCE28zM @ 00:01:15]. On the Medicare side, '
                              'the ACCESS Model team pays CMPs at $30 per service subject to geographic '
                              'adjustments plus an additional payment of $10 for the onboarding service, '
                              'but warns the outcome aligned payment is a full replacement payment and not '
                              'an add-on payment [CMSHHSgov — I2Jpg5mx6LE @ 00:21:56], [CMSHHSgov — '
                              "I2Jpg5mx6LE @ 00:22:34], [CMSHHSgov — I2Jpg5mx6LE @ 00:37:33]. Colorado's "
                              'HCPF team warns of the inverse trap: when Medicaid makes a benefit that '
                              "doesn't align with other payers, it creates an additional barrier to care "
                              '[Center for Health Care Strategies — gsm2O5zG2m0 @ 00:23:58].'],
               'key_metrics': [{'label': 'CHI 60-minute national average vs CCM at the same hour',
                                'metric': 'CHI 60-minute national average vs CCM at the same hour',
                                'value': '$79.25 for CHI versus $157.57 for CCM',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Dan of ThoroughCare prices G0019 at a $79.25 national average '
                                           'and states the same 60 minutes in CCM yields $157.57.',
                                'source': '[Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ '
                                          '00:03:37]'},
                               {'label': 'Medical policies a commercial payer must digitize',
                                'metric': 'Medical policies a commercial payer must digitize',
                                'value': '300 to 600 medical policies',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Michael Lunzer of Itiliti Health sizes the commercial policy '
                                           'library and notes the guideline is buried within 10 to 50 '
                                           'pages.',
                                'source': '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY '
                                          '@ 00:41:02]'},
                               {'label': 'Texas MCOs referencing the same Medicaid policies',
                                'metric': 'Texas MCOs referencing the same Medicaid policies',
                                'value': '19 managed care organizations',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Lunzer argues duplicated digitization across all 19 is a shame '
                                           'and states should author questionnaires once.',
                                'source': '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY '
                                          '@ 00:51:41]'},
                               {'label': 'ACCESS Model co-management payment per service',
                                'metric': 'ACCESS Model co-management payment per service',
                                'value': '$30 per service subject to geographic adjustments',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Coleman Adams sets the CMP rate, with an additional $10 '
                                           'onboarding payment carrying the AC modifier.',
                                'source': '[CMSHHSgov — I2Jpg5mx6LE @ 00:21:56]'}],
               'table': {'caption': 'Side-by-side playbooks where speakers took different roads on '
                                    'Medicaid financing and payer rules [WEDI: Workgroup for Electronic '
                                    'Data Interchange — D093nShjQGY @ 01:07:43] [Health Weave RCM LLC — '
                                    'ucD70GHiufk @ 00:04:55]',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Treat Medicaid as a separate payer lane or one lane',
                                   'Same providers hold multiple contracts, so commercial and Medicaid are '
                                   'not diverging',
                                   "Always check your own state's rules because Medicaid in Florida is not "
                                   'identical elsewhere',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '01:07:43]'],
                                  ['Who digitizes the prior authorization policy library',
                                   'States author FHIR questionnaires once and let the 19 Texas MCOs '
                                   'absorb them',
                                   'Each payer digitizes its own 300 to 600 medical policies separately',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '00:51:41]'],
                                  ['How much of the mandate to build in the first wave',
                                   'Prioritize foundational core APIs and defer PAS with CDex attachments',
                                   'Chase every update and never cross the finish line, which is version '
                                   'fatigue',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '01:04:28]'],
                                  ['Route transactions through the state or direct to plans',
                                   'One operational data store so all transactions flow through the state '
                                   'for accountability',
                                   'Provider bills the managed care plan directly instead of the state '
                                   'agency',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '01:10:52]'],
                                  ['Bill the new SDOH bundle or stay in chronic care management',
                                   'Almost everything on the CHI list can already be done under CCM',
                                   'Bill caregiver training because practitioners do it now and get $0 for '
                                   'it',
                                   '[Care Coordination Software by ThoroughCare — 8Iu3vBwyH-w @ 00:04:02]'],
                                  ['Design a Medicaid-only benefit or align with other payers',
                                   'DSMES became a benefit in 2015 with a billing guide carrying codes and '
                                   'reimbursement rates',
                                   'A Medicaid benefit that does not align with other payers creates an '
                                   'additional barrier',
                                   '[Center for Health Care Strategies — gsm2O5zG2m0 @ 00:20:32]']]}},
              {'heading': 'Section 4: Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The reimbursement arithmetic breaks facilities before any policy debate '
                              'does. Honest Healthcare reports Medicaid accounted for 74.09 percent of '
                              'skilled nursing residents across Connecticut in 2019, quotes the American '
                              'Healthcare Association that "medicaid has not covered the actual cost of '
                              'care for decades," and prices the gap: Medicare typically pays between 600 '
                              'and 800 per day depending on condition while Medicaid pays only 239 dollars '
                              'a day regardless of condition [Honest Healthcare — HfjMGN21B5s @ 00:00:28], '
                              '[Honest Healthcare — HfjMGN21B5s @ 00:00:42], [Honest Healthcare — '
                              'HfjMGN21B5s @ 00:01:09]. The downstream failure mode is explicit: even '
                              'before the crisis brought on by COVID-19 many skilled nursing facilities '
                              'were struggling to break even or operating at a loss, and having a greater '
                              'majority of patients covered by Medicaid has correlated with lower staffing '
                              'capacity [Honest Healthcare — HfjMGN21B5s @ 00:02:10]. The advocacy ask '
                              'quantifies the shortfall at a 15.6 increase in the Medicaid reimbursement '
                              'rate so facilities can afford the mandated 4.1 hours of direct care per '
                              'resident per day [Honest Healthcare — HfjMGN21B5s @ 00:04:24]. Meanwhile '
                              "the Iowa Ombudsman's office holds the floor regardless of payer mix: "
                              'nursing homes must meet federal resident rights requirements if they '
                              'participate in Medicare or Medicaid, including equal access to quality care '
                              'regardless of payment source [Iowa Office of the State Long-Term Care '
                              'Ombudsman — ymvsWzvyTTM @ 00:31:04].',
                              'Churn and eligibility timing are the second trap. Tom Richards reports high '
                              'churn because most recipients are non-disabled working adults with '
                              'fluctuating income, and he has seen states notify people who then have 10 '
                              'days to resolve the issue, which he calls not much time, with churn '
                              'producing lost preventive care, preventable hospitalization and worse '
                              'medication adherence [N3C — dVCl8UAWpnY @ 00:09:37], [N3C — dVCl8UAWpnY @ '
                              '00:09:58]. Cathy Birjeri of Withum warns providers must prepare for both '
                              'actual loss of eligibility and administrative churn among patients who may '
                              'still qualify, and that beginning in January 2027 the retroactive window '
                              'gets shorter, with expansion adults dropping to 1 month and most other '
                              'populations reduced to 2 months from the historical 3 months [Garfunkel '
                              'Wild, P.C. — 5WbbPl2USok @ 00:09:02], [Garfunkel Wild, P.C. — 5WbbPl2USok @ '
                              '00:09:57], [Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:10:16]. Juricue adds '
                              'the work-requirement trap: some adults must show 80 hours a month of work, '
                              'community service, school or qualifying income, states must put the '
                              "requirements in place by January 1st, 2027, and the court kept the rule's "
                              '12-month limit on claims and encounter data used to verify medical frailty '
                              '[Juricue — dzZzEgVliH8 @ 00:00:00], [Juricue — dzZzEgVliH8 @ 00:00:54].',
                              'Claim-construction and model-version errors finish the list. Richards warns '
                              'that Hopkins patients can be inpatient a year or more so facilities submit '
                              'interim bills, meaning a bunch of claims for one hospital stay, and failing '
                              "to link them over-counts; his gold-standard rule is that if it's important "
                              "to get paid then it's going to be accurate and on the claim [N3C — "
                              'dVCl8UAWpnY @ 00:21:07], [N3C — dVCl8UAWpnY @ 00:22:10]. On risk models, '
                              'June Bronner warns a same-numbered HCC does not mean the same meaning, '
                              'counts rise to 115 HCCs in version 28 against 86 in version 24 while ICD '
                              'codes drop from approximately 9,797, and if more patients move to HCC 38 '
                              'under version 28 the impact is most likely negative [IMO Health — '
                              'CSPykRlSdxY @ 00:12:00], [IMO Health — CSPykRlSdxY @ 00:17:48]. David Arko '
                              'adds that about half of all patients have unnecessary items on their '
                              'problem list while two-thirds to three quarters have undocumented important '
                              'chronic conditions [IMO Health — CSPykRlSdxY @ 00:25:14]. The billing-floor '
                              'trap is simpler: providers who accept Medicaid generally must accept '
                              "Medicaid's payment as payment in full [Health Weave RCM LLC — ucD70GHiufk @ "
                              '00:03:26].'],
               'key_metrics': [{'label': 'Skilled nursing per-diem spread between the two programs',
                                'metric': 'Skilled nursing per-diem spread between the two programs',
                                'value': '239 dollars a day regardless of condition',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Honest Healthcare contrasts this against Medicare typically '
                                           'paying between 600 and 800 depending on the condition.',
                                'source': '[Honest Healthcare — HfjMGN21B5s @ 00:01:09]'},
                               {'label': 'Window states gave enrollees to cure an eligibility issue',
                                'metric': 'Window states gave enrollees to cure an eligibility issue',
                                'value': '10 days to resolve the issue',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Tom Richards saw states notify people with a 10-day cure '
                                           'period and called it not much time.',
                                'source': '[N3C — dVCl8UAWpnY @ 00:09:37]'},
                               {'label': 'Retroactive eligibility reduction for expansion adults',
                                'metric': 'Retroactive eligibility reduction for expansion adults',
                                'value': '1 month beginning January 2027',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Cathy Birjeri notes the window shortens from the historical '
                                           'three months before the application month.',
                                'source': '[Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:09:57]'},
                               {'label': 'Problem lists carrying stale or missing chronic conditions',
                                'metric': 'Problem lists carrying stale or missing chronic conditions',
                                'value': 'About half have unnecessary items and two-thirds to three '
                                         'quarters have undocumented chronic conditions',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'David Arko reports this pattern across the IMO Health customer '
                                           'base as the core risk-capture failure.',
                                'source': '[IMO Health — CSPykRlSdxY @ 00:25:14]'}],
               'table': {'caption': 'Firsthand failure modes, the trigger, and the fix the speakers '
                                    'actually ran [Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:21:12]',
                         'headers': ['Failure Mode',
                                     'What Triggered It',
                                     'Practitioner Countermeasure',
                                     'Expert Source'],
                         'rows': [['Claim denied for wrong payer on a managed care member',
                                   "Sending a managed care patient's claim to the state agency",
                                   'Credential with each plan separately and bill the plan, not the state',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:02:32]'],
                                  ['Denial for billing Medicaid before the other coverage',
                                   'Ignoring payer of last resort and third-party liability order',
                                   'Bill the other payer first, wait for remittance, then send Medicaid '
                                   'the adjustments',
                                   '[Health Weave RCM LLC — ucD70GHiufk @ 00:04:55]'],
                                  ['Over-counting one hospital stay as many encounters',
                                   'Long inpatient stays billed as interim bills across months',
                                   'Link claims with a date window because services are often off by a day',
                                   '[N3C — dVCl8UAWpnY @ 00:21:07]'],
                                  ['Finding the revenue problem too late to act on it',
                                   'Waiting on monthly financials and the aged trial balance',
                                   'Run an executive dashboard by entity, service, payer and population',
                                   '[Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:19:58]'],
                                  ['Prior authorization exchange stalls at the first hook',
                                   "Coverage requirements discovery returning I don't know to the provider",
                                   'Start paper testing before APIs are up and fully connected',
                                   '[WEDI: Workgroup for Electronic Data Interchange — D093nShjQGY @ '
                                   '01:24:30]'],
                                  ['Risk score drops after a model version change',
                                   'Assuming a same-numbered HCC carries the same meaning across versions',
                                   'Map each top version 24 HCC to version 28 and keep documenting removed '
                                   'conditions',
                                   '[IMO Health — CSPykRlSdxY @ 00:12:00]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before You Sign Another Medicaid Contract',
                           'body': 'Every gate below came from a speaker who hit the wall first: Cathy '
                                   "Birjeri's warning that six states requested implementation extensions "
                                   'and as of mid-October they were not granted, so do not build readiness '
                                   'plans assuming delay [Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:07:53].',
                           'items': ['Confirm you can absorb a Medicaid floor of 239 dollars a day '
                                     'regardless of condition against Medicare at between 600 and 800 per '
                                     'day before taking census [Honest Healthcare — HfjMGN21B5s @ '
                                     '00:01:09].',
                                     'Verify eligibility is active on the date of service at every visit, '
                                     'because eligibility can change month to month and verification is '
                                     'never a one-time event [Health Weave RCM LLC — ucD70GHiufk @ '
                                     '00:02:12].',
                                     'Prove your intra-agency and data use agreements survive review, '
                                     "after Idaho's spring 2026 attorney general review found more than 10 "
                                     'sections needing updates for federal compliance [Center for Health '
                                     'Care Strategies — gsm2O5zG2m0 @ 00:58:33].',
                                     'Check that your prior authorization clock runs on standard seven '
                                     'calendar days and expedited 72 hours counted in calendar days and '
                                     'hours, not business days [WEDI: Workgroup for Electronic Data '
                                     'Interchange — D093nShjQGY @ 00:21:18].']}}],
 'pull_quote': 'I think one of the most important messages from today is that this is much bigger than a '
               'Medicaid cut. [Garfunkel Wild, P.C. — 5WbbPl2USok @ 00:01:53]',
 'diagram_id': 'diag-07',
 'action_checklist': ['Build a one-page cheat sheet per payer and document every eligibility check with '
                      'date, source and result [Health Weave RCM LLC — ucD70GHiufk @ 00:09:41].',
                      'Run eligibility checks at scheduling, near the date of service, at registration and '
                      'at claim submission, then automate batch eligibility in 2027 [Garfunkel Wild, P.C. '
                      '— 5WbbPl2USok @ 00:21:12].',
                      'Map each version 24 HCC driving a large portion of your population to version 28 '
                      'and estimate the coefficient impact before provider education [IMO Health — '
                      'CSPykRlSdxY @ 00:15:38].',
                      'Pull prior authorization policies out of thousand-page provider manuals into '
                      'discrete searchable subsections linked to procedure codes [WEDI: Workgroup for '
                      'Electronic Data Interchange — D093nShjQGY @ 00:47:40].',
                      'Compare the payment for CHI against CCM before committing staff hours, since the '
                      'two numbers to remember are $79.25 and $49.45 [Care Coordination Software by '
                      'ThoroughCare — 8Iu3vBwyH-w @ 00:03:19].',
                      'Stand up a baseline care plan within 48 hours of admission and send a copy of every '
                      'transfer notice to the state Ombudsman [Iowa Office of the State Long-Term Care '
                      'Ombudsman — ymvsWzvyTTM @ 00:04:49].'],
 'statutory_citations': [{'title': 'Garfunkel Wild, P.C. — 2026 Garfunkel Wild Health Care Conference | '
                                   'Preparing for the Impact of the OBBBA Medicaid Reform [00:09:57]',
                          'url': 'https://www.youtube.com/watch?v=5WbbPl2USok&t=597s',
                          'relevance': 'Primary practitioner testimony on retroactive eligibility windows '
                                       'shortening beginning January 2027 and the revenue cycle response.'},
                         {'title': 'WEDI: Workgroup for Electronic Data Interchange — Preparing State '
                                   'Medicaid for CMS-0057-F: What Implementation Looks Like, sponsored by '
                                   'Itiliti Health [00:21:18]',
                          'url': 'https://www.youtube.com/watch?v=D093nShjQGY&t=1278s',
                          'relevance': 'Primary practitioner testimony on prior authorization decision '
                                       'timeframes, reporting metrics, and state Medicaid API build '
                                       'sequencing.'},
                         {'title': 'Honest Healthcare — Understanding Medicare & Medicaid - Provider '
                                   'Reimbursement | Honest Healthcare [00:01:09]',
                          'url': 'https://www.youtube.com/watch?v=HfjMGN21B5s&t=69s',
                          'relevance': 'Primary practitioner testimony on Medicaid per-diem shortfall '
                                       'against Medicare rates in skilled nursing economics.'},
                         {'title': 'Health Weave RCM LLC — Medicaid Billing Basics and Rules | Medical '
                                   'Billing Class 7 [00:04:55]',
                          'url': 'https://www.youtube.com/watch?v=ucD70GHiufk&t=295s',
                          'relevance': 'Primary practitioner testimony on payer of last resort, '
                                       'coordination of benefits, and dual eligible billing order.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'gsm2O5zG2m0',
                       'title': 'Improving Population Health Through Medicaid and Public Health '
                                'Partnerships',
                       'channel': 'Center for Health Care Strategies',
                       'author': 'Center for Health Care Strategies',
                       'text': 'One of the ways that we talk about it is that public health sees the '
                               'population, Medicaid sees the journey.',
                       'tip': 'One of the ways that we talk about it is that public health sees the '
                              'population, Medicaid sees the journey.',
                       'timestamp': 2101,
                       'timestamp_seconds': 2101,
                       'timestamp_label': '[00:35:01]',
                       'url': 'https://www.youtube.com/watch?v=gsm2O5zG2m0&t=2101s',
                       'markdown': '[00:35:01](https://www.youtube.com/watch?v=gsm2O5zG2m0&t=2101s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gsm2O5zG2m0',
                       'title': 'Improving Population Health Through Medicaid and Public Health '
                                'Partnerships',
                       'channel': 'Center for Health Care Strategies',
                       'author': 'Center for Health Care Strategies',
                       'text': "One of one of important things that I think we've learned is that "
                               "sustainable partnership can't depend on a single person, a single leader, "
                               'a single project, or even a single administration over time.',
                       'tip': "One of one of important things that I think we've learned is that "
                              "sustainable partnership can't depend on a single person, a single leader, a "
                              'single project, or even a single administration over time.',
                       'timestamp': 3069,
                       'timestamp_seconds': 3069,
                       'timestamp_label': '[00:51:09]',
                       'url': 'https://www.youtube.com/watch?v=gsm2O5zG2m0&t=3069s',
                       'markdown': '[00:51:09](https://www.youtube.com/watch?v=gsm2O5zG2m0&t=3069s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ucD70GHiufk',
                       'title': 'Medicaid Billing Basics and Rules | Medical Billing Class 7',
                       'channel': 'Health Weave RCM LLC',
                       'author': 'Health Weave RCM LLC',
                       'text': "So, the first rule of Medicaid billing is always check your own state's "
                               'rules.',
                       'tip': "So, the first rule of Medicaid billing is always check your own state's "
                              'rules.',
                       'timestamp': 56,
                       'timestamp_seconds': 56,
                       'timestamp_label': '[00:00:56]',
                       'url': 'https://www.youtube.com/watch?v=ucD70GHiufk&t=56s',
                       'markdown': '[00:00:56](https://www.youtube.com/watch?v=ucD70GHiufk&t=56s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ucD70GHiufk',
                       'title': 'Medicaid Billing Basics and Rules | Medical Billing Class 7',
                       'channel': 'Health Weave RCM LLC',
                       'author': 'Health Weave RCM LLC',
                       'text': "Providers who accept Medicaid generally must accept Medicaid's payment as "
                               'payment in full.',
                       'tip': "Providers who accept Medicaid generally must accept Medicaid's payment as "
                              'payment in full.',
                       'timestamp': 206,
                       'timestamp_seconds': 206,
                       'timestamp_label': '[00:03:26]',
                       'url': 'https://www.youtube.com/watch?v=ucD70GHiufk&t=206s',
                       'markdown': '[00:03:26](https://www.youtube.com/watch?v=ucD70GHiufk&t=206s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HfjMGN21B5s',
                       'title': 'Understanding Medicare & Medicaid - Provider Reimbursement | Honest '
                                'Healthcare',
                       'channel': 'Honest Healthcare',
                       'author': 'Honest Healthcare',
                       'text': 'medicaid only pays 239 dollars a day regardless of condition.',
                       'tip': 'medicaid only pays 239 dollars a day regardless of condition.',
                       'timestamp': 69,
                       'timestamp_seconds': 69,
                       'timestamp_label': '[00:01:09]',
                       'url': 'https://www.youtube.com/watch?v=HfjMGN21B5s&t=69s',
                       'markdown': '[00:01:09](https://www.youtube.com/watch?v=HfjMGN21B5s&t=69s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HfjMGN21B5s',
                       'title': 'Understanding Medicare & Medicaid - Provider Reimbursement | Honest '
                                'Healthcare',
                       'channel': 'Honest Healthcare',
                       'author': 'Honest Healthcare',
                       'text': 'advocating for a 15.6 increase in the medicaid reimbursement rate so the '
                               'facilities can afford to provide the mandated 4.1 hours of direct care per '
                               'resident per day.',
                       'tip': 'advocating for a 15.6 increase in the medicaid reimbursement rate so the '
                              'facilities can afford to provide the mandated 4.1 hours of direct care per '
                              'resident per day.',
                       'timestamp': 264,
                       'timestamp_seconds': 264,
                       'timestamp_label': '[00:04:24]',
                       'url': 'https://www.youtube.com/watch?v=HfjMGN21B5s&t=264s',
                       'markdown': '[00:04:24](https://www.youtube.com/watch?v=HfjMGN21B5s&t=264s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5WbbPl2USok',
                       'title': '2026 Garfunkel Wild Health Care Conference | Preparing for the Impact of '
                                'the OBBBA Medicaid Reform',
                       'channel': 'Garfunkel Wild, P.C.',
                       'author': 'Garfunkel Wild, P.C.',
                       'text': 'Providers need to prepare for both actual loss of eligibility and '
                               'administrative churn among patients who may still qualify for Medicaid.',
                       'tip': 'Providers need to prepare for both actual loss of eligibility and '
                              'administrative churn among patients who may still qualify for Medicaid.',
                       'timestamp': 542,
                       'timestamp_seconds': 542,
                       'timestamp_label': '[00:09:02]',
                       'url': 'https://www.youtube.com/watch?v=5WbbPl2USok&t=542s',
                       'markdown': '[00:09:02](https://www.youtube.com/watch?v=5WbbPl2USok&t=542s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5WbbPl2USok',
                       'title': '2026 Garfunkel Wild Health Care Conference | Preparing for the Impact of '
                                'the OBBBA Medicaid Reform',
                       'channel': 'Garfunkel Wild, P.C.',
                       'author': 'Garfunkel Wild, P.C.',
                       'text': 'And second, this is not simply a 50 billion rural hospital relief fund.',
                       'tip': 'And second, this is not simply a 50 billion rural hospital relief fund.',
                       'timestamp': 962,
                       'timestamp_seconds': 962,
                       'timestamp_label': '[00:16:02]',
                       'url': 'https://www.youtube.com/watch?v=5WbbPl2USok&t=962s',
                       'markdown': '[00:16:02](https://www.youtube.com/watch?v=5WbbPl2USok&t=962s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dzZzEgVliH8',
                       'title': 'Medicaid Work Requirements: Do They Change If You Are Medically Frail '
                                'After This Ruling?',
                       'channel': 'Juricue',
                       'author': 'Juricue',
                       'text': 'A federal judge threw out an extra test for medically frail people, but '
                               'the work requirements remain and states must put them in place by January '
                               '1st, 2027.',
                       'tip': 'A federal judge threw out an extra test for medically frail people, but the '
                              'work requirements remain and states must put them in place by January 1st, '
                              '2027.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=dzZzEgVliH8&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=dzZzEgVliH8&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dzZzEgVliH8',
                       'title': 'Medicaid Work Requirements: Do They Change If You Are Medically Frail '
                                'After This Ruling?',
                       'channel': 'Juricue',
                       'author': 'Juricue',
                       'text': 'You still have to fit one of the categories Congress listed, and the court '
                               "kept the rule's 12-month limit on the claims and encounter data used to "
                               'verify medical frailty.',
                       'tip': 'You still have to fit one of the categories Congress listed, and the court '
                              "kept the rule's 12-month limit on the claims and encounter data used to "
                              'verify medical frailty.',
                       'timestamp': 54,
                       'timestamp_seconds': 54,
                       'timestamp_label': '[00:00:54]',
                       'url': 'https://www.youtube.com/watch?v=dzZzEgVliH8&t=54s',
                       'markdown': '[00:00:54](https://www.youtube.com/watch?v=dzZzEgVliH8&t=54s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-2MLU2kM5aU',
                       'title': 'MHS 16 Hour Medicaid Provider Training Certification',
                       'channel': 'MHS Behavioral Services, Inc.',
                       'author': 'MHS Behavioral Services, Inc.',
                       'text': 'this training course is intense but it is purposefully kept small and '
                               'intimate so that it produces only the best.',
                       'tip': 'this training course is intense but it is purposefully kept small and '
                              'intimate so that it produces only the best.',
                       'timestamp': 84,
                       'timestamp_seconds': 84,
                       'timestamp_label': '[00:01:24]',
                       'url': 'https://www.youtube.com/watch?v=-2MLU2kM5aU&t=84s',
                       'markdown': '[00:01:24](https://www.youtube.com/watch?v=-2MLU2kM5aU&t=84s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lbk4VMLfGNw',
                       'title': 'Medicaid 101: Hospital Payment and Financing',
                       'channel': 'Medicaid and CHIP Payment and Access Commission',
                       'author': 'Medicaid and CHIP Payment and Access Commission',
                       'text': 'Medicaid 101: Hospital Payment and Financing.',
                       'tip': 'Medicaid 101: Hospital Payment and Financing.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=lbk4VMLfGNw&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=lbk4VMLfGNw&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YioYY234Fg0',
                       'title': 'Home Care 2027: New CMS Rules, Medicaid Compliance & MCO Expectations',
                       'channel': 'Core Health Metrics IQ',
                       'author': 'Core Health Metrics IQ',
                       'text': 'Home Care 2027: New CMS Rules, Medicaid Compliance & MCO Expectations.',
                       'tip': 'Home Care 2027: New CMS Rules, Medicaid Compliance & MCO Expectations.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=YioYY234Fg0&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=YioYY234Fg0&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'D093nShjQGY',
                       'title': 'Preparing State Medicaid for CMS-0057-F: What Implementation Looks Like, '
                                'sponsored by Itiliti Health',
                       'channel': 'WEDI: Workgroup for Electronic Data Interchange',
                       'author': 'WEDI: Workgroup for Electronic Data Interchange',
                       'text': "For every hour it takes to make one connection, that's 250 years of "
                               'full-time IT resources if we were trying to connect every payer with every '
                               'provider.',
                       'tip': "For every hour it takes to make one connection, that's 250 years of "
                              'full-time IT resources if we were trying to connect every payer with every '
                              'provider.',
                       'timestamp': 1752,
                       'timestamp_seconds': 1752,
                       'timestamp_label': '[00:29:12]',
                       'url': 'https://www.youtube.com/watch?v=D093nShjQGY&t=1752s',
                       'markdown': '[00:29:12](https://www.youtube.com/watch?v=D093nShjQGY&t=1752s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'D093nShjQGY',
                       'title': 'Preparing State Medicaid for CMS-0057-F: What Implementation Looks Like, '
                                'sponsored by Itiliti Health',
                       'channel': 'WEDI: Workgroup for Electronic Data Interchange',
                       'author': 'WEDI: Workgroup for Electronic Data Interchange',
                       'text': "We anticipate that when we get to the policy questionnaires we're going to "
                               'see an approval rate of 85 to 90% before we even have to pass that on to a '
                               'utilization manager or some AI tool.',
                       'tip': "We anticipate that when we get to the policy questionnaires we're going to "
                              'see an approval rate of 85 to 90% before we even have to pass that on to a '
                              'utilization manager or some AI tool.',
                       'timestamp': 3458,
                       'timestamp_seconds': 3458,
                       'timestamp_label': '[00:57:38]',
                       'url': 'https://www.youtube.com/watch?v=D093nShjQGY&t=3458s',
                       'markdown': '[00:57:38](https://www.youtube.com/watch?v=D093nShjQGY&t=3458s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CSPykRlSdxY',
                       'title': 'CMS-HCC Version 28: Get informed and be prepared for change',
                       'channel': 'IMO Health',
                       'author': 'IMO Health',
                       'text': 'if more patients move to HC hcc38 under version 28 the impact is most '
                               'likely negative.',
                       'tip': 'if more patients move to HC hcc38 under version 28 the impact is most '
                              'likely negative.',
                       'timestamp': 1068,
                       'timestamp_seconds': 1068,
                       'timestamp_label': '[00:17:48]',
                       'url': 'https://www.youtube.com/watch?v=CSPykRlSdxY&t=1068s',
                       'markdown': '[00:17:48](https://www.youtube.com/watch?v=CSPykRlSdxY&t=1068s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dVCl8UAWpnY',
                       'title': 'CMS Medicaid Training',
                       'channel': 'N3C',
                       'author': 'N3C',
                       'text': "so they'll submit interim bills so there may be a bunch of claims for one "
                               'Hospital stay.',
                       'tip': "so they'll submit interim bills so there may be a bunch of claims for one "
                              'Hospital stay.',
                       'timestamp': 1267,
                       'timestamp_seconds': 1267,
                       'timestamp_label': '[00:21:07]',
                       'url': 'https://www.youtube.com/watch?v=dVCl8UAWpnY&t=1267s',
                       'markdown': '[00:21:07](https://www.youtube.com/watch?v=dVCl8UAWpnY&t=1267s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'I2Jpg5mx6LE',
                       'title': 'ACCESS Model Primary Care Practitioner (PCP) and Referring Clinician '
                                'Webinar',
                       'channel': 'CMSHHSgov',
                       'author': 'CMSHHSgov',
                       'text': 'CMPs will be paid $30 per servant per service subject to geographic '
                               'adjustments.',
                       'tip': 'CMPs will be paid $30 per servant per service subject to geographic '
                              'adjustments.',
                       'timestamp': 1316,
                       'timestamp_seconds': 1316,
                       'timestamp_label': '[00:21:56]',
                       'url': 'https://www.youtube.com/watch?v=I2Jpg5mx6LE&t=1316s',
                       'markdown': '[00:21:56](https://www.youtube.com/watch?v=I2Jpg5mx6LE&t=1316s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8Iu3vBwyH-w',
                       'title': 'CMS 2024 Final Rule: Community Health Integration: Explained',
                       'channel': 'Care Coordination Software by ThoroughCare',
                       'author': 'Care Coordination Software by ThoroughCare',
                       'text': 'If you were to spend the same 60 minutes in CHI as you did in CCM, you '
                               'would get $157.57.',
                       'tip': 'If you were to spend the same 60 minutes in CHI as you did in CCM, you '
                              'would get $157.57.',
                       'timestamp': 217,
                       'timestamp_seconds': 217,
                       'timestamp_label': '[00:03:37]',
                       'url': 'https://www.youtube.com/watch?v=8Iu3vBwyH-w&t=217s',
                       'markdown': '[00:03:37](https://www.youtube.com/watch?v=8Iu3vBwyH-w&t=217s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yh0JhCE28zM',
                       'title': 'CMS 2025 Final Rule: Caregiver Training Services',
                       'channel': 'Care Coordination Software by ThoroughCare',
                       'author': 'Care Coordination Software by ThoroughCare',
                       'text': 'However, the patient does need does not need to be present when the '
                               'training is given.',
                       'tip': 'However, the patient does need does not need to be present when the '
                              'training is given.',
                       'timestamp': 209,
                       'timestamp_seconds': 209,
                       'timestamp_label': '[00:03:29]',
                       'url': 'https://www.youtube.com/watch?v=yh0JhCE28zM&t=209s',
                       'markdown': '[00:03:29](https://www.youtube.com/watch?v=yh0JhCE28zM&t=209s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '773oupC2l2Y',
                       'title': 'Dental Care in Your Community | NH Medicaid Mobile Dental Clinic',
                       'channel': 'ABLE NH',
                       'author': 'ABLE NH',
                       'text': 'If you have New Hampshire Medicaid and are 21 or older, this mobile dental '
                               'clinic may be available to you.',
                       'tip': 'If you have New Hampshire Medicaid and are 21 or older, this mobile dental '
                              'clinic may be available to you.',
                       'timestamp': 214,
                       'timestamp_seconds': 214,
                       'timestamp_label': '[00:03:34]',
                       'url': 'https://www.youtube.com/watch?v=773oupC2l2Y&t=214s',
                       'markdown': '[00:03:34](https://www.youtube.com/watch?v=773oupC2l2Y&t=214s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ymvsWzvyTTM',
                       'title': 'Protecting Resident Rights in Nursing Facilities',
                       'channel': 'Iowa Office of the State Long-Term Care Ombudsman',
                       'author': 'Iowa Office of the State Long-Term Care Ombudsman',
                       'text': 'all nursing homes must meet federal resident rights requirements if they '
                               'participate in Medicare or Medicaid.',
                       'tip': 'all nursing homes must meet federal resident rights requirements if they '
                              'participate in Medicare or Medicaid.',
                       'timestamp': 1864,
                       'timestamp_seconds': 1864,
                       'timestamp_label': '[00:31:04]',
                       'url': 'https://www.youtube.com/watch?v=ymvsWzvyTTM&t=1864s',
                       'markdown': '[00:31:04](https://www.youtube.com/watch?v=ymvsWzvyTTM&t=1864s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'}]}
