from __future__ import annotations

def build_volume_051_workbook() -> dict:
    return {'workbook_id': 'wb-051-sovereign-lending-fintech-and-captives',
 'volume_id': 'vol-051-sovereign-lending-fintech-and-captives',
 'title': 'Tribal Sovereign Lending, Fintech Rails & Captive Insurance — Practitioner Testimony Operator '
          'Workbook',
 'subtitle': 'Pressure-testing the sovereign shield, the permissioned cash-flow stack and the rails '
             'underneath: rent-a-tribe revenue splits and auto-renewal traps, bank-statement underwriting '
             'and coverage arithmetic, origination and management modules, servicing cadence caps and draw '
             'discipline, ACH authorization proof and return math, and captive policy schedules an '
             'examiner would actually recognize',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': 'Sovereign Shield Diligence and the Permissioned Cash-Flow Population',
                 'purpose': 'Separate a defensible lending or captive structure from a paper shield by '
                            'pricing the revenue split, the renewal chain, the licensing record, the '
                            'assignment paperwork and the examination exposure, then mapping the '
                            'permissioned cash-flow population a lawful version of the product would '
                            'actually serve, including the share of people living without a credit score '
                            '[Plaid — EqDA5J4mM68 @ 00:14:15].',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Work the structure before the rate: name the chartering party, the '
                                  'servicing party and the bank account that receives originations, since '
                                  'prosecutors reported the tribes received about 1% of the revenue from '
                                  'the lending businesses they supposedly owned [Sun and Soil — '
                                  'QCTqy3OF5xI @ 00:15:12].',
                                  'Price the renewal chain in dollars rather than annual percentages '
                                  'alone, because a borrower who took out $500 could end up paying around '
                                  '$1,925, and most of that was fees [Sun and Soil — QCTqy3OF5xI @ '
                                  '00:02:53].',
                                  'Run the licensing and choice-of-law checks before signing anything, '
                                  'using the state regulator and free NMLS Consumer Access, with the '
                                  'military cap cited at 36% [Findli — B-13x55bLhs @ 00:08:30].',
                                  'Attack paperwork before balances on any collection claim, remembering '
                                  'that a bill of sale is not an assignment [KillDebt & ParkerGPT: The New '
                                  'Way To Law — jtTn_nilq44 @ 00:05:11].',
                                  'Close with the captive column and build toward a mini State Farm or '
                                  'mini Allstate rather than 12 separate policies for esoteric risk [Derek '
                                  'Kaczmarek — z0N7M2G5IcE @ 00:05:46].'],
                 'fields': [{'name': 'revenue_split_and_charter_holder',
                             'type': 'textarea',
                             'prompt': 'Record the revenue split disclosed in the lending structure you '
                                       'are examining, naming who holds the sovereign charter, who holds '
                                       'the servicing contract, and which party actually banks the '
                                       'originations, then state the percentage each party received.',
                             'example': 'Prosecutors described a structure where the tribes received about '
                                        '1% of the revenue from the lending businesses they supposedly '
                                        'owned, with the rest flowing out to the operator [Sun and Soil — '
                                        'QCTqy3OF5xI @ 00:15:12]. Our target file shows the same pattern: '
                                        'charter on paper, servicing agreement controlling pricing, '
                                        'collections, and the operating account.'},
                            {'name': 'renewal_chain_dollar_total',
                             'type': 'textarea',
                             'prompt': 'Transcribe the renewal mechanics from the note itself: the '
                                       'disclosed finance charge, the total disclosed payback, how many '
                                       'paydays the balance can roll, and the cumulative amount owed if '
                                       'the borrower misses a single payment.',
                             'example': 'The chain runs a $150 finance charge and $650 total disclosed, '
                                        'renewed to at least the fifth payday, ending at $1,925 with a '
                                        'real finance charge of $1,425 [Findli — B-13x55bLhs @ 00:03:16]. '
                                        'Treat auto-renewal as the trap: if one missed payment doubles '
                                        'what you owe, that loan is a trap [Problem Solved Lab — '
                                        'JU8ir8TXWZA @ 00:08:54].'},
                            {'name': 'per_hundred_quote_conversion',
                             'type': 'textarea',
                             'prompt': 'Convert every per-hundred price quote in the offer into an '
                                       'annualized rate, showing the dollars charged per hundred borrowed, '
                                       'the term in weeks, and the annual figure that quote conceals from '
                                       'the borrower before any renewal.',
                             'example': 'The per-$100 quote hides that $15 per hundred over 2 weeks runs '
                                        'close to 400% a year [Sun and Soil — QCTqy3OF5xI @ 00:07:10]. Our '
                                        'sheet quotes the same per-hundred pricing, so the annualized line '
                                        'sits beside it, and the rule holds: if the annual rate is in '
                                        'triple digits, walk away [Problem Solved Lab — JU8ir8TXWZA @ '
                                        '00:08:33].'},
                            {'name': 'licensing_and_choice_of_law_log',
                             'type': 'textarea',
                             'prompt': 'Log the licensing check for each lender in the pipeline: state '
                                       'regulator result, consumer access lookup result, whether the '
                                       'contract disclaims your state law, and the military rate ceiling '
                                       'the file must respect before any signature.',
                             'example': 'Verify licensing before signing by checking the state regulator '
                                        'and free NMLS Consumer Access, with the military cap cited at 36% '
                                        '[Findli — B-13x55bLhs @ 00:08:30], and run the state license '
                                        'check in about a minute [Problem Solved Lab — JU8ir8TXWZA @ '
                                        '00:08:33]. Lender two failed: unlicensed, and its contract says '
                                        "our state's law does not apply."},
                            {'name': 'settlement_posture_for_class',
                             'type': 'textarea',
                             'prompt': 'Describe the settlement posture for the borrower group you '
                                       'represent, including the size of the current fund, whether claims '
                                       'or proof are required, how payment reaches class members, and what '
                                       'court date remains ahead on the calendar.',
                             'example': 'The operator opens with a $16.5 million second fund for the same '
                                        'borrower group, paid automatically with a February court date '
                                        'ahead [Problem Solved Lab — JU8ir8TXWZA @ 00:00:00], and states '
                                        'plainly: you do not need to file a claim, and you do not need to '
                                        'prove anything [Problem Solved Lab — JU8ir8TXWZA @ 00:05:49].'},
                            {'name': 'assignment_chain_attack',
                             'type': 'textarea',
                             'prompt': 'Diagram the ownership chain behind any collection suit on your '
                                       'file, listing the original creditor, each transfer document '
                                       'produced, whether an actual assignment exists, and the answer '
                                       'deadline you intend to meet without default.',
                             'example': 'Attack the assignment, not the balance: a bill of sale is not an '
                                        'assignment [KillDebt & ParkerGPT: The New Way To Law — '
                                        'jtTn_nilq44 @ 00:05:11], and eight to nine of 10 lawsuits filed '
                                        'in America draw no answer at all [KillDebt & ParkerGPT: The New '
                                        'Way To Law — jtTn_nilq44 @ 00:07:09]. Our file answers and '
                                        'demands the chain.'},
                            {'name': 'captive_examination_exposure',
                             'type': 'textarea',
                             'prompt': "Score your captive's examination exposure by recording the number "
                                       'of examination teams deployed against ongoing arrangements, the '
                                       'tax court record practitioners report, and the share of taxpayers '
                                       'who accepted settlement rather than litigating, then date each '
                                       'entry.',
                             'example': 'Captive counsel report taxpayers lost every one of seven or eight '
                                        'tax court cases, with nearly 80 percent accepting settlement '
                                        '[IRSMedic — V8-gWhaPlDU @ 00:09:13], and 12 new micro-captive '
                                        'examination teams deployed to substantially increase examinations '
                                        'of ongoing arrangements [Accounting Instruction, Help, & How To '
                                        '(Financial & Managerial) — Ay2hqG8Y3NE @ 00:05:15]. Our exposure '
                                        'line is dated and signed.'},
                            {'name': 'policy_schedule_versus_mini_carrier',
                             'type': 'textarea',
                             'prompt': "Compare your captive's policy schedule against the mini-carrier "
                                       'standard: list each coverage line, the commercial market '
                                       'comparison used to price it, and any esoteric policy you would '
                                       'remove before an examiner reads the file line by line.',
                             'example': 'Build the captive to look like a mini State Farm or mini Allstate '
                                        'rather than 12 separate policies for esoteric risk [Derek '
                                        'Kaczmarek — z0N7M2G5IcE @ 00:05:46], and test the cheap lever '
                                        'first, since raising a deductible from $10,000 to $50,000 drops '
                                        'the premium 60% [Construction Genius Podcast, Eric Anderton — '
                                        'xa-G0vw4I8o @ 00:46:42].'},
                            {'name': 'thin_file_population_map',
                             'type': 'textarea',
                             'prompt': 'Size the underwriting population your product targets by recording '
                                       'how many adults carry weak or no score, the share living without a '
                                       'score, and the share sitting below prime with thin or no file, '
                                       'with each source named.',
                             'example': "Plaid's team frames nearly 100 million adults with weak or no "
                                        'score [Plaid — nbgqxHERL5Y @ 00:02:30] and nearly 20% of '
                                        'Americans living without a credit score [Plaid — EqDA5J4mM68 @ '
                                        '00:14:15], while about 50% of the US population has a credit '
                                        'score below prime [Clair — 0yvzUb3pOi4 @ 00:09:23]. Our target '
                                        'segment sits inside those bands.'},
                            {'name': 'permission_screen_sequence',
                             'type': 'textarea',
                             'prompt': 'Write the consent and permissioning sequence a borrower passes '
                                       'through, naming the screen that requests bank access, the insights '
                                       'returned, the response time you accept, and the risk reduction you '
                                       'expect from the score once live.',
                             'example': 'Without the consumer actively permissioning access this would be '
                                        'a non-starter [BadCredit Industry News — vTMNnZeG5iY @ 00:03:02]. '
                                        'Permissioned insights come back in under two seconds [Plaid — '
                                        '9JES_-fM9rQ @ 00:00:34], and subprime and prime lenders can cut '
                                        'risk 10 to 20% without reducing originations [Starr Carter — '
                                        'zXgeW2D5W8I @ 00:02:02]. Our consent screen states both.'}],
                 'completion_gate': 'Complete when every lender, settlement and captive line carries a '
                                    'named revenue split, a dollar-total renewal chain, a licensing '
                                    'result, an assignment status and a policy schedule priced against the '
                                    'traditional market. The gate fails if any annual rate sits in triple '
                                    'digits without a documented walk-away decision [Problem Solved Lab — '
                                    'JU8ir8TXWZA @ 00:08:33], or if premium moves out on December 31st '
                                    'with a loan requested back from the captive on January 2nd for $2 '
                                    'million [Derek Kaczmarek — z0N7M2G5IcE @ 00:13:50].'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': 'Statement-Level Underwriting and the Origination-to-Management Module Map',
                 'purpose': 'Convert raw bank statements and application data into a decision you can '
                            'defend by running the banker coverage arithmetic, backing out non-revenue '
                            'credits, counting funder positions and setting trend tests, then specifying '
                            'the origination and management modules that must carry the same logic in '
                            'production, since the origination system is a platform of eight to 12 modules '
                            '[THE FINTECH BA — uQApvydfLfA @ 00:01:19].',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ['Start with coverage arithmetic: divide the income number by annual debt '
                                  'payments, then compare the result to the one point two five banks '
                                  'usually look for [Paul T. Long — 7j70UnqB2iM @ 00:02:02].',
                                  'Back out non-revenue credits such as a $30,000 transfer before any '
                                  'revenue formula runs on the statements [Ocrolus — MepiHPZNRU8 @ '
                                  '00:08:44].',
                                  'Count funder debits before trusting deposits, since four positions '
                                  'already puts the file in high-risk territory [SamKSells — IucMAL7rHj8 @ '
                                  '00:02:14].',
                                  'Ask only the minimum required information first, build trust, then go '
                                  'deeper, because most people drop off if the form looks long or '
                                  'confusing [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:01:36].',
                                  'Prove the exception path rather than the happy path, and confirm the '
                                  'core banking handoff creates the loan account, disburses funds, '
                                  'generates the schedule and updates liabilities as one structured '
                                  'request [Rajat Kalra - Product Manager at JP Morgan — SM7pHFQ31jE @ '
                                  '00:04:07].'],
                 'fields': [{'name': 'debt_service_coverage_rebuild',
                             'type': 'textarea',
                             'prompt': 'Rebuild the banker arithmetic for your borrower: state the cash '
                                       'flow income figure, the new monthly and annual debt payment, the '
                                       'resulting debt service coverage ratio, and the threshold the '
                                       'credit committee actually looks for.',
                             'example': 'The new debt they are coming to see me for is $500 a month and '
                                        'that is $6,000 a year [Paul T. Long — 7j70UnqB2iM @ 00:01:25], '
                                        'producing a debt service coverage ratio of 2.43 times against a '
                                        'bank look-for of 1.25, so the business would qualify [Paul T. '
                                        'Long — 7j70UnqB2iM @ 00:01:44].'},
                            {'name': 'non_revenue_credit_backout',
                             'type': 'textarea',
                             'prompt': 'List every credit on the statement you will exclude from revenue, '
                                       'naming the transfer type, the amount, and the verification step '
                                       'that proves whether the deposit is genuine sales income or '
                                       'recycled cash before any score runs.',
                             'example': 'Do not count an online banking transfer of $200, a Zelle of 1363 '
                                        'or another $100 as revenue; usually there are a lot of online '
                                        'transfers and you have to find out if that is actually revenue '
                                        '[SamKSells — IucMAL7rHj8 @ 00:00:55]. Back out non-revenue '
                                        'credits such as a $30,000 transfer first [Ocrolus — MepiHPZNRU8 @ '
                                        '00:08:44].'},
                            {'name': 'holdback_and_position_count',
                             'type': 'textarea',
                             'prompt': "Total the funder debits visible on the merchant's statements, "
                                       'converting the weekly holdback into a monthly figure, counting how '
                                       'many advance positions are present, and recording the risk tier '
                                       'that count assigns the file.',
                             'example': 'The underwriter totals the debit side and states the merchant is '
                                        'paying 15,000 per week, which is like 60,000 per month [SamKSells '
                                        '— IucMAL7rHj8 @ 00:01:58], and counts funder debits before '
                                        'trusting deposits because four positions already puts the file in '
                                        'high-risk territory [SamKSells — IucMAL7rHj8 @ 00:02:14]. Our '
                                        'file lands the same way.'},
                            {'name': 'payoff_rescue_call_script',
                             'type': 'textarea',
                             'prompt': 'Script the payoff calls that could rescue a stacked file, naming '
                                       'each funder, the balance you expect to confirm, and the corrected '
                                       'holdback you will carry into the credit decision after payoffs '
                                       'land in writing.',
                             'example': 'Rescue a stacked file by calling for payoffs rather than '
                                        'declining it, as the underwriter does when he says OnDeck has got '
                                        'a balance of 1 grand to prove the real holdback is lower '
                                        '[SamKSells — IucMAL7rHj8 @ 00:04:13]. Our call list names each '
                                        'funder and logs the quoted payoff beside it.'},
                            {'name': 'trend_tests_and_hidden_debt',
                             'type': 'textarea',
                             'prompt': 'Define the trend tests you will run on transaction data, including '
                                       'the month-over-month income decline threshold that flags a '
                                       'borrower and the amount searches you will use to surface '
                                       'obligations the application never declared.',
                             'example': 'Flag any borrower whose income is decreasing by a 10% or more '
                                        'threshold month over month [Ocrolus — MepiHPZNRU8 @ 00:16:48], '
                                        'then run the amount search operators, equals, greater than, less '
                                        'than, the way the mortgage product lead uses a 1,500 rent search '
                                        'to surface undeclared obligations [Ocrolus — MepiHPZNRU8 @ '
                                        '00:26:36].'},
                            {'name': 'automation_boundary_split',
                             'type': 'textarea',
                             'prompt': 'Set the automation boundary for your book: state the share of '
                                       'files that pass without human touch, the share you flag for '
                                       'rigorous review, and the breadth of bank formats your parser must '
                                       'normalize.',
                             'example': 'Automate the safe portion of the book and reserve rigorous review '
                                        'for the slice carrying signals and warnings, sized as roughly 90% '
                                        'automated against about 10% flagged [Ocrolus — D2oebQT8pCM @ '
                                        '00:23:25], against statements from 7600 unique banks processed in '
                                        'the past year [Ocrolus — D2oebQT8pCM @ 00:05:18]. Our reviewer '
                                        'staffing follows that split.'},
                            {'name': 'straight_through_verification_rate',
                             'type': 'textarea',
                             'prompt': 'Record your straight-through income verification rate now and at '
                                       'the start of the program, then describe the friction you removed, '
                                       'since excess friction creates adverse selection rather than '
                                       'protection for the lender and its book.',
                             'example': 'When he started at SoFi four years ago, 30% or less of applicants '
                                        'processed straight through on income verification, and today that '
                                        'number is over 70% [Plaid — 5JNjWQJ9pg4 @ 00:19:58]. That level '
                                        'of friction actually is disingenuous and it actually creates '
                                        'adverse selection [Plaid — 5JNjWQJ9pg4 @ 00:11:10]. Our current '
                                        'rate is logged beside it.'},
                            {'name': 'origination_module_inventory',
                             'type': 'textarea',
                             'prompt': 'Inventory the origination platform as modules rather than one '
                                       'system, listing each module you must specify, its data '
                                       'requirements, its integration points, and the business rules a '
                                       'flat requirement document would otherwise miss entirely, module by '
                                       'module.',
                             'example': 'The origination system is not one system, it is a platform '
                                        'typically made of eight to 12 modules, each with its own data '
                                        'requirements, integration points, and business rules; a BA who '
                                        'treats it as a single system will produce a requirement that '
                                        'cannot be implemented [THE FINTECH BA — uQApvydfLfA @ 00:01:35].'},
                            {'name': 'decision_engine_timing_walkthrough',
                             'type': 'textarea',
                             'prompt': 'Walk one application end to end with timestamps, naming the '
                                       'identity step, the bureau score returned, the validation band the '
                                       'score must fall inside, the decision engine response time, and the '
                                       'total cycle time.',
                             'example': 'Aadhaar OTP KYC, bureau score 720, steady salary, decision engine '
                                        'approves instantly, agreement e-signed, money disbursed, total '
                                        'time 60 to 120 seconds [Sukhjinder Singh | Fintech — KYcpACxbJ9I '
                                        '@ 00:04:31]. The bureau field validates between 300 to 900, so '
                                        '200 returns an invalid bureau score [THE FINTECH BA — ZBrzcR_EFcw '
                                        '@ 00:04:41].'},
                            {'name': 'exception_path_and_build_economics',
                             'type': 'textarea',
                             'prompt': 'Document the exception path and the build economics together: '
                                       'describe the audit trail entry when identity verification is '
                                       'complete while income evidence still needs review, and record the '
                                       'foundational investment band quoted for a custom management '
                                       'system.',
                             'example': "The engineer checks the audit trail, the system's timestamped "
                                        'history of actions and decisions, which shows identity '
                                        'verification complete while income evidence still needs review '
                                        '[CandiMentor — 0KlUiQug0g0 @ 00:10:56]. A solid foundational '
                                        'custom build with core modules and standard integrations is '
                                        'quoted at $120,000 to $250,000 [Intellivon — JUI8qfkJUS4 @ '
                                        '00:06:14].'}],
                 'completion_gate': 'Complete when the file shows a computed coverage ratio against the '
                                    'one point two five threshold [Paul T. Long — 7j70UnqB2iM @ 00:02:02], '
                                    'every excluded credit itemized, every funder position counted, a '
                                    'declared automation split against the slice held for rigorous review '
                                    '[Ocrolus — D2oebQT8pCM @ 00:23:25], and a module list sized at eight '
                                    'to 12 modules with named owners [THE FINTECH BA — uQApvydfLfA @ '
                                    '00:01:19]. Mock records must be stripped from origination, '
                                    'disbursement and management menus before sign-off.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Servicing Cadence, Fraud Controls, and the ACH Authorization Ledger',
                 'purpose': 'Lock the post-funding machine: capacity and onboarding ramp, '
                            'jurisdiction-aware contact caps, soft-pull screening, draw discipline, fraud '
                            'quantification and decision reconstruction, then the payment rails that move '
                            'the money, where permission, validation and return math decide whether the '
                            'bank keeps the program alive, because return patterns are one of the fastest '
                            'ways a bank decides your program is risky [Jay Get It — p0g4uXQQ2pc @ '
                            '00:02:49].',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ['Encode the contact caps before the first campaign runs, because in the '
                                  'state of Massachusetts you can text or dial twice per week and that is '
                                  'it [First Associates — 8oaE81mJJgk @ 00:13:56].',
                                  'Screen before you talk by pulling soft credit first, the way an '
                                  'applicant sitting at about a 480 was disqualified before any '
                                  'conversation happened [Hard Money Mastermind — mRmQe26Bkmk @ 00:07:05].',
                                  'Hold the draw line by rejecting requests that arrive without pictures, '
                                  'receipts or lien waivers, and fund partially where warranted [Hard '
                                  'Money Mastermind — mRmQe26Bkmk @ 00:29:27].',
                                  "Treat return patterns as the bank's early-warning system and monitor "
                                  'returns and anomalies continuously [Jay Get It — p0g4uXQQ2pc @ '
                                  '00:02:49].',
                                  'Store the authorization plus timestamps, change history and channel '
                                  'evidence, and use version control to prove what the customer agreed to '
                                  'at the time of the transaction [Jay Get It — p0g4uXQQ2pc @ 00:04:12].'],
                 'fields': [{'name': 'servicing_capacity_and_ramp',
                             'type': 'textarea',
                             'prompt': 'Describe your servicing capacity plan, naming whether you insource '
                                       'or outsource, the share of marketplace players your servicer '
                                       'already supports, and the onboarding ramp the platform must absorb '
                                       'without breaking payment posting or investor reporting.',
                             'example': 'First Associates services approximately 75% of the players in the '
                                        'market [First Associates — 8oaE81mJJgk @ 00:03:11], and clients '
                                        'demand zero to 10,000 loans a month in the space of a month '
                                        '[First Associates — 8oaE81mJJgk @ 00:15:26]. Our plan names the '
                                        'staffing and the posting controls behind that ramp today.'},
                            {'name': 'jurisdiction_contact_matrix',
                             'type': 'textarea',
                             'prompt': 'Build the jurisdiction-aware contact matrix your dialer and '
                                       'texting platform will enforce, recording the per-week contact cap '
                                       'for each state you collect in, which regulator governs texting, '
                                       'and where city rules stack on state rules.',
                             'example': 'In the state of Massachusetts you can text or dial twice per week '
                                        'and that is it, texting is regulated by the FCC, and state plus '
                                        'city rules stack in New York and Chicago [First Associates — '
                                        '8oaE81mJJgk @ 00:13:56]. Omni channel beats single channel phone '
                                        'call [First Associates — 8oaE81mJJgk @ 00:26:14].'},
                            {'name': 'soft_pull_screen_and_pipeline',
                             'type': 'textarea',
                             'prompt': 'Set your pre-conversation screening rule and pipeline shape, '
                                       'naming the soft credit pull threshold that disqualifies an '
                                       'applicant, the score trend you read, and how many pipeline stages '
                                       'you will actually keep in production.',
                             'example': 'Before even talking to them, I went and pulled their credit and '
                                        'they were at like a 480 [Hard Money Mastermind — mRmQe26Bkmk @ '
                                        '00:07:05], and the trend view shows the 650, 710, 600, 660 path. '
                                        'Some lenders run 16 columns; Bryce runs 4 — new, underwriting, on '
                                        'hold, ready to close [Hard Money Mastermind — mRmQe26Bkmk @ '
                                        '00:13:45].'},
                            {'name': 'draw_release_checklist',
                             'type': 'textarea',
                             'prompt': 'Write the draw release checklist you will hold, listing the '
                                       'evidence required with each request, the approved draw amount on a '
                                       'live file, and the partial amount you would fund on a thin packet.',
                             'example': "I reject a lot of draw requests because they don't submit "
                                        "pictures, they don't upload receipts, they don't upload lien "
                                        'waivers, and partial funding beats full release — 20,000 instead '
                                        'of 27 on a $27,000 approved draw [Hard Money Mastermind — '
                                        'mRmQe26Bkmk @ 00:29:27]. Our checklist names pictures, receipts '
                                        'and waivers as mandatory.'},
                            {'name': 'fraud_exposure_board',
                             'type': 'textarea',
                             'prompt': 'Quantify the fraud exposure sitting inside your book, recording '
                                       'the industry loss exposure figure and its year-over-year movement, '
                                       'the leading misrepresentation category, and the share of reported '
                                       'fraud that is first-party in your own portfolio.',
                             'example': 'Jill Rodd reports $9.2 billion of risk loss exposure in 2024, a '
                                        'more than 16% increase over $7.9 billion, with income '
                                        'misrepresentation at 42% [GDS Link — UZF7lQNW3cI @ 00:09:53], '
                                        'while first party fraud now accounts for 36% of all reported '
                                        'fraud globally [Intellivon — 96hxOgX-45U @ 00:01:16]. Our '
                                        'portfolio tags each category separately.'},
                            {'name': 'decision_reconstruction_record',
                             'type': 'textarea',
                             'prompt': 'State how you would reconstruct an automated credit decision after '
                                       'the fact, naming the data snapshot, model version and logic you '
                                       'retain, plus the review time your team now spends per file under '
                                       'examination.',
                             'example': 'Decision reconstruction asks whether you can rebuild an AI credit '
                                        'decision from 6 months ago with the exact data, model version and '
                                        'logic that produced it [Intellivon — 96hxOgX-45U @ 00:07:46], '
                                        'while the review itself goes from a grueling 2-hour manual task '
                                        'down to maybe 15 minutes [Intellivon — 96hxOgX-45U @ 00:03:34].'},
                            {'name': 'return_rate_ceilings',
                             'type': 'textarea',
                             'prompt': 'Record the three return rates your originating bank polices, with '
                                       'the ceiling for each category, the monitoring cadence you will '
                                       'run, and the remediation step you take before the bank forces the '
                                       'rate down.',
                             'example': 'Nacha watches three return rates: unauthorized returns need to '
                                        'stay under 0.5%, administrative returns, like closed or invalid '
                                        'accounts, under 3%, and all returns together, under 15% '
                                        '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                        '00:01:27]. Breaching them forces the bank to bring the rate down '
                                        'or stop ACH processing.'},
                            {'name': 'authorization_proof_vault',
                             'type': 'textarea',
                             'prompt': 'Specify the authorization evidence you store for every debit, '
                                       'including timestamps, change history, channel evidence, version '
                                       'control, and the internal service level you set for retrieving '
                                       'proof when a dispute lands on a consumer account.',
                             'example': 'Routine returns land within about two banking days while consumer '
                                        'unauthorized claims run up to 60 calendar days [Jay Get It — '
                                        'X_53_6SnqPU @ 00:04:00], and a business has only 2 banking days '
                                        'to return a debit as unauthorized, not 60 [High-Risk Merchant '
                                        'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:03:17]. Our vault '
                                        'stores both windows.'},
                            {'name': 'account_validation_placement',
                             'type': 'textarea',
                             'prompt': 'Describe where account validation happens in your flow, naming the '
                                       'first-time screening step, the validation data source configured '
                                       'in the gateway, the enforcement date cited for the rule, and how '
                                       'returning payers are recognized.',
                             'example': 'A merchant in the US collecting a payment for the first time from '
                                        "a customer's bank account must first screen that account "
                                        '[Chargent — vELrJwZ8O2I @ 00:01:21], with the plan that the rule '
                                        'will be fully enforced on March 19 2022, and the Lyons Data '
                                        'account configured once in the gateway [Chargent — vELrJwZ8O2I @ '
                                        '00:02:20].'},
                            {'name': 'role_duties_and_transfer_ceilings',
                             'type': 'textarea',
                             'prompt': 'Split the return-code duties by role and record the transfer '
                                       'ceilings you operate under, naming what the originating bank must '
                                       'ensure, what the receiving bank must notify, and what the merchant '
                                       'must stop doing.',
                             'example': 'The ODFI must ensure transactions are valid, the RDFI must notify '
                                        'if a return is initiated, and merchants must respond and stop '
                                        'billing if required [Jay Get It — Y5ace5WXta4 @ 00:03:04]. Same '
                                        'Day ACH runs up to one million dollars per payment [Jay Get It — '
                                        'X_53_6SnqPU @ 00:05:18]. Our rails note cites both.'}],
                 'completion_gate': 'Complete when servicing capacity, contact caps, screening thresholds, '
                                    'draw evidence rules and fraud tags are written down and owned by a '
                                    'named person. The gate fails if unauthorized returns are not held '
                                    'under 0.5%, administrative returns under 3% and all returns together '
                                    'under 15% [High-Risk Merchant Accounts | Adaptiv Payments — '
                                    'PDPNoXCUPyI @ 00:01:27], or if a decision from 6 months ago cannot be '
                                    'rebuilt with the exact data, model version and logic that produced it '
                                    '[Intellivon — 96hxOgX-45U @ 00:07:46].'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'NACHA Risk Rules, Fraud Monitoring, and the Audit File',
                 'purpose': 'Build the documented, risk-based fraud monitoring file the 2026 Nacha risk '
                            'package demands of every non-consumer participant. You will place yourself in '
                            'the correct phase population, write detection rules on both credits and '
                            'debits, size the alert load before go-live, and rehearse the audit response '
                            'path so a document request does not arrive to an empty shelf.',
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Work the phase question first. Amy Morris sets the phase one population '
                                  'at all ODFIs plus large originators, third-party senders and '
                                  'third-party service providers that moved 6 million or more ACH '
                                  'origination transactions in 2023, with phase two sweeping everybody '
                                  'else regardless of volume. Write down which bucket holds you and why.',
                                  "Treat Sally's framing at Saltmarsh as the governing read: the rule is "
                                  'risk-based, not volume-based, and monitoring may run post-processing. '
                                  'Do not design a real-time interdiction system if your actual exposure '
                                  'is answered by a once-a-day batch review you can staff.',
                                  'Draft every detection rule in the Unit21 shape, naming the signals '
                                  'explicitly rather than gesturing at them: account age under 30 days, '
                                  '$10,000 or more in debits, and at least two transactions is a complete '
                                  "rule; 'watch for weird accounts' is not.",
                                  'Run thresholds in validation before production. Unit21 shows projected '
                                  "alert volumes, impacted entities and realistic thresholds and asks 'Can "
                                  "your team handle the operational load?' Answer that question on paper "
                                  'with a named reviewer and a daily queue ceiling.',
                                  'Close with the audit and paperwork lane. Sean Carter contrasts the old '
                                  'manual formal audit letter requiring a 10-day response against the new '
                                  "portal process Nacha is boosting to 30, and advises hitting the 'ask "
                                  "Nacha' button right away. Record which window you should assume applies "
                                  'to you.'],
                 'fields': [{'name': 'phase_population_placement',
                             'type': 'textarea',
                             'prompt': 'State which 2026 phase population captures your institution or '
                                       'program, and show the arithmetic behind the placement. Name your '
                                       '2023 origination count, the role you occupy, and the compliance '
                                       'date you are now building toward on that basis.',
                             'example': 'We originate as a third-party sender and moved well under the '
                                        'phase one trigger in 2023, so we land in phase two. Amy Morris '
                                        'sets phase one at ODFIs plus originators, third-party senders and '
                                        'third-party service providers at 6 million or more ACH '
                                        'origination transactions in 2023, with phase two on June 22 for '
                                        'everybody else regardless of volume [Accelitas — FpDSFaYxA5c @ '
                                        '00:09:10].'},
                            {'name': 'rdfi_receipt_side_check',
                             'type': 'textarea',
                             'prompt': 'If you receive entries, document your 2023 receipt volume against '
                                       'the receiving-side trigger and describe the fraud detection '
                                       'process you must stand up. If you do not receive, say so and name '
                                       'the receiving partner who carries that obligation for your flow.',
                             'example': 'Our partner bank receives on our behalf and sits above the '
                                        'receiving trigger, so detection lives with them in phase one. '
                                        'Payments Professor states RDFIs above over 10 million '
                                        'transactions in 2023 must stand up fraud detection processes in '
                                        'phase one alongside the big ODFIs and corporate credit unions '
                                        '[Payments Professor — hgm0c_D3TME @ 00:03:22].'},
                            {'name': 'inbound_credit_rule_draft',
                             'type': 'textarea',
                             'prompt': 'Write your new-account inbound credit rule in literal field terms. '
                                       'Include the account age window, the dollar trigger, and the '
                                       'memo-matching logic, then name who reviews a hit and how quickly '
                                       'that review must clear the queue.',
                             'example': 'Rule CR-01 fires on any account opened in the last 30 days '
                                        'receiving more than $10,000, with fuzzy memo match on payroll, '
                                        "routed to the on-duty analyst same day. Unit21's walkthrough "
                                        "flags exactly that pattern: 'This rule flags any account opened "
                                        'in the last 30 days that receives more than $10,000, especially '
                                        "if it's payroll' [Unit21 — nr1QUTq9Tyk @ 00:00:41]."},
                            {'name': 'debit_side_rule_draft',
                             'type': 'textarea',
                             'prompt': 'Mirror the credit rule on the debit side using the signal stack '
                                       'shown in the vendor demo. State account age, dollar threshold, and '
                                       'minimum transaction count, then explain why stacking three signals '
                                       'beats firing on any single one of them.',
                             'example': 'Rule DB-01 requires all three conditions together, which cuts '
                                        "noise: a brand-new account alone is not fraud. Unit21's demo "
                                        "detects 'account age is under 30 days, $10,000 or more in debits, "
                                        "and at least two transactions' [Unit21 — HSqRsIj7igk @ 00:01:04]. "
                                        'Dormant accounts suddenly receiving large credits are handled by '
                                        'a separate companion rule [Unit21 — nr1QUTq9Tyk @ 00:01:21].'},
                            {'name': 'threshold_dry_run_plan',
                             'type': 'textarea',
                             'prompt': 'Describe your validation run before any rule touches live traffic. '
                                       'Record projected alert volume, impacted entities, the thresholds '
                                       'you tested, and the honest staffing answer to the operational load '
                                       'question the vendor puts on screen.',
                             'example': 'We ran both rules in shadow mode for a full cycle, logged '
                                        'projected alerts and impacted entities, then widened the dollar '
                                        'floor until one analyst could clear the queue daily. Unit21 shows '
                                        'projected alert volumes, impacted entities and realistic '
                                        "thresholds before going live, asking 'Can your team handle the "
                                        "operational load?' [Unit21 — HSqRsIj7igk @ 00:02:05]."},
                            {'name': 'agreement_amendment_path',
                             'type': 'textarea',
                             'prompt': 'Decide how you will push the new obligations into existing '
                                       'originator agreements without re-executing every contract. Name '
                                       'the clause you rely on, the instrument you issue, and the delivery '
                                       'proof you will retain for examiners.',
                             'example': 'We invoke the modification clause and issue an ACH rule '
                                        "supplement rather than re-papering every originator. Sally's "
                                        'guidance is to rely on a modification clause and issue an '
                                        'addendum or ACH rule supplement instead, keeping proof of '
                                        'delivery, email logs and portal confirmations [Saltmarsh — '
                                        'nIJATPCu0TA @ 00:06:17]. Our portal confirmations export '
                                        'nightly.'},
                            {'name': 'descriptor_automation_control',
                             'type': 'textarea',
                             'prompt': 'Explain how you will handle entry descriptors without assigning a '
                                       'human to police them. Describe the template change, the '
                                       'auto-population step, and the exception report that catches '
                                       'batches missing the required descriptor before transmission.',
                             'example': 'Templates auto-populate the descriptor and an exception report '
                                        "lists any batch missing payroll before the file cuts. Saltmarsh's "
                                        'approach is updated templates and auto-populating descriptors '
                                        'plus an exception report flagging batches missing payroll, since '
                                        'the ODFI does not have to police it but must educate [Saltmarsh — '
                                        'nIJATPCu0TA @ 00:08:49].'},
                            {'name': 'request_for_return_expectation',
                             'type': 'textarea',
                             'prompt': 'Document what your recovery playbook assumes when you send a '
                                       'request for return. State plainly whether the receiving '
                                       'institution must honor it, name the common reason it cannot, and '
                                       'describe your fallback step when recovery fails.',
                             'example': 'Our playbook never books a recovery as expected cash. The '
                                        'receiving institution is not mandated to honor a request for '
                                        'return, for example if the funds are gone [Accelitas — '
                                        'FpDSFaYxA5c @ 00:48:31]. Fallback is immediate notification to '
                                        'the originator and a loss entry, because as Jay Get It warns, '
                                        "'Waiting for confirmation often makes things worse' [Jay Get It — "
                                        'ycsuynuNxpQ @ 00:03:46].'},
                            {'name': 'audit_response_readiness',
                             'type': 'textarea',
                             'prompt': 'Write your audit response runbook. Record which response window '
                                       'you assume applies, the first action you take on receipt of a '
                                       'request, and the named owner who assembles the document package '
                                       'while the clock runs.',
                             'example': 'We assume the shorter manual window and treat the longer one as a '
                                        "bonus. Sean Carter notes 'Normally you have 10 days. Notch is "
                                        "going to boost that up to 30' [NEACH - Your Trusted Resource in "
                                        'Payments — P0ZXmCkguX8 @ 00:01:30], while a sampling of '
                                        'institutions still get manual letters with a 10-day response '
                                        '[NEACH - Your Trusted Resource in Payments — P0ZXmCkguX8 @ '
                                        '00:05:23].'},
                            {'name': 'nested_relationship_disclosure',
                             'type': 'textarea',
                             'prompt': 'Map every sender relationship sitting beneath you and state '
                                       'whether any of them is nested. Record what your sponsoring bank '
                                       'has told you about nested arrangements and how you will answer the '
                                       'authorization paperwork your payroll or processing vendor sends.',
                             'example': 'We disclosed two downstream senders and confirmed neither nests '
                                        "beneath the other. Asure notes 'Most of the bigger banks are "
                                        "saying we don't want to play that game, we're not going to have "
                                        "nested third party sender relationships' [Asure Software — "
                                        "glRpBPjtH8I @ 00:02:55], and warns 'of course those are not you "
                                        "know not requests that you want to ignore' [Asure Software — "
                                        'glRpBPjtH8I @ 00:03:44].'}],
                 'completion_gate': 'Gate passes only when all five hold. One: your phase placement is '
                                    'written with your 2023 origination count against the 6 million or '
                                    'more trigger, and your receiving-side exposure is placed against the '
                                    'over 10 million 2023 receipt trigger. Two: both rules are drafted in '
                                    'literal field terms, the inbound credit rule naming accounts opened '
                                    'in the last 30 days receiving more than $10,000, and the debit rule '
                                    'naming account age under 30 days, $10,000 or more in debits, and at '
                                    'least two transactions. Three: the validation dry run is logged with '
                                    'a named reviewer who answered the operational load question. Four: '
                                    'agreement amendments moved by addendum or ACH rule supplement with '
                                    'retained delivery proof, and descriptors auto-populate behind an '
                                    'exception report. Five: the audit runbook assumes the 10-day manual '
                                    'letter rather than the 30-day portal window, names an owner, and '
                                    'routes the first action to the help path immediately.'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Lead Flow, Ping Post Economics, and Buyer Mapping',
                 'purpose': 'Construct a loan-inquiry distribution lane you can defend on margin, latency '
                            'and data handling. You will strip the ping snippet, map buyers against live '
                            'specs, read the auction result codes honestly, hold the response-time line, '
                            'and record the ethical objection practitioners raise against the whole '
                            'practice before you decide to run it.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ['Separate the two architectures before building anything. Ping post '
                                  'sends a stripped snippet to many buyers at once and posts the full '
                                  'record only to the winner; the rival ping tree is ordered highest price '
                                  'to lowest with no auction at all.',
                                  'Define the snippet by what you remove, not what you send. Elevarus '
                                  'strips phone, email and all personal identifying data, sending credit '
                                  'score alone, then sells to the highest bid among the returns that come '
                                  'back simultaneously.',
                                  'Lock the lead type before you create any delivery method, because '
                                  'ClickPoint is explicit that the lead type cannot be changed once the '
                                  "method is created. Grab the buyer's sample response first, then map "
                                  'success key, reference ID and bid price.',
                                  'Read result codes as business intelligence. A green unmatched means a '
                                  'successful ping where the post never came through, which boberdoo reads '
                                  'as your returned offer not being the highest bid roughly 99% of the '
                                  'time rather than a technical fault.',
                                  "Write the counter-argument into the file. Databowl's Simon Delaney "
                                  'calls the practice an evil comparison site that exploits data and '
                                  'refuses to build it; if you proceed, state what changes in your build '
                                  'to answer that objection.'],
                 'fields': [{'name': 'snippet_field_strip_list',
                             'type': 'textarea',
                             'prompt': 'List every field you strip from the ping snippet and the single '
                                       'field you actually transmit for bidding. Explain how the stripped '
                                       'design limits what a losing buyer learns about an applicant who '
                                       'never becomes their customer.',
                             'example': 'Our snippet carries credit score only. Phone, email, name and '
                                        'address are withheld until a winner is declared, so nine losing '
                                        'buyers hold nothing identifying. Elevarus strips phone, email and '
                                        'all personal identifying data, sending credit score alone, then '
                                        'sells to the highest of three bids at 32, 33 and 34 dollars '
                                        '[Elevarus — QqQejBZzhD0 @ 00:01:26].'},
                            {'name': 'auction_bid_spread_log',
                             'type': 'textarea',
                             'prompt': 'Record a live auction you observed or modeled. Capture how many '
                                       'buyers returned bids simultaneously, the spread between the '
                                       'returned prices, and which bid took the post. Note what the spread '
                                       'tells you about your buyer mix.',
                             'example': 'Three buyers answered within the same window and the top bid took '
                                        'the record, a tight spread showing our buyers price this segment '
                                        'nearly identically. Elevarus walks the live auction with three '
                                        'buyers returning bids at 32, 33 and 34 dollars simultaneously, '
                                        'and the lead goes to the highest bidder [Elevarus — QqQejBZzhD0 @ '
                                        '00:01:26].'},
                            {'name': 'margin_stack_arithmetic',
                             'type': 'textarea',
                             'prompt': 'Show your margin arithmetic on one auctioned record from buyer '
                                       'price down to what you keep after the vendor subtraction. State '
                                       'the buyer price, the acquisition cost, and the resulting margin, '
                                       'then say whether that margin survives your overhead.',
                             'example': 'On our auto finance test the economics were thin and we repriced '
                                        'the source. boberdoo recaps a worked auction where the lead sold '
                                        'for $11 against a $10 cost, leaving a $1 margin after the vendor '
                                        'subtraction, with three buyers matched, margins taken out and the '
                                        'record sold to buyer 123 [boberdoo.com — Ly-eMuw9cUw @ '
                                        '00:35:28].'},
                            {'name': 'latency_escalation_threshold',
                             'type': 'textarea',
                             'prompt': 'Set your delivery-time escalation rule and name the buyer contact '
                                       'you call when it breaches. Explain why a single slow responder '
                                       'damages the whole auction rather than only its own bid, and what '
                                       'you do while waiting.',
                             'example': "We alert at the published ceiling and call the buyer's "
                                        'integration contact the same day. boberdoo reads a delivery time '
                                        "of 62 as great and warns 'you never want to see it in double "
                                        "digits higher than 10 seconds,' because sellers run timeouts and "
                                        'one slow buyer blocks others from bidding [boberdoo.com — '
                                        'Ly-eMuw9cUw @ 00:34:32].'},
                            {'name': 'unmatched_result_diagnosis',
                             'type': 'textarea',
                             'prompt': 'Explain how you interpret a successful ping with no following '
                                       'post, and what report you build from those records. State the '
                                       'default explanation you assume and the pricing action you take '
                                       'when the pattern repeats across a source.',
                             'example': 'We treat it as a bid-too-low report, not a bug, and raise the '
                                        "offer on segments where it clusters. boberdoo explains 'the green "
                                        'unmatched means that there was a successful ping but then the '
                                        "post never came through' [boberdoo.com — Ly-eMuw9cUw @ 00:39:40], "
                                        'and that 99% of the time the returned price simply was not the '
                                        'highest bid [boberdoo.com — Ly-eMuw9cUw @ 00:10:11].'},
                            {'name': 'buyer_spec_mapping_sheet',
                             'type': 'textarea',
                             'prompt': "Document your mapping process against a buyer's live API spec. "
                                       'Name the sample artifact you collect first, the three response '
                                       'fields you define, and how you carry the ping mappings over to the '
                                       'post side without retyping them.',
                             'example': 'We capture the sample response, define success key, reference ID '
                                        'and bid price, then import the ping mappings into the post side '
                                        'in one click rather than rebuilding them [ClickPoint Software — '
                                        'hrupNIcjBNo @ 00:02:27]. The spec lists fields, types and allowed '
                                        'values with required fields highlighted in red [boberdoo.com — '
                                        'PHUtXf7MhKM @ 00:00:40].'},
                            {'name': 'lead_type_lock_confirmation',
                             'type': 'text',
                             'prompt': 'Confirm the lead type is final before any delivery method exists, '
                                       'and record the type and src values exactly as the spec requires. '
                                       'Note who signed off that the type will not need changing after the '
                                       'method is created.',
                             'example': 'Type locked and signed off by the integration lead before method '
                                        "creation, because 'the lead type can't be changed once the method "
                                        "is created' [ClickPoint Software — hrupNIcjBNo @ 00:01:14]. The "
                                        'type value is unique to each lead type and must be submitted '
                                        'exactly as in the specs, with src unique to each source and '
                                        'assigned by us [boberdoo.com — PHUtXf7MhKM @ 00:00:57].'},
                            {'name': 'filter_selection_audit',
                             'type': 'textarea',
                             'prompt': 'Audit every filter on each buyer setup and state which ones you '
                                       'left unselected. Explain the exposure an unselected filter creates '
                                       'across geography, score band and income, and show the corrected '
                                       'configuration you saved.',
                             'example': 'We found state and score filters unselected on two buyers, which '
                                        'silently accepted everything. boberdoo warns to select each '
                                        'filter explicitly, because an unselected filter accepts every '
                                        'state, zip, credit score and income value [boberdoo.com — '
                                        'Ly-eMuw9cUw @ 00:27:05]. Both setups were corrected and retested '
                                        'before production traffic resumed.'},
                            {'name': 'test_url_promotion_gate',
                             'type': 'textarea',
                             'prompt': 'Describe how a buyer moves from test to production in your '
                                       'environment. Name the testing endpoint used first, the campaign '
                                       'test that must pass, and who approves the endpoint swap so no '
                                       'untested buyer ever sees live inquiry data.',
                             'example': 'Every buyer runs on the testing ping URL first and swaps to '
                                        'production only after a successful campaign test, approved by the '
                                        'distribution manager [Lead Prosper — SYzha_T8VAM @ 00:00:01]. We '
                                        "also confirm the buyer's delivery timer behaves under test load "
                                        'before promotion, since slow responders block the rest of the '
                                        'auction [boberdoo.com — Ly-eMuw9cUw @ 00:34:50].'},
                            {'name': 'ethical_objection_response',
                             'type': 'textarea',
                             'prompt': 'Record the strongest practitioner objection to running this '
                                       'distribution model, then write your answer to it. State what you '
                                       'changed in the build because of the objection, or state plainly '
                                       'that you decline to run it and why.',
                             'example': "The objection is total refusal. Databowl's Simon Delaney calls "
                                        'the whole practice an evil comparison site that exploits data and '
                                        'will not build it [Databowl Ltd — dT_sXWTtXCY @ 00:02:52], '
                                        'describing a collector or broker sat in the middle blasting '
                                        'postcode and name snippets out to 10 different buyers for bids '
                                        '[Databowl Ltd — dT_sXWTtXCY @ 00:00:55]. We answer by shrinking '
                                        'the snippet to score only.'}],
                 'completion_gate': 'Gate passes only when all five hold. One: the snippet strip list is '
                                    'written and the transmitted field set is as narrow as credit score '
                                    'alone, with the auction spread logged at 32, 33 and 34 dollars or '
                                    'your own observed figures. Two: margin arithmetic is shown end to '
                                    'end, including the $11 sale against a $10 cost leaving a $1 margin as '
                                    'the worked reference. Three: the latency rule is set so no delivery '
                                    'time sits in double digits higher than 10 seconds, with a named buyer '
                                    'contact for escalation. Four: lead type is locked before method '
                                    'creation, every filter is explicitly selected rather than left open '
                                    'to every state, zip, credit score and income value, and each buyer '
                                    'passed on the testing ping URL before production. Five: the green '
                                    'unmatched report is interpreted as a bid-too-low signal, and the '
                                    'refusal objection is recorded with your written answer.'},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Captive Structure, Domicile, and the Underwriting Profit File',
                 'purpose': 'Decide whether a captive belongs in your structure at all, and if so which '
                            'form, which domicile and which premium band. You will test the cheap lever '
                            'first, run the loss-ratio and break-even gates, choose between a cell and a '
                            'standalone, and document the paperwork that makes underwriting profit '
                            'defensible rather than merely deducted.',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Lead with risk, never tax. Stuart Feldman insists the first, second and '
                                  'third inquiry be risk, and Tax Goddess is blunter: if you are doing it '
                                  'just for the tax benefits, the IRS calls that a straw man.',
                                  'Test the cheap lever before forming anything. Wesley Sierk notes that '
                                  'raising a deductible from $10,000 to $50,000 drops the premium 60% with '
                                  'no new entity at all, which is the honest baseline every captive pitch '
                                  'must beat.',
                                  'Run the premium and spend gates in order: total insurance spend across '
                                  'all lines, the break-even premium a manager fee can survive, the 831(b) '
                                  'election ceiling, and the filing-structure threshold that cannot be '
                                  'averaged across years.',
                                  'Build the policy file to look like a single real insurer rather than a '
                                  "pile of niche wrappers. Derek Kaczmarek's test is a mini State Farm or "
                                  'mini Allstate instead of 12 separate policies for esoteric risk, and he '
                                  'expects depositions of actuaries, administrators and owners.',
                                  'Document how money leaves before any money goes in. Follow the actuary '
                                  'release, the dividend path, and the shareholder loan path policed as a '
                                  'performing note, and keep the December-31-out, January-2-loan pattern '
                                  'out of your plan entirely.'],
                 'fields': [{'name': 'deductible_lever_test',
                             'type': 'textarea',
                             'prompt': 'Before forming anything, document the deductible test on your '
                                       'largest commercial line. Record the current retention, the raised '
                                       'retention you quoted, the premium movement, and whether that '
                                       'result alone solves the problem you brought to the table.',
                             'example': 'We quoted our general liability line at a higher retention and '
                                        'the savings landed without any new entity, so the captive case '
                                        "must clear a higher bar. Sierk's cheap lever is explicit: raising "
                                        'a deductible from $10,000 to $50,000 drops the premium 60% '
                                        'without any new entity [Construction Genius Podcast, Eric '
                                        'Anderton — xa-G0vw4I8o @ 00:46:42].'},
                            {'name': 'insurance_spend_qualification',
                             'type': 'textarea',
                             'prompt': 'Total your annual insurance spend across all lines and compare it '
                                       'to the published candidacy floor. List each line and its premium, '
                                       'then state whether you qualify, fall short, or qualify only by '
                                       'including lines you do not actually control.',
                             'example': 'Our combined property, liability, auto and workers lines clear '
                                        'the floor on real controlled spend, not projections. 3F Captive '
                                        "Services' first self-qualification question for owners and "
                                        'executives is whether total insurance spend sits at or above '
                                        '$250,000 a year across all lines [3F Captive Services — '
                                        'HBg2gg3e_tM @ 00:08:09]. Two niche lines were excluded as '
                                        'broker-placed.'},
                            {'name': 'loss_ratio_gate_reading',
                             'type': 'textarea',
                             'prompt': 'Pull your claims history and compute claims as a percentage of '
                                       'premium across available years. Place yourself against the '
                                       'writable band practitioners describe, and state where reinsurance '
                                       'should attach above your retained layer.',
                             'example': 'Our three-year claims run inside the comfortable band, so the '
                                        "program is writable without repricing. Sierk's gate: claims at "
                                        '50% of premium he will write all day long, 60 to 75% may still '
                                        'make sense, and reinsurance should take the first 100 to 200 '
                                        'thousand dollars or a million dollars per claim [Construction '
                                        'Genius Podcast, Eric Anderton — xa-G0vw4I8o @ 00:24:26].'},
                            {'name': 'election_ceiling_and_band',
                             'type': 'textarea',
                             'prompt': 'Record the premium ceiling you are planning against and the band '
                                       'your projected net written premium occupies. Name the figure you '
                                       'are using, the year it applies to, and the headroom left before '
                                       'the election stops being available.',
                             'example': 'We model premium with deliberate headroom under the ceiling '
                                        'rather than crowding it. Stuart Feldman caps net written premiums '
                                        'at $2.2 million with underwriting profit at a zero percent income '
                                        'tax rate [Capstone Associated — 0Bp-9H9dZs8 @ 00:01:23], while '
                                        'Sierk puts the inflation-adjusted limit at $2.4 million a year '
                                        '[Construction Genius Podcast, Eric Anderton — xa-G0vw4I8o @ '
                                        '00:20:02].'},
                            {'name': 'break_even_premium_proof',
                             'type': 'textarea',
                             'prompt': 'Prove the premium base clears break-even before you agree to any '
                                       'manager fee. Show the premium figure, the fixed service-provider '
                                       'load, and the profit you expect to distribute, naming the failure '
                                       'case that sits below your number.',
                             'example': 'Our premium clears the break-even Phil Haloka draws, so fixed '
                                        'costs do not eat the program. He warns a group captive collecting '
                                        "four hundred and fifty thousand dollars a premium is 'upside down "
                                        "24 Grand' [Complete Captive — _W9-tSu09Mc @ 00:05:23], while at a "
                                        'million dollars you should look forward to about 50 Grand of '
                                        'profit to distribute [Complete Captive — _W9-tSu09Mc @ '
                                        '00:08:02].'},
                            {'name': 'cell_versus_standalone_decision',
                             'type': 'textarea',
                             'prompt': 'Choose between a protected cell and a standalone captive and '
                                       'defend it on capital. State the premium level that triggers cell '
                                       'economics for you, the capital you avoid paying in, and the '
                                       'control you give up to the sponsoring core.',
                             'example': "We enter as a cell on the core's balance sheet and keep the exit "
                                        'open. Carter names the magic number at about a million dollars in '
                                        'premium with up to six hundred thousand dollars of recoverable '
                                        'underwriting profit [Vested Risk Strategies — HHYsuGlu5C8 @ '
                                        '00:00:49], and a cell can start with really none of your own '
                                        'capital rather than the 250 or more requirement [Carr, Riggs & '
                                        'Ingram — pMU0CEweQBo @ 00:04:13].'},
                            {'name': 'domicile_selection_rationale',
                             'type': 'textarea',
                             'prompt': 'Name your chosen domicile and the comparison that produced the '
                                       'choice. Cite the regulatory track record you weighed onshore '
                                       'against offshore, and state the election or filing obligation the '
                                       'choice creates for you.',
                             'example': 'We chose onshore for regulator depth after comparing the two '
                                        'tracks. Brittany Nevins cites Vermont at 1271 captives licensed '
                                        'over 40 years, number one in the US [Global Risk Community — '
                                        "swZbu1SP-cU @ 00:04:59], against Cayman's 683 captives writing 57 "
                                        'billion in annual premium [Risk Management Advisors — wYjFOEDxloM '
                                        '@ 00:00:50]. Offshore would have required the election filing we '
                                        'declined to carry.'},
                            {'name': 'policy_portfolio_shape',
                             'type': 'textarea',
                             'prompt': 'List the coverages your captive will write and describe the shape '
                                       'of the portfolio. Explain how the line-up reads as one '
                                       'conventional insurer rather than an assembly of niche wrappers, '
                                       'and name any coverage you deliberately excluded.',
                             'example': 'We write a small number of real, priced lines tied to our '
                                        "operations and excluded every novelty wrapper. Derek Kaczmarek's "
                                        'test is to build the captive to look like a mini State Farm or '
                                        'mini Allstate rather than 12 separate policies for esoteric risk '
                                        '[Derek Kaczmarek — z0N7M2G5IcE @ 00:05:46], and he expects '
                                        'depositions of the actuaries, the administrator and the owners '
                                        '[Derek Kaczmarek — z0N7M2G5IcE @ 00:06:44].'},
                            {'name': 'exit_path_documentation',
                             'type': 'textarea',
                             'prompt': 'Document every path money can take out of the captive and the '
                                       'control on each one. Name the actuary release step, the dividend '
                                       'mechanic, and the loan terms you will honor, then state the timing '
                                       'pattern you refuse to run.',
                             'example': "Distributions wait on the actuary: 'once the actuary says that "
                                        "you're good to go, you then just dividend out the money however "
                                        "you see fit' [Captive Insurance Partners — opEoYk6-yKI @ "
                                        '00:01:41]. Shareholder loans are policed as performing notes at '
                                        'AFR rates with principal and interest actually moving [Toby '
                                        'Mathis Esq | Tax Planning & Asset Protection — Javsvxu4-9Y @ '
                                        '00:09:04]. We refuse the year-end-out, January-loan pattern '
                                        '[Derek Kaczmarek — z0N7M2G5IcE @ 00:13:50].'},
                            {'name': 'listed_transaction_exposure_test',
                             'type': 'textarea',
                             'prompt': 'Run the long-horizon loss-ratio test against your projected book '
                                       'and state your exposure. Record the ratio threshold and '
                                       'measurement period that trips the listed-transaction prong, the '
                                       'financing factor, and the penalty you are pricing as downside.',
                             'example': 'We modeled claims high enough to stay clear of the prong rather '
                                        'than hoping. Rick Woods explains the second prong is a loss ratio '
                                        'less than 30% over a 10-year period combined with a financing '
                                        'factor [Cherry Bekaert — vz1thcFbUkU @ 00:14:53], and The Money '
                                        'Rules prices the downside at a 40% penalty [The Money Rules — '
                                        'ghWNFv2r1sk @ 00:02:33]. Life insurance stays out entirely '
                                        '[Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:31:44].'}],
                 'completion_gate': 'Gate passes only when all six hold. One: the deductible lever was '
                                    'tested first, with the $10,000 to $50,000 move and its 60% premium '
                                    'drop recorded as the baseline the captive must beat. Two: total '
                                    'insurance spend is totaled line by line against the $250,000 a year '
                                    'across all lines floor. Three: the loss-ratio gate is read against '
                                    'the 50% write-all-day band and the 60 to 75% band, with reinsurance '
                                    'attaching above the first 100 to 200 thousand dollars or a million '
                                    'dollars per claim. Four: the premium plan names its ceiling, whether '
                                    'the $2.2 million net written premium cap or the $2.4 million per year '
                                    'inflation-adjusted figure, and clears break-even rather than sitting '
                                    'upside down 24 Grand at four hundred and fifty thousand dollars of '
                                    'premium. Five: the cell-versus-standalone choice is defended on '
                                    'capital against the 250 or more requirement, the domicile is chosen '
                                    'on record, and the portfolio reads as one insurer rather than 12 '
                                    'separate policies for esoteric risk. Six: exit paths are documented '
                                    'with the actuary release and performing-note loan terms, the '
                                    'year-end-out pattern is refused in writing, and the loss ratio less '
                                    'than 30% over a 10-year period test is modeled with its 40% penalty '
                                    'priced.'}]}
