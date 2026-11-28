from __future__ import annotations

CHAPTER_3 = {'id': 'Q3',
 'chapter_id': 'Q3',
 'chapter_number': 3,
 'question_number': 3,
 'slug': 'cash-flow-and-bank-statement-underwriting-from-documents-to-decisions',
 'question_prompt': 'How do you underwrite from raw bank transactions, statements and documents when the '
                    'bureau file does not tell you enough — and how does that work for merchant advances '
                    'and small business paper?',
 'kicker': 'Q3 / THE BIG MONEY PLAYBOOKS',
 'title': 'Cash Flow and Bank Statement Underwriting, from Documents to Decisions',
 'subtitle': 'Why cash-flow underwriting is unlocking approvals, how bankers read cash flow, cash-flow '
             'data in card decisioning, Ocrolus cash-flow analytics with marketplace lenders, '
             'docs-plus-digital collection widgets, bank statement income calculators for non-QM, reading '
             'deposits, credits, NSFs and true revenue on merchant cash advance submissions, how an MCA is '
             'priced and repaid, non-conventional MSME underwriting, SMS-based verification, and '
             'AI-generated underwriting scores',
 'layout_template': 'financial_analysis',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners across consumer, mortgage, and small-business desks converge on one '
                      'point: bank transaction data, not bureau history, is where present-tense repayment '
                      'capacity actually lives. Paul Wong walks the classic banker arithmetic to a 2.43 '
                      'times debt service coverage ratio against a 1.25 bank threshold, while Edge, Lend '
                      'API, Plaid, SoFi, and Oportun operators report the same logic compressed into '
                      'sub-second decisions on permissioned bank feeds. Ocrolus and Flinks operators '
                      'report statements from 7600 unique banks, roughly 7 million credit applications in '
                      '2024, and docs-plus-digital customers seeing over a 50% increase in application '
                      'volume. MCA underwriters read the same statements street-level: minimum balance, '
                      'holdbacks, stacked positions. Disagreements run hard on AI autonomy, credential '
                      'friction, and whether SMS or spatial data belongs anywhere near a decision [Paul T. '
                      'Long — 7j70UnqB2iM @ 00:01:44] [Ocrolus — D2oebQT8pCM @ 00:05:18] [Ocrolus — '
                      'D2oebQT8pCM @ 00:04:13].',
 'key_metrics': [{'label': 'Debt service coverage ratio produced by banker cash flow math',
                  'metric': 'Debt service coverage ratio produced by banker cash flow math',
                  'value': '2.43 times against a bank look-for of 1.25',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Paul Wong of Timberland Bank divides the income number by annual debt '
                             'payments and lands on a debt service coverage ratio of two point four three '
                             'times, then states banks usually look for one point two five.',
                  'source': '[Paul T. Long — 7j70UnqB2iM @ 00:01:44]'},
                 {'label': 'Straight-through income verification lift at SoFi',
                  'metric': 'Straight-through income verification lift at SoFi',
                  'value': '30% or less four years ago, today over 70%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Aaron Welcher reports that when he started at SoFi four years ago 30% or '
                             'less of applicants processed straight through on income verification, and '
                             'today that number is over 70%.',
                  'source': '[Plaid — 5JNjWQJ9pg4 @ 00:19:58]'},
                 {'label': 'MCA holdback load on a stacked file',
                  'metric': 'MCA holdback load on a stacked file',
                  'value': '$15,000 per week, roughly $60,000 per month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The SamKSells underwriter totals the debit side of the statement and states '
                             'the merchant is paying 15,000 per week, which is like 60,000 per month, '
                             'pushing the file into four positions and high-risk territory.',
                  'source': '[SamKSells — IucMAL7rHj8 @ 00:01:58]'},
                 {'label': 'Bank statement coverage behind normalized cash flow analytics',
                  'metric': 'Bank statement coverage behind normalized cash flow analytics',
                  'value': '7600 unique banks processed in the past year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'David Snitkof of Ocrolus states they process bank statements from 7600 '
                             'unique banks in the past year and calls the figure pretty astounding.',
                  'source': '[Ocrolus — D2oebQT8pCM @ 00:05:18]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The agreement starts with a definition, not a technology. John Ulzheimer '
                              'frames cash flow underwriting as an alternative or a supplement to the '
                              'normal underwriting process, where normal means the lender pulls a credit '
                              'report and a FICO or VantageScore and then approves or denies, while the '
                              'cash flow version looks at incoming money into accounts and how it is spent '
                              '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:01:06]. He is emphatic '
                              'that this is not new, that it has been around many, many years, and that '
                              'within the past decade, 10 to 15 years or so, it became more common '
                              '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:02:19]. The Kadel Labs '
                              'pitch compresses the same thesis into a slogan a banker would recognize: '
                              'every lender checks CIBIL, but CIBIL shows the past while risk lives in the '
                              'present, and when fluctuating cash flows and incomplete data cause signals '
                              'to be missed at approval they show up later as defaults, as NPAs, and '
                              'ultimately as losses [Kadel Labs - Tech Talks & Know-how Channel — '
                              "Z_jvngyflJU @ 00:00:00]. Brian Rasheesky's Edge frames the destination "
                              'identically, aiming to assemble a clean consumer picture where it does not '
                              'matter whether they are deep subprime, subprime, or near prime because it '
                              'is still free cash flow [EDGEWISE — Y9bdl6iFLJo @ 00:22:36].',
                              'Second point of consensus: the arithmetic underneath has not changed, only '
                              'the speed. Paul Wong of Timberland Bank tells borrowers to take out the P&L '
                              'or last tax return and follow along, subtracting expenses such as rent and '
                              'salaries of five hundred thousand to reach a net income number of $80,000, '
                              'then adding back depreciation and interest expense to reach EBITDA [Paul T. '
                              'Long — 7j70UnqB2iM @ 00:00:29]. He builds the debt schedule explicitly, '
                              'noting the new debt they are coming to see him for is $500 a month and that '
                              'is $6,000 a year, then divides to a debt service coverage ratio of two '
                              'point four three times against the one point two five banks usually look '
                              'for [Paul T. Long — 7j70UnqB2iM @ 00:01:25] [Paul T. Long — 7j70UnqB2iM @ '
                              '00:02:02]. Rahul Vemulapalli of Oportun draws the same line conceptually, '
                              'observing that a traditional credit score is willingness to repay, which is '
                              'why the bank feed is doing different work [Plaid — 5JNjWQJ9pg4 @ 00:27:26]. '
                              'Aaron Welcher adds the hard floor SoFi keeps: they do not underwrite to a '
                              'zero dollar ability to pay [Plaid — 5JNjWQJ9pg4 @ 00:31:16].',
                              'Third, everyone names the same beneficiary cohort and the same gating '
                              'prerequisite. The BadCredit practitioner ranks the biggest immediate gain '
                              'as consumers with no credit bureau file or a very thin file, then the '
                              'subprime population, who unlike prime consumers with a lot of options are '
                              'more willing to go through the open banking experience, providing '
                              'credentials or the phone one time password [BadCredit Industry News — '
                              'bQaLSksj2xI @ 00:02:28] [BadCredit Industry News — bQaLSksj2xI @ 00:02:43]. '
                              'Ulzheimer agrees on targeting and warns on the price of entry: cash flow '
                              'data is not reported to the credit bureaus, so you have to give a '
                              'third-party company permission to essentially log into your bank account, '
                              'and in some scenarios hand over login credentials, username, password '
                              '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:03:41] [Tradeline Supply '
                              'Company, LLC — DKBRjAde-Kc @ 00:04:13]. Michelle Boros counters that the '
                              'appetite exists, citing a poll finding 78% of consumers comfortable sharing '
                              'their cash flow or bank data [Plaid — 5JNjWQJ9pg4 @ 00:04:43]. On the '
                              'business side the prerequisite is simply statements: the lender asks for a '
                              "few months of the business's bank statements to make sure the advance can "
                              'be repaid easily [Premier Business Capital — eJO3af0PiTU @ 00:01:06].'],
               'table': {'caption': 'Consensus positions on what the bank feed replaces, who it serves, '
                                    'and the prerequisite each practitioner names [Paul T. Long — '
                                    '7j70UnqB2iM @ 00:02:02] [BadCredit Industry News — bQaLSksj2xI @ '
                                    '00:02:43]',
                         'headers': ['Consensus Point',
                                     'What The Practitioner Actually Said',
                                     'Stated Prerequisite Or Limit',
                                     'Expert Source'],
                         'rows': [['Cash flow is a supplement, not a replacement',
                                   'Alternative or supplement to the normal pull-report-and-score process',
                                   'Not common or necessary for a three-decade-old report with fantastic '
                                   'scores',
                                   '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:02:39]'],
                                  ['Banker math still governs the answer',
                                   'Debt service coverage ratio of two point four three times on the '
                                   'worked file',
                                   'Banks usually look for one point two five before qualifying the loan',
                                   '[Paul T. Long — 7j70UnqB2iM @ 00:02:02]'],
                                  ['Thin-file and subprime cohorts capture the gain',
                                   'No file, thin file first, then the subprime population second best',
                                   'Only about one year of history or a few trade lines lenders would not '
                                   'trust much',
                                   '[BadCredit Industry News — bQaLSksj2xI @ 00:01:57]'],
                                  ['Permissioned access is the price of entry',
                                   'Consumer must let a third party essentially log into the bank account',
                                   'Cash flow data is not reported to the credit bureaus at all',
                                   '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:03:25]'],
                                  ['Ability to pay gets a hard floor',
                                   'SoFi does not underwrite to a zero dollar ability to pay on applicants',
                                   'Will not allow a two hundred dollar a month loan to zero out capacity',
                                   '[Plaid — 5JNjWQJ9pg4 @ 00:31:16]'],
                                  ['Statements are the universal small-business artifact',
                                   "Lender asks for a few months of the business's bank statements upfront",
                                   'Purpose is making sure the advance can be repaid easily, no collateral',
                                   '[Premier Business Capital — eJO3af0PiTU @ 00:01:06]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The MCA desk reads a statement in a fixed order and the numbers are blunt. '
                              'The SamKSells underwriter opens on deposits of 186k and immediately says we '
                              'do not know if it is true revenue yet, then checks minimum balance is 4,000 '
                              'implying no negative days [SamKSells — IucMAL7rHj8 @ 00:00:00]. Average '
                              'balance 22k is called a really good sign, with ending balance almost 15,000 '
                              '[SamKSells — IucMAL7rHj8 @ 00:00:14]. He then strips the credits, '
                              'dismissing an online banking transfer of $200, a Zelle of 1363, and another '
                              '$100 as non-revenue [SamKSells — IucMAL7rHj8 @ 00:00:39]. The debit side '
                              'names the competition: these are all funding companies, Samson twice, '
                              'Forward, and OnDeck at 6K, totalling 15,000 per week which is like 60,000 '
                              'per month, so now we are going into high-risk territory where we have four '
                              'positions [SamKSells — IucMAL7rHj8 @ 00:01:27] [SamKSells — IucMAL7rHj8 @ '
                              '00:01:58]. Grade: C-, with a fifth position likely only 10, 20, maybe 30K '
                              '[SamKSells — IucMAL7rHj8 @ 00:03:33].',
                              'Pricing mechanics on the funder side are stated as flat multipliers, not '
                              'APRs. Adam Grippo of Bell Tower Funding describes a tier three funder '
                              'giving terms generally in the 6 and 8 month range, funding second, third, '
                              'and fourth positions on cash flow and remittance, and notes pre-COVID a '
                              'position was considered overleveraged with greater than 15% of receivables '
                              'going toward MCA payments [Jeff Newman - AI Transformation — eD_H1vWTxKE @ '
                              '00:02:09] [Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:05:50]. He '
                              'declines deals he considers too short, saying he does not really like '
                              'giving terms so short anyway [Jeff Newman - AI Transformation — eD_H1vWTxKE '
                              '@ 00:16:01]. The Consumer Reviews breakdown puts independent research '
                              'across the category at roughly 1.1 to 1.5, works 25 grand at a factor rate '
                              'of 1.3, and stresses the cost is locked the day you sign [Consumer Reviews '
                              '— UFrj0veHEXg @ 00:02:52] [Consumer Reviews — UFrj0veHEXg @ 00:03:08] '
                              '[Consumer Reviews — UFrj0veHEXg @ 00:03:26]. Premier adds that ACH '
                              'withdrawals are now the most common way to repay, with most advances '
                              'designed to be repaid within 18 months [Premier Business Capital — '
                              'eJO3af0PiTU @ 00:01:42] [Premier Business Capital — eJO3af0PiTU @ '
                              '00:01:58].',
                              'On the document-to-decision rails, the tooling specifics are precise. Becca '
                              'Seward calls transaction tags the place where the secret sauce is born for '
                              'bank statement analytics, with tags built from statement descriptions over '
                              'ten years of operation [Ocrolus — MepiHPZNRU8 @ 00:05:31]. An amount filter '
                              'surfaces a $30,000 transfer backed out of revenue, and non-QM bank '
                              'statement loans typically run between 12 to 24 months of statements, with '
                              'the demo truncated to 5 months and a decline column triggering when income '
                              'month over month decreases by a 10% or more threshold [Ocrolus — '
                              'MepiHPZNRU8 @ 00:08:44] [Ocrolus — MepiHPZNRU8 @ 00:12:16] [Ocrolus — '
                              "MepiHPZNRU8 @ 00:16:48]. Craig McKeon's widget mechanics are equally "
                              'literal: white-labeled submission, subdomain required with wild cards not '
                              'supported, PDFs, JPEGs, PNG with a 200 megabyte limit, and code that will '
                              'not be generated until you click save [Ocrolus — PabAdK1qia4 @ 00:07:07] '
                              '[Ocrolus — PabAdK1qia4 @ 00:09:45] [Ocrolus — PabAdK1qia4 @ 00:10:05].'],
               'table': {'caption': 'Street pricing, thresholds, and tool settings exactly as spoken by '
                                    'the operators [SamKSells — IucMAL7rHj8 @ 00:01:58] [Consumer Reviews '
                                    '— UFrj0veHEXg @ 00:03:08]',
                         'headers': ['Mechanic Or Setting',
                                     'Exact Figure Or Rule Spoken',
                                     'Operator Use Of That Number',
                                     'Expert Source'],
                         'rows': [['Statement health screen on an MCA file',
                                   'Minimum balance 4,000 and average balance 22k on the account',
                                   'No negative days signal plus merchant keeps money in the account',
                                   '[SamKSells — IucMAL7rHj8 @ 00:00:14]'],
                                  ['Holdback stress test before a new position',
                                   '15,000 per week, which is like 60,000 per month of remittance',
                                   'Four positions already in place, so file graded into high-risk '
                                   'territory',
                                   '[SamKSells — IucMAL7rHj8 @ 00:01:58]'],
                                  ['Overleverage threshold used by the funder',
                                   'Greater than 15% of receivables going toward payment of MCAs',
                                   'Pre-COVID line for calling a merchant position overleveraged',
                                   '[Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:05:50]'],
                                  ['Factor rate pricing math shown to a merchant',
                                   'Roughly 1.1 to 1.5 range, with 25 grand taken at a factor rate of 1.3',
                                   'Converts the advance into a flat dollar cost locked at signing',
                                   '[Consumer Reviews — UFrj0veHEXg @ 00:03:08]'],
                                  ['Non-QM bank statement income window',
                                   'Typically between 12 to 24 months of statements per program',
                                   'Feeds the expense factor and ownership inputs on the calculator',
                                   '[Ocrolus — MepiHPZNRU8 @ 00:12:16]'],
                                  ['Declining income flag inside the calculator',
                                   'Income decreasing month over month by a 10% or more threshold',
                                   'Decline column represents the total so reviewers see erosion fast',
                                   '[Ocrolus — MepiHPZNRU8 @ 00:16:48]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Desks Do That The Slide Decks Skip',
                           'body': 'These are the moves operators volunteered as the difference between a '
                                   'clean pull and a burned file: strip the credits before believing '
                                   'revenue, call the incumbent funders for balances, and automate only '
                                   'the portion of the book the data says is safe [SamKSells — IucMAL7rHj8 '
                                   '@ 00:00:39] [Ocrolus — D2oebQT8pCM @ 00:23:25].',
                           'items': ['Do not count an online banking transfer of $200, a Zelle of 1363, or '
                                     'another $100 as revenue; the underwriter warns usually there are a '
                                     'lot of online transfers and you have to find out if that is actually '
                                     'revenue [SamKSells — IucMAL7rHj8 @ 00:00:55].',
                                     'Rescue a stacked file by calling for payoffs rather than declining '
                                     'it, as the underwriter does when he says OnDeck has got a balance of '
                                     '1 grand to prove the real holdback is lower [SamKSells — IucMAL7rHj8 '
                                     '@ 00:04:13].',
                                     'Automate the safe portion of the book and reserve rigorous review '
                                     'for the slice carrying signals and warnings, which the Ocrolus '
                                     'operator sizes as roughly 90% automated against about 10% flagged '
                                     '[Ocrolus — D2oebQT8pCM @ 00:23:25].',
                                     'Run the amount search operators, equals, greater than, less than, to '
                                     'hunt undisclosed debts, the way the mortgage product lead uses a '
                                     '1,500 rent search to surface obligations the file never declared '
                                     '[Ocrolus — MepiHPZNRU8 @ 00:26:36].']},
               'sop_steps': [{'step': 1,
                              'title': 'Collect the statements through a channel the applicant will '
                                       'actually finish',
                              'action': 'Offer connection choice and a white-labeled uploader at the top '
                                        'of funnel',
                              'detail': 'Give users a choice of connection method after bank selection and '
                                        'customize how many statements are collected in one experience, '
                                        'because the operator sees as high as 20% of people putting in '
                                        'their wrong credentials [Ocrolus — D2oebQT8pCM @ 00:08:06]; the '
                                        'uploader supports PDFs, JPEGs, PNG with a 200 megabyte limit '
                                        '[Ocrolus — PabAdK1qia4 @ 00:09:45].'},
                             {'step': 2,
                              'title': 'Normalize every institution into one schema',
                              'action': 'Decode varied statement formats into a common structured output',
                              'detail': 'Statements arrive as PDFs whose formats differ between two banks '
                                        'in line spacings and header names, which is why ML and AI are '
                                        'used to decode statements [FinTech Logix — gl0cE0ir42s @ '
                                        '00:01:55]; the processing side normalizes statements from 7600 '
                                        'unique banks into the same schema as open banking [Ocrolus — '
                                        'D2oebQT8pCM @ 00:05:18].'},
                             {'step': 3,
                              'title': 'Classify transactions and back out the non-revenue',
                              'action': 'Apply tags, revenue formulas, and bulk exclusions before any '
                                        'ratio is computed',
                              'detail': 'Transaction tags are where the secret sauce is born, built from '
                                        'statement descriptions over ten years of operation [Ocrolus — '
                                        'MepiHPZNRU8 @ 00:05:31], and the amount filter is used to catch '
                                        'items such as a $30,000 transfer that gets backed out of revenue '
                                        '[Ocrolus — MepiHPZNRU8 @ 00:08:44]; on MCA files the same '
                                        'discipline dismisses transfers and Zelle credits as non-revenue '
                                        '[SamKSells — IucMAL7rHj8 @ 00:00:39].'},
                             {'step': 4,
                              'title': 'Compute capacity, then decide at machine speed',
                              'action': 'Run coverage math, score, and return the decision inside the '
                                        'application session',
                              'detail': 'Divide income by debt payments for a debt service coverage ratio '
                                        'of two point four three times against the one point two five '
                                        'banks usually look for [Paul T. Long — 7j70UnqB2iM @ 00:02:02]; '
                                        'orchestration operators return the decision within two to three '
                                        'hundred milliseconds if not two to three seconds [EDGEWISE — '
                                        'Y9bdl6iFLJo @ 00:27:25] because retailers want 85 to 90% '
                                        'approval, instantly [EDGEWISE — Y9bdl6iFLJo @ 00:28:56].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is whether bank transaction data can carry a decision by '
                              'itself. The FinTech Logix presenter is blunt that it cannot: '
                              'device-resident financial SMS is "still taken as an alternated data for '
                              'underwriting and not the primary source" [FinTech Logix — 13p4KmXXtQ0 @ '
                              '00:09:40], because "all this is good if customers SMS is there in the '
                              'mobile device right" [FinTech Logix — 13p4KmXXtQ0 @ 00:09:15]. Timothy Lee '
                              'at Lend API argues the opposite for small tickets: when he is "offering a '
                              '$500, you know, $1,200 kind of a short-term credit" he does not need seven '
                              'years of bureau depth [EDGEWISE — Y9bdl6iFLJo @ 00:25:20], and he points at '
                              'the legacy flow\'s arithmetic — "if you work on imperfect data 30% of '
                              'people is going to get declined another 20% is going to be in the review '
                              'status," while retailers "want 85 90% approval" instantly [EDGEWISE — '
                              'Y9bdl6iFLJo @ 00:28:56]. John Ulzheimer lands in the middle, calling cash '
                              'flow underwriting "an alternative or a supplement to the normal '
                              'underwriting process" [Tradeline Supply Company, LLC — DKBRjAde-Kc @ '
                              '00:01:06]. Kadel Labs pushes the hardest product line, selling a layer '
                              'because "CIBIL shows the past, but risk lives in the present" and leading '
                              'lenders "don\'t rely on CIBIL alone" [Kadel Labs - Tech Talks & Know-how '
                              'Channel — Z_jvngyflJU @ 00:00:25].',
                              'Segment targeting also splits the room. The BadCredit practitioner ranks '
                              'the gain explicitly — "no file thin file and then the second best I would '
                              'say is the supreme uh population" — and explains why subprime converts: '
                              '"the subprime consumers they unlike the prime consumers that have a lot of '
                              'options they are more willing to go through that you know open banking '
                              'experience you provide the credentials or the phone one time password" '
                              '[BadCredit Industry News — bQaLSksj2xI @ 00:02:43], [BadCredit Industry '
                              'News — bQaLSksj2xI @ 00:02:28]. Ulzheimer agrees on the thin-file use case '
                              'but draws a hard exclusion: someone with "a three-decade-old credit report '
                              'and fantastic credit scores does not need a lender to look at their cash '
                              'flow" [Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:02:39]. Vincent '
                              'Zang at Bravian reframes it as pricing rather than population, insisting '
                              'free cash flow reads the same regardless of tier — "It doesn\'t matter '
                              'whether they are deep subprime, subprime, nearpow is still free cash flow" '
                              '[EDGEWISE — Y9bdl6iFLJo @ 00:22:36] — and that "more information creates '
                              'more accurate risk pricing" [EDGEWISE — Y9bdl6iFLJo @ 00:44:49]. Michelle '
                              'Boros at Plaid attacks the opposite end, arguing document friction "is '
                              'disingenuous and it actually creates adverse selection" [Plaid — '
                              '5JNjWQJ9pg4 @ 00:11:10].',
                              "On automation depth, Plaid's panel openly refuses what the vendors sell. "
                              'Aaron Welcher and Rahul Vemulapalli both reject AI for the decision itself '
                              '— Welcher saying "I would agree with Rahul 100%" and grounding it in the '
                              'fact that "it\'s a highly highly highly regulated industry" [Plaid — '
                              '5JNjWQJ9pg4 @ 00:23:13] — yet SoFi still moved straight-through income '
                              'verification from "30% or less" four years ago to "over 70%" today [Plaid — '
                              '5JNjWQJ9pg4 @ 00:19:58]. Adam Grippo at Bell Tower Funding went the other '
                              'direction in merchant cash advance: "Now it\'s mostly AI" [Jeff Newman - AI '
                              'Transformation — eD_H1vWTxKE @ 00:19:51]. David Snitkof at Ocrolus holds a '
                              'hybrid line, automating "the safe" portion while routing signal-bearing '
                              'files to rigorous review, and notes the CFPB deadline for the smallest '
                              'banks "was in 2030" so documents are not disappearing [Ocrolus — '
                              "D2oebQT8pCM @ 00:10:34]. Lendio's practitioner says the dynamic-data "
                              'upgrade was worth forcing on partners after years of "just provide a PDF of '
                              'a bank statement and pass that onward to lenders" [Ocrolus — QQfu4_tvFBI @ '
                              '00:00:46].'],
               'table': {'caption': 'Competing playbooks on how far bank transaction data is allowed to '
                                    'drive the decision [EDGEWISE — Y9bdl6iFLJo @ 00:28:56]',
                         'headers': ['Playbook',
                                     'Core Position',
                                     'Stated Trigger Or Number',
                                     'Expert Source'],
                         'rows': [['Cash flow as sole input for small tickets',
                                   'Skip deep bureau history on short-term paper',
                                   'Offering a $500 to $1,200 short-term credit line',
                                   '[EDGEWISE — Y9bdl6iFLJo @ 00:25:20]'],
                                  ['Alternate data only, bureau stays primary',
                                   'Financial SMS enriches but never decides alone',
                                   'Window analysis across last three, six or nine months',
                                   '[FinTech Logix — 13p4KmXXtQ0 @ 00:03:28]'],
                                  ['Supplement for thin and new-to-credit files',
                                   'Fantastic long-file scores need no cash flow look',
                                   'Became more common within the past decade, 10 to 15 years',
                                   '[Tradeline Supply Company, LLC — DKBRjAde-Kc @ 00:02:19]'],
                                  ['Open banking first, documents as fallback',
                                   'Document chasing creates adverse selection against you',
                                   '78% of consumers comfortable sharing cash flow data',
                                   '[Plaid — 5JNjWQJ9pg4 @ 00:04:43]'],
                                  ['Hybrid docs plus digital for a long horizon',
                                   'Normalize scraped statements into open banking schema',
                                   'Bank statements processed from 7600 unique banks',
                                   '[Ocrolus — D2oebQT8pCM @ 00:05:18]'],
                                  ['Score every file before approval using behavior',
                                   'Rule-based engine plus AI-native layer on existing origination',
                                   'Reads cash flow patterns and checks data quality',
                                   '[Kadel Labs - Tech Talks & Know-how Channel — Z_jvngyflJU @ '
                                   '00:00:45]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most concrete failure mode is a merchant already drowning in positions '
                              'that still reads like a win. SamKSells walks a file showing deposits with a '
                              'minimum balance of "4,000" and an average balance of "22k, that\'s a really '
                              'good sign" [SamKSells — IucMAL7rHj8 @ 00:00:14], then pulls the debits and '
                              'finds funder names: "These are all funding companies" [SamKSells — '
                              'IucMAL7rHj8 @ 00:01:27]. The economics check lands immediately — "He\'s '
                              'paying 15,000 per week, which is like 60,000 per month" — so "now we\'re '
                              'kind of going into high-risk territory where we have four positions" '
                              '[SamKSells — IucMAL7rHj8 @ 00:01:58], [SamKSells — IucMAL7rHj8 @ 00:02:14]. '
                              'He grades the file "a C- minus" and notes the merchant "is absolutely '
                              'getting smoked every single week" [SamKSells — IucMAL7rHj8 @ 00:03:33], '
                              '[SamKSells — IucMAL7rHj8 @ 00:03:45]. Adam Grippo sets the historical bar '
                              'that explains the grade: "generally we would consider a position to be '
                              'overleveraged if they had greater than 15% of their receivables going '
                              'towards the payment of MCAs" [Jeff Newman - AI Transformation — eD_H1vWTxKE '
                              '@ 00:05:50], and he declines on term shape too — "I\'ll just decline the '
                              'deal because I I don\'t really like giving terms so short anyway" [Jeff '
                              'Newman - AI Transformation — eD_H1vWTxKE @ 00:16:01].',
                              'Funders themselves are the second casualty class. Grippo has watched the '
                              'body count: "I\'ve seen probably over 100 funders die in over the course of '
                              'my career from overleveraging themselves" [Jeff Newman - AI Transformation '
                              '— eD_H1vWTxKE @ 00:27:21], and his forward ask is structural — "by the end '
                              "of 2026, I would like to see a world really where there's no more 80-day or "
                              'less deals" [Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:29:18]. On '
                              'the borrower side, the Consumer Reviews breakdown prices the trap '
                              'precisely: at "25 grand out at a factor rate of 1.3" the obligation is '
                              'fixed because "the cost is locked the day you sign" [Consumer Reviews — '
                              'UFrj0veHEXg @ 00:03:08], [Consumer Reviews — UFrj0veHEXg @ 00:03:26], with '
                              'the category multiplier "roughly 1.1 to 1.5" [Consumer Reviews — '
                              'UFrj0veHEXg @ 00:02:52]. Premier Business Capital frames the same '
                              'instrument from the sell side, noting "most merchant cash advances are '
                              'designed to be repaid within 18 months" and that the lender "asks for a few '
                              "months of the business's bank statements this is to make sure that the "
                              'advance can be repaid easily" [Premier Business Capital — eJO3af0PiTU @ '
                              '00:01:58], [Premier Business Capital — eJO3af0PiTU @ 00:01:06].',
                              'Document and data plumbing produces its own losses. Eric at Flinks reports '
                              'that "as high as numbers as 20% of uh people are putting in their wrong '
                              'credentials" [Ocrolus — D2oebQT8pCM @ 00:08:06], and Snitkof treats '
                              'manipulation as permanent: "fraud is an unfortunately reality of lending '
                              "when you're in the business of making Capital available someone will try to "
                              'steal that" and "I just think fraud is an arms race" [Ocrolus — D2oebQT8pCM '
                              '@ 00:21:33], [Ocrolus — D2oebQT8pCM @ 00:22:55]. Becca Seward shows the '
                              'revenue-inflation trap inside statements, surfacing "this transfer which '
                              'was a $30,000 transfer" that had to be backed out [Ocrolus — MepiHPZNRU8 @ '
                              '00:08:44], and sets the decline tripwire: "if income month over month is '
                              'decreasing by a 10% or more threshold, this decline column here will '
                              'represent that total" [Ocrolus — MepiHPZNRU8 @ 00:16:48]. Craig McKeon '
                              'flags the widget-side gotchas — "wild cards are not supported" on allowed '
                              'URLs, and generated code "will not be generated until you click save" '
                              '[Ocrolus — PabAdK1qia4 @ 00:07:07], [Ocrolus — PabAdK1qia4 @ 00:10:05].'],
               'table': {'caption': 'Firsthand traps and the economics check each practitioner ran against '
                                    'it [SamKSells — IucMAL7rHj8 @ 00:01:58]',
                         'headers': ['Failure Mode',
                                     'How It Surfaced',
                                     'Practitioner Check Or Threshold',
                                     'Expert Source'],
                         'rows': [['Healthy balances masking stacked positions',
                                   'Debits showed multiple named funding companies',
                                   'Paying 15,000 per week, about 60,000 per month',
                                   '[SamKSells — IucMAL7rHj8 @ 00:01:58]'],
                                  ['Overleveraged receivables across advances',
                                   'Pre-COVID files loaded past the house limit',
                                   'Greater than 15% of receivables going to MCA payments',
                                   '[Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:05:50]'],
                                  ['Funder insolvency from own overleverage',
                                   'Shops wrote too aggressively and stopped funding',
                                   'Over 100 funders died across his career',
                                   '[Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:27:21],'],
                                  ['Internal transfers inflating stated revenue',
                                   'Amount filter surfaced an outsized credit entry',
                                   'A $30,000 transfer backed out of revenue',
                                   '[Ocrolus — MepiHPZNRU8 @ 00:08:44]'],
                                  ['Applicants failing the bank credential step',
                                   'Connection attempts collapsed at login screens',
                                   'As high as 20% enter their wrong credentials',
                                   '[Ocrolus — D2oebQT8pCM @ 00:08:06]'],
                                  ['Legacy flow bleeding approvable applicants',
                                   'Imperfect data forced declines and manual review',
                                   '30% declined plus another 20% in review status',
                                   '[EDGEWISE — Y9bdl6iFLJo @ 00:28:56]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Gate Every File On These Practitioner-Reported Tripwires',
                           'body': 'Before a position or a line goes out, run the checks these operators '
                                   'ran after getting burned: holdback math, transfer scrubbing, '
                                   'credential drop-off, and term length [SamKSells — IucMAL7rHj8 @ '
                                   '00:02:14], [Jeff Newman - AI Transformation — eD_H1vWTxKE @ 00:16:01].',
                           'items': ['Count funder debits before trusting deposits; four positions already '
                                     'puts the file in high-risk territory [SamKSells — IucMAL7rHj8 @ '
                                     '00:02:14].',
                                     'Back out non-revenue credits such as a $30,000 transfer before any '
                                     'revenue formula runs [Ocrolus — MepiHPZNRU8 @ 00:08:44].',
                                     'Flag any borrower whose income is decreasing by a 10% or more '
                                     'threshold month over month [Ocrolus — MepiHPZNRU8 @ 00:16:48].',
                                     'Expect fraud as an arms race and staff a reviewer for edited or '
                                     're-dated statements [Ocrolus — D2oebQT8pCM @ 00:22:55].']}}],
 'pull_quote': "He's paying 15,000 per week, which is like 60,000 per month [SamKSells — IucMAL7rHj8 @ "
               '00:01:58].',
 'diagram_id': 'diag-03',
 'action_checklist': ['Open the statement on credits first and confirm whether online transfers are '
                      'actually revenue before grading the file [SamKSells — IucMAL7rHj8 @ 00:00:55].',
                      'Rebuild the debt schedule and divide income by debt payments to get a debt service '
                      'coverage ratio, against the 1.25 banks usually look for [Paul T. Long — 7j70UnqB2iM '
                      '@ 00:02:02].',
                      'Decline short-duration paper outright rather than stretching remittance, as the '
                      'funder does with terms he considers too short [Jeff Newman - AI Transformation — '
                      'eD_H1vWTxKE @ 00:16:01].',
                      'Give applicants a choice of connection method and reuse the active token so repeat '
                      'users skip username and password re-entry [Plaid — 5JNjWQJ9pg4 @ 00:07:22].',
                      'Set the revenue formula at org level to exclude internal transfers, then '
                      'bulk-exclude by tag or counterparty [Ocrolus — MepiHPZNRU8 @ 00:08:44].',
                      'Pull at least 60 days of transactions for program eligibility, and 12 to 24 months '
                      'for bank statement loan files [Ocrolus — MepiHPZNRU8 @ 00:26:36]. [Ocrolus — '
                      'MepiHPZNRU8 @ 00:12:16]'],
 'statutory_citations': [{'title': 'EDGEWISE — Cash Flow Underwriting Explained: How Bank Transaction Data '
                                   'Is Transforming Consumer Lending [00:28:56]',
                          'url': 'https://www.youtube.com/watch?v=Y9bdl6iFLJo&t=1736s',
                          'relevance': 'Primary practitioner testimony on decline and review rates '
                                       'produced by imperfect underwriting data versus retailer approval '
                                       'expectations.'},
                         {'title': 'SamKSells — Merchant Cash Advance Underwriting: How to Analyze Bank '
                                   'Statements [00:01:58]',
                          'url': 'https://www.youtube.com/watch?v=IucMAL7rHj8&t=118s',
                          'relevance': 'Primary practitioner testimony on reading funder debits and weekly '
                                       'holdback to grade a stacked merchant file.'},
                         {'title': 'Jeff Newman - AI Transformation — Merchant Cash Advances Explained | '
                                   'Growing Threat or Opportunity? [00:05:50]',
                          'url': 'https://www.youtube.com/watch?v=eD_H1vWTxKE&t=350s',
                          'relevance': 'Primary practitioner testimony on receivables-based overleverage '
                                       'thresholds and funder failure rates.'},
                         {'title': 'Ocrolus — Inside the new Ocrolus bank statement income calculator for '
                                   'non-QM lenders [00:16:48]',
                          'url': 'https://www.youtube.com/watch?v=MepiHPZNRU8&t=1008s',
                          'relevance': 'Primary practitioner testimony on declining-income flags and '
                                       'transaction exclusion mechanics in statement income calculation.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Y9bdl6iFLJo',
                       'title': 'Cash Flow Underwriting Explained: How Bank Transaction Data Is '
                                'Transforming Consumer Lending',
                       'channel': 'EDGEWISE',
                       'author': 'EDGEWISE',
                       'text': "It doesn't matter whether they are deep subprime, subprime, nearpow is "
                               'still free cash flow.',
                       'tip': "It doesn't matter whether they are deep subprime, subprime, nearpow is "
                              'still free cash flow.',
                       'timestamp': 1356,
                       'timestamp_seconds': 1356,
                       'timestamp_label': '[00:22:36]',
                       'url': 'https://www.youtube.com/watch?v=Y9bdl6iFLJo&t=1356s',
                       'markdown': '[00:22:36](https://www.youtube.com/watch?v=Y9bdl6iFLJo&t=1356s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Y9bdl6iFLJo',
                       'title': 'Cash Flow Underwriting Explained: How Bank Transaction Data Is '
                                'Transforming Consumer Lending',
                       'channel': 'EDGEWISE',
                       'author': 'EDGEWISE',
                       'text': "That is the only thing I need to do because I'm offering a $500, you know, "
                               '$1,200 kind of a short-term credit.',
                       'tip': "That is the only thing I need to do because I'm offering a $500, you know, "
                              '$1,200 kind of a short-term credit.',
                       'timestamp': 1520,
                       'timestamp_seconds': 1520,
                       'timestamp_label': '[00:25:20]',
                       'url': 'https://www.youtube.com/watch?v=Y9bdl6iFLJo&t=1520s',
                       'markdown': '[00:25:20](https://www.youtube.com/watch?v=Y9bdl6iFLJo&t=1520s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bQaLSksj2xI',
                       'title': "Going With The Flow: The Lending Shift That's Unlocking More Loan "
                                'Approvals',
                       'channel': 'BadCredit Industry News',
                       'author': 'BadCredit Industry News',
                       'text': 'a lot of reason is also you know the subprime consumers they unlike the '
                               'prime consumers that have a lot of options they are more willing to go '
                               'through that you know open banking experience you provide the credentials '
                               'or the phone one time password that I just mentioned.',
                       'tip': 'a lot of reason is also you know the subprime consumers they unlike the '
                              'prime consumers that have a lot of options they are more willing to go '
                              'through that you know open banking experience you provide the credentials '
                              'or the phone one time password that I just mentioned.',
                       'timestamp': 148,
                       'timestamp_seconds': 148,
                       'timestamp_label': '[00:02:28]',
                       'url': 'https://www.youtube.com/watch?v=bQaLSksj2xI&t=148s',
                       'markdown': '[00:02:28](https://www.youtube.com/watch?v=bQaLSksj2xI&t=148s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bQaLSksj2xI',
                       'title': "Going With The Flow: The Lending Shift That's Unlocking More Loan "
                                'Approvals',
                       'channel': 'BadCredit Industry News',
                       'author': 'BadCredit Industry News',
                       'text': "but for the bank transaction data it's kind of a standardization haven't "
                               "been haven't been built yet you know so in that regards that's why we're "
                               'definitely still in the early stage.',
                       'tip': "but for the bank transaction data it's kind of a standardization haven't "
                              "been haven't been built yet you know so in that regards that's why we're "
                              'definitely still in the early stage.',
                       'timestamp': 217,
                       'timestamp_seconds': 217,
                       'timestamp_label': '[00:03:37]',
                       'url': 'https://www.youtube.com/watch?v=bQaLSksj2xI&t=217s',
                       'markdown': '[00:03:37](https://www.youtube.com/watch?v=bQaLSksj2xI&t=217s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7j70UnqB2iM',
                       'title': 'Quick Tips: How Business Bankers look at Cash flow when underwriting a '
                                'loan',
                       'channel': 'Paul T. Long',
                       'author': 'Paul T. Long',
                       'text': 'and banks usually look for one point two five so from an underwriting '
                               "standpoint this business would actually be qualified for a loan and we'd "
                               'be able to help.',
                       'tip': 'and banks usually look for one point two five so from an underwriting '
                              "standpoint this business would actually be qualified for a loan and we'd be "
                              'able to help.',
                       'timestamp': 122,
                       'timestamp_seconds': 122,
                       'timestamp_label': '[00:02:02]',
                       'url': 'https://www.youtube.com/watch?v=7j70UnqB2iM&t=122s',
                       'markdown': '[00:02:02](https://www.youtube.com/watch?v=7j70UnqB2iM&t=122s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7j70UnqB2iM',
                       'title': 'Quick Tips: How Business Bankers look at Cash flow when underwriting a '
                                'loan',
                       'channel': 'Paul T. Long',
                       'author': 'Paul T. Long',
                       'text': "the new debt that they're coming to see me for is $500 a month and that's "
                               '$6,000 a year.',
                       'tip': "the new debt that they're coming to see me for is $500 a month and that's "
                              '$6,000 a year.',
                       'timestamp': 85,
                       'timestamp_seconds': 85,
                       'timestamp_label': '[00:01:25]',
                       'url': 'https://www.youtube.com/watch?v=7j70UnqB2iM&t=85s',
                       'markdown': '[00:01:25](https://www.youtube.com/watch?v=7j70UnqB2iM&t=85s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DKBRjAde-Kc',
                       'title': 'Cash-flow Underwriting for Credit Cards: Can It Help You?',
                       'channel': 'Tradeline Supply Company, LLC',
                       'author': 'Tradeline Supply Company, LLC',
                       'text': 'But, within the past decade, 10 to 15 years or so, cash flow underwriting '
                               'has become more common.',
                       'tip': 'But, within the past decade, 10 to 15 years or so, cash flow underwriting '
                              'has become more common.',
                       'timestamp': 139,
                       'timestamp_seconds': 139,
                       'timestamp_label': '[00:02:19]',
                       'url': 'https://www.youtube.com/watch?v=DKBRjAde-Kc&t=139s',
                       'markdown': '[00:02:19](https://www.youtube.com/watch?v=DKBRjAde-Kc&t=139s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DKBRjAde-Kc',
                       'title': 'Cash-flow Underwriting for Credit Cards: Can It Help You?',
                       'channel': 'Tradeline Supply Company, LLC',
                       'author': 'Tradeline Supply Company, LLC',
                       'text': 'You have to give this third-party company permission to essentially log '
                               'into your bank account.',
                       'tip': 'You have to give this third-party company permission to essentially log '
                              'into your bank account.',
                       'timestamp': 221,
                       'timestamp_seconds': 221,
                       'timestamp_label': '[00:03:41]',
                       'url': 'https://www.youtube.com/watch?v=DKBRjAde-Kc&t=221s',
                       'markdown': '[00:03:41](https://www.youtube.com/watch?v=DKBRjAde-Kc&t=221s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5JNjWQJ9pg4',
                       'title': 'Tech Talk: Lending smarter with cash flow data ft. SoFi & Oportun',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'when I started at SoFi 4 years ago, 30% or less of our applicants actually '
                               'were processed straight through from an income verification perspective.',
                       'tip': 'when I started at SoFi 4 years ago, 30% or less of our applicants actually '
                              'were processed straight through from an income verification perspective.',
                       'timestamp': 1198,
                       'timestamp_seconds': 1198,
                       'timestamp_label': '[00:19:58]',
                       'url': 'https://www.youtube.com/watch?v=5JNjWQJ9pg4&t=1198s',
                       'markdown': '[00:19:58](https://www.youtube.com/watch?v=5JNjWQJ9pg4&t=1198s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5JNjWQJ9pg4',
                       'title': 'Tech Talk: Lending smarter with cash flow data ft. SoFi & Oportun',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'That actually that level of friction actually is disingenuous and it '
                               'actually creates adverse selection.',
                       'tip': 'That actually that level of friction actually is disingenuous and it '
                              'actually creates adverse selection.',
                       'timestamp': 670,
                       'timestamp_seconds': 670,
                       'timestamp_label': '[00:11:10]',
                       'url': 'https://www.youtube.com/watch?v=5JNjWQJ9pg4&t=670s',
                       'markdown': '[00:11:10](https://www.youtube.com/watch?v=5JNjWQJ9pg4&t=670s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '13p4KmXXtQ0',
                       'title': 'Digital Loan Underwriting using SMS || Lending Transformation #digital '
                                '#lending #fintech #technology',
                       'channel': 'FinTech Logix',
                       'author': 'FinTech Logix',
                       'text': 'that is why this is still taken as an alternated data for underwriting and '
                               'not the primary source.',
                       'tip': 'that is why this is still taken as an alternated data for underwriting and '
                              'not the primary source.',
                       'timestamp': 580,
                       'timestamp_seconds': 580,
                       'timestamp_label': '[00:09:40]',
                       'url': 'https://www.youtube.com/watch?v=13p4KmXXtQ0&t=580s',
                       'markdown': '[00:09:40](https://www.youtube.com/watch?v=13p4KmXXtQ0&t=580s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Z_jvngyflJU',
                       'title': 'UltraBanker LWS | AI-Powered Loan Underwriting Score for Smarter Lending',
                       'channel': 'Kadel Labs - Tech Talks & Know-how Channel',
                       'author': 'Kadel Labs - Tech Talks & Know-how Channel',
                       'text': 'Not just credit score, it understands behavior, it checks data quality, it '
                               'reads cash flow patterns.',
                       'tip': 'Not just credit score, it understands behavior, it checks data quality, it '
                              'reads cash flow patterns.',
                       'timestamp': 45,
                       'timestamp_seconds': 45,
                       'timestamp_label': '[00:00:45]',
                       'url': 'https://www.youtube.com/watch?v=Z_jvngyflJU&t=45s',
                       'markdown': '[00:00:45](https://www.youtube.com/watch?v=Z_jvngyflJU&t=45s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gl0cE0ir42s',
                       'title': 'Smart Underwriting for MSME Lending || Non-conventional Underwriting',
                       'channel': 'FinTech Logix',
                       'author': 'FinTech Logix',
                       'text': 'but you have to understand that this data is very limited and most of our '
                               'msmes are NTC or new to credit.',
                       'tip': 'but you have to understand that this data is very limited and most of our '
                              'msmes are NTC or new to credit.',
                       'timestamp': 344,
                       'timestamp_seconds': 344,
                       'timestamp_label': '[00:05:44]',
                       'url': 'https://www.youtube.com/watch?v=gl0cE0ir42s&t=344s',
                       'markdown': '[00:05:44](https://www.youtube.com/watch?v=gl0cE0ir42s&t=344s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'QQfu4_tvFBI',
                       'title': 'Lendio and 75+ lender partners streamline underwriting with Ocrolus’ Cash '
                                'Flow Analytics',
                       'channel': 'Ocrolus',
                       'author': 'Ocrolus',
                       'text': 'Prior to that, we would just provide a PDF of a bank statement and pass '
                               'that onward to lenders.',
                       'tip': 'Prior to that, we would just provide a PDF of a bank statement and pass '
                              'that onward to lenders.',
                       'timestamp': 46,
                       'timestamp_seconds': 46,
                       'timestamp_label': '[00:00:46]',
                       'url': 'https://www.youtube.com/watch?v=QQfu4_tvFBI&t=46s',
                       'markdown': '[00:00:46](https://www.youtube.com/watch?v=QQfu4_tvFBI&t=46s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'D2oebQT8pCM',
                       'title': 'Simplifying loan underwriting: The power of docs + digital | Ocrolus live '
                                'session',
                       'channel': 'Ocrolus',
                       'author': 'Ocrolus',
                       'text': "I mean we've seen about we can see as high as numbers as 20% of uh people "
                               'are putting in their wrong credentials.',
                       'tip': "I mean we've seen about we can see as high as numbers as 20% of uh people "
                              'are putting in their wrong credentials.',
                       'timestamp': 486,
                       'timestamp_seconds': 486,
                       'timestamp_label': '[00:08:06]',
                       'url': 'https://www.youtube.com/watch?v=D2oebQT8pCM&t=486s',
                       'markdown': '[00:08:06](https://www.youtube.com/watch?v=D2oebQT8pCM&t=486s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'IucMAL7rHj8',
                       'title': 'Merchant Cash Advance Underwriting: How to Analyze Bank Statements',
                       'channel': 'SamKSells',
                       'author': 'SamKSells',
                       'text': "He's paying 15,000 per week, which is like 60,000 per month.",
                       'tip': "He's paying 15,000 per week, which is like 60,000 per month.",
                       'timestamp': 118,
                       'timestamp_seconds': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=IucMAL7rHj8&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=IucMAL7rHj8&t=118s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PabAdK1qia4',
                       'title': 'Ocrolus Widget demo: Seamless document collection & digital bank data for '
                                'lenders',
                       'channel': 'Ocrolus',
                       'author': 'Ocrolus',
                       'text': 'We support PDFs, JPEGs, PNG just like we do in dashboard.',
                       'tip': 'We support PDFs, JPEGs, PNG just like we do in dashboard.',
                       'timestamp': 585,
                       'timestamp_seconds': 585,
                       'timestamp_label': '[00:09:45]',
                       'url': 'https://www.youtube.com/watch?v=PabAdK1qia4&t=585s',
                       'markdown': '[00:09:45](https://www.youtube.com/watch?v=PabAdK1qia4&t=585s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'MepiHPZNRU8',
                       'title': 'Inside the new Ocrolus bank statement income calculator for non-QM '
                                'lenders',
                       'channel': 'Ocrolus',
                       'author': 'Ocrolus',
                       'text': 'And now I can see this transfer which was a $30,000 transfer and your '
                               "regular amount for this borrower's account.",
                       'tip': 'And now I can see this transfer which was a $30,000 transfer and your '
                              "regular amount for this borrower's account.",
                       'timestamp': 524,
                       'timestamp_seconds': 524,
                       'timestamp_label': '[00:08:44]',
                       'url': 'https://www.youtube.com/watch?v=MepiHPZNRU8&t=524s',
                       'markdown': '[00:08:44](https://www.youtube.com/watch?v=MepiHPZNRU8&t=524s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eD_H1vWTxKE',
                       'title': 'Merchant Cash Advances Explained | Growing Threat or Opportunity?',
                       'channel': 'Jeff Newman - AI Transformation',
                       'author': 'Jeff Newman - AI Transformation',
                       'text': 'you know, generally we would consider a position to be overleveraged if '
                               'they had greater than 15% of their receivables going towards the payment '
                               'of MCAs.',
                       'tip': 'you know, generally we would consider a position to be overleveraged if '
                              'they had greater than 15% of their receivables going towards the payment of '
                              'MCAs.',
                       'timestamp': 350,
                       'timestamp_seconds': 350,
                       'timestamp_label': '[00:05:50]',
                       'url': 'https://www.youtube.com/watch?v=eD_H1vWTxKE&t=350s',
                       'markdown': '[00:05:50](https://www.youtube.com/watch?v=eD_H1vWTxKE&t=350s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UFrj0veHEXg',
                       'title': 'How a Merchant Cash Advance Works',
                       'channel': 'Consumer Reviews',
                       'author': 'Consumer Reviews',
                       'text': 'Independent research across the category puts it at roughly 1.1 to 1.5.',
                       'tip': 'Independent research across the category puts it at roughly 1.1 to 1.5.',
                       'timestamp': 172,
                       'timestamp_seconds': 172,
                       'timestamp_label': '[00:02:52]',
                       'url': 'https://www.youtube.com/watch?v=UFrj0veHEXg&t=172s',
                       'markdown': '[00:02:52](https://www.youtube.com/watch?v=UFrj0veHEXg&t=172s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eJO3af0PiTU',
                       'title': 'Merchant Cash Advances: How They Work',
                       'channel': 'Premier Business Capital',
                       'author': 'Premier Business Capital',
                       'text': 'most merchant cash advances are designed to be repaid within 18 months.',
                       'tip': 'most merchant cash advances are designed to be repaid within 18 months.',
                       'timestamp': 118,
                       'timestamp_seconds': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=eJO3af0PiTU&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=eJO3af0PiTU&t=118s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'}]}
