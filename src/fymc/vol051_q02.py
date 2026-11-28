from __future__ import annotations

CHAPTER_2 = {'id': 'Q2',
 'chapter_id': 'Q2',
 'chapter_number': 2,
 'question_number': 2,
 'slug': 'cash-flow-underwriting-and-the-plaid-stack',
 'question_prompt': 'How do consumer-permissioned bank-link rails deliver cash-flow, asset and income data '
                    'into a credit decision, and what does a score built on that data actually change?',
 'kicker': 'Q2 / THE BIG MONEY PLAYBOOKS',
 'title': 'Cash Flow Underwriting and the Plaid Stack',
 'subtitle': 'Plaid Link, LendScore, Assets, and Consumer Report cash flow data for lending; UltraFICO and '
             'bank-data-enhanced credit scoring; Experian and Salesforce bank-connect integrations; plus '
             'captive insurance and 831(b) structures for business owners',
 'layout_template': 'executive_summary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one claim: bank-account cash flow tells lenders something '
                      "a credit report cannot. Plaid's team reports nearly 100 million US adults with weak "
                      'or no score and nearly 20% living without a credit score at all, while Jason Rosen '
                      'of Prism Data puts about 50% of the population below prime and 20-25% of those thin '
                      'or no file. The street mechanics are permissioned Link flows, asset reports '
                      "reaching back two years, income detection, and scores like LendScore's 1-to-99 band "
                      'with reason codes. Lenders report conversion lift up to 25%, approval lift up to '
                      '30%, and risk cuts of 10-20%. Disagreement runs on whether cash flow complements or '
                      'replaces FICO, how fast adoption arrives, and what consumers surrender at the '
                      'consent screen [Plaid — nbgqxHERL5Y @ 00:02:30] [Clair — 0yvzUb3pOi4 @ 00:09:23] '
                      '[Plaid — te7pIUV0-uQ @ 00:01:02]',
 'key_metrics': [{'label': 'Adults without usable credit files',
                  'metric': 'Adults without usable credit files',
                  'value': 'Nearly 100 million adults',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'John He frames the addressable underwriting gap at the open of the Plaid '
                             'Effects product deep dive',
                  'source': '[Plaid — nbgqxHERL5Y @ 00:02:30]'},
                 {'label': 'Income stream detection rate',
                  'metric': 'Income stream detection rate',
                  'value': '92% of income streams detected at 90% dollar-weighted precision',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Nikolai Oudalov reporting measured model performance on detected income '
                             'streams',
                  'source': '[Plaid — nbgqxHERL5Y @ 00:12:01]'},
                 {'label': 'Risk reduction from LendScore',
                  'metric': 'Risk reduction from LendScore',
                  'value': 'Cut risk 10 to 20% without reducing originations',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Plaid's LendScore explainer on subprime and near-prime lender outcomes, with "
                             'over 25% better underwriting performance',
                  'source': '[Plaid — te7pIUV0-uQ @ 00:01:32]'},
                 {'label': 'Verifications powered to date',
                  'metric': 'Verifications powered to date',
                  'value': 'Over 45 million verifications',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Plaid's 2025 lending update, cited alongside Zillow Home Loans pre-approving "
                             '29% faster',
                  'source': '[Plaid — 19g4JF1baYw @ 00:01:50]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ["The agreement starts with a population count. John He opens Plaid's lending "
                              'deep dive with the statement that nearly a hundred million adults have less '
                              'than stellar credit scores or not enough history to generate a score at all '
                              '[Plaid — nbgqxHERL5Y @ 00:02:30], and a separate Plaid credit update puts '
                              'it at over 100 million adults in the US with less than stellar credit or no '
                              "credit score at all [Plaid — 9Di1hMiUgl0 @ 00:00:05]. Michelle Young's team "
                              'narrows the sharpest slice: nearly 20% of Americans are living without a '
                              'credit score [Plaid — EqDA5J4mM68 @ 00:14:15]. Jason Rosen of Prism Data, '
                              'who built underwriting at Petal before spinning Prism out, slices the same '
                              'market differently and says about 50% of the US population has a credit '
                              'score below prime [Clair — 0yvzUb3pOi4 @ 00:09:23], and of that 50% a good '
                              '20 to 25% are thin file or no file [Clair — 0yvzUb3pOi4 @ 00:09:39]. He '
                              'then supplies the line that drives every playbook in this chapter: the '
                              'delta there is the cost of uncertainty [Clair — 0yvzUb3pOi4 @ 00:09:55]. '
                              'Every practitioner here is monetizing that delta.',
                              'The second point of consensus is that cash flow is orthogonal rather than '
                              'cosmetic. Rosen states flatly that one of the things they found '
                              'analytically is that cash flow underwriting tells you something wholly '
                              'different from what a credit report tells you [Clair — 0yvzUb3pOi4 @ '
                              '00:11:59]. Starr Carter reaches the same conclusion from outside the vendor '
                              "world, saying this isn't enhancing FICO, this is underwriting built on cash "
                              'flow [Starr Carter — zXgeW2D5W8I @ 00:00:17], and noting that if someone '
                              "doesn't have much debt history but maintains steady deposits and steady "
                              'balances, this may work in their favor [Starr Carter — zXgeW2D5W8I @ '
                              "00:03:55]. Plaid's own framing concedes the limitation of the old file: "
                              "traditional scores are built on a history of loan payments but don't say "
                              'why someone needs a loan, whether job loss, an unexpected expense, or '
                              'overspending on vacations [Plaid — 19g4JF1baYw @ 00:00:26]. The FICO '
                              'spokesperson interviewed by Adam adds the testing result that cash flow '
                              'data consistently provides incremental value across the entirety of the '
                              'score spectrum [BadCredit Industry News — vTMNnZeG5iY @ 00:01:52], '
                              'concentrated in limited or blemished histories.',
                              'Third, everyone agrees the gate is consent and the enemy is friction. '
                              "Plaid's Instant Link pitch names it directly: one major thing has always "
                              'stood between lenders and cash flow data, friction [Plaid — 9JES_-fM9rQ @ '
                              '00:00:04], and the fix is a flow where the lender sends basic borrower '
                              'information [Plaid — 9JES_-fM9rQ @ 00:00:19] and Plaid sends back consumer '
                              'permissioned insights in under two seconds [Plaid — 9JES_-fM9rQ @ '
                              "00:00:34]. FICO's representative says the whole process is triggered based "
                              'on the consumer actively permissioning access to their bank account '
                              'information, and that otherwise this would be a non-starter [BadCredit '
                              'Industry News — vTMNnZeG5iY @ 00:03:02]. Your Solvent Uncle, who tested the '
                              'rails himself, confirms the user side: once you enter your bank login '
                              'details, Plaid may be able to view your account balance and share those '
                              'details with another service [Your Solvent Uncle — FwttUumxFTk @ 00:11:08], '
                              'and for some transactions like getting a loan or a credit card, you have no '
                              "choice [Your Solvent Uncle — FwttUumxFTk @ 00:18:03]. Carter's warning "
                              'closes the loop: as consumers, we need awareness before we click connect '
                              '[Starr Carter — zXgeW2D5W8I @ 00:07:49].'],
               'table': {'caption': 'Baseline prerequisites multiple practitioners agree on before any '
                                    'cash flow decision engine runs [Plaid — nbgqxHERL5Y @ 00:04:40]',
                         'headers': ['Prerequisite',
                                     'What the Speaker Requires',
                                     'Reported Outcome or Stake',
                                     'Expert Source'],
                         'rows': [['Explicit borrower permissioning at the application',
                                   'Process triggered by the consumer actively permissioning access to '
                                   'bank account information',
                                   'Without it the entire score design is a non-starter per FICO',
                                   '[BadCredit Industry News — vTMNnZeG5iY @ 00:03:02]'],
                                  ['Consumer reporting agency infrastructure and dispute handling',
                                   'Plaid Check CRA with a dispute portal that mirrors the credit bureau '
                                   'process',
                                   'Adverse action notices can reference Plaid Check for lender use',
                                   '[Plaid — nbgqxHERL5Y @ 00:17:47]'],
                                  ['Fresh data rather than stale bureau reporting',
                                   'Reported bureau data described as thirty days old or even longer',
                                   'Account balance trends detect distress before it hits a credit report',
                                   '[Plaid — nbgqxHERL5Y @ 00:03:09]'],
                                  ['Accurate transaction categorization before any modeling',
                                   'AI categorization run across billions of transactions as step one',
                                   'Get that step wrong and everything else you do is compromised',
                                   '[Clair — 0yvzUb3pOi4 @ 00:14:23]'],
                                  ['Score output a risk team can actually interpret',
                                   'Score range from one to 99 delivered with reason codes explaining the '
                                   'drivers',
                                   'Designed to complement rather than replace a traditional credit score',
                                   '[Plaid — te7pIUV0-uQ @ 00:01:02]'],
                                  ['Operational simplicity so governance does not stall adoption',
                                   'Preserve the look and feel of the flagship score, range 300 to 850',
                                   'Avoids testing and governance review that can take months on end',
                                   '[BadCredit Industry News — vTMNnZeG5iY @ 00:00:58]']]},
               'key_takeaways': ['Both Plaid and Prism Data size the unscorable or below-prime market in '
                                 'the tens of millions of adults [Plaid — nbgqxHERL5Y @ 00:02:30]',
                                 'Cash flow signal is described as orthogonal to the credit report, not a '
                                 'cosmetic add-on [Clair — 0yvzUb3pOi4 @ 00:11:59]',
                                 'Consent at the application screen is the structural gate every speaker '
                                 'treats as mandatory [BadCredit Industry News — vTMNnZeG5iY @ 00:03:02]']},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["The mechanical core is the Link call and the asset report. Plaid's Assets "
                              'walkthrough instructs operators to run the Link process for each financial '
                              'institution the user wants included, unlike single-access-token products '
                              '[Plaid — 98Lq6Fb-bwo @ 00:00:22], and to add Assets to the original link '
                              "token early because Plaid won't generate a report until you request it, so "
                              "it's okay to ask for it early even if you never end up using it [Plaid — "
                              '98Lq6Fb-bwo @ 00:00:45]. History depth is an explicit parameter and you can '
                              'go back as far as two years [Plaid — 98Lq6Fb-bwo @ 00:01:02]. Fetching '
                              'balance and transaction data typically takes 10-40 seconds before the '
                              'webhook fires with the report ID [Plaid — 98Lq6Fb-bwo @ 00:01:43]. The '
                              'Salesforce-native implementation shown by Cloud Maven sets the same dial '
                              'from the operator console, where the number of days requested is set to 60 '
                              'by default but can be set to any number of days you want up to 2 years '
                              '[Cloud Maven, Inc — Y86OyG6Qr7E @ 00:03:14], and the borrower receives a '
                              "white labeled email that reflects your brand's logo and the color theme "
                              '[Cloud Maven, Inc — Y86OyG6Qr7E @ 00:03:53], which is how a lender keeps '
                              'the pull feeling native.',
                              "Attribute depth is where the unit economics get made. Plaid's 2025 update "
                              'reports proprietary machine learning models that enrich 500 million '
                              'transactions daily across the network [Plaid — 19g4JF1baYw @ 00:02:32] and '
                              "a real-time view of a borrower's account connection activity across more "
                              'than 7,000 financial apps [Plaid — 19g4JF1baYw @ 00:03:11]. Nikolai '
                              "Oudalov's income stack is trained on over 8 million income-related "
                              'transactions covering over 700,000 distinct income sources [Plaid — '
                              'nbgqxHERL5Y @ 00:11:26], detecting 92% of all income streams with dollar '
                              'weighted precision of 90% on those detected streams [Plaid — nbgqxHERL5Y @ '
                              '00:12:01], with median absolute error on gross income estimates of only '
                              'around $200 [Plaid — nbgqxHERL5Y @ 00:12:22]. Network Insights adds '
                              'behavioral separation: connecting to a wealth management app showed 20% '
                              'lower risk of loan delinquency [Plaid — te7pIUV0-uQ @ 00:00:47], while '
                              'Starr Carter relays the inverse, that ten or more wealth apps doubles '
                              'default risk [Starr Carter — zXgeW2D5W8I @ 00:01:34]. Lending and cash '
                              'advance app connections signal loan stacking or over-reliance on short-term '
                              'credit [Plaid — 19g4JF1baYw @ 00:03:32].',
                              "Deployment and pricing follow a fixed sequence. Mike Goodwin's first "
                              'instruction is blunt, you gotta pick the right vendor [Plaid — EqDA5J4mM68 '
                              '@ 00:27:33], then integrate by API or batch, then blend into existing '
                              'models rather than replacing them. Measured outcomes reported on that path '
                              'include a huge conversion lift of up to 25% from the onboarding experience '
                              '[Plaid — EqDA5J4mM68 @ 00:28:21], a lift in approval rates of up to 30% '
                              'plus a 25% lift in performance of decisioning models when the data is '
                              'incorporated [Plaid — EqDA5J4mM68 @ 00:31:20], and the ability to get back '
                              'to applicants in less than 10 seconds [Plaid — EqDA5J4mM68 @ 00:32:44]. '
                              'Pricing is per seat of data, not per bundle, with John He stating they '
                              'price their products per user essentially [Plaid — nbgqxHERL5Y @ 00:27:16] '
                              'and modules such as Income Insights and Network Insights priced separately '
                              'per API call. The fallback waterfall is specified too: start with bank '
                              'income, fall back to document upload of pay stubs and W2s, then payroll '
                              'login [Plaid — nbgqxHERL5Y @ 00:28:27].'],
               'table': {'caption': 'Exact configuration dials, model numbers, and pricing mechanics as '
                                    'taught by the practitioners [Plaid — 98Lq6Fb-bwo @ 00:01:02]',
                         'headers': ['Mechanic',
                                     'Exact Setting or Figure',
                                     'Where It Bites in the Funnel',
                                     'Expert Source'],
                         'rows': [['Transaction history depth on the asset report',
                                   'Default 60 days requested, configurable up to 2 years',
                                   'Sets how much seasonality underwriters can actually see',
                                   '[Cloud Maven, Inc — Y86OyG6Qr7E @ 00:03:14]'],
                                  ['Report generation latency before webhook',
                                   'Typically takes 10-40 seconds to assemble the report',
                                   'Determines whether the decision stays inside the session',
                                   '[Plaid — 98Lq6Fb-bwo @ 00:01:43]'],
                                  ['Instant Link round trip for permissioned insights',
                                   'Insights returned in under two seconds after basic borrower info',
                                   'Lets cash flow run earlier in the funnel on more borrowers',
                                   '[Plaid — 9JES_-fM9rQ @ 00:00:34]'],
                                  ['Income model training base and accuracy',
                                   '8 million income transactions, 700,000 distinct sources',
                                   'Replaces manual stub review on variable income applicants',
                                   '[Plaid — nbgqxHERL5Y @ 00:11:26]'],
                                  ['Gross income estimate error tolerance',
                                   'Median absolute error only around $200 on gross income',
                                   'Sets the band for debt-to-income and affordability rules',
                                   '[Plaid — nbgqxHERL5Y @ 00:12:22]'],
                                  ['Commercial pricing structure for the stack',
                                   'Priced per user, with modules billed separately per API call',
                                   'Forces operators to gate expensive modules behind triage logic',
                                   '[Plaid — nbgqxHERL5Y @ 00:27:16]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Shortcuts Pulled Straight From The Practitioners',
                           'body': 'These are the configuration moves and sequencing tricks the speakers '
                                   'teach outright, including asking for Assets consent early even when '
                                   'you may never request the report [Plaid — 98Lq6Fb-bwo @ 00:00:45] and '
                                   'pricing modules per API call so triage logic controls spend [Plaid — '
                                   'nbgqxHERL5Y @ 00:27:16].',
                           'items': ['Set include_insights to true so transactions are categorized with '
                                     'loan-decisioning categories that surface loan disbursements, loan '
                                     'payments, and income [Plaid — 98Lq6Fb-bwo @ 00:01:56]',
                                     'Add the investments add-on for brokerage and 401k holdings at no '
                                     'additional charge rather than running a separate pull [Plaid — '
                                     '98Lq6Fb-bwo @ 00:01:14]',
                                     'Use assetReportRefresh with the old token to return a new report on '
                                     'the same accounts updated to the most recent data instead of '
                                     'relinking [Plaid — 98Lq6Fb-bwo @ 00:02:43]',
                                     'Hand loan officers the no-code Credit Dashboard and let them email a '
                                     'link, which is how hundreds of loan offices run manual review [Plaid '
                                     '— nbgqxHERL5Y @ 00:15:12]']},
               'sop_steps': [{'step': 1,
                              'title': 'Place the connection at the very front of the application',
                              'action': 'Launch the link request before any document chase so the prospect '
                                        'never goes cold',
                              'detail': "Plaid's lending lead insists the data must be captured at the "
                                        'very start of the application journey with UX that feels like a '
                                        'soft credit pull [Plaid — 19g4JF1baYw @ 00:05:37], and Cloud '
                                        'Maven frames the same move as improving lead to loan ratio '
                                        'because Bank Connect saves the prospects going cold while waiting '
                                        'for the documents [Cloud Maven, Inc — Y86OyG6Qr7E @ 00:00:20]'},
                             {'step': 2,
                              'title': 'Walk the borrower through the Link screens without surprises',
                              'action': 'Pre-brief the credential entry, institution picker, and authorize '
                                        'step',
                              'detail': 'Dennis demonstrates that you plug in your username and password '
                                        'as if you were logging into that bank account [TruFinancials — '
                                        'UgIqHCQ3pDE @ 00:00:50], choose the account based off the last '
                                        'four numbers of the account number [TruFinancials — UgIqHCQ3pDE @ '
                                        '00:01:42], then either decline or authorize at the bottom of the '
                                        'consent screen [TruFinancials — UgIqHCQ3pDE @ 00:02:20]'},
                             {'step': 3,
                              'title': 'Pull the report with the right depth and insight flags',
                              'action': 'Call assetReportCreate with every access token and set history '
                                        'depth deliberately',
                              'detail': 'Pass each access token you want included and specify days of past '
                                        'transaction history, which can go back as far as two years [Plaid '
                                        "— 98Lq6Fb-bwo @ 00:01:02]; Cloud Maven's console ships the same "
                                        'dial set to 60 days by default but configurable to any number of '
                                        'days up to 2 years [Cloud Maven, Inc — Y86OyG6Qr7E @ 00:03:14]'},
                             {'step': 4,
                              'title': 'Blend the attributes into the existing decision engine',
                              'action': 'Run cash flow and network attributes alongside the traditional '
                                        'score, not instead of it',
                              'detail': "Mike Goodwin's rollout path starts with picking the right vendor "
                                        "[Plaid — EqDA5J4mM68 @ 00:27:33], and Plaid's analysis shows cash "
                                        'flow plus network attributes alongside traditional credit data '
                                        'boosting predictive performance of scoring by up to 25% for '
                                        'targeted risk tiers [Plaid — 19g4JF1baYw @ 00:04:08]'}],
               'key_takeaways': ['History depth, insight flags, and refresh calls are the three dials that '
                                 'decide report quality [Plaid — 98Lq6Fb-bwo @ 00:01:02]',
                                 'Per-user pricing with separately billed modules means triage logic is an '
                                 'economics decision [Plaid — nbgqxHERL5Y @ 00:27:16]',
                                 'Front-loading the connection is credited with conversion lift of up to '
                                 '25% [Plaid — 19g4JF1baYw @ 00:06:15]']},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this stack is whether cash flow data should replace '
                              'the traditional score or sit beside it. Starr Carter frames LendScore as a '
                              'clean break: "This isn\'t this isn\'t enhancing FICO. This is underwriting '
                              'built on cash flow" [Starr Carter — zXgeW2D5W8I @ 00:00:17]. Plaid\'s own '
                              'LendScore explainer pulls in the opposite direction, saying the score '
                              '"predicts likelihood of default in 12 months, and it\'s designed to '
                              'complement, not replace a traditional credit score" [Plaid — te7pIUV0-uQ @ '
                              '00:00:14]. The FICO spokesperson interviewed by Adam goes further toward '
                              'continuity, stating the UltraFICO score "really goes from 300 to 850" and '
                              '"is really calibrated to the core FICO score" so that meaning and '
                              'interpretation stay consistent [BadCredit Industry News — vTMNnZeG5iY @ '
                              '00:00:58]. Nikolai Oudalov on the Plaid product side splits the difference '
                              'by refusing a proprietary score at all, running the Prism cash score '
                              'alongside FICO and Vantage rather than against them [Plaid — nbgqxHERL5Y @ '
                              "00:19:34]. Jason Rosen's analytic position is why both camps can be right: "
                              '"One of the things that we found analytically is that cash flow '
                              "underwriting tells you something that's wholly different from what a credit "
                              'report tells you" [Clair — 0yvzUb3pOi4 @ 00:11:59].',
                              "The second fault line is integration surface. Plaid's 2025 lending session "
                              'pushes a vendor-first path, with Mike Goodwin blunt that "Like, you gotta '
                              'pick the right vendor" before API or batch work begins, then blending the '
                              'output with existing models [Plaid — EqDA5J4mM68 @ 00:27:33]. The Experian '
                              'route hands the analytics layer to the bureau entirely: after consent, "a '
                              'Plaid token is shared with Experian to leverage cash flow analytics and '
                              'insights to help increase Claudia\'s visibility and her score" [Experian — '
                              "okEKwvVZc4Q @ 00:01:18]. Cloud Maven's playbook skips both and keeps "
                              'everything inside the CRM, pitching bank connect so there is "no need for '
                              'three-way calls to Banks or waiting for borrowers to provide statements" '
                              "[Cloud Maven, Inc — Y86OyG6Qr7E @ 00:00:20]. Plaid's Assets walkthrough "
                              'offers a fourth option for shops with no engineering appetite at all — a '
                              'PDF report sent straight to underwriters without building an interface '
                              '[Plaid — 98Lq6Fb-bwo @ 00:02:43]. The newest Plaid position argues against '
                              'all custom builds, embedding account linking directly into lending software '
                              'platforms so lenders adopt without rebuilding workflow [Plaid — 19g4JF1baYw '
                              '@ 00:06:56].',
                              'Practitioners also disagree on where in the funnel to pull the data and how '
                              "much friction is tolerable. Plaid's Instant Link pitch treats relinking as "
                              'the enemy, arguing friction has "always stood between lenders and cash flow '
                              'data" and that insights come back "in under two seconds" from borrowers who '
                              'already consented through the consumer reporting agency [Plaid — '
                              '9JES_-fM9rQ @ 00:00:04] [Plaid — 9JES_-fM9rQ @ 00:00:34]. The 2024 Ascend '
                              'demo instead places the ask at the moment of near-decline, when the '
                              'applicant shows a 680 against a 700 approval threshold [Plaid — 9Di1hMiUgl0 '
                              '@ 00:01:58]. Dennis at TruFinancials defends the hands-on linking flow as '
                              'the efficiency win itself, since it avoids waiting a couple of days for '
                              'test deposits, and walks the borrower through selecting an account by the '
                              'last four digits [TruFinancials — UgIqHCQ3pDE @ 00:01:42]. Your Solvent '
                              'Uncle is the dissenting consumer voice, drawing a line between credit '
                              'products where "you have no choice" and everything else, which should be '
                              'decided case by case [Your Solvent Uncle — FwttUumxFTk @ 00:18:03]. Starr '
                              'Carter lands on the same ambivalence: "So, this is neither good or bad. '
                              'It\'s powerful" [Starr Carter — zXgeW2D5W8I @ 00:07:32].'],
               'table': {'caption': 'Competing playbooks for putting bank data into a credit decision, as '
                                    'taught by each practitioner [Plaid — EqDA5J4mM68 @ 00:27:33].',
                         'headers': ['Playbook', 'Core Move', 'Stated Payoff', 'Expert Source'],
                         'rows': [['Replace the score with cash flow',
                                   'Underwrite on deposits and balances rather than debt history',
                                   "Steady deposits and balances may work in the borrower's favor",
                                   '[Starr Carter — zXgeW2D5W8I @ 00:03:55]'],
                                  ['Complement the score, never replace',
                                   'Blend cash flow with Network Insights behind a 1 to 99 output',
                                   'Score predicts likelihood of default in 12 months alongside bureau '
                                   'data',
                                   '[Plaid — te7pIUV0-uQ @ 00:00:14]'],
                                  ['Calibrate to the incumbent scale',
                                   'Keep the look and feel plus adverse action codes intact',
                                   'Score runs 300 to 850 and is calibrated to the core FICO score',
                                   '[BadCredit Industry News — vTMNnZeG5iY @ 00:00:58]'],
                                  ['Hand analytics to the bureau',
                                   'Pass a Plaid token to Experian after borrower consent',
                                   'Raises borrower visibility and her score, then approval follows',
                                   '[Experian — okEKwvVZc4Q @ 00:01:18]'],
                                  ['Keep it inside the CRM',
                                   'Fire a bank verification request from a Salesforce record',
                                   'Days requested set to 60 by default, configurable up to 2 years',
                                   '[Cloud Maven, Inc — Y86OyG6Qr7E @ 00:03:14]'],
                                  ['No-code manual review lane',
                                   'Loan officers email a link and read the report in a dashboard',
                                   'No-code solution that loan officers can use for manual review',
                                   '[Plaid — 9Di1hMiUgl0 @ 00:02:49]']]},
               'key_metrics': [{'label': 'Risk reduction without cutting originations',
                                'metric': 'Risk reduction without cutting originations',
                                'value': '10 to 20%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Starr Carter's read on what subprime and prime lenders can "
                                           'take out of the book using LendScore.',
                                'source': '[Starr Carter — zXgeW2D5W8I @ 00:02:02]'},
                               {'label': 'Population below prime',
                                'metric': 'Population below prime',
                                'value': 'about 50%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Jason Rosen sizing the addressable base, of which 20 to 25% '
                                           'are thin file or no file.',
                                'source': '[Clair — 0yvzUb3pOi4 @ 00:09:23]'},
                               {'label': 'Governance lag on a new score',
                                'metric': 'Governance lag on a new score',
                                'value': 'months on end',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "FICO's stated reason for calibrating UltraFICO to the "
                                           'incumbent score instead of shipping a new scale.',
                                'source': '[BadCredit Industry News — vTMNnZeG5iY @ 00:00:43]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The failures practitioners actually hit start with data plumbing, not '
                              'models. John He recounts an applicant showing a $2M salary because income '
                              'and account numbers had been switched, with the team running around for '
                              'hours before catching it, which is why he insists "Manual workflows are '
                              'slow, expensive and prone to human error" [Plaid — nbgqxHERL5Y @ 00:07:35]. '
                              'Jason Rosen names categorization as the single point of failure: "But if '
                              'you get that step wrong, everything else that you do is going to be '
                              'compromised, right?" [Clair — 0yvzUb3pOi4 @ 00:14:23]. Nikolai Oudalov '
                              'publishes the error bars instead of hiding them — detection of 92% of '
                              'income streams at 90% dollar-weighted precision, and a median absolute '
                              'error of only around $200 on gross income estimates [Plaid — nbgqxHERL5Y @ '
                              '00:12:01] [Plaid — nbgqxHERL5Y @ 00:12:22]. Starr Carter adds the signal '
                              'most likely to misfire in the field, warning on seasonal income fluctuation '
                              'and how spending patterns get scored [Starr Carter — zXgeW2D5W8I @ '
                              '00:04:44]. The Assets walkthrough quietly flags a structural gap underneath '
                              'all of it: "Banks do not provide this data directly, so Plaid calculates '
                              'these balances based on the transactions we\'ve received" [Plaid — '
                              '98Lq6Fb-bwo @ 00:02:27].',
                              "The second trap is conversion and consent economics. Plaid's own framing is "
                              'that the data must be captured at the very start of the application journey '
                              'and the experience must feel like a soft credit pull, or the funnel leaks '
                              'before any attribute exists [Plaid — 19g4JF1baYw @ 00:05:37]. Your Solvent '
                              'Uncle supplies the borrower-side counterweight, reporting that Plaid '
                              '"agreed to pay $58 million to individuals who had used its interface '
                              'including Venmo, Robin Hood, and Coinbase users" over allegations it '
                              'acquired more data than needed [Your Solvent Uncle — FwttUumxFTk @ '
                              '00:08:32], and refusing the absolute: "Plot is not going to really uh be '
                              '100% secure, but they try their best to get to that level" [Your Solvent '
                              "Uncle — FwttUumxFTk @ 00:10:45]. FICO's spokesperson treats permission as "
                              'the load-bearing element, noting the whole process is triggered by the '
                              'consumer actively permissioning access and "Again, otherwise this would be '
                              'a non-starter" [BadCredit Industry News — vTMNnZeG5iY @ 00:03:02]. Starr '
                              "Carter's closing instruction to borrowers is the same lesson from the other "
                              'end of the wire: "And as consumers, we need awareness before we click '
                              'connect" [Starr Carter — zXgeW2D5W8I @ 00:07:49].',
                              'On the captive side of the volume the failure math is explicit and brutal. '
                              'Natalia walks the downside cold: five years at one hundred and fifty '
                              'thousand dollars a year paid to an insurance company you own, disallowed, '
                              'producing back tax at a blended thirty-six percent rate of two hundred and '
                              'seventy thousand dollars plus a twenty percent accuracy penalty of another '
                              'fifty-four thousand dollars, plus interest, plus legal fees [Custom '
                              'Accounting CPA — kHunRhH725w @ 00:00:00]. Her structural tell is a captive '
                              'with no claims paid: "A captive that pays no claims is a savings account '
                              'with an insurance label on it" [Custom Accounting CPA — kHunRhH725w @ '
                              '00:03:38]. Risk Management Advisors partially disputes that reading, '
                              'arguing not having claims is not necessarily a bad thing and that what '
                              "raised the IRS's ire was captives writing policies with no chance of a "
                              'claim [Risk Management Advisors — 2fKDtQqXvN8 @ 00:01:04], then conceding '
                              'the pricing abuse outright: buying a policy in the traditional market for '
                              'five thousand dollars while charging fifty thousand dollars inside your own '
                              'captive is not valid and reasonable [Risk Management Advisors — 2fKDtQqXvN8 '
                              "@ 00:02:07]. The fee-drag check is Natalia's: at half a million dollars of "
                              'net income, the fees take too big of a bite and she usually says no [Custom '
                              'Accounting CPA — kHunRhH725w @ 00:05:33].'],
               'table': {'caption': 'Firsthand failure modes and the economics check each practitioner '
                                    'applies before proceeding [Clair — 0yvzUb3pOi4 @ 00:14:23].',
                         'headers': ['Failure Mode', 'How It Showed Up', 'Check Applied', 'Expert Source'],
                         'rows': [['Switched income and account numbers',
                                   'An applicant surfaced with a $2M salary in review',
                                   'Automate income verification instead of manual review',
                                   '[Plaid — nbgqxHERL5Y @ 00:07:58]'],
                                  ['Bad transaction categorization upstream',
                                   'Everything downstream of the step gets compromised',
                                   'AI categorization trained across billions of transactions',
                                   '[Clair — 0yvzUb3pOi4 @ 00:14:23]'],
                                  ['Stale bureau snapshots',
                                   'Reported data is 30 days old or even longer',
                                   'Pull live cash flow rather than wait on reported files',
                                   '[Plaid — nbgqxHERL5Y @ 00:03:09]'],
                                  ['Over-collection of consumer data',
                                   'Class action settled for $58 million to interface users',
                                   'Review the Plaid Portal and delete stale connections',
                                   '[Your Solvent Uncle — FwttUumxFTk @ 00:08:32]'],
                                  ['Captive priced without actuarial support',
                                   'A $5,000 market policy billed at $50,000 internally',
                                   'Independent actuary prices premium on actual risk',
                                   '[Risk Management Advisors — 2fKDtQqXvN8 @ 00:02:07]'],
                                  ['Fixed captive costs swamping the benefit',
                                   'Setup twenty-five to forty thousand dollars up front',
                                   'Annual operating thirty-five to sixty thousand dollars tested against '
                                   'premium',
                                   '[Custom Accounting CPA — kHunRhH725w @ 00:06:17]']]},
               'key_metrics': [{'label': 'Income stream detection rate',
                                'metric': 'Income stream detection rate',
                                'value': '92% of income streams',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Nikolai Oudalov's published model performance, with 90% "
                                           'dollar-weighted precision on detected streams.',
                                'source': '[Plaid — nbgqxHERL5Y @ 00:12:01]'},
                               {'label': 'Asset report generation time',
                                'metric': 'Asset report generation time',
                                'value': 'typically 10-40 seconds',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Window before the webhook fires with the report ID in the '
                                           'Plaid Assets flow.',
                                'source': '[Plaid — 98Lq6Fb-bwo @ 00:01:43]'},
                               {'label': '831(b) tax court verdicts heard',
                                'metric': '831(b) tax court verdicts heard',
                                'value': '5 cases heard, 3 verdicts',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Risk Management Advisors counting outcomes since 2015 against '
                                           '750 to 1,500 estimated filings, all three against the '
                                           'taxpayer.',
                                'source': '[Risk Management Advisors — 2fKDtQqXvN8 @ 00:03:04]'},
                               {'label': 'Captive fee-drag cutoff',
                                'metric': 'Captive fee-drag cutoff',
                                'value': 'half a million dollars of net income',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Natalia's decline line, where the fees take too big of a bite "
                                           'and she usually says no.',
                                'source': '[Custom Accounting CPA — kHunRhH725w @ 00:05:33]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Four Before You Ship Cash Flow Underwriting Or A Captive',
                           'body': 'Every gate below comes from a mistake a practitioner actually ate, not '
                                   'a hypothetical: categorization errors compromise everything downstream '
                                   '[Clair — 0yvzUb3pOi4 @ 00:14:23], and a captive that exists for the '
                                   'deduction fails [Custom Accounting CPA — kHunRhH725w @ 00:02:05].',
                           'items': ['Kill manual income review first, since manual workflows are slow, '
                                     'expensive and prone to human error [Plaid — nbgqxHERL5Y @ 00:07:35].',
                                     'Treat permissioning as the trigger, because without the consumer '
                                     'actively permissioning access this would be a non-starter [BadCredit '
                                     'Industry News — vTMNnZeG5iY @ 00:03:02].',
                                     'Price captive coverage against the traditional market, not against '
                                     'your tax bill, or you get the five thousand dollar policy charged at '
                                     'fifty thousand dollars problem [Risk Management Advisors — '
                                     '2fKDtQqXvN8 @ 00:02:07].',
                                     'Ask who gets paid if you say yes before anything else [Custom '
                                     'Accounting CPA — kHunRhH725w @ 00:02:05].']}}],
 'pull_quote': 'One of the things that we found analytically is that cash flow underwriting tells you '
               "something that's wholly different from what a credit report tells you [Clair — 0yvzUb3pOi4 "
               '@ 00:11:59].',
 'diagram_id': 'diag-04',
 'action_checklist': ['Capture bank data at the very start of the application journey so the experience '
                      'feels like a soft credit pull [Plaid — 19g4JF1baYw @ 00:05:37].',
                      'Run the Link process for each financial institution the borrower wants in the '
                      'report, rather than assuming one access token covers everything [Plaid — '
                      '98Lq6Fb-bwo @ 00:00:22].',
                      'Set include_insights to true so transactions are categorized with '
                      'loan-decisioning-specific categories [Plaid — 98Lq6Fb-bwo @ 00:01:56].',
                      'Pick the right vendor before writing any API or batch integration, then blend '
                      'output with existing models [Plaid — EqDA5J4mM68 @ 00:27:33].',
                      'Configure days requested deliberately, starting from the 60-day default and '
                      'extending up to 2 years where the file needs it [Cloud Maven, Inc — Y86OyG6Qr7E @ '
                      '00:03:14].',
                      'Before the next captive premium is due, confirm it has paid a claim, that no money '
                      'was loaned back, and that required disclosures were filed [Custom Accounting CPA — '
                      'kHunRhH725w @ 00:07:02].'],
 'statutory_citations': [{'title': 'Plaid — Lend smarter with cash flow data | Plaid Effects 2024 product '
                                   'deep dive [00:12:01]',
                          'url': 'https://www.youtube.com/watch?v=nbgqxHERL5Y&t=721s',
                          'relevance': 'Primary practitioner testimony on income-stream detection rates, '
                                       'dollar-weighted precision, and the manual-review failures that '
                                       'forced automation.'},
                         {'title': 'Clair — Beyond FICO: How Real-Time Bank Data is Reinventing '
                                   'Underwriting with Jason Rosen [00:11:59]',
                          'url': 'https://www.youtube.com/watch?v=0yvzUb3pOi4&t=719s',
                          'relevance': 'Primary practitioner testimony on cash flow underwriting being '
                                       'orthogonal to the credit report and on categorization as the '
                                       'single point of failure.'},
                         {'title': 'BadCredit Industry News — Who Benefits Most From UltraFICO? FICO '
                                   'Breaks It Down [00:00:58]',
                          'url': 'https://www.youtube.com/watch?v=vTMNnZeG5iY&t=58s',
                          'relevance': 'Primary practitioner testimony on calibrating a cash flow score to '
                                       'the 300 to 850 scale and on consumer permissioning as the '
                                       'trigger.'},
                         {'title': 'Risk Management Advisors — Are 831(b) Insurance Companies Still '
                                   'Viable? [00:03:04]',
                          'url': 'https://www.youtube.com/watch?v=2fKDtQqXvN8&t=184s',
                          'relevance': 'Primary practitioner testimony on 831(b) tax court case counts, '
                                       'verdict outcomes, and the pricing conduct that drew enforcement.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '9JES_-fM9rQ',
                       'title': 'Instant Link and LendScore 2',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'Plaid sends back consumer permissioned insights in under two seconds.',
                       'tip': 'Plaid sends back consumer permissioned insights in under two seconds.',
                       'timestamp': 34,
                       'timestamp_seconds': 34,
                       'timestamp_label': '[00:00:34]',
                       'url': 'https://www.youtube.com/watch?v=9JES_-fM9rQ&t=34s',
                       'markdown': '[00:00:34](https://www.youtube.com/watch?v=9JES_-fM9rQ&t=34s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9JES_-fM9rQ',
                       'title': 'Instant Link and LendScore 2',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'One major thing has always stood between lenders and cash flow data: '
                               'friction.',
                       'tip': 'One major thing has always stood between lenders and cash flow data: '
                              'friction.',
                       'timestamp': 4,
                       'timestamp_seconds': 4,
                       'timestamp_label': '[00:00:04]',
                       'url': 'https://www.youtube.com/watch?v=9JES_-fM9rQ&t=4s',
                       'markdown': '[00:00:04](https://www.youtube.com/watch?v=9JES_-fM9rQ&t=4s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'zXgeW2D5W8I',
                       'title': 'Plaid’s LendScore Explained: Is This the Future of Credit? '
                                '#plaidlendscore',
                       'channel': 'Starr Carter',
                       'author': 'Starr Carter',
                       'text': 'Subprime and prime lenders can cut risk 10 to 20% without reducing '
                               'originations.',
                       'tip': 'Subprime and prime lenders can cut risk 10 to 20% without reducing '
                              'originations.',
                       'timestamp': 122,
                       'timestamp_seconds': 122,
                       'timestamp_label': '[00:02:02]',
                       'url': 'https://www.youtube.com/watch?v=zXgeW2D5W8I&t=122s',
                       'markdown': '[00:02:02](https://www.youtube.com/watch?v=zXgeW2D5W8I&t=122s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'zXgeW2D5W8I',
                       'title': 'Plaid’s LendScore Explained: Is This the Future of Credit? '
                                '#plaidlendscore',
                       'channel': 'Starr Carter',
                       'author': 'Starr Carter',
                       'text': 'And as consumers, we need awareness before we click connect.',
                       'tip': 'And as consumers, we need awareness before we click connect.',
                       'timestamp': 469,
                       'timestamp_seconds': 469,
                       'timestamp_label': '[00:07:49]',
                       'url': 'https://www.youtube.com/watch?v=zXgeW2D5W8I&t=469s',
                       'markdown': '[00:07:49](https://www.youtube.com/watch?v=zXgeW2D5W8I&t=469s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EqDA5J4mM68',
                       'title': 'Plaid Effects 2025 | Smarter lending with cash flow insights',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'Like, you gotta pick the right vendor.',
                       'tip': 'Like, you gotta pick the right vendor.',
                       'timestamp': 1653,
                       'timestamp_seconds': 1653,
                       'timestamp_label': '[00:27:33]',
                       'url': 'https://www.youtube.com/watch?v=EqDA5J4mM68&t=1653s',
                       'markdown': '[00:27:33](https://www.youtube.com/watch?v=EqDA5J4mM68&t=1653s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EqDA5J4mM68',
                       'title': 'Plaid Effects 2025 | Smarter lending with cash flow insights',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'We know that nearly 20% of Americans are living without a credit score.',
                       'tip': 'We know that nearly 20% of Americans are living without a credit score.',
                       'timestamp': 855,
                       'timestamp_seconds': 855,
                       'timestamp_label': '[00:14:15]',
                       'url': 'https://www.youtube.com/watch?v=EqDA5J4mM68&t=855s',
                       'markdown': '[00:14:15](https://www.youtube.com/watch?v=EqDA5J4mM68&t=855s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'te7pIUV0-uQ',
                       'title': 'LendScore, explained: A first-of-its-kind credit risk score for modern '
                                'lending',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': "The score predicts likelihood of default in 12 months, and it's designed "
                               'to complement, not replace a traditional credit score.',
                       'tip': "The score predicts likelihood of default in 12 months, and it's designed to "
                              'complement, not replace a traditional credit score.',
                       'timestamp': 14,
                       'timestamp_seconds': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=te7pIUV0-uQ&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=te7pIUV0-uQ&t=14s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0yvzUb3pOi4',
                       'title': 'Beyond FICO: How Real-Time Bank Data is Reinventing Underwriting with '
                                'Jason Rosen',
                       'channel': 'Clair',
                       'author': 'Clair',
                       'text': 'But if you get that step wrong, everything else that you do is going to be '
                               'compromised, right?',
                       'tip': 'But if you get that step wrong, everything else that you do is going to be '
                              'compromised, right?',
                       'timestamp': 863,
                       'timestamp_seconds': 863,
                       'timestamp_label': '[00:14:23]',
                       'url': 'https://www.youtube.com/watch?v=0yvzUb3pOi4&t=863s',
                       'markdown': '[00:14:23](https://www.youtube.com/watch?v=0yvzUb3pOi4&t=863s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0yvzUb3pOi4',
                       'title': 'Beyond FICO: How Real-Time Bank Data is Reinventing Underwriting with '
                                'Jason Rosen',
                       'channel': 'Clair',
                       'author': 'Clair',
                       'text': 'So about 50% of the US population has a credit score below prime.',
                       'tip': 'So about 50% of the US population has a credit score below prime.',
                       'timestamp': 563,
                       'timestamp_seconds': 563,
                       'timestamp_label': '[00:09:23]',
                       'url': 'https://www.youtube.com/watch?v=0yvzUb3pOi4&t=563s',
                       'markdown': '[00:09:23](https://www.youtube.com/watch?v=0yvzUb3pOi4&t=563s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9Di1hMiUgl0',
                       'title': 'Plaid Effects 2024 | Credit Update',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'In the background, Ascend pulls my credit score and sees I have a six '
                               "eighty below their approval threshold of seven hundred but I don't see a "
                               'decline.',
                       'tip': 'In the background, Ascend pulls my credit score and sees I have a six '
                              "eighty below their approval threshold of seven hundred but I don't see a "
                              'decline.',
                       'timestamp': 118,
                       'timestamp_seconds': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=9Di1hMiUgl0&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=9Di1hMiUgl0&t=118s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UgIqHCQ3pDE',
                       'title': 'How Plaid Works',
                       'channel': 'TruFinancials',
                       'author': 'TruFinancials',
                       'text': 'so we can go ahead and choose based off of the last four numbers of the '
                               'account number.',
                       'tip': 'so we can go ahead and choose based off of the last four numbers of the '
                              'account number.',
                       'timestamp': 102,
                       'timestamp_seconds': 102,
                       'timestamp_label': '[00:01:42]',
                       'url': 'https://www.youtube.com/watch?v=UgIqHCQ3pDE&t=102s',
                       'markdown': '[00:01:42](https://www.youtube.com/watch?v=UgIqHCQ3pDE&t=102s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'okEKwvVZc4Q',
                       'title': 'Experian and Plaid: Smarter, faster lending starts here',
                       'channel': 'Experian',
                       'author': 'Experian',
                       'text': 'After consenting, a Plaid token is shared with Experian to leverage cash '
                               "flow analytics and insights to help increase Claudia's visibility and her "
                               'score.',
                       'tip': 'After consenting, a Plaid token is shared with Experian to leverage cash '
                              "flow analytics and insights to help increase Claudia's visibility and her "
                              'score.',
                       'timestamp': 78,
                       'timestamp_seconds': 78,
                       'timestamp_label': '[00:01:18]',
                       'url': 'https://www.youtube.com/watch?v=okEKwvVZc4Q&t=78s',
                       'markdown': '[00:01:18](https://www.youtube.com/watch?v=okEKwvVZc4Q&t=78s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nbgqxHERL5Y',
                       'title': 'Lend smarter with cash flow data | Plaid Effects 2024 product deep dive',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': "We're able to detect 92% of all income streams with a dollar weighted "
                               'precision or accuracy rates of 90% on those detected streams.',
                       'tip': "We're able to detect 92% of all income streams with a dollar weighted "
                              'precision or accuracy rates of 90% on those detected streams.',
                       'timestamp': 721,
                       'timestamp_seconds': 721,
                       'timestamp_label': '[00:12:01]',
                       'url': 'https://www.youtube.com/watch?v=nbgqxHERL5Y&t=721s',
                       'markdown': '[00:12:01](https://www.youtube.com/watch?v=nbgqxHERL5Y&t=721s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nbgqxHERL5Y',
                       'title': 'Lend smarter with cash flow data | Plaid Effects 2024 product deep dive',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'Manual workflows are slow, expensive and prone to human error.',
                       'tip': 'Manual workflows are slow, expensive and prone to human error.',
                       'timestamp': 455,
                       'timestamp_seconds': 455,
                       'timestamp_label': '[00:07:35]',
                       'url': 'https://www.youtube.com/watch?v=nbgqxHERL5Y&t=455s',
                       'markdown': '[00:07:35](https://www.youtube.com/watch?v=nbgqxHERL5Y&t=455s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Y86OyG6Qr7E',
                       'title': 'Plaid Bank Connect: Streamline Loan Applications with Real-Time Financial '
                                'Data through Salesforce',
                       'channel': 'Cloud Maven, Inc',
                       'author': 'Cloud Maven, Inc',
                       'text': 'here you can see the number of days requested which we have set set to 60 '
                               'by default but it can be set to any number of days that you want up to 2 '
                               'years.',
                       'tip': 'here you can see the number of days requested which we have set set to 60 '
                              'by default but it can be set to any number of days that you want up to 2 '
                              'years.',
                       'timestamp': 194,
                       'timestamp_seconds': 194,
                       'timestamp_label': '[00:03:14]',
                       'url': 'https://www.youtube.com/watch?v=Y86OyG6Qr7E&t=194s',
                       'markdown': '[00:03:14](https://www.youtube.com/watch?v=Y86OyG6Qr7E&t=194s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vTMNnZeG5iY',
                       'title': 'Who Benefits Most From UltraFICO? FICO Breaks It Down',
                       'channel': 'BadCredit Industry News',
                       'author': 'BadCredit Industry News',
                       'text': 'So again, the score itself really goes from 300 to 850.',
                       'tip': 'So again, the score itself really goes from 300 to 850.',
                       'timestamp': 58,
                       'timestamp_seconds': 58,
                       'timestamp_label': '[00:00:58]',
                       'url': 'https://www.youtube.com/watch?v=vTMNnZeG5iY&t=58s',
                       'markdown': '[00:00:58](https://www.youtube.com/watch?v=vTMNnZeG5iY&t=58s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '19g4JF1baYw',
                       'title': 'Plaid Effects 2025 | Cash flow data update for lending',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'Plaid has powered over 45 million verifications, boosting speed and '
                               'efficiency for hundreds of lenders, including Oportun, Upstart, YouLend, '
                               'and Rocket Mortgage.',
                       'tip': 'Plaid has powered over 45 million verifications, boosting speed and '
                              'efficiency for hundreds of lenders, including Oportun, Upstart, YouLend, '
                              'and Rocket Mortgage.',
                       'timestamp': 110,
                       'timestamp_seconds': 110,
                       'timestamp_label': '[00:01:50]',
                       'url': 'https://www.youtube.com/watch?v=19g4JF1baYw&t=110s',
                       'markdown': '[00:01:50](https://www.youtube.com/watch?v=19g4JF1baYw&t=110s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kHunRhH725w',
                       'title': 'Captive Insurance for Dentists: Tax Break or IRS Trap? | Vault Episode 8',
                       'channel': 'Custom Accounting CPA',
                       'author': 'Custom Accounting CPA',
                       'text': 'Setup typically runs twenty-five to forty thousand dollars, and annual '
                               'operating costs between thirty-five to sixty thousand dollars.',
                       'tip': 'Setup typically runs twenty-five to forty thousand dollars, and annual '
                              'operating costs between thirty-five to sixty thousand dollars.',
                       'timestamp': 377,
                       'timestamp_seconds': 377,
                       'timestamp_label': '[00:06:17]',
                       'url': 'https://www.youtube.com/watch?v=kHunRhH725w&t=377s',
                       'markdown': '[00:06:17](https://www.youtube.com/watch?v=kHunRhH725w&t=377s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '98Lq6Fb-bwo',
                       'title': 'Plaid Assets in 3 Minutes',
                       'channel': 'Plaid',
                       'author': 'Plaid',
                       'text': 'When everything is ready – a process that typically takes 10-40 seconds – '
                               'we will notify you through a webhook, sending along the report ID.',
                       'tip': 'When everything is ready – a process that typically takes 10-40 seconds – '
                              'we will notify you through a webhook, sending along the report ID.',
                       'timestamp': 103,
                       'timestamp_seconds': 103,
                       'timestamp_label': '[00:01:43]',
                       'url': 'https://www.youtube.com/watch?v=98Lq6Fb-bwo&t=103s',
                       'markdown': '[00:01:43](https://www.youtube.com/watch?v=98Lq6Fb-bwo&t=103s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2fKDtQqXvN8',
                       'title': 'Are 831(b) Insurance Companies Still Viable?',
                       'channel': 'Risk Management Advisors',
                       'author': 'Risk Management Advisors',
                       'text': 'so when you go out and you can buy a policy in the traditional market for '
                               "five thousand dollars and you're charging fifty thousand dollars inside "
                               "your own captive the IRS says that's not valid and reasonable and I think "
                               'the IRS got it right in that circumstance.',
                       'tip': 'so when you go out and you can buy a policy in the traditional market for '
                              "five thousand dollars and you're charging fifty thousand dollars inside "
                              "your own captive the IRS says that's not valid and reasonable and I think "
                              'the IRS got it right in that circumstance.',
                       'timestamp': 127,
                       'timestamp_seconds': 127,
                       'timestamp_label': '[00:02:07]',
                       'url': 'https://www.youtube.com/watch?v=2fKDtQqXvN8&t=127s',
                       'markdown': '[00:02:07](https://www.youtube.com/watch?v=2fKDtQqXvN8&t=127s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FwttUumxFTk',
                       'title': 'Plaid Explained in 2026: I Tested It For Loans And Accounts And My '
                                'Experience Will Help You Win',
                       'channel': 'Your Solvent Uncle',
                       'author': 'Your Solvent Uncle',
                       'text': 'So plot settled a class action uh in which it agreed to pay $58 million to '
                               'individuals who had used its interface including Venmo, Robin Hood, and '
                               'Coinbase users.',
                       'tip': 'So plot settled a class action uh in which it agreed to pay $58 million to '
                              'individuals who had used its interface including Venmo, Robin Hood, and '
                              'Coinbase users.',
                       'timestamp': 512,
                       'timestamp_seconds': 512,
                       'timestamp_label': '[00:08:32]',
                       'url': 'https://www.youtube.com/watch?v=FwttUumxFTk&t=512s',
                       'markdown': '[00:08:32](https://www.youtube.com/watch?v=FwttUumxFTk&t=512s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'}]}
