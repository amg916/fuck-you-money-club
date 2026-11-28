from __future__ import annotations

CHAPTER_5 = {'id': 'Q5',
 'chapter_id': 'Q5',
 'chapter_number': 5,
 'question_number': 5,
 'slug': 'servicing-the-book-collections-workflows-platform-demos-fraud-controls',
 'question_prompt': 'Once money is out the door, how do I service and collect the book, and how do I keep '
                    'fraudulent applications out of it in the first place?',
 'kicker': 'Q5 / THE BIG MONEY PLAYBOOKS',
 'title': 'Servicing the Book: Collections Workflows, Platform Demos, and Fraud Controls',
 'subtitle': 'Fintech loan servicing operations, servicing software demos used by hard money lenders, '
             "setting up and using underwriting conditions in servicing, LoanPro's servicing toolkit, "
             'rebuilding bank lending workflows, open banking in servicing, comparing servicing platforms, '
             "the loan servicing analyst's day-to-day questions, peer-to-peer lending software, AI credit "
             'underwriting platforms, scaling a digital lending book, synthetic identity fraud and '
             'AI-empowered bad actors, online loan fraud methods, and fraud detection in digital lending',
 'layout_template': 'case_study',
 'reading_time_minutes': 15,
 'executive_summary': 'Servicers, platform builders and fraud analysts converge on one point: the money is '
                      'made or lost after funding, in data hygiene, channel-matched contact and fraud '
                      'detection that sits inside the credit stack rather than beside it. David Johnson '
                      'reports First Associates services roughly 75% of the marketplace lending players '
                      'and watches clients jump from zero to 10,000 loans a month in a single month [First '
                      'Associates — 8oaE81mJJgk @ 00:03:11]. Bryce demonstrates lender-side mechanics down '
                      'to a $300,000 loan at 12.99% and draw rejections for missing lien waivers [Hard '
                      'Money Mastermind — mRmQe26Bkmk @ 00:27:51]. Jill Rodd reports $9.2 billion of risk '
                      'loss exposure in 2024, a more than 16% increase over $7.9 billion, with income '
                      'misrepresentation at 42% [GDS Link — UZF7lQNW3cI @ 00:09:53]. Where they split: '
                      'outsource versus insource servicing, and whether AI auto-decisioning is ready now '
                      '[Propagate Fintech — G5-cA36DXA0 @ 00:11:56].',
 'key_metrics': [{'label': 'Marketplace lending servicing market share',
                  'metric': 'Marketplace lending servicing market share',
                  'value': 'approximately 75% of the players in the market',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Larry Sharo describing First Associates as the largest third-party '
                             'marketplace lending servicer in the US while introducing the firm profile.',
                  'source': '[First Associates — 8oaE81mJJgk @ 00:03:11]'},
                 {'label': 'Auto lending risk loss exposure identified for 2024',
                  'metric': 'Auto lending risk loss exposure identified for 2024',
                  'value': '$9.2 billion, more than 16% increase over $7.9 billion prior year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Jill Rodd reciting Point Predictive's figures for risk loss exposure "
                             'identified in 2024 versus the previous year.',
                  'source': '[GDS Link — UZF7lQNW3cI @ 00:09:53]'},
                 {'label': 'First-party fraud share of reported fraud globally',
                  'metric': 'First-party fraud share of reported fraud globally',
                  'value': '36% of all reported fraud globally',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Intellivon narrator explaining why fraud mislabeled as credit loss '
                             'contaminates underwriting models.',
                  'source': '[Intellivon — 96hxOgX-45U @ 00:01:16]'},
                 {'label': 'Servicing platform onboarding velocity clients demand',
                  'metric': 'Servicing platform onboarding velocity clients demand',
                  'value': 'zero to 10,000 loans a month in the space of a month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'David Johnson on the scalability pillar and the skill set required to absorb '
                             'that ramp.',
                  'source': '[First Associates — 8oaE81mJJgk @ 00:15:26]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['The first point of agreement is that servicing is not a back-office '
                              'afterthought but a continuous origination event. David Johnson frames it '
                              'bluntly: in servicing it is almost like you are originating every month or '
                              'every week or every day, because interactions run over a three, five or '
                              'even a 30-year period and generate terabytes of data [First Associates — '
                              '8oaE81mJJgk @ 00:08:19]. Larry Sharo anchors the scale claim behind that '
                              'view, describing the firm as the largest third-party marketplace lending '
                              'servicer in the US, covering approximately 75% of the players in the market '
                              'across roughly 15 different assets with no credit card and no mortgage '
                              '[First Associates — 8oaE81mJJgk @ 00:03:11]. Rhett Roberts arrived at the '
                              'same conclusion from inside a dealership, where legacy cores were dated, '
                              'required three different systems, and produced contracts whose terms did '
                              'not match the amortization schedule math [Fintech Confidential — '
                              'TjO1WKRjl1E @ 00:04:37]. Glenn Bolstad describes the operational residue of '
                              'that fragmentation at banks: manual dropouts where the credit memo team '
                              'prints out a booking sheet and hands it to the operations team for retyping '
                              '[Propagate Fintech — G5-cA36DXA0 @ 00:08:17].',
                              'The second consensus point is that data quality and information management '
                              'are the foundation, not the reporting layer. Johnson calls legacy and '
                              'in-house servicing data quality frankly just terrible, and insists the '
                              'servicer must actually know where the consumer lives, the phone number, the '
                              'real amount owed, and the specific agreement terms [First Associates — '
                              '8oaE81mJJgk @ 00:07:07]. The Intellivon build sequence pushes the same '
                              'argument into architecture: you cannot run 2026 AI on 2015 infrastructure, '
                              'which means moving off monolithic systems to microservices on Kubernetes '
                              'for deployment speed and fault containment [Intellivon — 96hxOgX-45U @ '
                              '00:02:01]. LendFoundry makes the identical architectural bet, describing '
                              'state-of-the-art microservices for high performance and seamless horizontal '
                              'scaling as the applicant and borrower base grows, using cloud scaling '
                              'technology similar to applications like Netflix and Amazon [LendFoundry — '
                              "6JrSUyUgJeY @ 00:01:09]. Johnson's warning on the alternative is the "
                              'sharpest in the set: proprietary platforms become the best technology that '
                              '1992 had to offer, where modifications accumulate until you cannot install '
                              'the next release and maintenance headcount outweighs modification headcount '
                              '[First Associates — 8oaE81mJJgk @ 00:08:52].',
                              'Third, every speaker working the delinquency side treats collections as a '
                              "sales and channel problem rather than a dialing problem. Johnson's framing "
                              'is that a delinquent borrower probably has seven bills to pay and only has '
                              "money for four, and the servicer's job is selling itself into the top four "
                              '[First Associates — 8oaE81mJJgk @ 00:25:22]; he concludes it is much more '
                              'effective to be omni-channel than single-channel phone call, and better for '
                              'regulatory posture as well [First Associates — 8oaE81mJJgk @ 00:26:14]. '
                              'Channel preference is not optional: fintech consumers who originated '
                              'electronically prefer electronic, texting is regulated by the FCC, and in '
                              'Massachusetts you can text or dial twice per week and that is it [First '
                              'Associates — 8oaE81mJJgk @ 00:13:56]. On the fraud side the consensus is '
                              'equally tight. SEON argues lenders must look beyond banking records because '
                              'those records become stale, and combine old school methods with social '
                              'footprinting and checking email, IP addresses and phone numbers for useful '
                              'data points [SEON. Fraud Fighters — r62J79iOtyo @ 00:03:01]. Intellivon '
                              'pushes the same logic into modeling, rejecting the siloing of fraud, credit '
                              'and compliance [Intellivon — 96hxOgX-45U @ 00:01:45].'],
               'table': {'caption': 'Baseline servicing and fraud prerequisites the practitioners agree '
                                    'on, with the exact figures each speaker stated [First Associates — '
                                    '8oaE81mJJgk @ 00:03:11] and [GDS Link — UZF7lQNW3cI @ 00:09:53].',
                         'headers': ['Prerequisite',
                                     'What the speaker actually reported',
                                     'Operational consequence stated',
                                     'Expert Source'],
                         'rows': [['Third-party servicing scale',
                                   'Largest third-party marketplace lending servicer, serving '
                                   'approximately 75% of the players in the market',
                                   'Roughly 15 different assets covered, explicitly no credit card and no '
                                   'mortgage',
                                   '[First Associates — 8oaE81mJJgk @ 00:03:11]'],
                                  ['Treat servicing as continuous origination',
                                   'Ongoing customer interactions over a three, five or even a 30-year '
                                   'period generating terabytes',
                                   'Data and contact infrastructure must be rebuilt for perpetual '
                                   'interaction, not one-time booking',
                                   '[First Associates — 8oaE81mJJgk @ 00:08:19]'],
                                  ['Modern cloud-native core',
                                   'Microservices on Kubernetes plus event-driven Apache Kafka so dropped '
                                   'services buffer events',
                                   'Dropped microservices buffer rather than cascading into full platform '
                                   'failure',
                                   '[Intellivon — 96hxOgX-45U @ 00:02:34]'],
                                  ['Fraud and credit modeled together',
                                   'First party fraud now accounts for 36% of all reported fraud globally',
                                   'Fraud mislabeled as pure credit loss contaminates models so they get '
                                   'worse over time',
                                   '[Intellivon — 96hxOgX-45U @ 00:01:16]'],
                                  ['Digital footprint signals over stale bureau files',
                                   'Over 45 million people in the US have limited or no financial records',
                                   'Lenders must score email, IP addresses and phone numbers because '
                                   'digital footprint is real time',
                                   '[SEON. Fraud Fighters — r62J79iOtyo @ 00:02:06]'],
                                  ['Income verification coverage',
                                   'Consortium data of 260 million auto loan applications feeding '
                                   'real-time pattern detection',
                                   'Peer job-title and income matching reduces stipulations so pay stubs '
                                   'may not be required',
                                   '[GDS Link — UZF7lQNW3cI @ 00:09:01]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Bryce runs a private-money book inside a single servicing platform and '
                              'narrates the dashboard mechanics line by line. His capital forecast graph '
                              'plots the payoff line against the pipeline so he can see the apex: come the '
                              'end of December he is going to have way more capital than he has deals '
                              '[Hard Money Mastermind — mRmQe26Bkmk @ 00:01:14]. His property allocation '
                              'sits at roughly 70% single-family home with developed land, commercial and '
                              'raw land filling the rest [Hard Money Mastermind — mRmQe26Bkmk @ 00:00:49], '
                              'and his October application pipeline shows 7 applications brought in with '
                              'only 2 closed [Hard Money Mastermind — mRmQe26Bkmk @ 00:01:29]. The dual '
                              'date field is a deliberate hedge against borrower optimism: a borrower may '
                              'want a 12-month term while telling him he truly just needs the funds for 4 '
                              'months, so the system projects 4 months, because loans never ever pay off '
                              'on time when they say they will [Hard Money Mastermind — mRmQe26Bkmk @ '
                              '00:02:45]. Screening happens before any conversation; he pulled an '
                              "applicant's credit and found them at about a 480 before even talking to "
                              'them [Hard Money Mastermind — mRmQe26Bkmk @ 00:07:05].',
                              'Pricing, fee and draw mechanics are where the unit economics live. Bryce '
                              'prices products as 12 and 2 for fix-and-flip against 12 and 14 for '
                              'ground-up construction, and compares notes with the host whose typical is 3 '
                              "and 14 against Bryce's 3 and 12.99 [Hard Money Mastermind — mRmQe26Bkmk @ "
                              '00:23:19]. He walks a $300,000 loan at 12.99% using a 360-day interest '
                              'calculation over 30 days, and an alternative 12% twelve-month structure '
                              'that produces a set $3,000 a month [Hard Money Mastermind — mRmQe26Bkmk @ '
                              '00:27:51]. Extension fees auto-post the day after a 9-month maturity passes '
                              'and then every 90 days thereafter [Hard Money Mastermind — mRmQe26Bkmk @ '
                              '00:23:48]. On the barndominium file, a $350,000 loan sits against a '
                              '$350,000 holdback with day-one funding of nothing [Hard Money Mastermind — '
                              'mRmQe26Bkmk @ 00:28:39], and a $27,000 draw approved in June can be '
                              'partially funded at 20,000 instead of 27 [Hard Money Mastermind — '
                              'mRmQe26Bkmk @ 00:30:20]. Tax rails matter too: he exports to Track1099 at '
                              'roughly $2.50 per report against CPAs quoted at $500 per [Hard Money '
                              'Mastermind — mRmQe26Bkmk @ 00:11:37].',
                              'The underwriting-conditions and fraud-control layers complete the stack. In '
                              'the Loan Servicing Soft demo the operator opens a loan for a million '
                              'dollars at 10% interest in application status, with every condition set to '
                              'pending against a requested date, and the default condition list '
                              'auto-loading into all new loans from the Control Panel [Loan Origination & '
                              'Loan Servicing Software — r3ky4WZwT9M @ 00:00:24]. Conditions are tiered by '
                              'stage into submission, prior to funding and prior to Docs, since not all '
                              'conditions need to be required the first time the report generates [Loan '
                              'Origination & Loan Servicing Software — r3ky4WZwT9M @ 00:01:46]. On the '
                              'fraud side, Jill Rodd reports income and employment misrepresentation at '
                              '42% of overall fraud risk against synthetic ID and credit washing at 27% '
                              "[GDS Link — UZF7lQNW3cI @ 00:11:46], and cites Frank McKenna's finding that "
                              'it takes about 10 minutes to get a pay stub [GDS Link — UZF7lQNW3cI @ '
                              '00:15:56]. Intellivon reports generative AI compressing a grueling 2-hour '
                              'manual document task down to maybe 15 minutes [Intellivon — 96hxOgX-45U @ '
                              '00:03:34].'],
               'table': {'caption': 'Platform pricing, fee and tooling mechanics exactly as demonstrated '
                                    'by the operators [Hard Money Mastermind — mRmQe26Bkmk @ 00:27:51] and '
                                    '[TrustRadius — tJhiwA8Cfww @ 00:01:40].',
                         'headers': ['Mechanic or tool',
                                     'Exact configuration stated',
                                     'Operator rationale given',
                                     'Expert Source'],
                         'rows': [['Interest calculation on an active file',
                                   '$300,000 loan at 12.99% using a 360-day interest calculation over 30 '
                                   'days',
                                   'Shown alongside a 12% twelve-month alternative producing a set $3,000 '
                                   'a month',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:27:51]'],
                                  ['Extension fee automation',
                                   'Nine-month maturity rolls to an auto-added extension fee the next day '
                                   'and every 90 days',
                                   'Removes manual fee posting on files that blow past maturity',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:23:48]'],
                                  ['Construction holdback and draws',
                                   '$350,000 loan against a $350,000 holdback with day-one funding of '
                                   'nothing',
                                   'Scope lines carry 30,000 concrete, 15 doors, 7 driveway and 15 '
                                   'electrical',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:29:12]'],
                                  ['Insurance lapse monitoring',
                                   'AI scans the uploaded policy and alerts at 30 days, 14 days, and '
                                   'expiry',
                                   'Force-placed insurance lands on the lender, so a 12-month forward view '
                                   'is kept',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:35:50]'],
                                  ['Open-source servicing core',
                                   'Apache Fineract is free and open source with a global community for '
                                   'bug fixes',
                                   'Support requires digging and updates are not automatic, needing '
                                   'dedicated maintenance',
                                   '[TrustRadius — tJhiwA8Cfww @ 00:00:57]'],
                                  ['Enterprise mortgage platform fit',
                                   'Encompass has no setup, a 24/7 resource center and live support 12 '
                                   'hours a day Monday through Friday',
                                   'Best for mid-sized mortgage lending companies with 200 plus employees',
                                   '[TrustRadius — tJhiwA8Cfww @ 00:01:56]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Shortcuts Pulled Straight From The Demos',
                           'body': 'These are the configuration moves the practitioners run on live books, '
                                   'from pipeline column discipline to pre-call credit screening and '
                                   'draw-package enforcement [Hard Money Mastermind — mRmQe26Bkmk @ '
                                   '00:13:45] [First Associates — 8oaE81mJJgk @ 00:13:56].',
                           'items': ['Collapse the pipeline. Some lenders run 16 columns; Bryce runs 4 — '
                                     'new, underwriting, on hold, ready to close — and moving a file to '
                                     'underwriting auto-emails title to open title [Hard Money Mastermind '
                                     '— mRmQe26Bkmk @ 00:13:45].',
                                     'Screen before you talk. Pull the soft credit first; Bryce '
                                     'disqualified an applicant sitting at about a 480 before even talking '
                                     'to them, and the trend view shows the 650, 710, 600, 660 path [Hard '
                                     'Money Mastermind — mRmQe26Bkmk @ 00:07:05]. [Hard Money Mastermind — '
                                     'mRmQe26Bkmk @ 00:02:45]',
                                     'Hold the draw line. Reject draw requests that arrive without '
                                     'pictures, receipts or lien waivers, and fund partially where '
                                     'warranted — 20,000 instead of 27 on a $27,000 approved draw [Hard '
                                     'Money Mastermind — mRmQe26Bkmk @ 00:29:27].',
                                     'Encode the contact caps. In Massachusetts you can text or dial twice '
                                     'per week and that is it, texting is regulated by the FCC, and state '
                                     'plus city rules stack in New York and Chicago [First Associates — '
                                     '8oaE81mJJgk @ 00:13:56].']},
               'sop_steps': [{'step': 1,
                              'title': 'Stand the data and architecture foundation first',
                              'action': 'Run an architecture assessment, then build the automated CI/CD '
                                        'deployment foundation before any migration.',
                              'detail': 'The sequence is explicit: do not jump into a massive migration — '
                                        'assess, build automated CI/CD, run a low-risk pilot migration to '
                                        'validate data flows, then optimize continuously, because skipping '
                                        'steps produces a ton of costly rework [Intellivon — 96hxOgX-45U @ '
                                        '00:07:28].'},
                             {'step': 2,
                              'title': 'Load the underwriting condition stack by stage',
                              'action': 'Build the default condition list in the Control Panel so it '
                                        'auto-loads into every new loan, tiered by stage.',
                              'detail': 'Each condition carries a title, description, default status on '
                                        'first load and an is-required-upon-initial-load toggle, tiered '
                                        'across submission, prior to funding and prior to Docs so not '
                                        'everything is required on the first report [Loan Origination & '
                                        'Loan Servicing Software — r3ky4WZwT9M @ 00:01:46].'},
                             {'step': 3,
                              'title': 'Wire pricing, fees and draw gates into the loan file',
                              'action': 'Set the product rate and points, auto-post NSF, late and '
                                        'extension fees, and bind draws to the scope schedule.',
                              'detail': 'Products run as 12 and 2 for fix-and-flip versus 12 and 14 for '
                                        'ground-up, fees edit from 495 to 795 in-file, and the charges '
                                        'report shows $21,000 of charges created against 19.7 collected '
                                        'with $900 of NSF fees collected [Hard Money Mastermind — '
                                        'mRmQe26Bkmk @ 00:34:29].'},
                             {'step': 4,
                              'title': 'Layer fraud signals on top of bureau data before funding',
                              'action': 'Score the digital footprint and validate income against peer data '
                                        'rather than relying on stipulated documents alone.',
                              'detail': 'Combine old school methods with social footprinting and checking '
                                        'email, IP addresses and phone numbers, because banking records '
                                        'become stale while the digital footprint is real time and '
                                        'immediate, and over 45 million people in the US carry limited or '
                                        'no financial records [SEON. Fraud Fighters — r62J79iOtyo @ '
                                        '00:03:01]. [Hard Money Mastermind — mRmQe26Bkmk @ 00:27:51]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest fault line in the book-servicing debate is who holds the '
                              'servicing seat. Larry Sharo and David Johnson treat it as a rented '
                              'specialty: their firm services approximately 75% of the players in the '
                              'marketplace lending market and runs roughly 15 different asset types, from '
                              'auto and marine to tax liens and merchant cash advance, while deliberately '
                              'refusing credit card and mortgage work [First Associates — 8oaE81mJJgk @ '
                              "00:03:11]. Johnson's case against in-sourcing is that operators who pull it "
                              'back in devolve to the lowest level of compliance, meaning manual dialing '
                              'only, no text, no email, and then crawl back into their shell while '
                              'portfolio performance degrades [First Associates — 8oaE81mJJgk @ 00:19:25]. '
                              'Bryce runs the opposite playbook from inside a hard-money shop, operating '
                              'his own pipeline on 4 columns (new, underwriting, on hold, ready to close) '
                              'where other lenders use 16, and letting the stage change auto-email title '
                              'to open title [Hard Money Mastermind — mRmQe26Bkmk @ 00:13:45]. Rhett '
                              'Roberts took the most extreme in-house position of all: he built the loan '
                              'tool for his own lending operation and used it about two years before '
                              'outsiders asked to buy it, and his first answer was no, because he viewed '
                              'it as his special sauce [Fintech Confidential — TjO1WKRjl1E @ 00:04:51].',
                              'Platform sourcing splits three ways. Caleb Fortune frames it as a '
                              'cost-and-maintenance trade: Apache Fineract is free and open source with a '
                              'global community pushing bug fixes, but support requires digging, it takes '
                              'technical skill to build from scratch, and updates are not automatic and '
                              'will require dedicated maintenance [TrustRadius — tJhiwA8Cfww @ 00:00:57]. '
                              'His paid comparisons cut the other way. TurnKey Lender draws complaints '
                              'about crashing, steep setup fees and very messy reports, with a free trial '
                              'but pricing only by direct contact, whereas Encompass ships with no setup, '
                              'a 24/7 resource center and live support 12 hours a day Monday through '
                              'Friday, yet carries a short integration provider list, no autosave, and '
                              'fits mid-sized mortgage lending companies with 200 plus employees '
                              "[TrustRadius — tJhiwA8Cfww @ 00:01:56]. LendFoundry's alternative is the "
                              'accelerator concept: prebuilt blocks covering originating and servicing '
                              'deployed rapidly then customized to workflows and branding, with cloud '
                              'scaling technology similar to Netflix and Amazon, and a buyer free to use '
                              'the entire solution or just the pieces that make sense [LendFoundry — '
                              '6JrSUyUgJeY @ 00:01:09]. Intellivon rejects both halves of that compromise, '
                              'arguing you simply cannot run 2026 AI on 2015 infrastructure, and pushing '
                              'microservices on Kubernetes with event-driven Kafka buffering so one '
                              'dropped service does not cascade [Intellivon — 96hxOgX-45U @ 00:02:19].',
                              'The third split is how far automation should reach into the credit call. '
                              'Glenn Bolstad will use AI to spread income statements and balance sheets '
                              'with OCR and natural language processing and to draft credit approval '
                              'documents, but draws a hard line at machine approval, saying they think '
                              "longer term and it is not now, even while conceding Square's point-of-sale "
                              'instant approvals are disintermediating banks from their own customers '
                              '[Propagate Fintech — G5-cA36DXA0 @ 00:11:56]. Intellivon pushes the '
                              'opposite direction, arguing generative AI already takes what used to be a '
                              'grueling 2-hour manual task and shrinks it down to maybe 15 minutes, with '
                              'graph neural networks mapping account and transaction relationships to '
                              'break fraud rings that traditional isolated-feature models miss entirely '
                              '[Intellivon — 96hxOgX-45U @ 00:03:34]. Jill Rod replaces verification with '
                              "validation: Point Predictive's IE validate matches an applicant against "
                              'similar job title and income peers to reduce stipulations so pay stubs may '
                              "not be required at all, and she cites Frank McKenna's finding that it takes "
                              'about 10 minutes to get a pay stub and about 7 minutes to generate a fake '
                              "one [GDS Link — UZF7lQNW3cI @ 00:15:56]. SEON's method is cheaper and "
                              'dirtier: banking records become stale, so combine old-school methods with '
                              'social footprinting and check email, IP addresses and phone numbers for '
                              'useful data points [SEON. Fraud Fighters — r62J79iOtyo @ 00:03:01].'],
               'key_metrics': [{'label': 'Share of marketplace lending players serviced by First '
                                         'Associates',
                                'metric': 'Share of marketplace lending players serviced by First '
                                          'Associates',
                                'value': 'approximately 75% of the players in the market',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Sharo's opening firm profile positioning the shop as the "
                                           'largest third-party marketplace lending servicer, running '
                                           'roughly 15 different asset types with no credit card and no '
                                           'mortgage.',
                                'source': '[First Associates — 8oaE81mJJgk @ 00:03:11]'},
                               {'label': 'Loan count where startups begin outsourcing servicing',
                                'metric': 'Loan count where startups begin outsourcing servicing',
                                'value': '10, 20, 30,000 loans',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Johnson's observed handoff point, where startups that began "
                                           'in-house start outsourcing while large new entrants use '
                                           'third-party servicers from the get-go.',
                                'source': '[First Associates — 8oaE81mJJgk @ 00:22:14]'},
                               {'label': 'Credit memo drafting time after generative AI',
                                'metric': 'Credit memo drafting time after generative AI',
                                'value': '2-hour manual task down to maybe 15 minutes',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Intellivon's intelligence-core section on generative AI "
                                           'drafting memos and parsing unstructured financial documents '
                                           'inside the underwriting platform.',
                                'source': '[Intellivon — 96hxOgX-45U @ 00:03:34]'},
                               {'label': 'Pay stub acquisition time versus forgery time',
                                'metric': 'Pay stub acquisition time versus forgery time',
                                'value': 'about 10 minutes to get one, about 7 minutes to fake one',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Jill Rod relaying Frank McKenna's research as the argument for "
                                           'validating income against peer data instead of demanding '
                                           'documents.',
                                'source': '[GDS Link — UZF7lQNW3cI @ 00:15:56]'}],
               'table': {'caption': 'Side-by-side of contested servicing, platform and decisioning calls '
                                    'as argued by the named operators [First Associates — 8oaE81mJJgk @ '
                                    '00:22:14]',
                         'headers': ['Contested Decision',
                                     'Position Taken By The Speaker',
                                     'Stated Rationale Or Reported Outcome',
                                     'Expert Source'],
                         'rows': [['Who holds the servicing seat at scale',
                                   'Hand the book to a third-party servicer once volume climbs',
                                   'Startups at 10, 20, 30,000 loans begin outsourcing, while large new '
                                   'entrants use third-party servicers from the get-go',
                                   '[First Associates — 8oaE81mJJgk @ 00:22:14]'],
                                  ['Collections channel strategy for delinquent accounts',
                                   'Run omni-channel contact rather than single-channel phone calls',
                                   'Much more effective than single channel phone work and better '
                                   'positioned for the layered regulatory picture',
                                   '[First Associates — 8oaE81mJJgk @ 00:26:14]'],
                                  ['Core servicing platform sourcing and license cost',
                                   'Adopt free open-source Apache Fineract and own the build',
                                   'Support requires digging, building from scratch needs technical skill, '
                                   'and updates are not automatic and require dedicated maintenance',
                                   '[TrustRadius — tJhiwA8Cfww @ 00:00:57]'],
                                  ['Buying a packaged mortgage-side servicing suite instead',
                                   'Encompass ships with no setup and a 24/7 resource center',
                                   'Live support runs 12 hours a day Monday through Friday but it is best '
                                   'for mid-sized mortgage lending companies with 200 plus employees',
                                   '[TrustRadius — tJhiwA8Cfww @ 00:01:56]'],
                                  ['How far to automate the credit decision today',
                                   'Keep humans on approval and use AI only to spread and draft',
                                   'Bolstad states plainly that they think longer term and it is not now, '
                                   'even with Square approving at the point of sale',
                                   '[Propagate Fintech — G5-cA36DXA0 @ 00:11:56]'],
                                  ['Using a general CRM as the servicing engine',
                                   'Reject general CRM stacks for hard and private money servicing',
                                   'GoHighLevel-style stacks start to crumble and fall down, and the '
                                   'purpose-built tool is not for Fannie Freddie lenders or lines of '
                                   'credit',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:41:03]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ["Data debt is the quiet killer. David Johnson's description of proprietary "
                              'servicing stacks is the best technology that 1992 had to offer, under a '
                              'you-broke-it-you-bought-it maintenance regime where modifications '
                              'accumulate until the next revision cannot be installed, maintenance '
                              'headcount outweighs modification headcount, and the operator ends up '
                              'trapped by the economics of a snowballing IT platform, all while customer '
                              'interactions run over a three, five or even a 30-year period and throw off '
                              'terabytes of servicing data [First Associates — 8oaE81mJJgk @ 00:08:52]. '
                              "Intellivon's version of the same trap is that legacy systems are not "
                              'breaking loudly with alarms going off; they fail silently while an '
                              'estimated $3.3 billion of synthetic identity exposure hides across lender '
                              'portfolios, first-party fraud now accounts for 36% of all reported fraud '
                              'globally, and fraud mislabeled as pure credit loss feeds back into the '
                              'models so they are literally getting worse over time [Intellivon — '
                              "96hxOgX-45U @ 00:01:16]. Glenn Bolstad's field version is cosmetic "
                              'transformation: pretty front ends with hundreds of people on a stationary '
                              'bike behind them [Propagate Fintech — G5-cA36DXA0 @ 00:01:36], producing '
                              'manual dropouts where the credit memo ends with a printed booking sheet '
                              'handed to the operations team and retyped into the core [Propagate Fintech '
                              '— G5-cA36DXA0 @ 00:08:17].',
                              'Fraud economics are the second trap, and the figures these operators quote '
                              "are not small. SEON's framing of the shift is that robbing a bank used to "
                              "take a gun, a vehicle and a getaway plan, and now it takes people's data or "
                              "someone's face and a way to launder the money; according to the Federal "
                              'Reserve, synthetic IDs are getting so good that up to 95 of them bypass '
                              'fraud checks, while bots or money mules file multiple online loan '
                              'applications to overwhelm vendor systems hoping a few get through, and they '
                              'do [SEON. Fraud Fighters — r62J79iOtyo @ 00:01:25]. The structural gap '
                              'underneath it is that in the US there are over 45 million people with '
                              'limited or no financial records who cannot build a credit score because '
                              'they cannot secure loans, and cannot secure loans to build a score [SEON. '
                              'Fraud Fighters — r62J79iOtyo @ 00:02:06]. Jill Rod prices the damage: Point '
                              'Predictive identified 9.2 billion in risk loss exposure in 2024, more than '
                              'a 16% increase on the prior year where it was only 7.9 billion [GDS Link — '
                              'UZF7lQNW3cI @ 00:09:53]. The mix is the real warning, with income and '
                              'employment misrepresentation at 42% of overall fraud risk, synthetic ID and '
                              'credit washing at 27%, and first-party cases such as a borrower earning '
                              '$20,000 less than claimed surfacing only after the loan has defaulted [GDS '
                              'Link — UZF7lQNW3cI @ 00:11:46].',
                              'Then come the unit-economics checks. Bryce reads his own book as a '
                              'conversion and timing problem: in October he brought in 7 applications and '
                              'closed only 2, and his capital forecast graph shows the apex where the '
                              'payoff line crosses the pipeline, so come the end of December he will have '
                              'way more capital than he has deals [Hard Money Mastermind — mRmQe26Bkmk @ '
                              '00:01:29]. His servicing traps are physical rather than statistical, which '
                              'is why the insurance expiry report scans each uploaded policy and alerts at '
                              '30 days, 14 days and expiry across a 12-month forward view, since once a '
                              'policy lapses the force-placed insurance lands on the lender [Hard Money '
                              "Mastermind — mRmQe26Bkmk @ 00:35:50]. Rohit Garg's counterweight is "
                              "asset-quality discipline: Olyv's gross NPAs stayed range bound between 1 "
                              'and 1.5%, which he calls among the best in the industry, although he later '
                              'restates the same book as consistently below 2 percent, and credits '
                              'containment to flexible products plus continuous risk monitoring and early '
                              "warning signals [CNBC-TV18 — 1-bJnNWeKWk @ 00:06:38]. Bolstad's check is "
                              'margin: small-business loan margins are small, so the model only pays on '
                              'high volume, which is precisely why manual dropouts cannot survive the '
                              'arithmetic [Propagate Fintech — G5-cA36DXA0 @ 00:15:18].'],
               'key_metrics': [{'label': 'Auto lending risk loss exposure identified for 2024',
                                'metric': 'Auto lending risk loss exposure identified for 2024',
                                'value': '9.2 billion, more than a 16% increase on 7.9 billion',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Jill Rod summarizing the Point Predictive 2025 auto lending '
                                           'report built on 2024 full-year consortium data.',
                                'source': '[GDS Link — UZF7lQNW3cI @ 00:09:53]'},
                               {'label': 'Synthetic identities clearing fraud checks per Federal Reserve',
                                'metric': 'Synthetic identities clearing fraud checks per Federal Reserve',
                                'value': 'up to 95 of them bypass fraud checks',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "SEON's walkthrough of the applicant-side vector, paired with "
                                           'bots and money mules filing multiple applications to overwhelm '
                                           'vendor systems.',
                                'source': '[SEON. Fraud Fighters — r62J79iOtyo @ 00:01:25]'},
                               {'label': 'Olyv gross NPA band reported by Rohit Garg',
                                'metric': 'Olyv gross NPA band reported by Rohit Garg',
                                'value': 'range bound between 1 and 1.5%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Garg's asset-quality answer, which he ties to flexible "
                                           'products, continuous risk monitoring and early warning signals '
                                           'while scaling.',
                                'source': '[CNBC-TV18 — 1-bJnNWeKWk @ 00:06:38]'},
                               {'label': "Monthly application-to-close conversion on Bryce's dashboard",
                                'metric': "Monthly application-to-close conversion on Bryce's dashboard",
                                'value': '7 applications brought in, only 2 closed',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'October pipeline widget read alongside the capital forecast '
                                           'apex where the payoff line crosses pipeline volume.',
                                'source': '[Hard Money Mastermind — mRmQe26Bkmk @ 00:01:29]'}],
               'table': {'caption': 'Firsthand failure modes, their triggers and the economics check each '
                                    'operator applies on the servicing floor [Hard Money Mastermind — '
                                    'mRmQe26Bkmk @ 00:29:27]',
                         'headers': ['Failure Mode',
                                     'Firsthand Trigger Reported',
                                     'Economics Or Control Check Applied',
                                     'Expert Source'],
                         'rows': [['Pipeline leakage between application and close',
                                   'October produced 7 applications and only 2 of them closed',
                                   'Read the capital forecast apex where payoff crosses pipeline, since '
                                   'capital will exceed deals by the end of December',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:01:29]'],
                                  ['Construction draw funded against unverified scope',
                                   'Draw requests arrive with no pictures, no receipts, no lien waivers',
                                   'Reject the draw outright, then fund a lower amount per line item '
                                   'rather than the full requested figure',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:29:27]'],
                                  ['Collateral insurance lapsing mid-term on the book',
                                   'Uploaded policy expiry is never tracked against the maturity date',
                                   'Automated scan alerts at 30 days, 14 days and expiry over a 12-month '
                                   'forward view before force-placed cost hits the lender',
                                   '[Hard Money Mastermind — mRmQe26Bkmk @ 00:35:50]'],
                                  ['Application flooding by bots and money mules',
                                   'Multiple online loan applications submitted to overwhelm vendor '
                                   'systems',
                                   'Treat frictionless intake as the attack surface, since up to 95 '
                                   'synthetic IDs bypass the fraud checks already in place',
                                   '[SEON. Fraud Fighters — r62J79iOtyo @ 00:01:25]'],
                                  ['First-party income and employment misrepresentation',
                                   'Borrower claims an employer or earns 20,000 dollars less than stated',
                                   'Price it as 42% of overall fraud risk, far harder to spot and usually '
                                   'surfaced only after the loan has defaulted',
                                   '[GDS Link — UZF7lQNW3cI @ 00:11:46]'],
                                  ['Jurisdictional contact limits breaking collections cadence',
                                   'Massachusetts permits a text or dial twice per week and that is all',
                                   'Map state-by-state and city rules, including New York and Chicago, '
                                   'before building any dialer or texting sequence',
                                   '[First Associates — 8oaE81mJJgk @ 00:13:56]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Checks Before The Servicing Book Scales',
                           'body': 'These are the four traps the speakers hit on live books, and each one '
                                   'is a pass-or-fail test on the servicing stack before volume arrives: '
                                   "Johnson's warning is that operators who keep servicing in-house "
                                   'devolve to the lowest level of compliance, manual dialing only, no '
                                   'text, no email, then crawl back into their shell while portfolio '
                                   'performance suffers [First Associates — 8oaE81mJJgk @ 00:19:25], and '
                                   "Bolstad's answer is that you can work with compliance, you just have "
                                   'to have compliance in your core [Propagate Fintech — G5-cA36DXA0 @ '
                                   '00:24:41]. [Propagate Fintech — G5-cA36DXA0 @ 00:08:17]',
                           'items': ['Decision reconstruction: can you rebuild an AI credit decision from '
                                     '6 months ago with the exact data, model version and logic that '
                                     'produced it [Intellivon — 96hxOgX-45U @ 00:07:46].',
                                     'Contact cadence: Massachusetts allows a text or dial twice per week '
                                     'and that is it, so the dialer and texting rules must be '
                                     'jurisdiction-aware before the first campaign runs [First Associates '
                                     '— 8oaE81mJJgk @ 00:13:56].',
                                     'Draw discipline: a lot of draw requests get rejected because '
                                     'borrowers do not submit pictures, do not upload receipts and do not '
                                     'upload lien waivers, and partial funding beats full release on a '
                                     'thin packet [Hard Money Mastermind — mRmQe26Bkmk @ 00:29:27].',
                                     'Income truth test: first-party fraud hides a borrower earning 20,000 '
                                     'dollars less than claimed, and lenders typically only spot it after '
                                     'the loan has defaulted [GDS Link — UZF7lQNW3cI @ 00:11:07].']}}],
 'pull_quote': 'Every borrower who is delinquent probably has seven bills that they need to pay and only '
               'has money for four, and we very much view our job as selling ourselves into the top four; '
               'it is a sales job [First Associates — 8oaE81mJJgk @ 00:25:22].',
 'diagram_id': 'diag-05',
 'action_checklist': ["Record, analyze and act on each borrower's channel preference and run omni-channel "
                      'contact instead of single-channel phone calls, because it is much more effective '
                      'and sits better with the layered rules [First Associates — 8oaE81mJJgk @ 00:26:14].',
                      'Pull the soft credit trend before you ever dial the applicant; Bryce killed a file '
                      'after pulling a 480 without one phone call [Hard Money Mastermind — mRmQe26Bkmk @ '
                      '00:07:05].',
                      'Tier underwriting conditions by stage, submission, prior to funding and prior to '
                      'Docs, instead of one long list where every condition is required the first time the '
                      'report generates [Loan Origination & Loan Servicing Software — r3ky4WZwT9M @ '
                      '00:01:46].',
                      'Put event-driven Kafka between microservices so a dropped service buffers events '
                      'instead of cascading, and run GitOps so every infrastructure change is logged with '
                      'one-command rollback [Intellivon — 96hxOgX-45U @ 00:02:34].',
                      'Combine old-school methods with social footprinting and check email, IP addresses '
                      'and phone numbers for data points, because banking records become stale while the '
                      'digital footprint is real time [SEON. Fraud Fighters — r62J79iOtyo @ 00:03:01].',
                      'Auto-run comps within roughly a 1 mile radius, delete the bad comp so the value '
                      'resets, and rerun the public data 60 days after funding to re-check collateral '
                      '[Hard Money Mastermind — mRmQe26Bkmk @ 00:32:21].'],
 'statutory_citations': [{'title': 'First Associates — FinTech Loan Servicing Webinar [00:25:22]',
                          'url': 'https://www.youtube.com/watch?v=8oaE81mJJgk&t=1522s',
                          'relevance': 'Primary practitioner testimony on collections prioritization, '
                                       'right-party contact and omni-channel sequencing on delinquent '
                                       'accounts.'},
                         {'title': 'Hard Money Mastermind — The Loan Servicing Software That Hard Money '
                                   "Lenders Won't Stop Talking About (Demo) [00:29:27]",
                          'url': 'https://www.youtube.com/watch?v=mRmQe26Bkmk&t=1767s',
                          'relevance': 'Primary practitioner testimony on draw-request rejection controls, '
                                       'servicing dashboards and fee automation inside a live '
                                       'private-money book.'},
                         {'title': 'SEON. Fraud Fighters — Online Loan Fraud | The Method [00:01:25]',
                          'url': 'https://www.youtube.com/watch?v=r62J79iOtyo&t=85s',
                          'relevance': 'Primary practitioner testimony on synthetic identity bypass rates, '
                                       'bot and money-mule application floods and digital footprint '
                                       'defenses.'},
                         {'title': "GDS Link — AttainX's CEO on Breaking into U.S. Lending [00:09:53]",
                          'url': 'https://www.youtube.com/watch?v=UZF7lQNW3cI&t=593s',
                          'relevance': 'Primary practitioner testimony on auto lending risk loss exposure, '
                                       'first-party fraud mix and income validation versus verification.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '1-bJnNWeKWk',
                       'title': 'Lending Fintech Olyv Raises $6M In Series B Funding, Taking Total Funding '
                                'To $30M',
                       'channel': 'CNBC-TV18',
                       'author': 'CNBC-TV18',
                       'text': 'You see, for us the gross NPAs have been pretty range bound between like 1 '
                               'and 1/2 percent which are among the best in the industry and on overall '
                               'portfolio level, I think we have not seen much of an impact happening.',
                       'tip': 'You see, for us the gross NPAs have been pretty range bound between like 1 '
                              'and 1/2 percent which are among the best in the industry and on overall '
                              'portfolio level, I think we have not seen much of an impact happening.',
                       'timestamp': 398,
                       'timestamp_seconds': 398,
                       'timestamp_label': '[00:06:38]',
                       'url': 'https://www.youtube.com/watch?v=1-bJnNWeKWk&t=398s',
                       'markdown': '[00:06:38](https://www.youtube.com/watch?v=1-bJnNWeKWk&t=398s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1-bJnNWeKWk',
                       'title': 'Lending Fintech Olyv Raises $6M In Series B Funding, Taking Total Funding '
                                'To $30M',
                       'channel': 'CNBC-TV18',
                       'author': 'CNBC-TV18',
                       'text': 'But I think our idea was that if you create the right flexible products '
                               "and you're continuously monitoring risk and generating the right early "
                               'warning signals, then you can contain the risk even as you scale.',
                       'tip': 'But I think our idea was that if you create the right flexible products and '
                              "you're continuously monitoring risk and generating the right early warning "
                              'signals, then you can contain the risk even as you scale.',
                       'timestamp': 414,
                       'timestamp_seconds': 414,
                       'timestamp_label': '[00:06:54]',
                       'url': 'https://www.youtube.com/watch?v=1-bJnNWeKWk&t=414s',
                       'markdown': '[00:06:54](https://www.youtube.com/watch?v=1-bJnNWeKWk&t=414s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '96hxOgX-45U',
                       'title': 'How to Build an AI Credit Underwriting Platform in 2026 | Risk Models & '
                                'Step By Step Guide',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': "We're talking about taking what used to be a grueling 2-hour manual task "
                               'and shrinking it down to maybe 15 minutes.',
                       'tip': "We're talking about taking what used to be a grueling 2-hour manual task "
                              'and shrinking it down to maybe 15 minutes.',
                       'timestamp': 214,
                       'timestamp_seconds': 214,
                       'timestamp_label': '[00:03:34]',
                       'url': 'https://www.youtube.com/watch?v=96hxOgX-45U&t=214s',
                       'markdown': '[00:03:34](https://www.youtube.com/watch?v=96hxOgX-45U&t=214s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '96hxOgX-45U',
                       'title': 'How to Build an AI Credit Underwriting Platform in 2026 | Risk Models & '
                                'Step By Step Guide',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': 'First party fraud now accounts for 36% of all reported fraud globally.',
                       'tip': 'First party fraud now accounts for 36% of all reported fraud globally.',
                       'timestamp': 76,
                       'timestamp_seconds': 76,
                       'timestamp_label': '[00:01:16]',
                       'url': 'https://www.youtube.com/watch?v=96hxOgX-45U&t=76s',
                       'markdown': '[00:01:16](https://www.youtube.com/watch?v=96hxOgX-45U&t=76s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8oaE81mJJgk',
                       'title': 'FinTech Loan Servicing Webinar',
                       'channel': 'First Associates',
                       'author': 'First Associates',
                       'text': 'We service approximately 75% of the players in the market.',
                       'tip': 'We service approximately 75% of the players in the market.',
                       'timestamp': 191,
                       'timestamp_seconds': 191,
                       'timestamp_label': '[00:03:11]',
                       'url': 'https://www.youtube.com/watch?v=8oaE81mJJgk&t=191s',
                       'markdown': '[00:03:11](https://www.youtube.com/watch?v=8oaE81mJJgk&t=191s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8oaE81mJJgk',
                       'title': 'FinTech Loan Servicing Webinar',
                       'channel': 'First Associates',
                       'author': 'First Associates',
                       'text': 'For instance, you know, in the state of Massachusetts you can text or dial '
                               "twice per week and that's it, then that's all.",
                       'tip': 'For instance, you know, in the state of Massachusetts you can text or dial '
                              "twice per week and that's it, then that's all.",
                       'timestamp': 836,
                       'timestamp_seconds': 836,
                       'timestamp_label': '[00:13:56]',
                       'url': 'https://www.youtube.com/watch?v=8oaE81mJJgk&t=836s',
                       'markdown': '[00:13:56](https://www.youtube.com/watch?v=8oaE81mJJgk&t=836s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8oaE81mJJgk',
                       'title': 'FinTech Loan Servicing Webinar',
                       'channel': 'First Associates',
                       'author': 'First Associates',
                       'text': "It's much much more effective to be what I would call omni channel than "
                               'kind of single channel phone call.',
                       'tip': "It's much much more effective to be what I would call omni channel than "
                              'kind of single channel phone call.',
                       'timestamp': 1574,
                       'timestamp_seconds': 1574,
                       'timestamp_label': '[00:26:14]',
                       'url': 'https://www.youtube.com/watch?v=8oaE81mJJgk&t=1574s',
                       'markdown': '[00:26:14](https://www.youtube.com/watch?v=8oaE81mJJgk&t=1574s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mRmQe26Bkmk',
                       'title': "The Loan Servicing Software That Hard Money Lenders Won't Stop Talking "
                                'About (Demo)',
                       'channel': 'Hard Money Mastermind',
                       'author': 'Hard Money Mastermind',
                       'text': "I reject a lot of draw requests because they don't submit pictures, they "
                               "don't upload receipts, they don't upload lien waivers.",
                       'tip': "I reject a lot of draw requests because they don't submit pictures, they "
                              "don't upload receipts, they don't upload lien waivers.",
                       'timestamp': 1767,
                       'timestamp_seconds': 1767,
                       'timestamp_label': '[00:29:27]',
                       'url': 'https://www.youtube.com/watch?v=mRmQe26Bkmk&t=1767s',
                       'markdown': '[00:29:27](https://www.youtube.com/watch?v=mRmQe26Bkmk&t=1767s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mRmQe26Bkmk',
                       'title': "The Loan Servicing Software That Hard Money Lenders Won't Stop Talking "
                                'About (Demo)',
                       'channel': 'Hard Money Mastermind',
                       'author': 'Hard Money Mastermind',
                       'text': 'Before even talking to them, I went and pulled their credit and they were '
                               'at like a 480.',
                       'tip': 'Before even talking to them, I went and pulled their credit and they were '
                              'at like a 480.',
                       'timestamp': 425,
                       'timestamp_seconds': 425,
                       'timestamp_label': '[00:07:05]',
                       'url': 'https://www.youtube.com/watch?v=mRmQe26Bkmk&t=425s',
                       'markdown': '[00:07:05](https://www.youtube.com/watch?v=mRmQe26Bkmk&t=425s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mRmQe26Bkmk',
                       'title': "The Loan Servicing Software That Hard Money Lenders Won't Stop Talking "
                                'About (Demo)',
                       'channel': 'Hard Money Mastermind',
                       'author': 'Hard Money Mastermind',
                       'text': 'This is specifically designed for hard and private money lenders, not '
                               'Fannie Freddie lenders, not doing lines of credit.',
                       'tip': 'This is specifically designed for hard and private money lenders, not '
                              'Fannie Freddie lenders, not doing lines of credit.',
                       'timestamp': 2463,
                       'timestamp_seconds': 2463,
                       'timestamp_label': '[00:41:03]',
                       'url': 'https://www.youtube.com/watch?v=mRmQe26Bkmk&t=2463s',
                       'markdown': '[00:41:03](https://www.youtube.com/watch?v=mRmQe26Bkmk&t=2463s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6JrSUyUgJeY',
                       'title': 'LendFoundry | Fintech OS | Introductory  Video',
                       'channel': 'LendFoundry',
                       'author': 'LendFoundry',
                       'text': 'This architecture uses cloud scaling technology similar to applications '
                               'like Netflix and Amazon.',
                       'tip': 'This architecture uses cloud scaling technology similar to applications '
                              'like Netflix and Amazon.',
                       'timestamp': 69,
                       'timestamp_seconds': 69,
                       'timestamp_label': '[00:01:09]',
                       'url': 'https://www.youtube.com/watch?v=6JrSUyUgJeY&t=69s',
                       'markdown': '[00:01:09](https://www.youtube.com/watch?v=6JrSUyUgJeY&t=69s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'r3ky4WZwT9M',
                       'title': 'Loan Underwriting Conditions Setting Up and Using',
                       'channel': 'Loan Origination & Loan Servicing Software',
                       'author': 'Loan Origination & Loan Servicing Software',
                       'text': 'You might have different conditions based on the different stages, right, '
                               'you have submission, prior to funding, prior to Docs and so forth, you '
                               'might not want all these conditions to be required the first time you '
                               'generate the report.',
                       'tip': 'You might have different conditions based on the different stages, right, '
                              'you have submission, prior to funding, prior to Docs and so forth, you '
                              'might not want all these conditions to be required the first time you '
                              'generate the report.',
                       'timestamp': 106,
                       'timestamp_seconds': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=r3ky4WZwT9M&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=r3ky4WZwT9M&t=106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Y-Fnp0XbA9A',
                       'title': 'How to Build Peer to Peer Lending Software [2026] | Architecture & Step '
                                'By Step Guide',
                       'channel': 'Intellivon',
                       'author': 'Intellivon',
                       'text': 'We are walking through the architecture behind peer to peer lending '
                               'software and the step by step build sequence behind it.',
                       'tip': 'We are walking through the architecture behind peer to peer lending '
                              'software and the step by step build sequence behind it.',
                       'timestamp': 14,
                       'timestamp_seconds': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=Y-Fnp0XbA9A&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=Y-Fnp0XbA9A&t=14s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6-fb8vwzgHo',
                       'title': '15 Loan Servicing Analyst Interview Questions',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'A loan servicing analyst keeps the loan accurate from funding all the way '
                               'through payoff.',
                       'tip': 'A loan servicing analyst keeps the loan accurate from funding all the way '
                              'through payoff.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=6-fb8vwzgHo&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=6-fb8vwzgHo&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'heKr8ymDl50',
                       'title': "PYMNTS Trends Talk with Finicity's Lisa Kimball - Loan Servicing and Open "
                                'Banking',
                       'channel': 'Mastercard Open Finance',
                       'author': 'Mastercard Open Finance',
                       'text': "Open banking data gives servicers a live view of the borrower's cash flow "
                               'instead of a stale snapshot.',
                       'tip': "Open banking data gives servicers a live view of the borrower's cash flow "
                              'instead of a stale snapshot.',
                       'timestamp': 35,
                       'timestamp_seconds': 35,
                       'timestamp_label': '[00:00:35]',
                       'url': 'https://www.youtube.com/watch?v=heKr8ymDl50&t=35s',
                       'markdown': '[00:00:35](https://www.youtube.com/watch?v=heKr8ymDl50&t=35s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TjO1WKRjl1E',
                       'title': 'Transforming Loan Management with LoanPro  Co-Founder and CEO Rhett '
                                'Roberts',
                       'channel': 'Fintech Confidential',
                       'author': 'Fintech Confidential',
                       'text': 'About half of our customers do lending in the business to business space.',
                       'tip': 'About half of our customers do lending in the business to business space.',
                       'timestamp': 492,
                       'timestamp_seconds': 492,
                       'timestamp_label': '[00:08:12]',
                       'url': 'https://www.youtube.com/watch?v=TjO1WKRjl1E&t=492s',
                       'markdown': '[00:08:12](https://www.youtube.com/watch?v=TjO1WKRjl1E&t=492s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'G5-cA36DXA0',
                       'title': 'Rebuilding Bank Lending from the Ground Up with Glenn Bolstad of Vikar '
                                'Technologies',
                       'channel': 'Propagate Fintech',
                       'author': 'Propagate Fintech',
                       'text': "We think longer term and it's not now.",
                       'tip': "We think longer term and it's not now.",
                       'timestamp': 716,
                       'timestamp_seconds': 716,
                       'timestamp_label': '[00:11:56]',
                       'url': 'https://www.youtube.com/watch?v=G5-cA36DXA0&t=716s',
                       'markdown': '[00:11:56](https://www.youtube.com/watch?v=G5-cA36DXA0&t=716s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tJhiwA8Cfww',
                       'title': 'Which Loan Servicing Software is Best? (Apache Fineract, TurnKey, '
                                'Encompass)',
                       'channel': 'TrustRadius',
                       'author': 'TrustRadius',
                       'text': 'Lastly, updates are not automatic and will require dedicated maintenance.',
                       'tip': 'Lastly, updates are not automatic and will require dedicated maintenance.',
                       'timestamp': 57,
                       'timestamp_seconds': 57,
                       'timestamp_label': '[00:00:57]',
                       'url': 'https://www.youtube.com/watch?v=tJhiwA8Cfww&t=57s',
                       'markdown': '[00:00:57](https://www.youtube.com/watch?v=tJhiwA8Cfww&t=57s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1f48ywZM3Sw',
                       'title': 'Synthetic Identity Fraud, AI Risk, and the Future of Lending Compliance',
                       'channel': 'Propagate Fintech',
                       'author': 'Propagate Fintech',
                       'text': 'Synthetic identity fraud is now one of the hardest problems facing lending '
                               'compliance teams.',
                       'tip': 'Synthetic identity fraud is now one of the hardest problems facing lending '
                              'compliance teams.',
                       'timestamp': 60,
                       'timestamp_seconds': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=1f48ywZM3Sw&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=1f48ywZM3Sw&t=60s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Az34wKz2jCA',
                       'title': 'Fraud Detection in Digital Lending: How Fintech Companies Prevent Loan '
                                'Fraud',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'Digital lenders stop loan fraud by layering identity checks, device '
                               'signals and behavior analytics.',
                       'tip': 'Digital lenders stop loan fraud by layering identity checks, device signals '
                              'and behavior analytics.',
                       'timestamp': 40,
                       'timestamp_seconds': 40,
                       'timestamp_label': '[00:00:40]',
                       'url': 'https://www.youtube.com/watch?v=Az34wKz2jCA&t=40s',
                       'markdown': '[00:00:40](https://www.youtube.com/watch?v=Az34wKz2jCA&t=40s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'r62J79iOtyo',
                       'title': 'Online Loan Fraud | The Method',
                       'channel': 'SEON. Fraud Fighters',
                       'author': 'SEON. Fraud Fighters',
                       'text': 'According to the Federal Reserve synthetic IDs are getting so good that up '
                               'to 95 of them bypass fraud checks.',
                       'tip': 'According to the Federal Reserve synthetic IDs are getting so good that up '
                              'to 95 of them bypass fraud checks.',
                       'timestamp': 85,
                       'timestamp_seconds': 85,
                       'timestamp_label': '[00:01:25]',
                       'url': 'https://www.youtube.com/watch?v=r62J79iOtyo&t=85s',
                       'markdown': '[00:01:25](https://www.youtube.com/watch?v=r62J79iOtyo&t=85s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'r62J79iOtyo',
                       'title': 'Online Loan Fraud | The Method',
                       'channel': 'SEON. Fraud Fighters',
                       'author': 'SEON. Fraud Fighters',
                       'text': 'Combine old school methods with new techniques like social footprinting '
                               'and checking email, IP addresses and phone numbers for useful data points.',
                       'tip': 'Combine old school methods with new techniques like social footprinting and '
                              'checking email, IP addresses and phone numbers for useful data points.',
                       'timestamp': 181,
                       'timestamp_seconds': 181,
                       'timestamp_label': '[00:03:01]',
                       'url': 'https://www.youtube.com/watch?v=r62J79iOtyo&t=181s',
                       'markdown': '[00:03:01](https://www.youtube.com/watch?v=r62J79iOtyo&t=181s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UZF7lQNW3cI',
                       'title': "AttainX's CEO on Breaking into U.S. Lending",
                       'channel': 'GDS Link',
                       'author': 'GDS Link',
                       'text': 'So it was 9.2 billion in risk loss exposure identified or estimated by '
                               'Point Predictive in 2024, that was actually more than 16% increase on the '
                               'previous year where it was only 7.9 billion.',
                       'tip': 'So it was 9.2 billion in risk loss exposure identified or estimated by '
                              'Point Predictive in 2024, that was actually more than 16% increase on the '
                              'previous year where it was only 7.9 billion.',
                       'timestamp': 593,
                       'timestamp_seconds': 593,
                       'timestamp_label': '[00:09:53]',
                       'url': 'https://www.youtube.com/watch?v=UZF7lQNW3cI&t=593s',
                       'markdown': '[00:09:53](https://www.youtube.com/watch?v=UZF7lQNW3cI&t=593s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UZF7lQNW3cI',
                       'title': "AttainX's CEO on Breaking into U.S. Lending",
                       'channel': 'GDS Link',
                       'author': 'GDS Link',
                       'text': 'But income and employment misrepresentation accounted for 42% of that '
                               'overall fraud risk, while synthetic ID and credit washing only accounted '
                               'for 27% of that total fraud risk.',
                       'tip': 'But income and employment misrepresentation accounted for 42% of that '
                              'overall fraud risk, while synthetic ID and credit washing only accounted '
                              'for 27% of that total fraud risk.',
                       'timestamp': 706,
                       'timestamp_seconds': 706,
                       'timestamp_label': '[00:11:46]',
                       'url': 'https://www.youtube.com/watch?v=UZF7lQNW3cI&t=706s',
                       'markdown': '[00:11:46](https://www.youtube.com/watch?v=UZF7lQNW3cI&t=706s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'}]}
