from __future__ import annotations

CHAPTER_4 = {'id': 'Q4',
 'chapter_id': 'Q4',
 'chapter_number': 4,
 'question_number': 4,
 'slug': 'building-the-loan-origination-and-loan-management-stack',
 'question_prompt': 'What does the origination and loan-management stack have to do, module by module, if '
                    'I am building or buying one?',
 'kicker': 'Q4 / THE BIG MONEY PLAYBOOKS',
 'title': 'Building the Loan Origination and Loan Management Stack',
 'subtitle': 'What an LOS is and how it differs from an LMS, end-to-end flow from lead and application to '
             'KYC, data assessment, bureau result, eligibility, approval and sanction, disbursement, loan '
             'booking, payment advice and release, NBFC loan management architecture and compliance, '
             'hard-coded versus configurable workflows, vendor platforms and build-it-yourself origination '
             'modules, automated underwriting architecture, and AI risk scoring in a small business '
             'lending platform',
 'layout_template': 'comparison_matrix',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one split: the origination system owns everything before '
                      'the money moves, and the management system owns everything after it. Sukhjinder '
                      'Singh walks six steps from intake to disbursement and clocks a mobile personal loan '
                      'at 60 to 120 seconds with a bureau score of 720. THE FINTECH BA insists an '
                      'origination platform is not one system but eight to 12 modules, then shows the '
                      'build live in Claude AI across lead, bureau, eligibility, approval, sanction, '
                      'booking, payment advice, release, EMI, penalty, part payment and foreclosure. Rajat '
                      'Kalra decomposes the same flow into application, credit, workflow, integration and '
                      'core banking layers. Intellivon prices a custom management system at $120,000 to '
                      '$250,000 foundational. Disagreement runs hard on custom versus off-the-shelf, and '
                      'on how much human review survives automation [Sukhjinder Singh | Fintech — '
                      'KYcpACxbJ9I @ 00:04:31] [THE FINTECH BA — uQApvydfLfA @ 00:01:19] [Intellivon — '
                      'JUI8qfkJUS4 @ 00:06:14].',
 'key_metrics': [{'label': 'End-to-end instant loan cycle time',
                  'metric': 'End-to-end instant loan cycle time',
                  'value': '60 to 120 seconds total time',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Sukhjinder Singh's worked example: a 50,000 rupee personal loan on a mobile "
                             'app, Aadhaar OTP KYC, bureau score 720, steady salary on bank statement, '
                             'instant decision-engine approval, e-sign, disbursed.',
                  'source': '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:04:31]'},
                 {'label': 'Decision engine response time',
                  'metric': 'Decision engine response time',
                  'value': 'Under two seconds',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Sukhjinder Singh states the decision engine checks eligibility rules, '
                             'income, credit score, fraud signals and risk model and returns approved, '
                             'rejected, more information, or human underwriter referral in under two '
                             'seconds.',
                  'source': '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:03:16]'},
                 {'label': 'Foundational custom loan management system build cost',
                  'metric': 'Foundational custom loan management system build cost',
                  'value': '$120,000 to $250,000',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Intellivon's quoted investment ballpark for a solid foundational custom LMS "
                             'carrying all the core modules plus pretty standard integrations.',
                  'source': '[Intellivon — JUI8qfkJUS4 @ 00:06:14]'},
                 {'label': 'Module count inside a real origination platform',
                  'metric': 'Module count inside a real origination platform',
                  'value': 'Eight to 12 modules',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'THE FINTECH BA warns the origination system is not one system but a platform '
                             'typically made of eight to 12 modules, each with its own data requirements, '
                             'integration points and business rules.',
                  'source': '[THE FINTECH BA — uQApvydfLfA @ 00:01:19]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The single hardest line every speaker draws is the money line. Sukhjinder '
                              'Singh puts it bluntly: the origination system manages the loan journey '
                              'before the money is given out to the customer, and once the loan is '
                              'approved and disbursed another system takes over called the loan management '
                              'system, which handles repayments and EMIs — origination is everything '
                              'before the money, management is everything after [Sukhjinder Singh | '
                              'Fintech — KYcpACxbJ9I @ 00:00:47]. His airport analogy makes the handoff '
                              'concrete: origination is check-in, security and boarding, while management '
                              'is the actual flight [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:01:02]. '
                              'Industry360 draws the same boundary from the operations side, noting that '
                              'once a lead is originated, everything until he gets sanctioned, until he '
                              'receives the amount, is origination, and then the customer lands in the '
                              'loan management system, which is altogether a different team — collections, '
                              'operations, customer service [Industry360 — U6qmaiVtvNw @ 00:08:08]. '
                              'Industry360 also insists the entity arriving at your website is not yet a '
                              'customer at all but a lead, which reframes the entire top of the stack as '
                              'lead management rather than account management [Industry360 — U6qmaiVtvNw @ '
                              '00:02:09].',
                              'Second point of agreement: the origination system is not one application, '
                              'it is a bundle of modules bolted onto external data pipes. THE FINTECH BA '
                              'is emphatic that the origination platform is not one system, it is a '
                              'platform typically made of eight to 12 modules, each with its own data '
                              'requirements, integration points and business rules, and that a business '
                              'analyst who treats it as a single system will produce requirements that '
                              'cannot be implemented [THE FINTECH BA — uQApvydfLfA @ 00:01:19]. Rajat '
                              'Kalra decomposes the same thing into named layers — application layer for '
                              'documents and income proof, credit engine that interacts with the credit '
                              'bureau, workflow engine that decides the approval flow for that particular '
                              'loan amount, integration layer, and core banking integration that creates '
                              'the account and manages the EMI [Rajat Kalra - Product Manager at JP Morgan '
                              '— SM7pHFQ31jE @ 00:00:41]. Intellivon pushes the same architecture as '
                              'deliberate design choice, describing modular design as a set of high-tech '
                              'Legos with a block for origination, another for underwriting, one for '
                              'collections, snapping together but independent so you can upgrade one piece '
                              'without tearing down the entire castle [Intellivon — JUI8qfkJUS4 @ '
                              '00:02:32].',
                              'Third consensus item: the audit trail is the product, not a compliance '
                              'garnish. CandiMentor returns to it repeatedly, describing the final '
                              'decision record as storing the loan amount, interest rate, conditions and '
                              'an audit trail showing what happened and when, and framing explainability '
                              'as being able to point to the checks that passed and the specific document '
                              'that caused a referral [CandiMentor — IyBqvVGCgFs @ 00:09:10]. In the '
                              'origination walkthrough the same channel treats the audit trail as the '
                              "system's timestamped history of actions and decisions, used to diagnose a "
                              'stalled file by showing identity verification complete while income '
                              'evidence still needs review [CandiMentor — 0KlUiQug0g0 @ 00:10:56]. MBB '
                              'Finance makes the same claim at architecture level: every step logs '
                              'transparent credit reasoning, establishing an immutable audit trail '
                              '[mbbfinance-com — Wk5bPOTMbVU @ 00:00:53]. Intellivon ties it to build '
                              'sequencing, insisting compliance has to be baked in from day one, not '
                              'bolted on as an afterthought, meaning complete audit trails, data '
                              'encryption and strict controls over who can see what [Intellivon — '
                              'JUI8qfkJUS4 @ 00:03:39].'],
               'table': {'caption': 'Where speakers agree the origination/management boundary sits and '
                                    'what each side owns [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ '
                                    '00:00:47] [Industry360 — U6qmaiVtvNw @ 00:08:08]',
                         'headers': ['Stack Layer', 'What It Owns', 'Named Mechanic', 'Expert Source'],
                         'rows': [['Origination (pre-money)',
                                   'Entire journey from apply tap through approval and ready-to-disburse',
                                   'Six steps: intake, identity, credit data, decision engine, documents '
                                   'and signing, disbursement',
                                   '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:01:19]'],
                                  ['Management (post-money)',
                                   'Repayments, EMIs, collections, customer service after funds land',
                                   'Welcome call first, then collections team explains payment channels, '
                                   'then service desk owns friction',
                                   '[Industry360 — U6qmaiVtvNw @ 00:08:37]'],
                                  ['Module architecture',
                                   'Application capture, document management, KYC, bureau, policy rules, '
                                   'offer, communication, disbursement trigger',
                                   'Platform of eight to 12 modules each with own data, integrations and '
                                   'business rules',
                                   '[THE FINTECH BA — uQApvydfLfA @ 00:01:19]'],
                                  ['Layered technical design',
                                   'Application, credit engine, workflow engine, integration, core banking',
                                   'Workflow engine decides who approves based on credit risk and approval '
                                   'amount',
                                   '[Rajat Kalra - Product Manager at JP Morgan — SM7pHFQ31jE @ 00:00:41]'],
                                  ['Control and evidence layer',
                                   'Permissions, fraud checks, audit trail, data protection around the '
                                   'loan record',
                                   'Audit trail records important actions and times so a file can be '
                                   'reviewed without exposing it unnecessarily',
                                   '[CandiMentor — 0KlUiQug0g0 @ 00:08:38]'],
                                  ['Underwriting automation tier',
                                   'Intake OCR, banking API pulls, model scoring, configurable rules, '
                                   'anomaly flags',
                                   'Machine learning evaluates debt service coverage and income '
                                   'consistency in milliseconds',
                                   '[mbbfinance-com — Wk5bPOTMbVU @ 00:00:36]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["Sukhjinder Singh's six-step sequence is the cleanest street map in the set. "
                              'Step one is application intake on a mobile app, website, a marketplace like '
                              'BankBazaar, through a DSA agent or a bank branch, collecting only name, '
                              'phone number, PAN, loan amount and loan reason, because most people drop '
                              'off if the form looks long or confusing [Sukhjinder Singh | Fintech — '
                              'KYcpACxbJ9I @ 00:01:19]. Step two is identity via Aadhaar OTP, PAN '
                              'validation, CKYC lookup, DigiLocker fetch or video KYC with face match. '
                              'Step three splits repayment signal into ability to pay versus willingness '
                              'to pay, and he rules that for small personal loans willingness is very '
                              'important while for big loans like home loans ability matters more '
                              '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:02:43]. Step four is the '
                              'decision engine returning approved, rejected, ask for more information, or '
                              'send to human underwriter, under two seconds [Sukhjinder Singh | Fintech — '
                              'KYcpACxbJ9I @ 00:03:16]. His worked file: 50,000 rupee personal loan, '
                              'bureau score 720, steady salary, e-signed, disbursed, total 60 to 120 '
                              'seconds [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:04:31].',
                              'Rajat Kalra runs the same pipeline on a real deal sheet. The requested '
                              'amount is $500,000 on a home loan, annual salary $180,000, existing car '
                              'loan EMI $700 per month, credit card debt $8,000, credit score 790 [Rajat '
                              'Kalra - Product Manager at JP Morgan — SM7pHFQ31jE @ 00:01:42]. The credit '
                              'evaluation engine then recomputes affordability: monthly salary $15,000, '
                              'existing EMIs $2,000, proposed home loan EMI $4,500, which is like 43% of '
                              'income, alongside a debt-to-income check and fraud screen [Rajat Kalra - '
                              'Product Manager at JP Morgan — SM7pHFQ31jE @ 00:02:23]. Bureau integration '
                              'returns credit score 790, existing loans $60,000, missed payments zero, and '
                              'the underwriter decides approve, reject, or pending, where pending means '
                              'additional documents required before a final decision [Rajat Kalra - '
                              'Product Manager at JP Morgan — SM7pHFQ31jE @ 00:03:25]. On the funded side, '
                              '250,000 euros are approved and core banking creates the dedicated mortgage '
                              'account with a 25-year repayment schedule and monthly EMI calendar [Rajat '
                              'Kalra - Product Manager at JP Morgan — SM7pHFQ31jE @ 00:04:07]. CandiMentor '
                              'runs the retail version: a $20,000 used car, $4,000 deposit, $16,000 '
                              'request, 16,000 divided by 20,000 giving loan to value of 80% [CandiMentor '
                              '— IyBqvVGCgFs @ 00:06:16].',
                              'THE FINTECH BA actually builds the thing on camera with Claude AI and shows '
                              'exactly which objects you need. Origination carries lead, loan '
                              'applications, KYC data assessment, bureau result, eligibility, approval and '
                              'sanction, with the bureau screen hard-validated to reject anything outside '
                              '300 to 900 — entering 200 triggers invalid bureau score, so 350 is saved '
                              'with a medium indicator [THE FINTECH BA — ZBrzcR_EFcw @ 00:04:41]. '
                              'Conversion sets tenure 24 and 11.15 for the home loan against property, and '
                              'approval records approved amount 5 lakhs rupees, approved ROI 11%, approved '
                              'tenure 20 [THE FINTECH BA — ZBrzcR_EFcw @ 00:06:24]. The management build '
                              'then threads booking, payment advice via NEFT, payment release with UTR, '
                              'and the repayment schedule showing EMI amount 27,500 against a 1 lakh rupee '
                              'receipt that marks earlier EMIs paid and one partially paid [THE FINTECH BA '
                              '— 4F-AFDWIBKM @ 00:08:06]. Penalty, waiver of 12 rupees, charges, ROI '
                              'change to new tenure 18 and new ROI 10, a 3 lakh part payment, then '
                              'foreclosure leaving 1 lakh 30,690 rupees due before status flips to '
                              'foreclosed [THE FINTECH BA — 4F-AFDWIBKM @ 00:09:44].'],
               'table': {'caption': 'Live build parameters, pricing and integration counts as the '
                                    'operators stated them [THE FINTECH BA — 4F-AFDWIBKM @ 00:07:12] '
                                    '[Intellivon — JUI8qfkJUS4 @ 00:06:29]',
                         'headers': ['Mechanic',
                                     'Exact Setting or Figure',
                                     'Operational Effect',
                                     'Expert Source'],
                         'rows': [['Bureau score validation band on the eligibility screen',
                                   'Hard range 300 to 900; 350 saved as medium indicator',
                                   'Entering 200 throws invalid bureau score and blocks the save outright',
                                   '[THE FINTECH BA — ZBrzcR_EFcw @ 00:04:41]'],
                                  ['Sanction terms written at approval',
                                   'Approved amount 5 lakhs rupees, approved ROI 11%, approved tenure 20',
                                   'These fields become the booking record that feeds payment advice '
                                   'downstream',
                                   '[THE FINTECH BA — ZBrzcR_EFcw @ 00:06:24]'],
                                  ['Repayment schedule generated post-booking',
                                   'Tenure was 20 months, EMI amount 27,500 against 5 lakhs rupees '
                                   'principal',
                                   'Rows sit unpaid until a receipt is posted, then allocate paid and '
                                   'partially paid',
                                   '[THE FINTECH BA — 4F-AFDWIBKM @ 00:07:12]'],
                                  ['Affordability recompute inside the credit engine',
                                   'Monthly salary $15,000, existing EMIs $2,000, proposed EMI $4,500 at '
                                   '43% of income',
                                   'Drives routing to the appropriate approver by risk parameters',
                                   '[Rajat Kalra - Product Manager at JP Morgan — SM7pHFQ31jE @ 00:02:23]'],
                                  ['Loan to value test on secured retail paper',
                                   'Car valued $20,000, borrowing $16,000, 16,000 divided by 20,000 equals '
                                   '80%',
                                   'The $4,000 deposit funds the remaining 20% and lowers lender exposure',
                                   '[CandiMentor — IyBqvVGCgFs @ 00:06:16]'],
                                  ['Third-party data breadth on a SaaS origination platform',
                                   '80 plus API integrations across leading third-party data providers',
                                   'Enriches application data so the decision engine can auto-approve, '
                                   'reject or push to manual review',
                                   '[LendFoundry — 2O5fqBWrbpg @ 00:01:06]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the builders actually do differently',
                           'body': 'These are the execution details the speakers flagged while building or '
                                   'operating the stack, not theory — minimum-field intake, hard '
                                   'validation bands, modular upgrade paths, and tracking rejects back '
                                   'through the bureau [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ '
                                   '00:01:36] [Industry360 — U6qmaiVtvNw @ 00:07:38].',
                           'items': ['Ask only the minimum required information first, build trust, then '
                                     'go deeper — most people drop off if the form looks long or confusing '
                                     '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:01:36].',
                                     'Trace, track and monitor both cohorts with the bureaus at regular '
                                     'intervals, including the once-rejected, then tweak the rule engine '
                                     'logic because some were good customers who got rejected [Industry360 '
                                     '— U6qmaiVtvNw @ 00:07:38].',
                                     'Before creating new tables, inspect the existing database and code, '
                                     'and instruct the model not to rebuild the application or create a '
                                     'new project — otherwise the patch will not stay in sync [THE FINTECH '
                                     'BA — 4F-AFDWIBKM @ 00:00:27].',
                                     'Let clients and brokers do some of the work through the portal; it '
                                     'improves turn time on closing these loans and makes for a better '
                                     'client experience [BLN Software — LL2PU6YktkE @ 00:01:20].']},
               'sop_steps': [{'step': 1,
                              'title': 'Lock the lending model before any architecture',
                              'action': 'Define loan types, regions, and secured versus unsecured product '
                                        'mix first, then plan the technical architecture.',
                              'detail': 'Intellivon insists you get crystal clear on your specific lending '
                                        'model — personal, vehicle financing, one region or many, secured, '
                                        'unsecured or hybrid — because those answers literally become the '
                                        'DNA of the entire system, and only then do you plan a modular '
                                        'architecture [Intellivon — JUI8qfkJUS4 @ 00:02:02].'},
                             {'step': 2,
                              'title': 'Wire the integration spine before the UI',
                              'action': 'Stand up regulatory KYC, bureau, account aggregator, and payment '
                                        'rails as named integrations, not as later add-ons.',
                              'detail': 'THE FINTECH BA maps the consumption list: KYC PAN and search ID '
                                        'surfaces, Experian for the score, account aggregator APIs, NPCI '
                                        'IMPS for instant disbursement, NPCI NACH, NEFT, RTGS and gateway '
                                        'orchestrator, plus internal loan management, CRM and core banking '
                                        'ledgers — without them the system is not ready to capture '
                                        'applications or release payment [THE FINTECH BA — uQApvydfLfA @ '
                                        '00:05:59].'},
                             {'step': 3,
                              'title': 'Build origination screens against real data, module by module',
                              'action': 'Strip mock data out of lead, application, credit assessment, '
                                        'bureau, eligibility, approval and sanction, then walk one file '
                                        'end to end.',
                              'detail': 'THE FINTECH BA captures a lead, auto-fetches full name, mobile '
                                        'and email from existing KYC, selects loan against property, '
                                        'converts to application with tenure 24 and 11.15, clears credit '
                                        'assessment, records the bureau result, assesses eligibility at '
                                        '11% ROI, approves and issues sanction with PDF and Excel export '
                                        'on every screen [THE FINTECH BA — ZBrzcR_EFcw @ 00:03:11].'},
                             {'step': 4,
                              'title': 'Prove the post-money path before you process a live dollar',
                              'action': 'Book the sanctioned loan, raise payment advice, release with a '
                                        'reference, then exercise receipts, penalty, waiver, part payment '
                                        'and foreclosure.',
                              'detail': "THE FINTECH BA books Rakesh Kumar's sanction to active, creates "
                                        'NEFT payment advice, releases payment with a UTR so status flips '
                                        'to released and then credited to the customer account, confirming '
                                        'the disbursement chain works before servicing events are tested '
                                        "[THE FINTECH BA — 4F-AFDWIBKM @ 00:06:25]. Intellivon's rule for "
                                        'this phase: validate every workflow, check every calculation and '
                                        'stress test every integration before a single dollar gets '
                                        'processed, because any mistake directly hits the bottom line '
                                        '[Intellivon — JUI8qfkJUS4 @ 00:05:26]. [THE FINTECH BA — '
                                        'ZBrzcR_EFcw @ 00:04:41]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is build-versus-buy. Intellivon argues generic '
                              'off-the-shelf software "just doesn\'t cut it" for an NBFC juggling massive '
                              'loan volumes and regulations that "seem to change every other week," and '
                              'that it "often becomes your biggest bottleneck," so a custom loan '
                              'management system is "the operational heart of your business" [Intellivon — '
                              'JUI8qfkJUS4 @ 00:00:00]. Intellivon prices that conviction openly: a '
                              'foundational custom LMS with core modules and standard integrations runs '
                              '"in the ballpark of $120,000 to $250,000," while an enterprise-grade build '
                              'with deep automation, predictive analytics and AI-driven risk scoring lands '
                              'in the "range of $250,000 to $600,000 and sometimes even more" [Intellivon '
                              '— JUI8qfkJUS4 @ 00:06:14]. HES FinTech stages the opposite argument as a '
                              'live customer objection — custom "takes a while," out-of-the-box "can\'t be '
                              'customized" — and sells a third path: "a personalized lending platform '
                              'built from off-the-shelf modules," delivered so that "three months later, '
                              'you get an easy-to-use, versatile solution created by industry experts" '
                              '[HES FinTech — F5WCAEcD6J4 @ 00:00:20]. LendFoundry pushes hardest against '
                              'capital outlay, claiming lenders "save significant effort and upfront '
                              'costs" with a SaaS solution and "quickly hit the market" [LendFoundry — '
                              '2O5fqBWrbpg @ 00:00:22].',
                              'The second disagreement is where the decision authority actually sits. '
                              'Sukhjinder Singh treats the decision engine as "the brain of LOS," checking '
                              'eligibility rules, income, credit score, fraud signals and risk model, with '
                              'the output being approved, rejected, ask for more information, or send to a '
                              'human underwriter — and insists "this decision often happens under two '
                              'seconds" [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:03:16]. LendFoundry '
                              'agrees machine-first, saying its decision engine "can automatically approve '
                              'or reject applications based on your rules" or "automatically provide one '
                              'or more offers or move an application for manual review" [LendFoundry — '
                              '2O5fqBWrbpg @ 00:01:06]. CandiMentor pushes back on full automation as a '
                              'design goal, warning that in a traditional process an assessor reviewing '
                              'every document "can take longer and produce inconsistent results," but that '
                              'technology "does not remove judgment" — it "helps people focus on '
                              'exceptions and records the reasons behind the decision" [CandiMentor — '
                              'IyBqvVGCgFs @ 00:08:20]. Intellivon frames the same tension as a staffing '
                              'economics argument instead, noting underwriting teams spend "up to 40% of '
                              'their day" on administrative tasks and that automation delivers "60 to 70% '
                              'faster approvals" while "slashing their operational costs by 30 to 40%" '
                              '[Intellivon — MIBHgb1xf98 @ 00:01:30].',
                              'Third, practitioners diverge on which data wins. Rajat Kalra runs a classic '
                              'bureau-and-ratio playbook: on a $500,000 home loan request against a '
                              '$180,000 annual salary, he reads monthly salary of $15,000, existing EMIs '
                              'of $2,000 and a proposed home loan EMI of $4,500 "which is like 43% of the '
                              'income," with a fetched credit score of 790 [Rajat Kalra - Product Manager '
                              'at JP Morgan — SM7pHFQ31jE @ 00:02:23]. Industry360 says bureau data alone '
                              'strands whole cohorts, arguing alternate data — "the phone that he is '
                              'using, the bills that he is paying" — is "mainly useful for people who are '
                              'first-time credit borrowers who do not have bureau information" '
                              '[Industry360 — U6qmaiVtvNw @ 00:04:55]. Intellivon escalates that to a '
                              'market thesis, citing a "$5.7 trillion" global financing gap for micro, '
                              'small and medium enterprises that is "actually widening, particularly for '
                              'women-led businesses," because traditional scoring models lock out '
                              'borrowers lacking formal credit histories [Intellivon — MIBHgb1xf98 @ '
                              '00:00:46]. mbbfinance-com splits the difference architecturally, having '
                              'machine learning models evaluate "debt service coverage, income '
                              'consistency, and alternative financial metrics alongside standard bureau '
                              'scores in milliseconds" [mbbfinance-com — Wk5bPOTMbVU @ 00:00:36].'],
               'table': {'caption': 'Competing origination stack playbooks as priced and staged by the '
                                    'speakers [Intellivon — JUI8qfkJUS4 @ 00:06:14]',
                         'headers': ['Playbook',
                                     'Stated Cost or Timeline',
                                     'Decision Authority',
                                     'Core Trade-off Named',
                                     'Expert Source'],
                         'rows': [['Fully custom modular LMS built for one NBFC lending model',
                                   'Foundational build quoted at $120,000 to $250,000 for core modules',
                                   'Custom risk scoring engines plus portfolio dashboards owned in-house',
                                   'Workflows are yours and designed from day one to grow with you',
                                   '[Intellivon — JUI8qfkJUS4 @ 00:06:14]'],
                                  ['Enterprise custom build with predictive analytics and AI risk scoring',
                                   'Investment climbs to $250,000 to $600,000 and sometimes even more',
                                   'Automated credit scoring and approval workflows with human escalation',
                                   'Final price comes down to integration depth and compliance intensity',
                                   '[Intellivon — JUI8qfkJUS4 @ 00:06:46]'],
                                  ['Hybrid personalized platform assembled from off-the-shelf modules',
                                   'Three months later you get an easy-to-use versatile solution',
                                   "Scoring module assesses the recipient's ability to pay accurately",
                                   'Out with the hassle, in with the perks versus long custom waits',
                                   '[HES FinTech — F5WCAEcD6J4 @ 00:01:01]'],
                                  ['SaaS AI-powered origination platform on microservices architecture',
                                   'Save significant effort and upfront costs and quickly hit the market',
                                   'Decision engine auto-approves, rejects, or routes to manual review',
                                   '80 plus API integrations enrich data but rules live in the vendor '
                                   'space',
                                   '[LendFoundry — 2O5fqBWrbpg @ 00:01:06]'],
                                  ['AI-assisted self-build using Claude to generate module code',
                                   'Prompt returns all files in zip format, patched into the project '
                                   'folder',
                                   'Operator marks credit assessment clear or records a rejection reason',
                                   'Mock data must be stripped before the module writes to the database',
                                   '[THE FINTECH BA — ZBrzcR_EFcw @ 00:00:44]'],
                                  ['MVP-first narrow platform scoped to a payment facilitator use case',
                                   'Starting somewhere around $400,000, past $2 million for multi-country',
                                   'Glass-box explainable AI with SHAP and LIME feature attribution',
                                   'Budget splits across build, run, and comply pillars before launch',
                                   '[Intellivon — MIBHgb1xf98 @ 00:07:33]']]},
               'key_metrics': [{'label': 'Foundational custom LMS investment band',
                                'metric': 'Foundational custom LMS investment band',
                                'value': '$120,000 to $250,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Intellivon's quote for a solid foundational custom LMS with "
                                           'core modules and pretty standard integrations.',
                                'source': '[Intellivon — JUI8qfkJUS4 @ 00:06:14]'},
                               {'label': 'Decision engine latency for instant approval',
                                'metric': 'Decision engine latency for instant approval',
                                'value': 'under two seconds',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Sukhjinder Singh on how the LOS decision engine produces '
                                           'approved, rejected, more information, or human underwriter '
                                           'outcomes.',
                                'source': '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:03:16]'},
                               {'label': 'Automation gain reported for AI underwriting',
                                'metric': 'Automation gain reported for AI underwriting',
                                'value': '60 to 70% faster approvals',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Intellivon pairs this with operational costs slashed by 30 to '
                                           '40% and teams losing up to 40% of the day to admin.',
                                'source': '[Intellivon — MIBHgb1xf98 @ 00:01:30]'},
                               {'label': 'End-to-end straight-through origination time',
                                'metric': 'End-to-end straight-through origination time',
                                'value': '60 to 120 seconds',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Sukhjinder Singh's worked example of a 50,000 rupee personal "
                                           'loan with a bureau score of 720 and an e-signed agreement.',
                                'source': '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:04:31]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most commonly reported failure is upstream, at intake. Sukhjinder Singh '
                              'says the LOS collects only name, phone number, PAN, loan amount and loan '
                              'reason because "most people drop off if the form looks long or confusing," '
                              'so "the smart way is to ask the only minimum required information first, '
                              'build trust, and then go deeper" [Sukhjinder Singh | Fintech — KYcpACxbJ9I '
                              '@ 00:01:36]. Industry360 reports the adjacent leak further down the funnel: '
                              'approved files that never fund, which the industry tags "ABND: Approved But '
                              'Not Disbursed," because "by the time the customer may have changed his '
                              'mind, or by the time the customer would have received the loan that he was '
                              'looking for from some other competitor," so "all the approved leads do not '
                              'end up being a customer" [Industry360 — U6qmaiVtvNw @ 00:06:17]. '
                              'Industry360\'s fix is to "trace, track, monitor the two cohorts with the '
                              'bureaus at regular intervals" and "continuously try to tweak the logic" '
                              'because some rejects were actually good customers [Industry360 — '
                              'U6qmaiVtvNw @ 00:07:38]. BLN Software names the operational version of the '
                              'same problem — teams still running origination out of "Outlook folders or '
                              'Excel spreadsheets" instead of one cloud record [BLN Software — LL2PU6YktkE '
                              '@ 00:02:39].',
                              'The second trap is data and rule quality masquerading as automation. '
                              'CandiMentor is blunt that "inaccurate income data can produce inaccurate '
                              'affordability results and biased historical data can create unfair '
                              'recommendations," and that "banks also make mistakes when they remove human '
                              'review instead of handling exceptions carefully" [CandiMentor — IyBqvVGCgFs '
                              '@ 00:11:11]. The same channel lists the full failure surface for an '
                              'origination platform: a bad outcome still happens "if the source data is '
                              'wrong, the rules are biased, the system is unavailable, or permissions are '
                              'poorly designed" [CandiMentor — 0KlUiQug0g0 @ 00:09:13]. Intellivon turns '
                              'that into a launch gate, insisting you run the model against historical '
                              'loan files to see whether its decisions align with known outcomes and '
                              '"absolutely must audit the system for algorithmic bias," because approval '
                              'rates differing unfairly across protected classes is "a massive '
                              'reputational and compliance risk" [Intellivon — MIBHgb1xf98 @ 00:08:04]. '
                              'mbbfinance-com\'s counterweight is logging: "every step logs transparent '
                              'credit reasoning, establishing an immutable audit trail" [mbbfinance-com — '
                              'Wk5bPOTMbVU @ 00:00:53].',
                              'Third, the economics only hold if the post-money module actually computes. '
                              'THE FINTECH BA ran a real booking through his own stack and surfaced the '
                              'arithmetic traps live: against a 20-month tenure and a 5 lakh rupee loan '
                              'the schedule showed an EMI amount of 27,500, and when he posted a receipt '
                              'of around 1 lakh rupees the allocator marked earlier EMIs paid and left one '
                              '"partially paid" [THE FINTECH BA — 4F-AFDWIBKM @ 00:08:06]. He then tested '
                              'the hostile paths — bounce reasons, penalty, waiver, and charges such as '
                              'foreclosure or processing fees — noting "penalty will not be applied '
                              'because EMI due is not over" and waiving 12 rupees to prove the reversal '
                              'worked [THE FINTECH BA — 4F-AFDWIBKM @ 00:08:38]. Validation gates matter '
                              'at origination too: his bureau screen refused a score of 200 with "invalid '
                              'bureau score, we have to put in between 300 to 900" [THE FINTECH BA — '
                              'ZBrzcR_EFcw @ 00:04:41]. Intellivon warns the remaining killer is '
                              'integration drag, since "connecting a cutting-edge AI brain to a '
                              '30-year-old legacy banking system is rarely a walk in the park" [Intellivon '
                              '— MIBHgb1xf98 @ 00:07:03].'],
               'table': {'caption': 'Failure modes the speakers hit firsthand and the control each one '
                                    'prescribed [THE FINTECH BA — 4F-AFDWIBKM @ 00:08:06]',
                         'headers': ['Failure Mode',
                                     'How It Showed Up',
                                     'Practitioner Control',
                                     'Economics Check',
                                     'Expert Source'],
                         'rows': [['Approved files that never convert into funded loans',
                                   "Customer changed mind or took a competitor's loan first",
                                   'Track ABND and reject cohorts with bureaus at regular intervals',
                                   'A very small portion of approvals become paying customers',
                                   '[Industry360 — U6qmaiVtvNw @ 00:06:42]'],
                                  ['Long intake forms killing the top of the funnel',
                                   'Most people drop off if the form looks long or confusing',
                                   'Ask only minimum required information first, then go deeper',
                                   'Name, phone, PAN, loan amount and loan reason captured at step one',
                                   '[Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:01:36]'],
                                  ['Garbage income evidence producing wrong affordability',
                                   'Inaccurate income data yields inaccurate affordability results',
                                   'Keep exception queues and human assessors on unusual documents',
                                   'One unconfirmed income document referred the whole file',
                                   '[CandiMentor — IyBqvVGCgFs @ 00:11:11]'],
                                  ['Bureau score entered outside the acceptable band',
                                   'Entering 200 triggered an invalid bureau score validation',
                                   'Hard-code the 300 to 900 range before the record can save',
                                   'Bad scores never reach eligibility or approval screens',
                                   '[THE FINTECH BA — ZBrzcR_EFcw @ 00:04:41]'],
                                  ['Repayment allocation breaking on partial receipts',
                                   'A 1 lakh rupee receipt against a 27,500 EMI split across rows',
                                   'Verify paid, partially paid and unpaid states before go-live',
                                   'Allocation errors directly misstate outstanding principal',
                                   '[THE FINTECH BA — 4F-AFDWIBKM @ 00:08:06]'],
                                  ['Legacy core integration stretching the whole timeline',
                                   'Connecting an AI brain to a 30-year-old banking system',
                                   'Plan extensive time for API orchestration across the ecosystem',
                                   'Budget spans build, run and comply pillars before launch',
                                   '[Intellivon — MIBHgb1xf98 @ 00:07:03]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Do Not Flip The Switch Until These Clear',
                           'body': 'Intellivon is explicit that launching is not the finish line and that '
                                   'before a single dollar gets processed through the system you have to '
                                   'validate every workflow, check every calculation, and stress test '
                                   'every integration, with absolutely no shortcuts in this phase '
                                   '[Intellivon — JUI8qfkJUS4 @ 00:05:26].',
                           'items': ['Run the new model against historical loan files to see whether its '
                                     'decisions align with known outcomes, and audit for algorithmic bias '
                                     'across protected classes before live traffic [Intellivon — '
                                     'MIBHgb1xf98 @ 00:08:04].',
                                     'Strip every mock record out of origination, disbursement and loan '
                                     'management menus and confirm the SQL server connection pool is '
                                     'established so saved data actually lands in the database [THE '
                                     'FINTECH BA — ZBrzcR_EFcw @ 00:01:50].',
                                     'Prove the exception path, not just the happy path: identity '
                                     'verification complete while income evidence still needs review must '
                                     'be visible in the timestamped audit trail [CandiMentor — 0KlUiQug0g0 '
                                     '@ 00:10:56].',
                                     'Confirm the core banking handoff creates the loan account, disburses '
                                     'funds, generates the EMI schedule and updates liabilities as one '
                                     'structured request [Rajat Kalra - Product Manager at JP Morgan — '
                                     'SM7pHFQ31jE @ 00:04:07].']},
               'sop_steps': [{'step': 1,
                              'detail': 'Lock the lending model first — loan types, regions with different '
                                        'compliance roles, and secured, unsecured or hybrid products — '
                                        'because those answers become the DNA of the entire system '
                                        '[Intellivon — JUI8qfkJUS4 @ 00:02:02].'},
                             {'step': 2,
                              'detail': 'Architect in modules like high-tech Legos, one block for '
                                        'origination, another for underwriting, one for collections, so '
                                        'you can upgrade one piece without tearing down the entire castle '
                                        '[Intellivon — JUI8qfkJUS4 @ 00:02:32].'},
                             {'step': 3,
                              'detail': 'Wire the integration layer out to credit bureau for score '
                                        'retrieval, core banking for loan account creation, CRM for '
                                        'customer profile, fraud system for real-time risk monitoring and '
                                        'a document system for secure storage [Rajat Kalra - Product '
                                        'Manager at JP Morgan — SM7pHFQ31jE @ 00:03:10].'},
                             {'step': 4,
                              'detail': 'Close the loop post-funding with monitoring pipelines that '
                                        'continuously analyze credit portfolio health and instantly alert '
                                        'risk officers to shifts in borrower liquidity or market risk '
                                        '[mbbfinance-com — Wk5bPOTMbVU @ 00:01:28].'}]}],
 'pull_quote': "These are the people who are highlighted as approved, but they haven't taken the loan, or "
               'you were not able to convert them into a customer. This is known as ABND: Approved But Not '
               'Disbursed. [Industry360 — U6qmaiVtvNw @ 00:06:42]',
 'diagram_id': 'diag-07',
 'action_checklist': ['Split the stack cleanly: everything before the money runs in the LOS, everything '
                      'after the money runs in the LMS which handles repayments and EMIs [Sukhjinder Singh '
                      '| Fintech — KYcpACxbJ9I @ 00:00:47].',
                      'Stand up the ten origination modules — application capture, document management, '
                      'KYC integrations, bureau, policy rules, offer and pricing, communication, cooling '
                      'off and disbursement trigger — rather than specifying one monolithic system [THE '
                      'FINTECH BA — uQApvydfLfA @ 00:01:51].',
                      'Build the affordability test explicitly: take monthly income, subtract housing, '
                      'living costs and existing debt, then test whether the new repayment fits inside the '
                      'remaining cash [CandiMentor — IyBqvVGCgFs @ 00:05:20].',
                      'Compute loan to value on every secured file the way a $16,000 request against a '
                      '$20,000 car gives an 80% ratio with a $4,000 deposit funding the remaining 20% '
                      '[CandiMentor — IyBqvVGCgFs @ 00:06:16].',
                      'Give each role its own dashboard — credit officers get underwriting views, ops gets '
                      'disbursements, collections sees who is behind, management gets the portfolio view '
                      '[Intellivon — JUI8qfkJUS4 @ 00:04:43].',
                      'Encrypt borrower data at rest with AES 256 and data in transit with TLS 1.3, and '
                      'enforce identity and access management using zero trust architecture and single '
                      'sign-on [Intellivon — MIBHgb1xf98 @ 00:06:17].'],
 'statutory_citations': [{'title': 'Intellivon — How to Build Custom Loan Management Systems for NBFC '
                                   '[2026] |Architecture & Compliance |Step By Step [00:06:14]',
                          'url': 'https://www.youtube.com/watch?v=JUI8qfkJUS4&t=374s',
                          'relevance': 'Primary practitioner testimony on custom LMS build cost bands and '
                                       'modular architecture for high-volume lenders.'},
                         {'title': 'Industry360 — LOS vs LMS Explained in 10 Minutes: Loan Origination vs '
                                   'Loan Management [00:06:42]',
                          'url': 'https://www.youtube.com/watch?v=U6qmaiVtvNw&t=402s',
                          'relevance': 'Primary practitioner testimony on the Approved But Not Disbursed '
                                       'leakage cohort and rule engine retuning.'},
                         {'title': 'THE FINTECH BA — I Built Loan Disbursement & Loan Management with '
                                   'Claude AI | FinTech [00:08:06]',
                          'url': 'https://www.youtube.com/watch?v=4F-AFDWIBKM&t=486s',
                          'relevance': 'Primary practitioner testimony on receipt allocation, penalty, '
                                       'waiver and foreclosure behavior inside a live loan management '
                                       'module.'},
                         {'title': 'CandiMentor — Loan Underwriting Technology Explained: How Banks Assess '
                                   'Borrower Risk [00:11:11]',
                          'url': 'https://www.youtube.com/watch?v=IyBqvVGCgFs&t=671s',
                          'relevance': 'Primary practitioner testimony on bad income data, biased '
                                       'historical data and the cost of removing human exception review.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'IyBqvVGCgFs',
                       'title': 'Loan Underwriting Technology Explained: How Banks Assess Borrower Risk',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'But inaccurate income data can produce inaccurate affordability results '
                               'and biased historical data can create unfair recommendations. Banks also '
                               'make mistakes when they remove human review instead of handling exceptions '
                               'carefully.',
                       'tip': 'But inaccurate income data can produce inaccurate affordability results and '
                              'biased historical data can create unfair recommendations. Banks also make '
                              'mistakes when they remove human review instead of handling exceptions '
                              'carefully.',
                       'timestamp': 671,
                       'timestamp_seconds': 671,
                       'timestamp_label': '[00:11:11]',
                       'url': 'https://www.youtube.com/watch?v=IyBqvVGCgFs&t=671s',
                       'markdown': '[00:11:11](https://www.youtube.com/watch?v=IyBqvVGCgFs&t=671s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'IyBqvVGCgFs',
                       'title': 'Loan Underwriting Technology Explained: How Banks Assess Borrower Risk',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'The car is valued at $20,000, while Maya requests $16,000 of borrowing. '
                               '16,000 divided by 20,000 gives a loan to value ratio of 80%.',
                       'tip': 'The car is valued at $20,000, while Maya requests $16,000 of borrowing. '
                              '16,000 divided by 20,000 gives a loan to value ratio of 80%.',
                       'timestamp': 376,
                       'timestamp_seconds': 376,
                       'timestamp_label': '[00:06:16]',
                       'url': 'https://www.youtube.com/watch?v=IyBqvVGCgFs&t=376s',
                       'markdown': '[00:06:16](https://www.youtube.com/watch?v=IyBqvVGCgFs&t=376s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KYcpACxbJ9I',
                       'title': 'Loan Origination System for Beginners | Complete Overview',
                       'channel': 'Sukhjinder Singh | Fintech',
                       'author': 'Sukhjinder Singh | Fintech',
                       'text': 'The most important thing at this stage is to keep it simple. Most people '
                               'drop off if the form looks long or confusing. So the smart way is to ask '
                               'the only minimum required information first, build trust, and then go '
                               'deeper.',
                       'tip': 'The most important thing at this stage is to keep it simple. Most people '
                              'drop off if the form looks long or confusing. So the smart way is to ask '
                              'the only minimum required information first, build trust, and then go '
                              'deeper.',
                       'timestamp': 96,
                       'timestamp_seconds': 96,
                       'timestamp_label': '[00:01:36]',
                       'url': 'https://www.youtube.com/watch?v=KYcpACxbJ9I&t=96s',
                       'markdown': '[00:01:36](https://www.youtube.com/watch?v=KYcpACxbJ9I&t=96s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KYcpACxbJ9I',
                       'title': 'Loan Origination System for Beginners | Complete Overview',
                       'channel': 'Sukhjinder Singh | Fintech',
                       'author': 'Sukhjinder Singh | Fintech',
                       'text': 'Decision engine approves instantly. Loan agreement is e-signed. Money is '
                               'disbursed. Total time, 60 to 120 seconds. This is LOS working smoothly.',
                       'tip': 'Decision engine approves instantly. Loan agreement is e-signed. Money is '
                              'disbursed. Total time, 60 to 120 seconds. This is LOS working smoothly.',
                       'timestamp': 271,
                       'timestamp_seconds': 271,
                       'timestamp_label': '[00:04:31]',
                       'url': 'https://www.youtube.com/watch?v=KYcpACxbJ9I&t=271s',
                       'markdown': '[00:04:31](https://www.youtube.com/watch?v=KYcpACxbJ9I&t=271s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LL2PU6YktkE',
                       'title': 'The Impact of Loan Origination Systems (LOS)',
                       'channel': 'BLN Software',
                       'author': 'BLN Software',
                       'text': 'Using an LOS can help you ditch the silos and step away from things like '
                               'Outlook folders or Excel spreadsheets and this can help to keep everybody '
                               "on your team whether it's the loan officer processor or even the folks "
                               'involved in the closing up to date and involved in that transaction.',
                       'tip': 'Using an LOS can help you ditch the silos and step away from things like '
                              'Outlook folders or Excel spreadsheets and this can help to keep everybody '
                              "on your team whether it's the loan officer processor or even the folks "
                              'involved in the closing up to date and involved in that transaction.',
                       'timestamp': 159,
                       'timestamp_seconds': 159,
                       'timestamp_label': '[00:02:39]',
                       'url': 'https://www.youtube.com/watch?v=LL2PU6YktkE&t=159s',
                       'markdown': '[00:02:39](https://www.youtube.com/watch?v=LL2PU6YktkE&t=159s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0KlUiQug0g0',
                       'title': 'What Is a Loan Origination System (LOS)? Lending Technology Explained',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'An LOS can still produce a bad outcome if the source data is wrong, the '
                               'rules are biased, the system is unavailable, or permissions are poorly '
                               'designed.',
                       'tip': 'An LOS can still produce a bad outcome if the source data is wrong, the '
                              'rules are biased, the system is unavailable, or permissions are poorly '
                              'designed.',
                       'timestamp': 553,
                       'timestamp_seconds': 553,
                       'timestamp_label': '[00:09:13]',
                       'url': 'https://www.youtube.com/watch?v=0KlUiQug0g0&t=553s',
                       'markdown': '[00:09:13](https://www.youtube.com/watch?v=0KlUiQug0g0&t=553s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0KlUiQug0g0',
                       'title': 'What Is a Loan Origination System (LOS)? Lending Technology Explained',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': "The engineer checks the audit trail, which is the system's timestamped "
                               'history of actions and decisions. It shows that identity verification is '
                               'complete, while income evidence still needs review.',
                       'tip': "The engineer checks the audit trail, which is the system's timestamped "
                              'history of actions and decisions. It shows that identity verification is '
                              'complete, while income evidence still needs review.',
                       'timestamp': 656,
                       'timestamp_seconds': 656,
                       'timestamp_label': '[00:10:56]',
                       'url': 'https://www.youtube.com/watch?v=0KlUiQug0g0&t=656s',
                       'markdown': '[00:10:56](https://www.youtube.com/watch?v=0KlUiQug0g0&t=656s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cSEEv0AaAM8',
                       'title': 'What is Loan Origination Software (LOS)?',
                       'channel': 'Centrex Software',
                       'author': 'Centrex Software',
                       'text': 'I need to originate a loan package from a borrower. I need to organize '
                               'those documents and that package. I need to be able to process a payment '
                               'for that package and I want to be able to do it in one place.',
                       'tip': 'I need to originate a loan package from a borrower. I need to organize '
                              'those documents and that package. I need to be able to process a payment '
                              'for that package and I want to be able to do it in one place.',
                       'timestamp': 28,
                       'timestamp_seconds': 28,
                       'timestamp_label': '[00:00:28]',
                       'url': 'https://www.youtube.com/watch?v=cSEEv0AaAM8&t=28s',
                       'markdown': '[00:00:28](https://www.youtube.com/watch?v=cSEEv0AaAM8&t=28s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'uQApvydfLfA',
                       'title': 'Loan Origination System (LOS) Explained Simply — What Every BA Must Know',
                       'channel': 'THE FINTECH BA',
                       'author': 'THE FINTECH BA',
                       'text': 'The LOS is not one system, it is a platform and typically made of eight to '
                               '12 modules, each with its own data requirements, integration points, and '
                               'business rules. A BA who treats the LOS as a single system will produce a '
                               'requirement that cannot be implemented.',
                       'tip': 'The LOS is not one system, it is a platform and typically made of eight to '
                              '12 modules, each with its own data requirements, integration points, and '
                              'business rules. A BA who treats the LOS as a single system will produce a '
                              'requirement that cannot be implemented.',
                       'timestamp': 95,
                       'timestamp_seconds': 95,
                       'timestamp_label': '[00:01:35]',
                       'url': 'https://www.youtube.com/watch?v=uQApvydfLfA&t=95s',
                       'markdown': '[00:01:35](https://www.youtube.com/watch?v=uQApvydfLfA&t=95s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ZBrzcR_EFcw',
                       'title': 'I Built a Loan Origination System with Claude AI | Lead Management',
                       'channel': 'THE FINTECH BA',
                       'author': 'THE FINTECH BA',
                       'text': 'Here we have given the condition 300 to 900. If I put 200 so we will get '
                               'the validation. See this invalid bureau score, we have to put in between '
                               '300 to 900.',
                       'tip': 'Here we have given the condition 300 to 900. If I put 200 so we will get '
                              'the validation. See this invalid bureau score, we have to put in between '
                              '300 to 900.',
                       'timestamp': 281,
                       'timestamp_seconds': 281,
                       'timestamp_label': '[00:04:41]',
                       'url': 'https://www.youtube.com/watch?v=ZBrzcR_EFcw&t=281s',
                       'markdown': '[00:04:41](https://www.youtube.com/watch?v=ZBrzcR_EFcw&t=281s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JUI8qfkJUS4',
                       'title': 'How to Build Custom Loan Management Systems for NBFC [2026] |Architecture '
                                '& Compliance |Step By Step',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': 'For a solid foundational custom LMS, one that has all the core modules '
                               "we've talked about and pretty standard integrations, you're typically "
                               'looking at an investment in the ballpark of $120,000 to $250,000.',
                       'tip': 'For a solid foundational custom LMS, one that has all the core modules '
                              "we've talked about and pretty standard integrations, you're typically "
                              'looking at an investment in the ballpark of $120,000 to $250,000.',
                       'timestamp': 374,
                       'timestamp_seconds': 374,
                       'timestamp_label': '[00:06:14]',
                       'url': 'https://www.youtube.com/watch?v=JUI8qfkJUS4&t=374s',
                       'markdown': '[00:06:14](https://www.youtube.com/watch?v=JUI8qfkJUS4&t=374s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JUI8qfkJUS4',
                       'title': 'How to Build Custom Loan Management Systems for NBFC [2026] |Architecture '
                                '& Compliance |Step By Step',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': 'Before a single dollar gets processed through this system, it needs to be '
                               'tested. And I mean rigorously tested. You have to validate every workflow, '
                               'check every calculation, and stress test every integration.',
                       'tip': 'Before a single dollar gets processed through this system, it needs to be '
                              'tested. And I mean rigorously tested. You have to validate every workflow, '
                              'check every calculation, and stress test every integration.',
                       'timestamp': 326,
                       'timestamp_seconds': 326,
                       'timestamp_label': '[00:05:26]',
                       'url': 'https://www.youtube.com/watch?v=JUI8qfkJUS4&t=326s',
                       'markdown': '[00:05:26](https://www.youtube.com/watch?v=JUI8qfkJUS4&t=326s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ThGVeS5x9Qg',
                       'title': 'Trustt Digital Lending Loan Origination, Loan Management, Collections',
                       'channel': 'Trustt',
                       'author': 'Trustt',
                       'text': 'With Trustt your lending team can see all the info they need about '
                               'customers quickly, from identity verification to credit underwriting to '
                               'loan disbursement. This helps them make decisions faster with fewer '
                               'mistakes.',
                       'tip': 'With Trustt your lending team can see all the info they need about '
                              'customers quickly, from identity verification to credit underwriting to '
                              'loan disbursement. This helps them make decisions faster with fewer '
                              'mistakes.',
                       'timestamp': 70,
                       'timestamp_seconds': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=ThGVeS5x9Qg&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=ThGVeS5x9Qg&t=70s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SM7pHFQ31jE',
                       'title': 'Loan Origination System (LOS) Architecture Explained | End-to-End Loan '
                                'Flow',
                       'channel': 'Rajat Kalra - Product Manager at JP Morgan',
                       'author': 'Rajat Kalra - Product Manager at JP Morgan',
                       'text': 'Monthly salary is $15,000, existing EMIs is $2,000, proposed home loan EMI '
                               'is $4,500, which is like 43% of the income.',
                       'tip': 'Monthly salary is $15,000, existing EMIs is $2,000, proposed home loan EMI '
                              'is $4,500, which is like 43% of the income.',
                       'timestamp': 143,
                       'timestamp_seconds': 143,
                       'timestamp_label': '[00:02:23]',
                       'url': 'https://www.youtube.com/watch?v=SM7pHFQ31jE&t=143s',
                       'markdown': '[00:02:23](https://www.youtube.com/watch?v=SM7pHFQ31jE&t=143s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2O5fqBWrbpg',
                       'title': "Overview - LendFoundry's Loan Origination System",
                       'channel': 'LendFoundry',
                       'author': 'LendFoundry',
                       'text': 'Our decision engine can automatically approve or reject applications based '
                               'on your rules, automatically provide one or more offers or move an '
                               'application for manual review.',
                       'tip': 'Our decision engine can automatically approve or reject applications based '
                              'on your rules, automatically provide one or more offers or move an '
                              'application for manual review.',
                       'timestamp': 66,
                       'timestamp_seconds': 66,
                       'timestamp_label': '[00:01:06]',
                       'url': 'https://www.youtube.com/watch?v=2O5fqBWrbpg&t=66s',
                       'markdown': '[00:01:06](https://www.youtube.com/watch?v=2O5fqBWrbpg&t=66s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'U6qmaiVtvNw',
                       'title': 'LOS vs LMS Explained in 10 Minutes: Loan Origination vs Loan Management',
                       'channel': 'Industry360',
                       'author': 'Industry360',
                       'text': "These are the people who are highlighted as approved, but they haven't "
                               'taken the loan, or you were not able to convert them into a customer. This '
                               'is known as ABND: Approved But Not Disbursed.',
                       'tip': "These are the people who are highlighted as approved, but they haven't "
                              'taken the loan, or you were not able to convert them into a customer. This '
                              'is known as ABND: Approved But Not Disbursed.',
                       'timestamp': 402,
                       'timestamp_seconds': 402,
                       'timestamp_label': '[00:06:42]',
                       'url': 'https://www.youtube.com/watch?v=U6qmaiVtvNw&t=402s',
                       'markdown': '[00:06:42](https://www.youtube.com/watch?v=U6qmaiVtvNw&t=402s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'F5WCAEcD6J4',
                       'title': 'Loan Management Software by HES FinTech',
                       'channel': 'HES FinTech',
                       'author': 'HES FinTech',
                       'text': 'Three months later, you get an easy-to-use, versatile solution created by '
                               'industry experts who care about your business.',
                       'tip': 'Three months later, you get an easy-to-use, versatile solution created by '
                              'industry experts who care about your business.',
                       'timestamp': 78,
                       'timestamp_seconds': 78,
                       'timestamp_label': '[00:01:18]',
                       'url': 'https://www.youtube.com/watch?v=F5WCAEcD6J4&t=78s',
                       'markdown': '[00:01:18](https://www.youtube.com/watch?v=F5WCAEcD6J4&t=78s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4F-AFDWIBKM',
                       'title': 'I Built Loan Disbursement & Loan Management with Claude AI | FinTech',
                       'channel': 'THE FINTECH BA',
                       'author': 'THE FINTECH BA',
                       'text': 'The EMI amount was 27,500, but we paid 1 lakh rupees, around 1 lakh '
                               'rupees. So, till here it got adjusted paid and partially it has been '
                               'adjusted here.',
                       'tip': 'The EMI amount was 27,500, but we paid 1 lakh rupees, around 1 lakh rupees. '
                              'So, till here it got adjusted paid and partially it has been adjusted here.',
                       'timestamp': 486,
                       'timestamp_seconds': 486,
                       'timestamp_label': '[00:08:06]',
                       'url': 'https://www.youtube.com/watch?v=4F-AFDWIBKM&t=486s',
                       'markdown': '[00:08:06](https://www.youtube.com/watch?v=4F-AFDWIBKM&t=486s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Wk5bPOTMbVU',
                       'title': 'Automated Loan Underwriting Architecture | MBBFinance',
                       'channel': 'mbbfinance-com',
                       'author': 'mbbfinance-com',
                       'text': 'Crucially, every step logs transparent credit reasoning, establishing an '
                               'immutable audit trail for complete compliance with regulatory lending '
                               'standards.',
                       'tip': 'Crucially, every step logs transparent credit reasoning, establishing an '
                              'immutable audit trail for complete compliance with regulatory lending '
                              'standards.',
                       'timestamp': 53,
                       'timestamp_seconds': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=Wk5bPOTMbVU&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=Wk5bPOTMbVU&t=53s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'MIBHgb1xf98',
                       'title': 'How to Build a Small Business Lending Platform with AI Risk Scoring | AI '
                                'Lending App Development',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': 'By implementing an automated AI solution, lenders are suddenly seeing 60 '
                               "to 70% faster approvals, and they're slashing their operational costs by "
                               '30 to 40%.',
                       'tip': 'By implementing an automated AI solution, lenders are suddenly seeing 60 to '
                              "70% faster approvals, and they're slashing their operational costs by 30 to "
                              '40%.',
                       'timestamp': 90,
                       'timestamp_seconds': 90,
                       'timestamp_label': '[00:01:30]',
                       'url': 'https://www.youtube.com/watch?v=MIBHgb1xf98&t=90s',
                       'markdown': '[00:01:30](https://www.youtube.com/watch?v=MIBHgb1xf98&t=90s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'}]}
