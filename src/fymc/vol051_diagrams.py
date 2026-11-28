from __future__ import annotations

VOLUME_051_SUBTITLE = 'Sovereign lending paperwork, cash-flow underwriting on permissioned bank feeds, origination and servicing stacks, ACH authorization and return discipline, ping-post lead auctions, and captive insurance structures built on real risk rather than the tax bill'

VOLUME_051_POSITIONING_ALTERNATIVES = [{'title': 'The Paperwork Shield Playbook',
  'subtitle': 'Immunity claims, revenue splits, assignment proof and insurer substance as '
              'practitioners actually litigate them',
  'audience': 'Consumer-side litigators, compliance leads and operators evaluating sovereign lending '
              'and micro-captive exposure',
  'research_basis': 'Built from narrators reporting the tribes received about 1% of the revenue, the '
                    '$500 loan ending near $1,925, the testified point that a bill of sale is not an '
                    'assignment, and counsel advising the captive be built to look like a mini State '
                    'Farm.',
  'sources': ['https://www.youtube.com/watch?v=QCTqy3OF5xI&t=912s',
              'https://www.youtube.com/watch?v=QCTqy3OF5xI&t=173s',
              'https://www.youtube.com/watch?v=awvdb18r-m0&t=260s',
              'https://www.youtube.com/watch?v=jtTn_nilq44&t=311s',
              'https://www.youtube.com/watch?v=z0N7M2G5IcE&t=346s'],
  'validation_status': 'Grounded strictly in Vol. 051 YouTube practitioner transcripts.'},
 {'title': 'Cash Flow Rails Operator Manual',
  'subtitle': 'Permissioned bank data, bank statement arithmetic, origination modules and ACH '
              'authorization discipline in one stack',
  'audience': 'Lending product managers, underwriters and payments operators building or repairing a '
              'digital lending stack',
  'research_basis': 'Draws on operators reporting cut risk 10 to 20% without reducing originations, '
                    'the 2.43 times debt service coverage walk against a 1.25 bank look-for, the eight '
                    'to 12 module origination platform warning, and the Nacha return-rate ceilings of '
                    'under 0.5%, under 3% and under 15%.',
  'sources': ['https://www.youtube.com/watch?v=zXgeW2D5W8I&t=122s',
              'https://www.youtube.com/watch?v=7j70UnqB2iM&t=104s',
              'https://www.youtube.com/watch?v=uQApvydfLfA&t=95s',
              'https://www.youtube.com/watch?v=PDPNoXCUPyI&t=87s',
              'https://www.youtube.com/watch?v=X_53_6SnqPU&t=240s'],
  'validation_status': 'Grounded strictly in Vol. 051 YouTube practitioner transcripts.'},
 {'title': 'Captive Economics Before the Tax Pitch',
  'subtitle': 'Premium base, cell versus sole parent, domicile choice and the ten-year loss-ratio test '
              'practitioners price first',
  'audience': 'Business owners, CPAs and captive managers screening 831(b) and protected cell programs',
  'research_basis': 'Assembled from the break-even put at about a million dollars a premium, the '
                    'twenty one thousand dollars in taxes example on a 1.5 million dollar underwriting '
                    'profit, the cell entry that avoids paying in the 250 or more capital requirement, '
                    'and the loss ratio less than 30% over a 10-year period listed-transaction prong.',
  'sources': ['https://www.youtube.com/watch?v=_W9-tSu09Mc&t=436s',
              'https://www.youtube.com/watch?v=buUoAlZp2jo&t=224s',
              'https://www.youtube.com/watch?v=pMU0CEweQBo&t=253s',
              'https://www.youtube.com/watch?v=vz1thcFbUkU&t=893s',
              'https://www.youtube.com/watch?v=2ZuFDEEE9yA&t=38s'],
  'validation_status': 'Grounded strictly in Vol. 051 YouTube practitioner transcripts.'}]

def build_volume_051_diagrams_data() -> list[dict]:
    return [{'diagram_id': 'diag-01-sovereign-shield-paperwork-sequence',
  'chapter_number': 1,
  'chart_type': 'process_flow',
  'title': 'Sovereign Shield Paperwork Sequence',
  'subtitle': 'From immunity claim to documented fee split and audit posture',
  'caption': 'Narrators tracing the Tucker operation report the tribes received about 1% of the '
             'revenue from the lending businesses they supposedly owned [Sun and Soil — QCTqy3OF5xI @ '
             '00:15:12], and that a borrower who took out $500 could end up paying around $1,925, most '
             'of it fees [Sun and Soil — QCTqy3OF5xI @ 00:02:53].',
  'assumptions_note': 'Assumes the practitioner framing that federally recognized tribes are '
                      'indisputably governments [Uncivil Law — awvdb18r-m0 @ 00:04:20] while some '
                      'tribes were doing some very questionable lending at some very high interest '
                      'rates [Uncivil Law — awvdb18r-m0 @ 00:01:08]; captive steps assume the mini '
                      'State Farm construction standard [Derek Kaczmarek — z0N7M2G5IcE @ 00:05:46].',
  'note': 'Step ordering follows the operator gates on auto-renewal and choice of law [Sun and Soil — '
          'QCTqy3OF5xI @ 00:36:02] and on assignment proof, where a bill of sale is not an assignment '
          '[KillDebt & ParkerGPT: The New Way To Law — jtTn_nilq44 @ 00:05:11].',
  'stages': [{'step': '01',
              'label': 'Establish governmental status',
              'value': 'Step 1',
              'detail': 'Start from the testified baseline that federally recognized tribes are '
                        'indisputably governments [Uncivil Law — awvdb18r-m0 @ 00:04:20].'},
             {'step': '02',
              'label': 'Document the revenue split',
              'value': 'Step 2',
              'detail': 'Prosecutors reported the tribes received about 1% of the revenue while the '
                        'rest flowed out [Sun and Soil — QCTqy3OF5xI @ 00:15:12].'},
             {'step': '03',
              'label': 'Stress-test the renewal chain',
              'value': 'Step 3',
              'detail': 'A borrower who took out $500 could end up paying around $1,925, and most of '
                        'that was fees [Sun and Soil — QCTqy3OF5xI @ 00:02:53].'},
             {'step': '04',
              'label': 'Verify licensing and assignment proof',
              'value': 'Step 4',
              'detail': 'A bill of sale is not an assignment, and a bill of sale with no chain of '
                        'title leaves no case [KillDebt & ParkerGPT: The New Way To Law — jtTn_nilq44 '
                        '@ 00:05:11].'},
             {'step': '05',
              'label': 'Build the insurer to look real',
              'value': 'Step 5',
              'detail': 'Build the captive to look like a mini State Farm or mini Allstate rather than '
                        '12 separate policies for esoteric risk [Derek Kaczmarek — z0N7M2G5IcE @ '
                        '00:05:46].'}]},
 {'diagram_id': 'diag-02-ach-authorization-funnel',
  'chapter_number': 6,
  'chart_type': 'funnel',
  'title': 'ACH Origination Funnel from Permission to Settled Debit',
  'subtitle': 'Permission first, validation second, return math third',
  'caption': 'Adaptiv Payments lists the three return rates Nacha watches: unauthorized returns need '
             'to stay under 0.5%, administrative returns under 3%, and all returns together under 15% '
             '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:01:27].',
  'assumptions_note': 'Stage indices are clean integers, not measured conversion data. Validation '
                      'stage assumes first-time collection screening: a merchant collecting a payment '
                      'for the first time from a customer bank account must first screen that account '
                      '[Chargent — vELrJwZ8O2I @ 00:01:21].',
  'note': 'Routine returns land in about two banking days while consumer unauthorized claims run '
          'commonly up to 60 calendar days [Jay Get It — X_53_6SnqPU @ 00:04:00], and the National '
          'Automated Clearing House Association sets the ACH Operating Rules [Jay Get It — o6qVbKUtezc '
          '@ 00:00:42]. [CandiMentor — IyBqvVGCgFs @ 00:08:20] [Consumer Reviews — UFrj0veHEXg @ '
          '00:02:52]',
  'stages': [{'label': 'Authorization captured with retrievable proof',
              'value': 100,
              'display': '100',
              'conversion': 'Stage 1 of 5',
              'detail': 'Store the authorization and the audit trail that supports it, timestamps, '
                        'change history and channel evidence [Jay Get It — p0g4uXQQ2pc @ 00:04:12].'},
             {'label': 'Account screened before first debit',
              'value': 80,
              'display': '80',
              'conversion': 'Stage 2 of 5',
              'detail': 'A merchant collecting a payment for the first time from a customer bank '
                        'account must first screen that account to ensure it is real and has not been '
                        'flagged for fraud [Chargent — vELrJwZ8O2I @ 00:01:21].'},
             {'label': 'SEC code and role mapped',
              'value': 60,
              'display': '60',
              'conversion': 'Stage 3 of 5',
              'detail': 'A client can actually be all three types of participants, so role definition '
                        'drives liability [EPCOR - Electronic Payments Core of Knowledge — zKbTD2ZQl7c '
                        '@ 00:01:11].'},
             {'label': 'Daily file originated and monitored',
              'value': 40,
              'display': '40',
              'conversion': 'Stage 4 of 5',
              'detail': 'You also monitor returns and anomalies, because return patterns are one of '
                        'the fastest ways a bank decides your program is risky [Jay Get It — '
                        'p0g4uXQQ2pc @ 00:02:49].'},
             {'label': 'Settled before fulfilment',
              'value': 20,
              'display': '20',
              'conversion': 'Stage 5 of 5',
              'detail': 'On large orders wait for the payment to settle before you ship, and block any '
                        'account that comes back unauthorized [High-Risk Merchant Accounts | Adaptiv '
                        'Payments — PDPNoXCUPyI @ 00:03:02].'}]},
 {'diagram_id': 'diag-03-bank-statement-revenue-waterfall',
  'chapter_number': 3,
  'chart_type': 'waterfall',
  'title': 'Bank Statement Revenue Waterfall on a Stacked Advance File',
  'subtitle': 'Back out non-revenue credits, then count funder debits',
  'caption': 'The underwriter totals the debit side and states the merchant is paying $15,000 per '
             'week, which is like $60,000 per month, pushing the file into four positions [SamKSells — '
             'IucMAL7rHj8 @ 00:01:58].',
  'assumptions_note': 'Bar values are the literal transaction amounts cited by the underwriter walking '
                      'a submission: an online banking transfer of $200, a Zelle of 1363, and another '
                      '$100 that must not be counted as revenue [SamKSells — IucMAL7rHj8 @ 00:00:55]; '
                      'no totals are extrapolated beyond the quoted figures.',
  'note': 'Four positions already puts the file in high-risk territory [SamKSells — IucMAL7rHj8 @ '
          '00:02:14], and rescuing a stacked file means calling for payoffs, as when OnDeck has got a '
          'balance of 1 grand [SamKSells — IucMAL7rHj8 @ 00:04:13].',
  'bars': [{'label': 'Gross credits on the statement',
            'value': 60000,
            'display': '$60,000 per month',
            'kind': 'total'},
           {'label': 'Online banking transfer backed out',
            'value': -200,
            'display': '$200',
            'kind': 'deduction'},
           {'label': 'Zelle credit backed out', 'value': -1363, 'display': '1363', 'kind': 'deduction'},
           {'label': 'Second small transfer backed out',
            'value': -100,
            'display': '$100',
            'kind': 'deduction'},
           {'label': 'Weekly funder holdback load',
            'value': -15000,
            'display': '$15,000 per week',
            'kind': 'deduction'},
           {'label': 'True revenue basis for the decision',
            'value': 43337,
            'display': 'Remaining credits after non-revenue items',
            'kind': 'result'}]},
 {'diagram_id': 'diag-04-cash-flow-signal-bands',
  'chapter_number': 2,
  'chart_type': 'horizontal_bars',
  'title': 'Cash Flow Underwriting Signal Bands Reported by Operators',
  'subtitle': 'What permissioned bank data moved, as testified',
  'unit': 'percent as quoted by the practitioner',
  'caption': 'Subprime and prime lenders can cut risk 10 to 20% without reducing originations [Starr '
             'Carter — zXgeW2D5W8I @ 00:02:02], and nearly 20% of Americans are living without a '
             'credit score [Plaid — EqDA5J4mM68 @ 00:14:15].',
  'assumptions_note': 'Bands reproduce only the ranges practitioners spoke aloud; where a single '
                      'figure was given, min, typical and max repeat that figure. About 50% of the US '
                      'population has a credit score below prime [Clair — 0yvzUb3pOi4 @ 00:09:23].',
  'note': 'The score predicts likelihood of default in 12 months and is designed to complement, not '
          'replace a traditional credit score [Plaid — te7pIUV0-uQ @ 00:00:14], with cut risk 10 to '
          '20% without reducing originations reported alongside over 25% better underwriting '
          'performance [Plaid — te7pIUV0-uQ @ 00:01:32]. [Plaid — nbgqxHERL5Y @ 00:12:01]',
  'bars': [{'label': 'Risk cut reported without reducing originations',
            'min': 10,
            'max': 20,
            'typical': 15,
            'display': '10 to 20%'},
           {'label': 'Underwriting performance improvement claimed',
            'min': 25,
            'max': 25,
            'typical': 25,
            'display': 'over 25%'},
           {'label': 'Americans living without a credit score',
            'min': 20,
            'max': 20,
            'typical': 20,
            'display': 'nearly 20%'},
           {'label': 'US population scoring below prime',
            'min': 50,
            'max': 50,
            'typical': 50,
            'display': 'about 50%'},
           {'label': 'Income streams detected by the model',
            'min': 90,
            'max': 92,
            'typical': 92,
            'display': '92% of income streams at 90% dollar-weighted precision'}]},
 {'diagram_id': 'diag-05-servicing-and-draw-decision-gates',
  'chapter_number': 5,
  'chart_type': 'decision_tree',
  'title': 'Servicing Decision Gates from Soft Pull to Draw Release',
  'subtitle': 'Screen, cadence, draw discipline, decision reconstruction',
  'caption': 'Bryce rejects a lot of draw requests because borrowers do not submit pictures, do not '
             'upload receipts and do not upload lien waivers [Hard Money Mastermind — mRmQe26Bkmk @ '
             '00:29:27].',
  'assumptions_note': 'Gates assume the collapsed pipeline the operator runs, new, underwriting, on '
                      'hold, ready to close, where moving a file to underwriting auto-emails title '
                      '[Hard Money Mastermind — mRmQe26Bkmk @ 00:13:45].',
  'note': 'Contact caps are jurisdiction-aware: in the state of Massachusetts you can text or dial '
          'twice per week and that is it [First Associates — 8oaE81mJJgk @ 00:13:56]; auditability '
          'means rebuilding an AI credit decision from 6 months ago with the exact data, model version '
          'and logic [Intellivon — 96hxOgX-45U @ 00:07:46].',
  'nodes': [{'gate': 'G1',
             'question': 'Was the soft credit pulled before anyone talked to the applicant',
             'pass_next': 'Advance to the collapsed pipeline stage of underwriting [Hard Money '
                          'Mastermind — mRmQe26Bkmk @ 00:13:45]',
             'fail_action': 'Pull first, as with the applicant sitting at like a 480 before even '
                            'talking to them [Hard Money Mastermind — mRmQe26Bkmk @ 00:07:05]'},
            {'gate': 'G2',
             'question': 'Is the dialer and texting cadence jurisdiction-aware before the first '
                         'campaign',
             'pass_next': 'Run omni channel rather than single channel phone call [First Associates — '
                          '8oaE81mJJgk @ 00:26:14]',
             'fail_action': 'Encode the caps, since Massachusetts allows a text or dial twice per week '
                            'and that is it [First Associates — 8oaE81mJJgk @ 00:13:56]'},
            {'gate': 'G3',
             'question': 'Did the draw packet arrive with pictures, receipts and lien waivers',
             'pass_next': 'Release the approved draw against the funded schedule [Hard Money '
                          'Mastermind — mRmQe26Bkmk @ 00:27:51]',
             'fail_action': 'Reject or fund partially, as with 20,000 instead of 27 on a $27,000 '
                            'approved draw [Hard Money Mastermind — mRmQe26Bkmk @ 00:29:27]'},
            {'gate': 'G4',
             'question': 'Can the credit decision be reconstructed with the exact data, model version '
                         'and logic',
             'pass_next': 'Keep the model in production and continue monitoring fraud signals '
                          '[Intellivon — 96hxOgX-45U @ 00:01:16]',
             'fail_action': 'Stop and rebuild the decision record from 6 months ago before scaling '
                            '[Intellivon — 96hxOgX-45U @ 00:07:46]'}]},
 {'diagram_id': 'diag-06-protected-cell-core-architecture',
  'chapter_number': 11,
  'chart_type': 'org_architecture',
  'title': 'Sponsored Core and Cell Architecture',
  'subtitle': 'One license, segregated cells, shared service providers',
  'caption': 'Instead of two pure captives, run one sponsored captive with one captive manager, one '
             'service, one set of auditor reports and tax filings [Captive Insurance Partners — '
             'YsItShSvngw @ 00:01:26].',
  'assumptions_note': 'Assumes the core is capitalized and set up properly, letting a participant '
                      'start a cell with really none of its own capital rather than paying in the 250 '
                      'or more capital requirement [Carr, Riggs & Ingram — pMU0CEweQBo @ 00:04:13].',
  'note': 'All the assets, liabilities, obligations, capital surplus do not cross the board to share '
          'between cells [Captive Insurance Partners — YsItShSvngw @ 00:00:42], while most domiciles '
          'require a combining schedule where you detail out cell by cell [Carr, Riggs & Ingram — '
          'pMU0CEweQBo @ 00:12:13].',
  'center': {'role': 'Sponsored core carrying the insurance license',
             'headcount': 'One captive manager, one service, one set of auditor reports',
             'focus': 'Host operating cells on a single license so participants save cost and fees and '
                      'some just rent a cell [Captive Insurance Partners — YsItShSvngw @ 00:01:06]'},
  'spokes': [{'role': 'Cell participant entering on core capital',
              'type': 'Protected cell',
              'kpi': 'Enters without paying in the 250 or more capital requirement [Carr, Riggs & '
                     'Ingram — pMU0CEweQBo @ 00:04:13]'},
             {'role': 'Cell outgrowing the series',
              'type': 'Standalone conversion candidate',
              'kpi': 'Relatively easy to pull out of the cell series and then relicense and capitalize '
                     'as their own standalone captive [Carr, Riggs & Ingram — pMU0CEweQBo @ 00:05:23]'},
             {'role': 'Single parent captive program',
              'type': 'Sole-parent structure',
              'kpi': 'Fits an owner with the timeline, the money and the history looking at a 15, 20, '
                     '30-year expectation of captive performance [Westwood Insurance Group — '
                     '2ZuFDEEE9yA @ 00:01:59]'},
             {'role': 'Domicile regulator oversight',
              'type': 'Regulatory counterparty',
              'kpi': 'All domiciles look at each cell as a regulated entity getting the same oversight '
                     'as a standalone program [Carr, Riggs & Ingram — pMU0CEweQBo @ 00:12:13]'}]},
 {'diagram_id': 'diag-07-origination-stack-build-buckets',
  'chapter_number': 4,
  'chart_type': 'stacked_comparison',
  'title': 'Origination and Management Stack Build Buckets',
  'subtitle': 'Where the quoted foundational build budget lands',
  'total_range': '$120,000 to $250,000',
  'caption': "Intellivon's quoted investment ballpark for a solid foundational custom loan management "
             'system carrying all the core modules plus pretty standard integrations is $120,000 to '
             '$250,000 [Intellivon — JUI8qfkJUS4 @ 00:06:14].',
  'assumptions_note': 'Bucket lows and highs are an allocation of the single quoted $120,000 to '
                      '$250,000 foundational range [Intellivon — JUI8qfkJUS4 @ 00:06:14] across the '
                      'module families practitioners describe; no separate per-module price was '
                      'testified. The origination platform is typically made of eight to 12 modules '
                      '[THE FINTECH BA — uQApvydfLfA @ 00:01:35].',
  'note': 'Decision engine returns approved, rejected, more information, or human underwriter referral '
          'in under two seconds [Sukhjinder Singh | Fintech — KYcpACxbJ9I @ 00:03:16], and the core '
          'banking handoff must create the loan account, disburse funds, generate the EMI schedule and '
          'update liabilities as one structured request [Rajat Kalra - Product Manager at JP Morgan — '
          'SM7pHFQ31jE @ 00:04:07].',
  'buckets': [{'label': 'Intake and application capture',
               'low': 20000,
               'high': 45000,
               'notes': 'Ask only the minimum required information first, build trust, then go deeper, '
                        'because most people drop off if the form looks long or confusing [Sukhjinder '
                        'Singh | Fintech — KYcpACxbJ9I @ 00:01:36]'},
              {'label': 'Bureau, eligibility and decision engine',
               'low': 35000,
               'high': 80000,
               'notes': 'Validation bands matter: the condition is 300 to 900, and a 200 input returns '
                        'an invalid bureau score [THE FINTECH BA — ZBrzcR_EFcw @ 00:04:41]'},
              {'label': 'Sanction, booking and disbursement handoff',
               'low': 35000,
               'high': 75000,
               'notes': 'One structured request must create the loan account, disburse funds, generate '
                        'the EMI schedule and update liabilities [Rajat Kalra - Product Manager at JP '
                        'Morgan — SM7pHFQ31jE @ 00:04:07]'},
              {'label': 'Audit trail, exception handling and portals',
               'low': 30000,
               'high': 50000,
               'notes': 'The timestamped audit trail must show identity verification complete while '
                        'income evidence still needs review [CandiMentor — 0KlUiQug0g0 @ 00:10:56]'}]},
 {'diagram_id': 'diag-08-captive-tax-posture-roadmap',
  'chapter_number': 12,
  'chart_type': 'timeline_roadmap',
  'title': 'Captive Underwriting Profit and Audit Posture Roadmap',
  'subtitle': 'Premium base, treaty year, release, and listed-transaction testing',
  'caption': 'Risk Management Advisors walks a retained underwriting profit year and concludes the '
             'insurance company only pays twenty one thousand dollars in taxes, not tax on the entire '
             '1.5 million dollar underwriting profit [Risk Management Advisors — buUoAlZp2jo @ '
             '00:03:44].',
  'assumptions_note': 'Phases assume the break-even premium base Phil Haloka puts at about a million '
                      'dollars a premium [Complete Captive — _W9-tSu09Mc @ 00:07:16] and the '
                      'small-insurer ceiling of $2.9 million of premiums in 2026 [The Money Rules — '
                      'ghWNFv2r1sk @ 00:00:42].',
  'note': 'A policy issued late in a calendar year stretches the treaty window to 26 months long '
          '[Complete Captive — 7-OxIUaUZz0 @ 00:06:19], and a loss ratio less than 30% over a 10-year '
          'period trips the listed-transaction threshold [Cherry Bekaert — vz1thcFbUkU @ 00:14:53].',
  'weeks': [{'week': 'Phase 1',
             'title': 'Prove the premium base clears break-even',
             'deliverable': 'Document the premium base against the break-even of about a million '
                            'dollars a premium before paying any manager fee [Complete Captive — '
                            '_W9-tSu09Mc @ 00:07:16]',
             'gate': 'A group captive collecting four hundred and fifty thousand dollars a premium is '
                     'upside down 24 Grand [Complete Captive — _W9-tSu09Mc @ 00:05:23]'},
            {'week': 'Phase 2',
             'title': 'Map the treaty year and the election ceiling',
             'deliverable': 'Measure the real treaty year, since a policy issued late in a calendar '
                            'year stretches the window to 26 months long [Complete Captive — '
                            '7-OxIUaUZz0 @ 00:06:19]',
             'gate': 'Confirm premiums stay inside the stated ceiling of $2.9 million of premiums in '
                     '2026 [The Money Rules — ghWNFv2r1sk @ 00:00:42]'},
            {'week': 'Phase 3',
             'title': 'Hold the profit until the actuary releases it',
             'deliverable': 'In the 831B space, once the actuary says that you are good to go, you '
                            'then just dividend out the money however you see fit [Captive Insurance '
                            'Partners — opEoYk6-yKI @ 00:01:41]',
             'gate': 'Reject open-ended discretion in the subscription, membership or operating '
                     'agreement over who is due underwriting profits [Complete Captive — 7-OxIUaUZz0 @ '
                     '00:02:44]'},
            {'week': 'Phase 4',
             'title': 'Test the arrangement against enforcement prongs',
             'deliverable': 'Price the ten-year loss-ratio test, where a ratio less than 30% over a '
                            '10-year period trips the listed-transaction threshold [Cherry Bekaert — '
                            'vz1thcFbUkU @ 00:14:53]',
             'gate': 'If you are doing it just for the tax benefits, the IRS calls that a straw man '
                     '[Tax Goddess - Top 1% Tax Strategist in USA — hjFCoZlqkyE @ 00:05:26]'}]}]
