from __future__ import annotations

CHAPTER_8 = {'id': 'Q8',
 'chapter_id': 'Q8',
 'chapter_number': 8,
 'question_number': 8,
 'slug': 'fintech-credit-invisible-primes-banking-as-a-service',
 'question_prompt': "How do fintech lenders underwrite non-prime and 'invisible prime' borrowers with "
                    'alternative data, and who holds the charter and middleware underneath the app?',
 'kicker': 'Q8 / THE BIG MONEY PLAYBOOKS',
 'title': 'Fintech Credit, Invisible Primes, and Banking-as-a-Service',
 'subtitle': 'Credit underwriting treated as a system, alternative-data and AI models for identifying '
             "invisible primes, Upstart's approach to fixing the credit system, trends in consumer "
             'underwriting panels, how subprime borrowers are performing for fintech lenders, new subprime '
             'models and non-prime access products, private credit and underwriting as a business, the '
             'changing face of consumer credit and cards, income and employment verification sources, plus '
             'banking-as-a-service, fintech middleware roles, and core banking as a service versus BaaS',
 'layout_template': 'legal_compliance_callout',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one street truth: the three-digit score throws away most '
                      'of the file and mislabels people who never defaulted. Jeff Keltner reports more '
                      'than 80% of Americans have never defaulted yet less than half carry a score that '
                      'qualifies them for a traditional bank loan, and Upstart answers with a '
                      'thousand-plus bureau variables plus education, job and tenure features. Dimuthu '
                      "Ratnadiwakara's study of Upstart files finds about 25% of low-credit-score "
                      "borrowers would have been denied under the traditional model. Lending Club's Kieran "
                      'runs credit as an operating system of 60 production models and 240 custom '
                      'strategies. Ken Rees pushes back hard that there is no magic to de-risk non-prime. '
                      'On rails, BaaS operators warn that anyone deciding outside the bank is in consent '
                      'order land. [Intrinio — iQIghFaWpYI @ 00:02:38] [Georgia State Fintech Conference — '
                      'o9l-qQy1LLU @ 00:07:08] [Fintech Takes — A6-aTZlGyX4 @ 00:17:31]',
 'key_metrics': [{'label': 'Never-defaulted Americans vs. bank-qualifying scores',
                  'metric': 'Never-defaulted Americans vs. bank-qualifying scores',
                  'value': 'more than 80% never defaulted, less than half qualify',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Jeff Keltner of Upstart citing the bureau study that framed the company's "
                             'founding thesis on who is actually creditworthy',
                  'source': '[Intrinio — iQIghFaWpYI @ 00:02:38]'},
                 {'label': 'Low-score borrowers denied by the traditional model',
                  'metric': 'Low-score borrowers denied by the traditional model',
                  'value': 'about 25%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Dimuthu Ratnadiwakara's headline result comparing Upstart decisions against "
                             'a traditional benchmark model',
                  'source': '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:07:08]'},
                 {'label': 'Lending Club production models in run',
                  'metric': 'Lending Club production models in run',
                  'value': '60 production models',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Kieran describing models across underwriting, pricing, verification, fraud '
                             'and collections at any given point in time',
                  'source': '[Fintech Takes — A6-aTZlGyX4 @ 00:17:31]'},
                 {'label': 'Public enforcement actions on bank-fintech partnering',
                  'metric': 'Public enforcement actions on bank-fintech partnering',
                  'value': '40 public enforcement actions',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Phil Goldfeder counting actions against banks over fintech partnering since '
                             'roughly 2021 alongside 18 rules or guidance pieces',
                  'source': '[Philadelphia Fed — VXFINfsUHcg @ 00:11:48]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The starting consensus is that the score is a compression artifact, not a '
                              'verdict. Jeff Keltner says a bureau file holds "over a thousand pieces of '
                              'information" that the industry squeezes into "a three-digit number" plus a '
                              'debt-to-income limit, and that more than 80% of Americans have never '
                              'defaulted on a credit obligation while less than half hold a score that '
                              'would qualify them for a traditional bank type loan [Intrinio — iQIghFaWpYI '
                              '@ 00:07:12] [Intrinio — iQIghFaWpYI @ 00:02:38]. Dimuthu Ratnadiwakara '
                              'independently lands on the same mismatch from survey data: roughly 80% of '
                              'individuals with a credit product never defaulted, but only 48% used '
                              'bank-quality credit, and about 53 million Americans have no credit score at '
                              'all [Georgia State Fintech Conference — o9l-qQy1LLU @ 00:00:39] [Georgia '
                              'State Fintech Conference — o9l-qQy1LLU @ 00:02:52]. Sean at PayPal Credit '
                              'pushes the same point globally, citing statistics that more than 65 to 70% '
                              'of the world is blind or invisible in terms of credit bureau reporting [CB '
                              'Insights — AJ5sQzobiqs @ 00:11:58]. The agreement is not that scores are '
                              'useless; it is that minimum thresholds manufacture invisibility, and the '
                              'population behind the threshold is mostly people who pay.',
                              'Second consensus: the fix is trajectory and cash flow, not a prettier '
                              'snapshot. Kieran at Lending Club contrasts a deleveraging borrower against '
                              'a debt-accelerating borrower with identical FICO, income and debt, arguing '
                              'direction beats the static file, and he reports his portfolio runs an '
                              'average FICO of 720 with income about $50,000 higher than the average US '
                              'population [Fintech Takes — A6-aTZlGyX4 @ 00:11:51] [Fintech Takes — '
                              'A6-aTZlGyX4 @ 00:03:15]. Ken Rees makes the same temporal argument from the '
                              'non-prime end, calling the prime/subprime binary an old world because '
                              'customers move in and out, and naming bank account transaction data as the '
                              'tool that shows exactly where a customer is today and six to twelve months '
                              'forward [Philadelphia Fed — elT5llK9gHo @ 01:32:43] [Philadelphia Fed — '
                              'elT5llK9gHo @ 01:32:59]. Michelle Young at Plaid operationalizes it: income '
                              'verification has to extend six months and twelve months past origination '
                              'and be monitored across the full lender life cycle, and she reports one in '
                              'two Americans connect to the Plaid network [Fintech Takes — A6-aTZlGyX4 @ '
                              '00:09:06] [Fintech Takes — A6-aTZlGyX4 @ 00:35:02]. The baseline '
                              'prerequisite is permissioned data plus the plumbing to re-pull it.',
                              "Third, everyone building on top of someone else's charter agrees the "
                              'charter holder keeps the risk. Amanda Swandal and the Unit/Synctera camp '
                              'are blunt that if anyone outside of the bank is making a decision about who '
                              'and how to bank someone, "that\'s consent order land," and Phil Goldfeder '
                              'counts 40 public enforcement actions against banks over fintech partnering '
                              'since roughly 2021 plus 18 rules or guidance pieces in four years '
                              '[Philadelphia Fed — VXFINfsUHcg @ 00:09:48] [Philadelphia Fed — VXFINfsUHcg '
                              '@ 00:11:48]. CandiMentor states the same rule in accounting language: the '
                              'licensed bank makes the approval decision because it owns the regulated '
                              'account relationship, and legal responsibility "cannot simply be '
                              'transferred by changing the logo" [CandiMentor — -F9xwREoSDA @ 00:05:24] '
                              '[CandiMentor — -F9xwREoSDA @ 00:01:44]. Kevin Moss closes the loop from the '
                              'bank seat, stating the bank is ultimately responsible for partner oversight '
                              'and warning that fraud will move to the weakest link [Philadelphia Fed — '
                              '-oQw5262w10 @ 00:51:01] [Philadelphia Fed — -oQw5262w10 @ 00:29:11]. '
                              'Distribution is rentable; accountability is not.'],
               'table': {'caption': 'Consensus pillars across lenders, data providers and BaaS operators, '
                                    'each sourced to the speaker who stated it [Fintech Takes — '
                                    'A6-aTZlGyX4 @ 00:17:31]',
                         'headers': ['Consensus Pillar',
                                     'What The Speaker Actually Stated',
                                     'Operating Implication',
                                     'Expert Source'],
                         'rows': [['Score compresses away the real file',
                                   'Bureau file holds over a thousand pieces of information squeezed into '
                                   'a three-digit number',
                                   'Rebuild features from raw bureau plus consumer-supplied attributes',
                                   '[Intrinio — iQIghFaWpYI @ 00:07:12]'],
                                  ['Invisibility is manufactured by thresholds',
                                   'About 53 million Americans have no credit score at all, skewing '
                                   'younger and lower income',
                                   'Minimum cutoffs delete a payer population before any model runs',
                                   '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:02:52]'],
                                  ['Credit is a system, not a model',
                                   'Sixty production models run across underwriting, pricing, '
                                   'verification, fraud and collections',
                                   'Budget for infrastructure and strategy count, not one scorecard',
                                   '[Fintech Takes — A6-aTZlGyX4 @ 00:17:31]'],
                                  ['Cash-flow data beats lagged bureau in stress',
                                   'Bureau data gives no insight into who is going to lose their job and '
                                   'it is lagged',
                                   'Monitor transaction data because people fail fast in a recession',
                                   '[Philadelphia Fed — elT5llK9gHo @ 01:33:17]'],
                                  ['Decisioning must stay inside the bank',
                                   'Anyone outside the bank deciding who and how to bank someone is '
                                   'consent order land',
                                   'Credit policy authority sits with the sponsor, not the brand',
                                   '[Philadelphia Fed — VXFINfsUHcg @ 00:09:48]'],
                                  ['Getting money back is the hard half',
                                   'Easy to give money, the difficult part is getting it back, so close '
                                   'the back door',
                                   'Fund collections and recovery before scaling origination volume',
                                   "[Entrepreneur's Live Interviews 🎙️ — g12XxcXMwYQ @ 00:13:43]"]]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The mechanics start with feature construction. Keltner layers '
                              'consumer-supplied level of education, area of study, job type, industry, '
                              'tenure and employer on top of the bureau pull, then prices every loan '
                              'amount against every duration at application, describing pricing "like 100" '
                              'offers, and looks at a thousand or two thousand variables and their '
                              'interactions [Intrinio — iQIghFaWpYI @ 00:07:55] [Intrinio — iQIghFaWpYI @ '
                              "00:09:55] [Intrinio — iQIghFaWpYI @ 00:10:31]. Ratnadiwakara's measurement "
                              'of that stack is the sharpest number in the field: probability of default '
                              'drops 4.2 points from lowest to highest education against an average PD of '
                              'about 22%, and a no-college borrower needs $107,000 more income or 40 more '
                              "credit-score points to match an advanced-degree borrower's PD [Georgia "
                              'State Fintech Conference — o9l-qQy1LLU @ 00:15:34] [Georgia State Fintech '
                              'Conference — o9l-qQy1LLU @ 00:16:10]. Jeffrey Miller at Marlette runs the '
                              'same play with heavier plumbing, citing a data lake of over 30 billion data '
                              'events and over 1,500 credit elements [Philadelphia Fed — elT5llK9gHo @ '
                              '00:21:17] [Philadelphia Fed — elT5llK9gHo @ 00:21:40].',
                              'Unit economics and speed are where the practitioners get specific. Miller '
                              'reports more than 50% of loans funded within 24 hours on a 9 to 11 minute '
                              'application, with terms of three and five years and experiments spanning '
                              'two to seven years, and a Net Promoter Score of 85 at twelve months on '
                              'booked [Philadelphia Fed — elT5llK9gHo @ 00:16:22] [Philadelphia Fed — '
                              'elT5llK9gHo @ 00:20:01]. Ken Rees runs 95% instant decision with overnight '
                              'ACH, serving over 2 million consumers and over 6 billion dollars of credit '
                              '[Philadelphia Fed — elT5llK9gHo @ 00:35:58] [Philadelphia Fed — elT5llK9gHo '
                              '@ 00:27:55]. Jason Gross explains why the automation is mandatory rather '
                              'than cosmetic: the average cost to underwrite a mortgage in the United '
                              'States is something like eight thousand dollars, which is infeasible for '
                              'small-dollar credit, so Petal prequalifies in a matter of seconds without a '
                              'credit-score impact [Philadelphia Fed — elT5llK9gHo @ 00:48:00] '
                              "[Philadelphia Fed — elT5llK9gHo @ 00:48:54]. Colin Luce's Klarna variant "
                              'strips underwriting to identity for the free 14-day product, taking only '
                              'email address and zip code with no credit checks [CB Insights — AJ5sQzobiqs '
                              '@ 00:08:22].',
                              'On the rails side the pricing model is explicit. Jelvix describes two BaaS '
                              'monetization strategies, charging customers a monthly fee to access the '
                              'platform and charging for each used service, with the fintech or '
                              'third-party provider paying a fee to access the platform in the first place '
                              '[Jelvix | TECH IN 5 MINUTES — 33R9UXCkgyY @ 00:00:38] [Jelvix | TECH IN 5 '
                              'MINUTES — 33R9UXCkgyY @ 00:00:18]. CandiMentor adds the full revenue stack '
                              'of setup fees, usage fees growing with accounts and transactions, '
                              'interchange income, account fees and an agreed revenue share, concluding '
                              'that "the contract and transaction volumes matter greatly" [CandiMentor — '
                              "-F9xwREoSDA @ 00:08:39]. Peter Hazlehurst's cost warning is the "
                              'counterweight: the fantasy of "we\'ll make it a dollar instead of $100" '
                              'collapses because "dude it costs $100" [Philadelphia Fed — VXFINfsUHcg @ '
                              '00:18:28]. BANCOS separates the layers, noting core banking as a service '
                              'handles account operations, transaction processing and KYC or KYB while '
                              'BaaS lets non-banks offer payments, cards and banking features without '
                              'becoming a bank themselves [BANCOS - Software for Banks — PWXZaRrQLKw @ '
                              '00:00:16] [BANCOS - Software for Banks — PWXZaRrQLKw @ 00:01:11].'],
               'table': {'caption': 'Execution parameters, pricing and measured outputs exactly as the '
                                    'operators stated them [Philadelphia Fed — elT5llK9gHo @ 00:16:22]',
                         'headers': ['Mechanic',
                                     'Stated Parameter Or Figure',
                                     'Where It Bites In The Funnel',
                                     'Expert Source'],
                         'rows': [['Application-to-funding cycle time',
                                   'More than half funded within 24 hours on a 9 to 11 minute application',
                                   'Conversion and abandonment at the top of funnel',
                                   '[Philadelphia Fed — elT5llK9gHo @ 00:16:22]'],
                                  ['Education feature lift in the model',
                                   'PD drops 4.2 points lowest to highest education against average PD '
                                   'around 22%',
                                   'Approves thin-score applicants a traditional cutoff deletes',
                                   '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:15:34]'],
                                  ['Score-equivalence trade for schooling',
                                   'No-college borrower needs $107,000 more income or 40 more score points',
                                   'Sets how aggressively to price education against income',
                                   '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:16:10]'],
                                  ['Automation cost ceiling on small-dollar',
                                   'Average cost to underwrite a mortgage is something like eight thousand '
                                   'dollars',
                                   'Forces fully automated decisioning for small balances',
                                   '[Philadelphia Fed — elT5llK9gHo @ 00:48:00]'],
                                  ['Zero-friction identity-only onboarding',
                                   'No credit checks, only email address and zip code for the free product',
                                   'Removes 16-digit card entry friction on mobile checkout',
                                   '[CB Insights — AJ5sQzobiqs @ 00:08:22]'],
                                  ['BaaS revenue model for the platform',
                                   'Two strategies, a monthly platform access fee and charging for each '
                                   'used service',
                                   'Determines whether volume or seat count drives margin',
                                   '[Jelvix | TECH IN 5 MINUTES — 33R9UXCkgyY @ 00:00:38]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Edges The Speakers Actually Deployed',
                           'body': 'These are the specific levers named on the record, from suppressing '
                                   'declines before they happen to typing-pattern fraud analytics and '
                                   'self-served delinquency resolution [CB Insights — AJ5sQzobiqs @ '
                                   '00:23:28] [Paris Fintech Forum Communities — DMR2kREQ2U4 @ 00:07:02] '
                                   '[Fintech Takes — A6-aTZlGyX4 @ 00:21:23].',
                           'items': ['Decide early and suppress the offer entirely if the applicant will '
                                     'not qualify, because a post-application decline drops conversion '
                                     'odds to basically zero, with email address as the main data point '
                                     '[CB Insights — AJ5sQzobiqs @ 00:24:04]',
                                     'Mine keystroke behavior: typing speed is unique enough to identify '
                                     'and cross-match people, and deploying it last year improved fraud '
                                     'and scoring models quite significantly while staying underused '
                                     'across the industry [Paris Fintech Forum Communities — DMR2kREQ2U4 @ '
                                     '00:07:02]',
                                     'Build self-service into collections, where about 40% of delinquency '
                                     'interactions are resolved through self-served capabilities and '
                                     'post-charge-off recovery strategies run about 25% better [Fintech '
                                     'Takes — A6-aTZlGyX4 @ 00:21:23]',
                                     'Use friction instead of hard declines on soft signals, since it is '
                                     'very hard to say you were denied for having no LinkedIn account, and '
                                     'it is the crooks who tolerate the extra friction anyway '
                                     '[Philadelphia Fed — elT5llK9gHo @ 00:59:49]']},
               'sop_steps': [{'step': 1,
                              'title': 'Rebuild the file before you score it',
                              'action': 'Pull the raw bureau attributes and layer consumer-supplied '
                                        'employment and education features on top rather than consuming '
                                        'the three-digit summary.',
                              'detail': 'Keltner describes a file of over a thousand pieces of information '
                                        'compressed into a three-digit number plus a debt-to-income limit, '
                                        'then adds level of education, area of study, job type, industry, '
                                        'tenure and employer [Intrinio — iQIghFaWpYI @ 00:07:12] [Intrinio '
                                        '— iQIghFaWpYI @ 00:07:55]'},
                             {'step': 2,
                              'title': 'Put fraud elimination ahead of credit',
                              'action': 'Run identity and fraud screening as a distinct first gate using '
                                        'behavioral and device signals before any affordability model '
                                        'touches the application.',
                              'detail': 'Davis Behrens states the first step into the scoring process '
                                        'would be the fraud elimination, using customer behavioral data, '
                                        'device fingerprint and sometimes information from social profiles '
                                        'or devices [Paris Fintech Forum Communities — DMR2kREQ2U4 @ '
                                        '00:06:21]'},
                             {'step': 3,
                              'title': 'Price the full grid, then verify forward',
                              'action': 'Quote every amount against every duration at application and keep '
                                        'pulling permissioned income data after the money goes out.',
                              'detail': 'Keltner prices every loan amount by every duration at '
                                        'application, and Michelle Young requires income verification '
                                        'extending six months and twelve months past origination across '
                                        'the full lender life cycle [Intrinio — iQIghFaWpYI @ 00:09:55] '
                                        '[Fintech Takes — A6-aTZlGyX4 @ 00:09:06]'},
                             {'step': 4,
                              'title': 'Keep the credit decision inside the charter',
                              'action': 'Document that the sponsor bank sets policy, approves and owns the '
                                        'ledger of record while the fintech owns the front office only.',
                              'detail': 'Jeffrey Miller describes Cross River Bank setting credit policy, '
                                        'approving, originating and retaining loans, and CandiMentor '
                                        'states the licensed bank makes the approval decision because it '
                                        'owns the regulated account relationship [Philadelphia Fed — '
                                        'elT5llK9gHo @ 00:15:37] [CandiMentor — -F9xwREoSDA @ 00:05:24]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this trade is whether alternative data actually '
                              'underwrites or merely identifies. Colin Luce of Klarna states flatly that '
                              'most alternative-data attempts over the past six to eight years have been '
                              '"pretty unsuccessful" and that companies revert to FICO, citing Prosper '
                              'using FICO as a floor [CB Insights — AJ5sQzobiqs @ 00:16:10]; for Klarna '
                              'the data question is identification, not creditworthiness, though a FICO '
                              'still gets pulled for a $5,000 TV [CB Insights — AJ5sQzobiqs @ 00:17:18]. '
                              'Jeff Keltner of Upstart takes the opposite position, arguing the bureau '
                              'file holds over a thousand pieces of information compressed into a '
                              'three-digit number plus a debt-to-income limit, and that consumer-supplied '
                              'education, area of study, job type, tenure and employer add real lift '
                              '[Intrinio — iQIghFaWpYI @ 00:07:12]. Sean of PayPal Credit sits between '
                              'them: not "a believer of FICO," yet he concedes bureaus still matter and '
                              'are highly predictive where available, while claiming more than 65 to 70% '
                              'of the world is blind or invisible in credit-bureau reporting [CB Insights '
                              '— AJ5sQzobiqs @ 00:10:37]. Ken Rees of Elevate refuses the magic-bullet '
                              'framing entirely, warning "there\'s no sort of magic to de-risk non-prime '
                              'lending" [Philadelphia Fed — elT5llK9gHo @ 00:33:15].',
                              'The second fault line is who the invisible prime actually is, and which '
                              'file thickness you will touch. Jeffrey Miller of Marlette serves FICO 640 '
                              'with 72% homeownership and thick files, and explicitly does not serve thin '
                              'or no-file borrowers, only banking-desert invisibles [Philadelphia Fed — '
                              'elT5llK9gHo @ 00:17:27]. Jason Gross of Petal attacks from the other end, '
                              'citing 45 million US adults unscored or credit-invisible and building '
                              'cash-flow underwriting as automated analysis of the full digital financial '
                              'record while rejecting social and behavioral data [Philadelphia Fed — '
                              'elT5llK9gHo @ 00:41:25]. Kieran at Lending Club targets the "motivated '
                              'middle" — roughly one-third of the US population, nearly half of the '
                              'non-mortgage credit wallet, average FICO 720 with income about $50,000 '
                              'higher than the average US population [Fintech Takes — A6-aTZlGyX4 @ '
                              '00:03:15]. Al Goldstein\'s Avant spans FICO "556 under" to "800 850" and '
                              'reports 585 and 600 FICOs that perform like a 720 or 750, and the reverse '
                              '[Philadelphia Fed — elT5llK9gHo @ 00:53:39]. Rees closes the argument by '
                              'rejecting the binary outright: prime versus subprime is "an old world," '
                              'customers move in and out, and the real tactic is temporal underwriting '
                              '[Philadelphia Fed — elT5llK9gHo @ 01:32:43]. [Philadelphia Fed — '
                              'elT5llK9gHo @ 00:07:15]',
                              'A third disagreement is academic and it is pointed. The presenter reports '
                              'about 25% of borrowers with low credit scores would have been denied credit '
                              'had Upstart used the traditional model [Georgia State Fintech Conference — '
                              'o9l-qQy1LLU @ 00:07:08], with education moving probability of default such '
                              'that a no-college borrower needs $107,000 more income or 40 more '
                              'credit-score points to match an advanced-degree borrower [Georgia State '
                              'Fintech Conference — o9l-qQy1LLU @ 00:16:10]. Discussant Nikhil counters '
                              "that nearly one in six of Upstart's borrowers are unscored at the time of "
                              'loan origination yet excluded from the analysis [Georgia State Fintech '
                              'Conference — o9l-qQy1LLU @ 00:28:06], and that he was surprised the '
                              'area-under-the-curve analysis suggests credit scores are "about as good as '
                              'flipping a coin" when German-data literature puts credit-score AUC near 68 '
                              '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:30:19]. He also flags '
                              'a channel-selection problem: roughly 40% of Upstart loans arrive via Credit '
                              'Karma referrals and price-comparison shoppers outperform paid-ad traffic '
                              '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:31:18]. On the capital '
                              'side, Mizuho\'s Dan argues "SUBPRIME IS THE PLACE TO BE" [CNBC Television — '
                              '62WphbysQz4 @ 00:01:33], while a VC on the Philadelphia Fed panel says '
                              'subprime and low-income lenders face the most headwind plus regulatory '
                              'scrutiny [Philadelphia Fed — -oQw5262w10 @ 00:33:46].'],
               'table': {'caption': 'Competing underwriting and distribution playbooks as argued on the '
                                    'record [Fintech Takes — A6-aTZlGyX4 @ 00:03:15] and [CB Insights — '
                                    'AJ5sQzobiqs @ 00:16:10].',
                         'headers': ['Playbook',
                                     'Core Position Argued',
                                     'Stated Numbers or Mechanism',
                                     'Expert Source'],
                         'rows': [['Alt data is identification, not credit',
                                   'Reverts to FICO; alt-data attempts largely unsuccessful',
                                   'Six to eight years of attempts called pretty unsuccessful; FICO pulled '
                                   'for a $5,000 TV',
                                   '[CB Insights — AJ5sQzobiqs @ 00:16:10]'],
                                  ['Alt data is the whole edge',
                                   'Bureau file compressed into a three-digit number wastes signal',
                                   'Over a thousand pieces of information plus education, job type, '
                                   'tenure, employer',
                                   '[Intrinio — iQIghFaWpYI @ 00:07:12]'],
                                  ['Thick-file banking-desert only',
                                   'Will not serve thin or no-file borrowers at all',
                                   'FICO 640 floor, 72% homeownership, thick files only',
                                   '[Philadelphia Fed — elT5llK9gHo @ 00:17:27]'],
                                  ['Cash-flow record for the unscored',
                                   'Automated analysis of the full digital financial record',
                                   '45 million US adults unscored or credit-invisible; rejects social data',
                                   '[Philadelphia Fed — elT5llK9gHo @ 00:41:25]'],
                                  ['Motivated middle, system not model',
                                   'Credit is an entire operating system across the life cycle',
                                   'Average FICO 720, income about $50,000 higher than average US '
                                   'population',
                                   '[Fintech Takes — A6-aTZlGyX4 @ 00:03:15]'],
                                  ['Typing-pattern proprietary scoring',
                                   'Builds signal banks are assumed not to use at all',
                                   'Started using it last year; improved fraud and scoring models quite '
                                   'significantly',
                                   '[Paris Fintech Forum Communities — DMR2kREQ2U4 @ 00:07:02]']]},
               'key_metrics': [{'label': 'Low-score denial rate under the traditional model',
                                'metric': 'Low-score denial rate under the traditional model',
                                'value': 'About 25%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Share of low-credit-score borrowers who would have been denied '
                                           'had the traditional model been used.',
                                'source': '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:07:08]'},
                               {'label': 'Income needed to offset no college degree',
                                'metric': 'Income needed to offset no college degree',
                                'value': '$107,000 more income, or 40 more credit-score points',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Equivalence required to match an advanced-degree borrower's "
                                           'probability of default.',
                                'source': '[Georgia State Fintech Conference — o9l-qQy1LLU @ 00:16:10]'},
                               {'label': 'Share of the world invisible to credit bureaus',
                                'metric': 'Share of the world invisible to credit bureaus',
                                'value': 'More than 65 to 70%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "PayPal Credit's risk lead citing statistics on global "
                                           'credit-bureau reporting blindness.',
                                'source': '[CB Insights — AJ5sQzobiqs @ 00:11:58]'},
                               {'label': 'Affirm share move cited by the sell side',
                                'metric': 'Affirm share move cited by the sell side',
                                'value': 'Up 5% today, up 66% in the past year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Price action quoted while arguing the subprime-over-prime '
                                           'delinquency disconnect.',
                                'source': '[CNBC Television — 62WphbysQz4 @ 00:04:21]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most literal loss story comes from David Gens: two of his biggest '
                              'clients, close to 20% of his book at the time, failed in the same week '
                              '[Corporate Finance Institute — dYWY_d3dIiw @ 00:20:24]. The remediation was '
                              'structural, not analytical — his biggest position is now 50 basis points '
                              'across north of 10,000 loans, and the lesson he repeats is "don\'t have 20 '
                              'of your book and two clients" [Corporate Finance Institute — dYWY_d3dIiw @ '
                              '00:21:12]. He disclosed the negative number in an LP letter and more '
                              'investors added money [Corporate Finance Institute — dYWY_d3dIiw @ '
                              '00:22:01]. The pandemic produced the second operational shock: a '
                              'significant portion of the book moved onto modified payment plans via '
                              'decision trees by industry and scenario, volumes dropped to 10% of normal, '
                              'climbed to 50% of normal over the next six, seven, eight months, then '
                              'gradually resumed [Corporate Finance Institute — dYWY_d3dIiw @ 00:34:36]. '
                              'His standing warning is to price discretionary industries differently and '
                              'never assume stimulus arrives in a typical recession [Corporate Finance '
                              'Institute — dYWY_d3dIiw @ 00:35:53]. Sean of PayPal Credit frames the same '
                              'discipline as back-door risk: growing 20, 30, 40% in lending, "if it grows '
                              'like a weed it\'s probably a weed" [CB Insights — AJ5sQzobiqs @ 00:13:53].',
                              'Funding structure kills more fintech lenders than credit does. Rebecca of '
                              'Maveron warns that if you are completely relying on securitizations and the '
                              'securitization market seizes up your company will not work "because the '
                              'model is flawed" [CB Insights — AJ5sQzobiqs @ 00:04:27]. Jonah Crane cites '
                              'the 2016 Treasury white paper flagging exactly two risks — lenders untested '
                              'by a credit cycle, and funding subject to the whims of the capital markets '
                              '— then notes that six years later they still had not been through a real '
                              'credit cycle [Philadelphia Fed — -oQw5262w10 @ 00:05:23]. The alternative '
                              'he prices out is deposits: SoFi raised a billion and a half dollars in '
                              'deposits in the last quarter at 1.8%, still saving 100 basis points '
                              'relative to warehouse lines [Philadelphia Fed — -oQw5262w10 @ 00:07:45]. On '
                              'the equity side, the VC describes contagion from late stage to early stage '
                              'as "not really about small haircuts... big shave," with deals that once '
                              'printed 20x, 30x, 40x, even 100x multiples now at 5 to 10x and hovering at '
                              'the lower end [Philadelphia Fed — -oQw5262w10 @ 00:32:23]. Al Goldstein '
                              'agrees the biggest risk is capital markets, not credit [Philadelphia Fed — '
                              'elT5llK9gHo @ 01:08:44].',
                              'On the rails side, the traps are contractual and supervisory. Christopher '
                              "Dean's blunt rule is that if anyone outside the bank is making a decision "
                              'about who and how to bank someone, "that\'s consent order land don\'t do '
                              'that" [Philadelphia Fed — VXFINfsUHcg @ 00:09:48], and he mocks the era '
                              'when banks said "I can just rent out my Charter" [Philadelphia Fed — '
                              'VXFINfsUHcg @ 00:15:18]. Phil Goldfeder quantifies the enforcement wave: 40 '
                              'public enforcement actions against banks over fintech partnering since '
                              'around 2021, plus 18 rules or guidance pieces proposed or finalized in four '
                              'years [Philadelphia Fed — VXFINfsUHcg @ 00:12:05]. Amanda Swandal, a former '
                              'sponsor-bank chief risk officer, points back to the prepaid-era consent '
                              'orders at Meta Bank, Web Bank and Bancorp in 2011 and 2012, with several '
                              'million dollars spent remediating [Philadelphia Fed — VXFINfsUHcg @ '
                              '00:21:03]. The cost trap is stated as "we\'ll make it a dollar instead of '
                              '$100 dude it costs $100" [Philadelphia Fed — VXFINfsUHcg @ 00:18:28]. '
                              'CandiMentor\'s warning completes it: legal responsibility "cannot simply be '
                              'transferred by changing the logo," weak reconciliation hides incorrect '
                              'balances, and partner concentration can become a serious business risk '
                              '[CandiMentor — -F9xwREoSDA @ 00:01:44].'],
               'table': {'caption': 'Firsthand failure modes, measured consequences and the fix '
                                    'practitioners deployed [Corporate Finance Institute — dYWY_d3dIiw @ '
                                    '00:20:24] and [Philadelphia Fed — VXFINfsUHcg @ 00:12:05].',
                         'headers': ['Failure Mode',
                                     'What Actually Happened',
                                     'Fix or Economics Check Applied',
                                     'Expert Source'],
                         'rows': [['Concentration in two borrowers',
                                   'Two biggest clients, close to 20% of the book, failed in the same week',
                                   'Largest position capped at 50 basis points across north of 10,000 '
                                   'loans',
                                   '[Corporate Finance Institute — dYWY_d3dIiw @ 00:21:12]'],
                                  ['Single-channel wholesale funding',
                                   'Securitization market seizure breaks the business model itself',
                                   'Treat full securitization reliance as a flawed model, not bad timing',
                                   '[CB Insights — AJ5sQzobiqs @ 00:04:27]'],
                                  ['Warehouse cost drag on the book',
                                   'Warehouse lines priced above deposit funding for the same loans',
                                   'Raised a billion and a half in deposits at 1.8%, saving 100 basis '
                                   'points',
                                   '[Philadelphia Fed — -oQw5262w10 @ 00:07:45]'],
                                  ['Decisioning performed outside the bank',
                                   'Partner banks pulled into public enforcement over fintech programs',
                                   '40 public enforcement actions since around 2021 plus 18 rules in four '
                                   'years',
                                   '[Philadelphia Fed — VXFINfsUHcg @ 00:12:05]'],
                                  ['Untested digital origination fraud',
                                   'Online transactions can surface heavy digital fraud when unproven',
                                   "Saw 300 to 400 basis points of digital fraud if it's untested; runs 50 "
                                   'different models',
                                   '[Philadelphia Fed — elT5llK9gHo @ 00:58:54]'],
                                  ['Chasing zero credit risk',
                                   'Approval tightening pushes acquisition cost the wrong direction',
                                   "If you get to zero credit risk but CAC is skyrocketing, that's the "
                                   'wrong outcome',
                                   '[Fintech Takes — A6-aTZlGyX4 @ 00:36:04]']]},
               'key_metrics': [{'label': 'Book concentration at the point of failure',
                                'metric': 'Book concentration at the point of failure',
                                'value': 'Close to 20% of the book in two clients',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Both clients failed in the same week, forcing a hard '
                                           'position-size rule afterward.',
                                'source': '[Corporate Finance Institute — dYWY_d3dIiw @ 00:20:24]'},
                               {'label': 'Deposit funding cost versus warehouse lines',
                                'metric': 'Deposit funding cost versus warehouse lines',
                                'value': '1.8% cost, saving 100 basis points',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'A billion and a half dollars of deposits raised in a single '
                                           'quarter.',
                                'source': '[Philadelphia Fed — -oQw5262w10 @ 00:07:45]'},
                               {'label': 'Untested digital origination fraud load',
                                'metric': 'Untested digital origination fraud load',
                                'value': '300 to 400 basis points of digital fraud',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Stated as what online transactions can show when the channel '
                                           'is untested.',
                                'source': '[Philadelphia Fed — elT5llK9gHo @ 00:58:54]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Pass these checks before you originate another dollar',
                           'body': 'Every gate below is a pitfall a named operator already paid for: '
                                   'concentration failure in a single week [Corporate Finance Institute — '
                                   'dYWY_d3dIiw @ 00:20:24], charter-renting that landed banks in '
                                   'enforcement [Philadelphia Fed — VXFINfsUHcg @ 00:15:18], and recession '
                                   'loss curves that moved far beyond the average [Philadelphia Fed — '
                                   'elT5llK9gHo @ 01:05:59].',
                           'items': ['Cap single-name exposure before growth, not after: the fix was a '
                                     'biggest position of 50 basis points across north of 10,000 loans '
                                     '[Corporate Finance Institute — dYWY_d3dIiw @ 00:21:12].',
                                     'Keep decisioning inside the bank — anyone outside the bank deciding '
                                     'who and how to bank someone is "consent order land" [Philadelphia '
                                     'Fed — VXFINfsUHcg @ 00:09:48].',
                                     'Stress to the historical tail, not the mean: unsecured charge-offs '
                                     'rose about 60% in an average recession and about two hundred seventy '
                                     'percent in the Great Recession [Philadelphia Fed — elT5llK9gHo @ '
                                     '01:05:59].',
                                     'Design for repayment first — "always design a product that can be '
                                     'paid back" — and close the back door with collections and recovery '
                                     'capability [Philadelphia Fed — -oQw5262w10 @ 00:57:11].']}}],
 'pull_quote': '"one thing i learned early on in my first years in lending was always design a product '
               'that can be paid back" [Philadelphia Fed — -oQw5262w10 @ 00:57:11].',
 'diagram_id': 'diag-04',
 'action_checklist': ['Cap concentration hard: move the largest single position to 50 basis points spread '
                      'across north of 10,000 loans before scaling the book [Corporate Finance Institute — '
                      'dYWY_d3dIiw @ 00:21:12].',
                      'Replace warehouse dependence with deposits where possible — 1.8% deposit cost still '
                      'saved 100 basis points versus warehouse lines on a billion and a half raised in a '
                      'quarter [Philadelphia Fed — -oQw5262w10 @ 00:07:45].',
                      'Instrument the life cycle, not one model: run production models across '
                      'underwriting, pricing, verification, fraud and collections, with 60 production '
                      'models live at any point [Fintech Takes — A6-aTZlGyX4 @ 00:17:31].',
                      'Keep income and cash-flow verification running 6 months and 12 months past '
                      'origination instead of stopping at the decision [Fintech Takes — A6-aTZlGyX4 @ '
                      '00:09:06].',
                      'Suppress offers early rather than declining late, because a post-application '
                      'decline drops conversion odds to basically zero [CB Insights — AJ5sQzobiqs @ '
                      '00:24:04].',
                      'Underwrite for an uncertain tomorrow and play the long game in credit rather than '
                      'looking like a hero while times are good [Corporate Finance Institute — dYWY_d3dIiw '
                      '@ 00:31:22].'],
 'statutory_citations': [{'title': 'Fintech Takes — Facing Credit: Credit Underwriting as a System '
                                   '[00:17:31]',
                          'url': 'https://www.youtube.com/watch?v=A6-aTZlGyX4&t=1051s',
                          'relevance': 'Primary practitioner testimony on running credit as an operating '
                                       'system with 60 production models and over 240 custom decision '
                                       'strategies.'},
                         {'title': 'Philadelphia Fed — BaaS Unlocked: The Roles of Fintech Infrastructure '
                                   'and Middleware [00:09:48]',
                          'url': 'https://www.youtube.com/watch?v=VXFINfsUHcg&t=588s',
                          'relevance': 'Primary practitioner testimony on keeping banking decisions inside '
                                       'the bank and the enforcement exposure created by charter renting.'},
                         {'title': 'Corporate Finance Institute — Underwriting Success: FinTech, '
                                   'Entrepreneurship, and the Private Credit Landscape with David Gens '
                                   '[00:20:24]',
                          'url': 'https://www.youtube.com/watch?v=dYWY_d3dIiw&t=1224s',
                          'relevance': 'Primary practitioner testimony on a concentration-driven loss '
                                       'event and the position-sizing rebuild that followed.'},
                         {'title': 'Philadelphia Fed — Using AI to Identify the "Invisible Prime" '
                                   '[00:33:15]',
                          'url': 'https://www.youtube.com/watch?v=elT5llK9gHo&t=1995s',
                          'relevance': 'Primary practitioner testimony on non-prime underwriting limits, '
                                       'temporal underwriting and recession loss sensitivity.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '62WphbysQz4',
                       'title': 'Subprime borrowers are doing better than prime for fintech players, says '
                                'Mizuho analyst',
                       'channel': 'CNBC Television',
                       'author': 'CNBC Television',
                       'text': "I KNOW IT'S COUNTERINTUITIVE, BUT SUBPRIME IS THE PLACE TO BE.",
                       'tip': "I KNOW IT'S COUNTERINTUITIVE, BUT SUBPRIME IS THE PLACE TO BE.",
                       'timestamp': 93,
                       'timestamp_seconds': 93,
                       'timestamp_label': '[00:01:33]',
                       'url': 'https://www.youtube.com/watch?v=62WphbysQz4&t=93s',
                       'markdown': '[00:01:33](https://www.youtube.com/watch?v=62WphbysQz4&t=93s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '62WphbysQz4',
                       'title': 'Subprime borrowers are doing better than prime for fintech players, says '
                                'Mizuho analyst',
                       'channel': 'CNBC Television',
                       'author': 'CNBC Television',
                       'text': 'SO THE LOW-END CONSUMER DEPLETED THEIR SAVINGS, YOU KNOW, 6 TO 12 MONTHS '
                               'AGO AND STARTED PULLING BACK ON SPEND.',
                       'tip': 'SO THE LOW-END CONSUMER DEPLETED THEIR SAVINGS, YOU KNOW, 6 TO 12 MONTHS '
                              'AGO AND STARTED PULLING BACK ON SPEND.',
                       'timestamp': 153,
                       'timestamp_seconds': 153,
                       'timestamp_label': '[00:02:33]',
                       'url': 'https://www.youtube.com/watch?v=62WphbysQz4&t=153s',
                       'markdown': '[00:02:33](https://www.youtube.com/watch?v=62WphbysQz4&t=153s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dYWY_d3dIiw',
                       'title': 'Underwriting Success: FinTech, Entrepreneurship, and the Private Credit '
                                'Landscape with David Gens',
                       'channel': 'Corporate Finance Institute',
                       'author': 'Corporate Finance Institute',
                       'text': 'and I had two of my biggest clients which was like close to 20 of my book '
                               'at the time fail in the same week.',
                       'tip': 'and I had two of my biggest clients which was like close to 20 of my book '
                              'at the time fail in the same week.',
                       'timestamp': 1224,
                       'timestamp_seconds': 1224,
                       'timestamp_label': '[00:20:24]',
                       'url': 'https://www.youtube.com/watch?v=dYWY_d3dIiw&t=1224s',
                       'markdown': '[00:20:24](https://www.youtube.com/watch?v=dYWY_d3dIiw&t=1224s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dYWY_d3dIiw',
                       'title': 'Underwriting Success: FinTech, Entrepreneurship, and the Private Credit '
                                'Landscape with David Gens',
                       'channel': 'Corporate Finance Institute',
                       'author': 'Corporate Finance Institute',
                       'text': 'you always have to be you know underwriting for an uncertain tomorrow and '
                               'playing a long game when it comes to credit as opposed to just trying to '
                               'be brave and trying to look like a hero in times are good because '
                               "eventually you'll lose it that game.",
                       'tip': 'you always have to be you know underwriting for an uncertain tomorrow and '
                              'playing a long game when it comes to credit as opposed to just trying to be '
                              'brave and trying to look like a hero in times are good because eventually '
                              "you'll lose it that game.",
                       'timestamp': 1882,
                       'timestamp_seconds': 1882,
                       'timestamp_label': '[00:31:22]',
                       'url': 'https://www.youtube.com/watch?v=dYWY_d3dIiw&t=1882s',
                       'markdown': '[00:31:22](https://www.youtube.com/watch?v=dYWY_d3dIiw&t=1882s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'A6-aTZlGyX4',
                       'title': 'Facing Credit: Credit Underwriting as a System',
                       'channel': 'Fintech Takes',
                       'author': 'Fintech Takes',
                       'text': 'Um at any given point in time we have 60 production models in run across '
                               'underwriting pricing verification fraud uh collections um all across the '
                               'board.',
                       'tip': 'Um at any given point in time we have 60 production models in run across '
                              'underwriting pricing verification fraud uh collections um all across the '
                              'board.',
                       'timestamp': 1051,
                       'timestamp_seconds': 1051,
                       'timestamp_label': '[00:17:31]',
                       'url': 'https://www.youtube.com/watch?v=A6-aTZlGyX4&t=1051s',
                       'markdown': '[00:17:31](https://www.youtube.com/watch?v=A6-aTZlGyX4&t=1051s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'A6-aTZlGyX4',
                       'title': 'Facing Credit: Credit Underwriting as a System',
                       'channel': 'Fintech Takes',
                       'author': 'Fintech Takes',
                       'text': 'Income tends to be much higher compared to an average uh US population '
                               'about 50,000 higher.',
                       'tip': 'Income tends to be much higher compared to an average uh US population '
                              'about 50,000 higher.',
                       'timestamp': 195,
                       'timestamp_seconds': 195,
                       'timestamp_label': '[00:03:15]',
                       'url': 'https://www.youtube.com/watch?v=A6-aTZlGyX4&t=195s',
                       'markdown': '[00:03:15](https://www.youtube.com/watch?v=A6-aTZlGyX4&t=195s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'xSFVdhr_Si8',
                       'title': 'Fintech Nexus 2014: Trends In Credit Underwriting Panel',
                       'channel': 'Fintech Nexus',
                       'author': 'Fintech Nexus',
                       'text': 'did you know that it takes on average 7 years to establish a credit file '
                               'for those new to Country.',
                       'tip': 'did you know that it takes on average 7 years to establish a credit file '
                              'for those new to Country.',
                       'timestamp': 1653,
                       'timestamp_seconds': 1653,
                       'timestamp_label': '[00:27:33]',
                       'url': 'https://www.youtube.com/watch?v=xSFVdhr_Si8&t=1653s',
                       'markdown': '[00:27:33](https://www.youtube.com/watch?v=xSFVdhr_Si8&t=1653s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'xSFVdhr_Si8',
                       'title': 'Fintech Nexus 2014: Trends In Credit Underwriting Panel',
                       'channel': 'Fintech Nexus',
                       'author': 'Fintech Nexus',
                       'text': 'it would be a bad thing to base your income decisions on the number of cat '
                               'vetos a person watches.',
                       'tip': 'it would be a bad thing to base your income decisions on the number of cat '
                              'vetos a person watches.',
                       'timestamp': 2733,
                       'timestamp_seconds': 2733,
                       'timestamp_label': '[00:45:33]',
                       'url': 'https://www.youtube.com/watch?v=xSFVdhr_Si8&t=2733s',
                       'markdown': '[00:45:33](https://www.youtube.com/watch?v=xSFVdhr_Si8&t=2733s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'o9l-qQy1LLU',
                       'title': 'Invisible Primes: Fintech Lending with Alternative Data| GSU-RFS Fintech '
                                'Conference',
                       'channel': 'Georgia State Fintech Conference',
                       'author': 'Georgia State Fintech Conference',
                       'text': 'about 25 of the borrowers with low credit scores would have been denied '
                               'credit had upset use that traditional model.',
                       'tip': 'about 25 of the borrowers with low credit scores would have been denied '
                              'credit had upset use that traditional model.',
                       'timestamp': 428,
                       'timestamp_seconds': 428,
                       'timestamp_label': '[00:07:08]',
                       'url': 'https://www.youtube.com/watch?v=o9l-qQy1LLU&t=428s',
                       'markdown': '[00:07:08](https://www.youtube.com/watch?v=o9l-qQy1LLU&t=428s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'o9l-qQy1LLU',
                       'title': 'Invisible Primes: Fintech Lending with Alternative Data| GSU-RFS Fintech '
                                'Conference',
                       'channel': 'Georgia State Fintech Conference',
                       'author': 'Georgia State Fintech Conference',
                       'text': 'it appears that nearly one in six of up starts borrowers are unscored at '
                               'the time of loan origination.',
                       'tip': 'it appears that nearly one in six of up starts borrowers are unscored at '
                              'the time of loan origination.',
                       'timestamp': 1686,
                       'timestamp_seconds': 1686,
                       'timestamp_label': '[00:28:06]',
                       'url': 'https://www.youtube.com/watch?v=o9l-qQy1LLU&t=1686s',
                       'markdown': '[00:28:06](https://www.youtube.com/watch?v=o9l-qQy1LLU&t=1686s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AJ5sQzobiqs',
                       'title': 'Twilight of the Credit Cards: The Changing Face of Consumer Credit',
                       'channel': 'CB Insights',
                       'author': 'CB Insights',
                       'text': "if you're completely relying on securitizations and the securitization "
                               "Market seizes up your company's not going to work not because now is a "
                               'hard time because the model is flawed.',
                       'tip': "if you're completely relying on securitizations and the securitization "
                              "Market seizes up your company's not going to work not because now is a hard "
                              'time because the model is flawed.',
                       'timestamp': 267,
                       'timestamp_seconds': 267,
                       'timestamp_label': '[00:04:27]',
                       'url': 'https://www.youtube.com/watch?v=AJ5sQzobiqs&t=267s',
                       'markdown': '[00:04:27](https://www.youtube.com/watch?v=AJ5sQzobiqs&t=267s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AJ5sQzobiqs',
                       'title': 'Twilight of the Credit Cards: The Changing Face of Consumer Credit',
                       'channel': 'CB Insights',
                       'author': 'CB Insights',
                       'text': "an old boss of mine used to say if it if it grows like a weed it's "
                               'probably a weed.',
                       'tip': "an old boss of mine used to say if it if it grows like a weed it's probably "
                              'a weed.',
                       'timestamp': 833,
                       'timestamp_seconds': 833,
                       'timestamp_label': '[00:13:53]',
                       'url': 'https://www.youtube.com/watch?v=AJ5sQzobiqs&t=833s',
                       'markdown': '[00:13:53](https://www.youtube.com/watch?v=AJ5sQzobiqs&t=833s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DMR2kREQ2U4',
                       'title': 'From new finance to new subprime models? - Paris Fintech Forum 2018',
                       'channel': 'Paris Fintech Forum Communities',
                       'author': 'Paris Fintech Forum Communities',
                       'text': "so we've been we started using it last year and this is it improved our of "
                               'fraud and scoring models quite significantly.',
                       'tip': "so we've been we started using it last year and this is it improved our of "
                              'fraud and scoring models quite significantly.',
                       'timestamp': 422,
                       'timestamp_seconds': 422,
                       'timestamp_label': '[00:07:02]',
                       'url': 'https://www.youtube.com/watch?v=DMR2kREQ2U4&t=422s',
                       'markdown': '[00:07:02](https://www.youtube.com/watch?v=DMR2kREQ2U4&t=422s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DMR2kREQ2U4',
                       'title': 'From new finance to new subprime models? - Paris Fintech Forum 2018',
                       'channel': 'Paris Fintech Forum Communities',
                       'author': 'Paris Fintech Forum Communities',
                       'text': "we are the competition not banks we don't see banks as a direct competitor "
                               'there are three four companies like ourselves and we enjoyed that healthy '
                               'competition.',
                       'tip': "we are the competition not banks we don't see banks as a direct competitor "
                              'there are three four companies like ourselves and we enjoyed that healthy '
                              'competition.',
                       'timestamp': 476,
                       'timestamp_seconds': 476,
                       'timestamp_label': '[00:07:56]',
                       'url': 'https://www.youtube.com/watch?v=DMR2kREQ2U4&t=476s',
                       'markdown': '[00:07:56](https://www.youtube.com/watch?v=DMR2kREQ2U4&t=476s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YkJGjXeb-vc',
                       'title': 'Everything you wanted to know about consumer underwriting',
                       'channel': 'Seeking the Truv podcast',
                       'author': 'Seeking the Truv podcast',
                       'text': 'Everything you wanted to know about consumer underwriting.',
                       'tip': 'Everything you wanted to know about consumer underwriting.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=YkJGjXeb-vc&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=YkJGjXeb-vc&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-oQw5262w10',
                       'title': 'A New Chapter for Fintech Lending',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': 'they raised a billion and a half dollars in deposits in the last quarter '
                               "it cost them 1.8 percent to raise those deposits so they're paying up for "
                               "them they're still saving 100 basis points relative to their warehouse "
                               'lines so pretty compelling economics.',
                       'tip': 'they raised a billion and a half dollars in deposits in the last quarter it '
                              "cost them 1.8 percent to raise those deposits so they're paying up for them "
                              "they're still saving 100 basis points relative to their warehouse lines so "
                              'pretty compelling economics.',
                       'timestamp': 465,
                       'timestamp_seconds': 465,
                       'timestamp_label': '[00:07:45]',
                       'url': 'https://www.youtube.com/watch?v=-oQw5262w10&t=465s',
                       'markdown': '[00:07:45](https://www.youtube.com/watch?v=-oQw5262w10&t=465s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-oQw5262w10',
                       'title': 'A New Chapter for Fintech Lending',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': 'one thing i learned early on in my first years in lending was always '
                               'design a product that can be paid back.',
                       'tip': 'one thing i learned early on in my first years in lending was always design '
                              'a product that can be paid back.',
                       'timestamp': 3431,
                       'timestamp_seconds': 3431,
                       'timestamp_label': '[00:57:11]',
                       'url': 'https://www.youtube.com/watch?v=-oQw5262w10&t=3431s',
                       'markdown': '[00:57:11](https://www.youtube.com/watch?v=-oQw5262w10&t=3431s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g12XxcXMwYQ',
                       'title': 'ELI - 309 | Anil K Pinapala (Founder of Flex Salary - credit access to '
                                'non-prime customers)',
                       'channel': "Entrepreneur's Live Interviews 🎙️",
                       'author': "Entrepreneur's Live Interviews 🎙️",
                       'text': 'credit businesses are not built by burning money they are built on strong '
                               'fundamentals and strong fundamental means low npas focus on profitability.',
                       'tip': 'credit businesses are not built by burning money they are built on strong '
                              'fundamentals and strong fundamental means low npas focus on profitability.',
                       'timestamp': 416,
                       'timestamp_seconds': 416,
                       'timestamp_label': '[00:06:56]',
                       'url': 'https://www.youtube.com/watch?v=g12XxcXMwYQ&t=416s',
                       'markdown': '[00:06:56](https://www.youtube.com/watch?v=g12XxcXMwYQ&t=416s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iQIghFaWpYI',
                       'title': 'Fintech, What the Heck? | Fixing the Credit System ft. Upstart',
                       'channel': 'Intrinio',
                       'author': 'Intrinio',
                       'text': 'we need to find things that statistically predict default not that we '
                               'think indicate High you know High credit worthiness or high '
                               'trustworthiness or whatever it is.',
                       'tip': 'we need to find things that statistically predict default not that we think '
                              'indicate High you know High credit worthiness or high trustworthiness or '
                              'whatever it is.',
                       'timestamp': 1055,
                       'timestamp_seconds': 1055,
                       'timestamp_label': '[00:17:35]',
                       'url': 'https://www.youtube.com/watch?v=iQIghFaWpYI&t=1055s',
                       'markdown': '[00:17:35](https://www.youtube.com/watch?v=iQIghFaWpYI&t=1055s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'elT5llK9gHo',
                       'title': 'Using AI to Identify the “Invisible Prime” - Fintech and the New '
                                'Financial Landscape',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': 'some of our banks have fraud losses that are 100 200 basis points in their '
                               'credit card products we help them bring those losses down to 10 20 basis '
                               'points.',
                       'tip': 'some of our banks have fraud losses that are 100 200 basis points in their '
                              'credit card products we help them bring those losses down to 10 20 basis '
                              'points.',
                       'timestamp': 592,
                       'timestamp_seconds': 592,
                       'timestamp_label': '[00:09:52]',
                       'url': 'https://www.youtube.com/watch?v=elT5llK9gHo&t=592s',
                       'markdown': '[00:09:52](https://www.youtube.com/watch?v=elT5llK9gHo&t=592s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'elT5llK9gHo',
                       'title': 'Using AI to Identify the “Invisible Prime” - Fintech and the New '
                                'Financial Landscape',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': 'exactly where that customer is today and where that customer might be six '
                               'to twelve months out in the future.',
                       'tip': 'exactly where that customer is today and where that customer might be six '
                              'to twelve months out in the future.',
                       'timestamp': 5579,
                       'timestamp_seconds': 5579,
                       'timestamp_label': '[01:32:59]',
                       'url': 'https://www.youtube.com/watch?v=elT5llK9gHo&t=5579s',
                       'markdown': '[01:32:59](https://www.youtube.com/watch?v=elT5llK9gHo&t=5579s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VXFINfsUHcg',
                       'title': 'BaaS Unlocked: The Roles of Fintech Infrastructure and Middleware',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': 'I would say that if anyone outside of the bank is making a decision about '
                               'who and how to bank someone that is you should not allow that full stop '
                               "that's consent order land don't do that.",
                       'tip': 'I would say that if anyone outside of the bank is making a decision about '
                              'who and how to bank someone that is you should not allow that full stop '
                              "that's consent order land don't do that.",
                       'timestamp': 588,
                       'timestamp_seconds': 588,
                       'timestamp_label': '[00:09:48]',
                       'url': 'https://www.youtube.com/watch?v=VXFINfsUHcg&t=588s',
                       'markdown': '[00:09:48](https://www.youtube.com/watch?v=VXFINfsUHcg&t=588s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VXFINfsUHcg',
                       'title': 'BaaS Unlocked: The Roles of Fintech Infrastructure and Middleware',
                       'channel': 'Philadelphia Fed',
                       'author': 'Philadelphia Fed',
                       'text': "we'll make it a dollar instead of $100 dude it costs $100 right it's it's "
                               "expensive and if you forget that you're never going to get anywhere.",
                       'tip': "we'll make it a dollar instead of $100 dude it costs $100 right it's it's "
                              "expensive and if you forget that you're never going to get anywhere.",
                       'timestamp': 1108,
                       'timestamp_seconds': 1108,
                       'timestamp_label': '[00:18:28]',
                       'url': 'https://www.youtube.com/watch?v=VXFINfsUHcg&t=1108s',
                       'markdown': '[00:18:28](https://www.youtube.com/watch?v=VXFINfsUHcg&t=1108s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-F9xwREoSDA',
                       'title': 'Banking-as-a-Service (BaaS) Explained: How Fintech Companies Offer '
                                'Banking Services',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'Its legal responsibility cannot simply be transferred by changing the '
                               'logo.',
                       'tip': 'Its legal responsibility cannot simply be transferred by changing the logo.',
                       'timestamp': 104,
                       'timestamp_seconds': 104,
                       'timestamp_label': '[00:01:44]',
                       'url': 'https://www.youtube.com/watch?v=-F9xwREoSDA&t=104s',
                       'markdown': '[00:01:44](https://www.youtube.com/watch?v=-F9xwREoSDA&t=104s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-F9xwREoSDA',
                       'title': 'Banking-as-a-Service (BaaS) Explained: How Fintech Companies Offer '
                                'Banking Services',
                       'channel': 'CandiMentor',
                       'author': 'CandiMentor',
                       'text': 'If one bank or provider becomes unavailable, partner concentration can '
                               'become a serious business risk.',
                       'tip': 'If one bank or provider becomes unavailable, partner concentration can '
                              'become a serious business risk.',
                       'timestamp': 676,
                       'timestamp_seconds': 676,
                       'timestamp_label': '[00:11:16]',
                       'url': 'https://www.youtube.com/watch?v=-F9xwREoSDA&t=676s',
                       'markdown': '[00:11:16](https://www.youtube.com/watch?v=-F9xwREoSDA&t=676s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '33R9UXCkgyY',
                       'title': 'How does Banking as a Service work? We can explain!',
                       'channel': 'Jelvix | TECH IN 5 MINUTES',
                       'author': 'Jelvix | TECH IN 5 MINUTES',
                       'text': "sure competition can shrink Bank's customer base as Banks face the "
                               'constant danger of losing some of their market shares to better serving '
                               'non-banks.',
                       'tip': "sure competition can shrink Bank's customer base as Banks face the constant "
                              'danger of losing some of their market shares to better serving non-banks.',
                       'timestamp': 146,
                       'timestamp_seconds': 146,
                       'timestamp_label': '[00:02:26]',
                       'url': 'https://www.youtube.com/watch?v=33R9UXCkgyY&t=146s',
                       'markdown': '[00:02:26](https://www.youtube.com/watch?v=33R9UXCkgyY&t=146s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PWXZaRrQLKw',
                       'title': 'Core Banking as a Service (CBaaS) vs Banking as a Service (BaaS)',
                       'channel': 'BANCOS - Software for Banks',
                       'author': 'BANCOS - Software for Banks',
                       'text': "here's the key difference core banking as a service helps Banks run their "
                               'operations while banking as a service helps non-banks offer banking '
                               'features to their customers.',
                       'tip': "here's the key difference core banking as a service helps Banks run their "
                              'operations while banking as a service helps non-banks offer banking '
                              'features to their customers.',
                       'timestamp': 88,
                       'timestamp_seconds': 88,
                       'timestamp_label': '[00:01:28]',
                       'url': 'https://www.youtube.com/watch?v=PWXZaRrQLKw&t=88s',
                       'markdown': '[00:01:28](https://www.youtube.com/watch?v=PWXZaRrQLKw&t=88s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'}]}
