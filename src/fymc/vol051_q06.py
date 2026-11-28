from __future__ import annotations

CHAPTER_6 = {'id': 'Q6',
 'chapter_id': 'Q6',
 'chapter_number': 6,
 'question_number': 6,
 'slug': 'ach-echeck-rails-origination-authorization-sec-codes-returns',
 'question_prompt': 'How do I actually originate ACH debits and eChecks as a lender — authorizations, SEC '
                    'codes, account validation, returns and Check 21?',
 'kicker': 'Q6 / THE BIG MONEY PLAYBOOKS',
 'title': 'ACH and eCheck Rails: Origination, Authorization, SEC Codes, and Returns',
 'subtitle': 'High-risk ACH and eCheck acceptance when cards are hard to get, what the ACH network does '
             'and who the participants are, third-party senders explained, the WEB debit account '
             'validation rule, originator basics for running a clean daily file, ACH rules and Reg E, '
             'return codes and what they mean, Check 21 image-based check processing for high-risk '
             'accounts, direct bank payments versus card fees, and processing an individual ACH or eCheck '
             'transaction',
 'layout_template': 'step_by_step_blueprint',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners selling, underwriting, and operating these rails agree on one '
                      'hierarchy: permission first, validation second, return math third. Adaptiv Payments '
                      'treats eChecks as the second rail when cards are hard to get, then prices the risk '
                      "through the ODFI's return exposure, with unauthorized returns under 0.5%, "
                      'administrative returns under 3%, and all returns under 15% [High-Risk Merchant '
                      'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:01:27]. Jay Get It drills the same '
                      'discipline from the rulebook side: debits must be authorized with retrievable '
                      'proof, SEC codes work as shipping labels, and routine returns land within about two '
                      'banking days while consumer unauthorized claims run up to 60 calendar days [Jay Get '
                      'It — X_53_6SnqPU @ 00:04:00]. Chargent and Jay Get It date the WEB debit validation '
                      'mandate differently, hrmerchant pushes Check 21 as a route around ACH rules, and '
                      'Nacha with EPCOR argues role definition decides who carries liability [Stronghold — '
                      'v1PI68D5Nl4 @ 00:00:21]. [hrmerchant — clOx5EaX2kE @ 00:00:32]',
 'key_metrics': [{'label': 'Return-rate ceilings the ODFI polices',
                  'metric': 'Return-rate ceilings the ODFI polices',
                  'value': 'Unauthorized under 0.5%, administrative under 3%, all returns under 15%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Adaptiv Payments lists the three return rates Nacha watches and says '
                             'breaching them forces the bank to bring the rate down or stop your ACH '
                             'processing',
                  'source': '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:01:27]'},
                 {'label': 'Same Day ACH per-payment ceiling',
                  'metric': 'Same Day ACH per-payment ceiling',
                  'value': 'Up to one million dollars per payment',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Jay Get It cites Nacha's public Same Day ACH overview listing the current "
                             'per-payment limit while stressing speed does not remove the rule set',
                  'source': '[Jay Get It — X_53_6SnqPU @ 00:05:18]'},
                 {'label': 'Consumer unauthorized return window',
                  'metric': 'Consumer unauthorized return window',
                  'value': 'Commonly up to 60 calendar days',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jay Get It contrasts routine returns landing in about two banking days with '
                             'extended consumer unauthorized reason codes because consumers may not notice '
                             'immediately',
                  'source': '[Jay Get It — X_53_6SnqPU @ 00:04:00]'},
                 {'label': 'Annual network volume and value',
                  'metric': 'Annual network volume and value',
                  'value': 'More than 31 billion transactions, more than $80 trillion estimated total '
                           'value',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Stronghold quantifies last year's ACH traffic while describing why Nacha's "
                             'rulemaking and consensus building across stakeholders matters',
                  'source': '[Stronghold — v1PI68D5Nl4 @ 00:00:21]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every operator on these rails starts from the same frame: ACH is a batch '
                              'network for bank-to-bank transfers that can move both credits and debits, '
                              'but it processes in windows, not instantly, which is exactly why planning '
                              'effective dates, reconciling settlement, and handling exceptions is the '
                              'real daily job [Jay Get It — p0g4uXQQ2pc @ 00:01:06]. Credits push money '
                              'out, think payroll or vendor payments, and debits pull money in, think '
                              'collections or bill pay, and debits operationally carry more dispute and '
                              'fraud risk, so authorization and validation practices have to be stronger '
                              'there [Jay Get It — p0g4uXQQ2pc @ 00:01:24]. Adaptiv Payments frames the '
                              'commercial case bluntly: when card processing is hard to get for your '
                              'business, ACH is a strong second way to get paid, and an eCheck is simply '
                              "an ACH debit from a customer's checking account with no paper check needed, "
                              'pulled straight from their bank once they hand over routing and account '
                              'numbers plus permission [High-Risk Merchant Accounts | Adaptiv Payments — '
                              'PDPNoXCUPyI @ 00:00:00]. The volume argument is why banks tolerate the '
                              'exposure at all: Stronghold counts more than 31 billion ACH transactions '
                              'last year with an estimated total value of more than $80 trillion '
                              '[Stronghold — v1PI68D5Nl4 @ 00:00:21].',
                              'The second consensus point is the timing asymmetry that wrecks '
                              'undercapitalized originators. Cards are approved in seconds and ACH is not, '
                              'because there is no real-time check that the money is there; payments '
                              'usually settle in one or two business days, or the same day with Same Day '
                              'ACH, which handles payments up to a million dollars [High-Risk Merchant '
                              'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:00:33]. The risk lives in '
                              'returns: if the account does not have the money the bank sends the payment '
                              'back, usually within 2 banking days, but if a consumer says they never '
                              'authorized the debit they can return it for up to 60 days, so you can ship '
                              'an order and lose the money two months later [High-Risk Merchant Accounts | '
                              'Adaptiv Payments — PDPNoXCUPyI @ 00:00:50]. Jay Get It teaches the same '
                              'split from the rulebook side: routine returns for insufficient funds, '
                              'account closed, or no account often happen within about two banking days '
                              'after settlement, while certain consumer unauthorized return reasons '
                              'commonly run up to 60 calendar days [Jay Get It — X_53_6SnqPU @ 00:04:00]. '
                              'hrmerchant, selling into high-risk and medium-risk books, describes funds '
                              'processed, cleared, and debited or credited to your account within two '
                              'business days [hrmerchant — clOx5EaX2kE @ 00:00:32]. That window is the '
                              'entire underwriting conversation.',
                              'Third, every speaker converges on authorization as the load-bearing '
                              'control. Jay Get It: if you remember one thing, ACH debits must be '
                              'authorized and you need proof, which means the permission matches the '
                              'method used, online, phone, written, or in-person, and the originator can '
                              'demonstrate that permission [Jay Get It — tVBHrseMStc @ 00:02:28]. The '
                              'minimum elements are who is paying, what you are doing, credit or debit, '
                              'where the account and routing details are, and when the transactions will '
                              'happen [Jay Get It — p0g4uXQQ2pc @ 00:03:23]. SEC codes carry that '
                              'permission into the network like a shipping label, telling the network what '
                              'kind of entry it is and which rule set applies, with PPD for consumer '
                              'entries, WEB for online-initiated consumer debits, TEL for phone-authorized '
                              'debits, and CCD for business-to-business payments [Jay Get It — tVBHrseMStc '
                              '@ 00:03:06]. Great West Pay runs the same mapping and adds RCC for remote '
                              'check capture, warning that TEL and WEB carry stricter requirements because '
                              'of higher fraud risk, including authentication and fraud detection systems '
                              "[Great West Pay — C4Dq0J1_x-U @ 00:01:32]. Adaptiv's street version: online "
                              'is WEB with a clear agreement, phone is TEL with a recorded call or written '
                              'notice, a signed form is PPD, and keep every authorization [High-Risk '
                              'Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:01:48].'],
               'table': {'caption': 'Baseline consensus across the practitioners on what ACH and eCheck '
                                    'origination actually requires before a single debit is sent '
                                    '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                    '00:01:27]',
                         'headers': ['Consensus Point',
                                     'What The Speakers Agree On',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['Network shape and settlement rhythm',
                                   'A batch network for bank-to-bank transfers that processes in windows, '
                                   'not instantly',
                                   'Effective dates, settlement reconciliation, and exception handling '
                                   'become the daily control loop',
                                   '[Jay Get It — p0g4uXQQ2pc @ 00:01:06]'],
                                  ['eCheck definition for high-risk merchants',
                                   "An eCheck is simply an ACH debit pulled from a customer's checking "
                                   'account',
                                   'Routing number, account number, and explicit permission replace the '
                                   'paper check entirely',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:00:16]'],
                                  ['Return-rate ceilings the bank enforces',
                                   'Unauthorized under 0.5%, administrative returns under 3%, and all '
                                   'returns together under 15%',
                                   'Go over and your bank must bring the rate down or stop your ACH '
                                   'processing',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:01:27]'],
                                  ['Extended consumer unauthorized window',
                                   'Consumer unauthorized reason codes commonly reach up to 60 calendar '
                                   'days after settlement',
                                   'Goods already shipped can be clawed back long after the deposit looks '
                                   'final',
                                   '[Jay Get It — X_53_6SnqPU @ 00:04:00]'],
                                  ['Authorization is the dispute battleground',
                                   'The number one cause of ACH debit disputes is authorization problems, '
                                   'not technology',
                                   'Whoever can produce matching proof fastest avoids eating the loss on '
                                   'that debit',
                                   '[Jay Get It — tVBHrseMStc @ 00:06:26]'],
                                  ['Third party sender role definition',
                                   "A provider using its own bank account to settle clients' payments is a "
                                   'third party sender',
                                   'Appropriate agreements and risk controls must sit behind that '
                                   'originating role',
                                   '[Nacha — 5wzW3KaTmLg @ 00:00:21]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Turning the rail on follows a fixed sequence. Great West Pay: first you '
                              'submit your application, then the underwriting team reviews your business, '
                              'and once approved you receive transaction limits and can begin processing '
                              'payments through phone, website, recurring billing, or B2B flows [Great '
                              'West Pay — C4Dq0J1_x-U @ 00:00:24]. Pricing is not a published rate card; '
                              'it depends on return rates, risk exposure, back processing costs, and '
                              'profit margins, and for high-risk businesses or faster funding requirements '
                              'discount rates may apply [Great West Pay — C4Dq0J1_x-U @ 00:00:52]. Adaptiv '
                              'is specific about the application file: business formation documents and '
                              'EIN, ID for every owner with 25% or more, recent bank statements, a sample '
                              'of your authorization language, how you validate accounts, and your return '
                              'history if you have processed ACH before [High-Risk Merchant Accounts | '
                              'Adaptiv Payments — PDPNoXCUPyI @ 00:04:11]. On economics, expect a fee per '
                              'payment, a fee on each return, and sometimes a monthly fee, while high-risk '
                              'ACH accounts often start with a reserve and a daily or monthly processing '
                              'limit that grows as you build a clean history [High-Risk Merchant Accounts '
                              '| Adaptiv Payments — PDPNoXCUPyI @ 00:03:37].',
                              'Validation is where WEB debit money actually gets protected, and the '
                              'operators teach it as a wiring job rather than a policy memo. Chargent '
                              'dates the mandate: in 2018 Nacha members approved the web debit account '
                              'validation rule to improve transactional security, with the plan that it '
                              'would be fully enforced on March 19, 2022, requiring the originator to use '
                              'a commercially reasonable means to determine that the account number to be '
                              'used for the web debit is a valid, legitimate open account at the RDFI, '
                              'which in plain terms means screening a first-time bank account to confirm '
                              'it is real and has not been flagged for fraud [Chargent — vELrJwZ8O2I @ '
                              '00:00:29]. Jay Get It puts the WEB Debit Account Validation requirement as '
                              'effective March 19, 2021, and stresses the rule is flexible on method but '
                              'not flexible on having a control [Jay Get It — X_53_6SnqPU @ 00:04:38]. The '
                              'method menu is instant verification, micro entries, database checks, and '
                              'risk-based step-up validation, blended so low-friction instant methods run '
                              'first and step-up triggers when risk increases [Jay Get It — p0g4uXQQ2pc @ '
                              "00:05:38]. Adaptiv agrees instant verification through the customer's bank "
                              'login is smoothest and micro-deposits work too [High-Risk Merchant Accounts '
                              '| Adaptiv Payments — PDPNoXCUPyI @ 00:02:07].',
                              'Day two of the operation is exception handling, and the control center is '
                              'daily reconciliation: confirm file acceptance, match settlement to what you '
                              'expected, and track exceptions like NOCs, returns, and rejects, treating '
                              'settlement as the midpoint rather than the finish line [Jay Get It — '
                              'p0g4uXQQ2pc @ 00:06:11]. A notice of change does not mean the transaction '
                              'failed; the RDFI is telling you that some piece of account information, '
                              'like an account number or transaction code, needs to be updated, and '
                              'originators are expected to act on it promptly [Jay Get It — p0g4uXQQ2pc @ '
                              '00:06:44]. Returns arrive as three character identifiers starting with the '
                              'letter R followed by two digits, like R01, R07, or R10, and fall into five '
                              'categories covering account issues, authorization problems, insufficient '
                              'funds, stop payments, and bank errors, with unauthorized claims potentially '
                              'requiring a written statement of unauthorized debit, a WSUD [Jay Get It — '
                              "Y5ace5WXta4 @ 00:00:59]. On the intake screen, CARET Legal's flow is "
                              'mechanical: toggle from credit and debit cards to eCheck ACH, enter account '
                              'owner, routing and account numbers, account type, billing address, and the '
                              'email address used to remit an electronic receipt [CARET Legal — '
                              '1vQhNdWgHOM @ 00:01:24].'],
               'table': {'caption': 'Hard specs, ceilings, and documentation the speakers name when '
                                    'standing up an ACH or eCheck program [Jay Get It — X_53_6SnqPU @ '
                                    '00:05:18]',
                         'headers': ['Mechanic Or Lever',
                                     'Exact Spec Or Number Taught',
                                     'Where It Bites In Operations',
                                     'Expert Source'],
                         'rows': [['Same Day ACH per-payment ceiling',
                                   "Nacha's published overview lists a current limit of up to one million "
                                   'dollars',
                                   'Faster money movement raises the cost of mistakes, so controls must '
                                   'match the speed',
                                   '[Jay Get It — X_53_6SnqPU @ 00:05:18]'],
                                  ['Proposed ceiling expansion to watch',
                                   'In late 2025 Nacha sought input on raising the limit to ten million '
                                   'dollars',
                                   'Described as a proposal rather than a final rule, so teams must stay '
                                   'current',
                                   '[Jay Get It — X_53_6SnqPU @ 00:05:37]'],
                                  ['Large-ticket B2B capacity',
                                   'Businesses can now send up to $100,000 per transaction over the rail',
                                   'Makes the rail a better option for large business-to-business payments '
                                   'versus cards',
                                   '[Payment Depot — izP_hHHo9g4 @ 00:01:26]'],
                                  ['Beneficial owner documentation package',
                                   'ID required for every owner holding 25% or more of the business',
                                   'Assembled alongside formation documents, EIN, bank statements, and '
                                   'authorization language samples',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:04:11]'],
                                  ['B2B unauthorized return window',
                                   'A business has only 2 banking days to return a debit as unauthorized, '
                                   'not 60',
                                   'That asymmetry makes CCD business debits much lower risk than consumer '
                                   'debits',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:03:02]'],
                                  ['Check 21 as a separate legal track',
                                   'Check 21 dealings are managed by uniform commercial code check laws, '
                                   'not ACH rules',
                                   'High-risk providers use it as an option alongside the more restrained '
                                   'rule set',
                                   '[hrmerchant — NRkO1EY1kSM @ 00:00:31]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Wiring Tricks The Operators Actually Run',
                           'body': 'These are the configuration and evidence habits the speakers describe '
                                   'as the difference between a boring ACH book and a program the bank '
                                   'throttles, starting with validation that lives in the gateway instead '
                                   'of in a checklist [Chargent — vELrJwZ8O2I @ 00:02:20].',
                           'items': ['Wire validation once at the gateway, not per transaction: reach out '
                                     'to your account executive to get set up with the Lyons Data account, '
                                     'configure the payment gateway in the app to enable ACH validation, '
                                     'enter the credentials on that same page, and save so first-time ACH '
                                     'transactions are validated automatically [Chargent — vELrJwZ8O2I @ '
                                     '00:02:20]',
                                     'Let the stack recognize returning payers so recurring billing '
                                     'detects that account validation has already been completed for those '
                                     'bank accounts and processes transactions accordingly, with no extra '
                                     'steps for you or your customers [Chargent — vELrJwZ8O2I @ 00:02:34]',
                                     'Store the authorization and the audit trail that supports it, '
                                     'timestamps, change history, and channel evidence, use version '
                                     'control to prove what the customer agreed to at the time, and set an '
                                     'internal SLA so proof retrieval is fast when a dispute lands [Jay '
                                     'Get It — p0g4uXQQ2pc @ 00:03:55]',
                                     'Watch for repeat returns from the same account, block any account '
                                     'that comes back unauthorized, and on large orders wait for the '
                                     'payment to settle before you ship [High-Risk Merchant Accounts | '
                                     'Adaptiv Payments — PDPNoXCUPyI @ 00:03:02]']},
               'sop_steps': [{'step': 1,
                              'title': 'Underwrite yourself before the ODFI does',
                              'action': 'Assemble the origination file and run the approval sequence in '
                                        'order',
                              'detail': 'Bring business formation documents and EIN, ID for every owner '
                                        'with 25% or more, recent bank statements, a sample of your '
                                        'authorization language, how you validate accounts, and your '
                                        'return history if you have processed before [High-Risk Merchant '
                                        'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:04:11], then '
                                        'follow the deployment path of application approval, underwriting, '
                                        'bank verification, payment integration, and proper authorization '
                                        'setup [Great West Pay — C4Dq0J1_x-U @ 00:02:15].'},
                             {'step': 2,
                              'title': 'Lock the channel-to-SEC-code decision rule',
                              'action': 'Document the mapping so the same choice gets made every time',
                              'detail': 'Online consumer bill enrollment maps to WEB, vendor invoice '
                                        'payments are typically CCD, and employee payroll is commonly PPD, '
                                        'with the goal being documented mapping rather than memorization '
                                        '[Jay Get It — p0g4uXQQ2pc @ 00:05:04]; pair each code with the '
                                        'matching proof, a clear online agreement for WEB, a recorded call '
                                        'or written notice before a TEL debit, and a signed form for PPD '
                                        '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                        '00:01:48].'},
                             {'step': 3,
                              'title': 'Validate first-use accounts before the first debit',
                              'action': 'Screen the account, then automate the screen inside the gateway',
                              'detail': "For online debits validate the customer's account before the "
                                        "first payment, using instant verification through the customer's "
                                        'bank login as the smoothest route or micro-deposits as the '
                                        'fallback, because validation stops wrong and closed accounts '
                                        'before they turn into returns [High-Risk Merchant Accounts | '
                                        'Adaptiv Payments — PDPNoXCUPyI @ 00:02:07]; then enable ACH '
                                        'validation in the gateway configuration and save so the check '
                                        'runs on its own [Chargent — vELrJwZ8O2I @ 00:02:20].'},
                             {'step': 4,
                              'title': 'Run daily reconciliation with a return triage loop',
                              'action': 'Classify, contain, investigate, and resolve every exception the '
                                        'same way',
                              'detail': 'Confirm file acceptance, match settlement to what you expected, '
                                        'and track NOCs, returns, and rejects daily so issues get caught '
                                        'early and return trends stay under control [Jay Get It — '
                                        'p0g4uXQQ2pc @ 00:06:11]; route each code by role, with the '
                                        'originating bank ensuring transactions are valid, the receiving '
                                        'bank notifying on a return, and merchants responding and stopping '
                                        'billing if required [Jay Get It — Y5ace5WXta4 @ 00:03:04].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Ceiling math is the first place these operators split. Adaptiv Payments '
                              'frames the rail for high-risk merchants by telling applicants that ACH '
                              'payments usually settle in one or two business days, or the same day with '
                              'Same Day ACH, which handles payments up to a million dollars [High-Risk '
                              'Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:00:33]. Jay Get It '
                              "reaches the same figure from the network side, pointing at Nacha's public "
                              'Same Day ACH overview and its current per-payment limit of up to one '
                              'million dollars [Jay Get It — X_53_6SnqPU @ 00:05:18], then immediately '
                              'warns operators not to build around it permanently: in late 2025 Nacha '
                              'sought input on a proposal to raise the Same Day ACH limit to ten million '
                              'dollars, which he labels a proposal and not a final rule, signalling '
                              'potential future changes [Jay Get It — X_53_6SnqPU @ 00:05:37]. Payment '
                              'Depot pitches a completely different ceiling to the same buyer, telling '
                              'owners that businesses can also now send up to $100,000 per transaction, '
                              'making it a better option for large B2B payments [Payment Depot — '
                              'izP_hHHo9g4 @ 00:01:26]. Nothing reconciles those numbers for the operator '
                              'sitting between them, so the real split is which ceiling you quote when you '
                              'tell a client an invoice clears on this rail.',
                              'The WEB debit validation mandate produces a flat date conflict. Chargent '
                              'tells Salesforce operators the rule is currently in effect and that, as of '
                              'the filming of the video, the plan is that it will be fully enforced on '
                              'March 19, 2022, tracing it back to 2018 when Nacha members approved the WEB '
                              'debit account validation rule to improve transactional security for the ACH '
                              'network [Chargent — vELrJwZ8O2I @ 00:00:29]. Jay Get It states the opposite '
                              "date outright: for online consumer debits, Nacha's WEB Debit Account "
                              'Validation requirement became effective March 19, 2021, and it requires '
                              'validating first-use consumer account information for online debit payments '
                              '[Jay Get It — X_53_6SnqPU @ 00:04:38]. The method split matters more than '
                              'the date. Adaptiv Payments tells merchants that instant verification '
                              "through the customer's bank login is the smoothest way, that micro-deposits "
                              'work too, and that either way validation stops wrong and closed accounts '
                              'before they turn into returns [High-Risk Merchant Accounts | Adaptiv '
                              'Payments — PDPNoXCUPyI @ 00:02:23]. Chargent runs the inverse playbook, '
                              'handing validation to a partner so the process is entirely managed on the '
                              'back end, with the app detecting returning customers, knowing the account '
                              'validation has already been completed, and leaving no extra steps for you '
                              'or your customers [Chargent — vELrJwZ8O2I @ 00:02:48].',
                              'Rail choice itself is contested. hrmerchant pushes Check 21 as an escape '
                              'hatch, arguing high-risk merchant providers found an exceptional option to '
                              'the more restrained ACH rules because high-risk Check 21 processing is '
                              'managed by certain laws regarding checks in the uniform commercial code '
                              'that have nothing to do with the ACH rules [hrmerchant — NRkO1EY1kSM @ '
                              "00:00:31]. The same shop's ACH pitch keeps both rails live: Check 21 "
                              'converts a paper check into an electronic check, the image is sent to the '
                              'bank instead of physically transporting paper, and funds are processed, '
                              'cleared and debited or credited to your account within two business days '
                              '[hrmerchant — clOx5EaX2kE @ 00:00:32]. Great West Pay folds the paper-check '
                              'route into the code table instead, listing RCC as remote check capture '
                              'alongside PPD for recurring, WEB for online, TEL for phone and CCD for '
                              'business-to-business, and insisting choosing the correct code ensures '
                              'proper processing and reduces risk [Great West Pay — C4Dq0J1_x-U @ '
                              '00:01:47]. Adaptiv Payments rejects the replacement framing entirely: it is '
                              'a solid backup while your card processing is under review, and for most '
                              'businesses a second rail next to cards, not a full replacement, because '
                              'many customers still prefer to pay by card [High-Risk Merchant Accounts | '
                              'Adaptiv Payments — PDPNoXCUPyI @ 00:03:37].'],
               'key_metrics': [{'label': 'Same Day ACH payment ceiling quoted to high-risk merchants',
                                'metric': 'Same Day ACH payment ceiling quoted to high-risk merchants',
                                'value': 'up to a million dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Stated while contrasting one-or-two business day settlement '
                                           'against same-day settlement for high-risk ACH origination.',
                                'source': '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                          '00:00:33]'},
                               {'label': 'Per-transaction send ceiling cited for large B2B ACH',
                                'metric': 'Per-transaction send ceiling cited for large B2B ACH',
                                'value': '$100,000 per transaction',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Offered as the reason ACH became a better option than paper '
                                           'checks for large business-to-business payments.',
                                'source': '[Payment Depot — izP_hHHo9g4 @ 00:01:26]'},
                               {'label': 'Proposed higher Same Day ACH limit under consultation',
                                'metric': 'Proposed higher Same Day ACH limit under consultation',
                                'value': 'ten million dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Described as input sought in late 2025 on a proposal, '
                                           'explicitly labelled a proposal rather than a final rule.',
                                'source': '[Jay Get It — X_53_6SnqPU @ 00:05:37]'}],
               'table': {'caption': 'Contested positions on ACH ceilings, validation timing, rail '
                                    'selection and sender classification, as argued by the named '
                                    'practitioners [Jay Get It — X_53_6SnqPU @ 00:05:18].',
                         'headers': ['Contested Decision',
                                     'Position As Stated',
                                     'Operator Consequence Claimed',
                                     'Expert Source'],
                         'rows': [['Same-day settlement ceiling for high-risk merchants',
                                   'Same Day ACH handles payments up to a million dollars',
                                   'Lets larger orders move on the bank rail instead of waiting one or two '
                                   'business days',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:00:33]'],
                                  ['Per-transaction ceiling quoted to business owners',
                                   'Businesses can now send up to $100,000 per transaction',
                                   'Framed as making ACH a better option for large B2B payments than paper '
                                   'checks',
                                   '[Payment Depot — izP_hHHo9g4 @ 00:01:26]'],
                                  ['Whether to plan around the current Same Day cap',
                                   'Late 2025 input was sought on raising the limit to ten million dollars',
                                   'Signals potential future changes, but it is a proposal and not a final '
                                   'rule',
                                   '[Jay Get It — X_53_6SnqPU @ 00:05:37]'],
                                  ['When the WEB debit validation mandate bites',
                                   'Rule currently in effect with full enforcement planned for March 19, '
                                   '2022',
                                   'Merchants collecting bank details online must screen the account on '
                                   'first use',
                                   '[Chargent — vELrJwZ8O2I @ 00:00:29]'],
                                  ['Whether to route high-risk checks off the ACH rulebook',
                                   'Check 21 sits under uniform commercial code check laws, not the ACH '
                                   'rules',
                                   'Marketed as an exceptional option to the more restrained ACH rules',
                                   '[hrmerchant — NRkO1EY1kSM @ 00:00:31]'],
                                  ['How a processor decides it is a third-party sender',
                                   'Four self-test questions on origination, bank agreement, settlement '
                                   'and obligation',
                                   'Answer them with your financial institution before you initiate client '
                                   'files',
                                   '[Nacha — 5wzW3KaTmLg @ 00:00:58]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Return-rate ceilings are the enforcement edge every speaker circles. '
                              'Adaptiv Payments spells out the thresholds plainly: Nacha watches three '
                              'return rates, unauthorized returns need to stay under 0.5%, administrative '
                              'returns like closed or invalid accounts under 3%, and all returns together '
                              'under 15%, and if you go over, your bank has to bring the rate down, or '
                              'stop your ACH processing [High-Risk Merchant Accounts | Adaptiv Payments — '
                              'PDPNoXCUPyI @ 00:01:27]. Great West Pay states the same consequence without '
                              'the numbers, warning that NACHA governs all ACH transactions and failing to '
                              'follow their rules can result in penalties, monitoring programs, or even '
                              'loss of ACH access, because compliance is not optional, it is essential '
                              '[Great West Pay — C4Dq0J1_x-U @ 00:01:32]. Jay Get It explains why the bank '
                              'usually moves first: you monitor returns and anomalies because return '
                              'patterns are one of the fastest ways a bank decides your program is risky '
                              '[Jay Get It — p0g4uXQQ2pc @ 00:02:49]. He then closes the loop on '
                              'exceptions, noting returns happen when a transaction cannot be completed or '
                              'is sent back, patterns matter, and too many returns can trigger risk '
                              'reviews or limitations from your bank [Jay Get It — p0g4uXQQ2pc @ '
                              '00:07:18].',
                              'The expensive trap is the late unauthorized claim. Adaptiv Payments walks '
                              'the asymmetry: if the account does not have the money the bank sends the '
                              'payment back, usually within 2 banking days, but if a consumer says they '
                              'never authorized the debit, they can return it for up to 60 days, so you '
                              'can ship an order and lose the money two months later [High-Risk Merchant '
                              'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:00:50]. Jay Get It confirms '
                              'the window from the rulebook side, saying routine returns often happen '
                              'within about two banking days after settlement, while for consumer accounts '
                              'certain unauthorized return reasons can have an extended timeframe, '
                              'commonly up to 60 calendar days, because consumers may not notice an issue '
                              'immediately, which is why missing authorization is expensive [Jay Get It — '
                              'X_53_6SnqPU @ 00:04:00]. He also names the paperwork that lands on the '
                              'biller: if a customer says a payment was unauthorized the bank may need to '
                              'collect a written statement of unauthorized debit, or WSUD, and merchants '
                              'must respond and stop billing if required [Jay Get It — Y5ace5WXta4 @ '
                              "00:01:58]. Adaptiv's counterweight is channel selection, since business "
                              'debits use CCD and a business has only 2 banking days to return a debit as '
                              'unauthorized, not 60 [High-Risk Merchant Accounts | Adaptiv Payments — '
                              'PDPNoXCUPyI @ 00:03:17].',
                              'Reversals are the second trap. Jay Get It is blunt that a reversal is not a '
                              'magic undo button, that some people try to use reversals like a take-back '
                              'when a payment does not go their way, and that you should treat reversals '
                              'like a fire extinguisher, document why you used it, and understand misuse '
                              'can trigger complaints, disputes, and enforcement attention [Jay Get It — '
                              'tVBHrseMStc @ 00:04:12]. He adds that Nacha has published rule changes '
                              'aimed at preventing improper reversals and strengthening enforcement tools '
                              'when reversals are abused [Jay Get It — X_53_6SnqPU @ 00:04:20]. The '
                              'quieter bottleneck is timing: cutoff is the last time your ODFI accepts '
                              'files and the effective date is when you intend posting settlement, so miss '
                              'a cutoff and your timeline shifts, which is why timing belongs inside the '
                              'SOP rather than inside a customer apology [Jay Get It — p0g4uXQQ2pc @ '
                              '00:06:11]. Adaptiv Payments prices the downside directly: expect a fee per '
                              'payment, a fee on each return, and sometimes a monthly fee, while high-risk '
                              'ACH accounts often start with a reserve and a daily or monthly limit on how '
                              'much you can process, with those limits usually growing as you build a '
                              'clean history [High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI '
                              '@ 00:03:53].'],
               'key_metrics': [{'label': 'Unauthorized return rate ceiling watched by the network',
                                'metric': 'Unauthorized return rate ceiling watched by the network',
                                'value': 'under 0.5%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Named alongside administrative returns under 3% and all '
                                           'returns together under 15%, with the bank forced to act if '
                                           'breached.',
                                'source': '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                          '00:01:27]'},
                               {'label': 'Extended consumer unauthorized return window',
                                'metric': 'Extended consumer unauthorized return window',
                                'value': 'commonly up to 60 calendar days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Contrasted against routine returns that often arrive within '
                                           'about two banking days after settlement.',
                                'source': '[Jay Get It — X_53_6SnqPU @ 00:04:00]'},
                               {'label': 'Business unauthorized return window on CCD debits',
                                'metric': 'Business unauthorized return window on CCD debits',
                                'value': 'only 2 banking days, not 60',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Cited as the reason business-to-business ACH is treated as '
                                           'much lower risk than consumer debits.',
                                'source': '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                          '00:03:17]'},
                               {'label': 'Error determination window driven by Regulation E',
                                'metric': 'Error determination window driven by Regulation E',
                                'value': 'within ten business days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Described as the window in many cases for a financial '
                                           'institution to determine whether an error occurred on an '
                                           'electronic transfer.',
                                'source': '[Jay Get It — X_53_6SnqPU @ 00:05:57]'}],
               'table': {'caption': 'Failure modes, triggers and economics checks named firsthand by the '
                                    'practitioners running ACH and eCheck origination [High-Risk Merchant '
                                    'Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:01:27].',
                         'headers': ['Failure Mode',
                                     'Trigger Reported By Practitioner',
                                     'Stated Consequence Or Check',
                                     'Expert Source'],
                         'rows': [['Return rate ceilings breached on consumer debits',
                                   'Unauthorized over 0.5%, administrative over 3%, or all returns over '
                                   '15%',
                                   'Your bank has to bring the rate down, or stop your ACH processing',
                                   '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                   '00:01:27]'],
                                  ['Losing the rail entirely for rule failures',
                                   'Failing to follow the rules that govern all ACH transactions',
                                   'Penalties, monitoring programs, or even loss of ACH access',
                                   '[Great West Pay — C4Dq0J1_x-U @ 00:01:32]'],
                                  ['Late unauthorized consumer claim after goods ship',
                                   'Consumer unauthorized reasons carrying an extended timeframe',
                                   'Commonly up to 60 calendar days, so missing authorization is expensive',
                                   '[Jay Get It — X_53_6SnqPU @ 00:04:00]'],
                                  ['Reversal used as a take-back instead of an error fix',
                                   'Team treats the reversal tool as a free reset button',
                                   'Misuse can trigger complaints, disputes, and enforcement attention',
                                   '[Jay Get It — tVBHrseMStc @ 00:04:12]'],
                                  ['Authorization proof cannot be produced fast enough',
                                   'No stored audit trail of timestamps, change history or channel '
                                   'evidence',
                                   'Set an internal SLA so proof retrieval is fast when a dispute lands',
                                   '[Jay Get It — p0g4uXQQ2pc @ 00:04:12]'],
                                  ['Unreadable check image on the Check 21 route',
                                   'Paper check written without legibility before the image is taken',
                                   'Clarity is of utmost importance, aiding steering clear of mistakes and '
                                   'overdrafts',
                                   '[hrmerchant — NRkO1EY1kSM @ 00:00:49]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Daily Controls The Speakers Say Keep The Rail Open',
                           'body': 'Jay Get It treats daily reconciliation as the control center of an ACH '
                                   'program: confirm file acceptance, match settlement to what you '
                                   'expected, and track exceptions like NOCs, returns, and rejects, '
                                   'because a consistent daily review is how originators catch issues '
                                   'early and keep return trends under control [Jay Get It — p0g4uXQQ2pc @ '
                                   '00:06:28].',
                           'items': ['Hold unauthorized returns under 0.5%, administrative returns under '
                                     '3%, and all returns together under 15%, because going over forces '
                                     'your bank to bring the rate down or stop your ACH processing '
                                     '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ '
                                     '00:01:27].',
                                     'For large orders, wait for the payment to settle before you ship, '
                                     'watch for repeat returns from the same account, and block any '
                                     'account that comes back unauthorized [High-Risk Merchant Accounts | '
                                     'Adaptiv Payments — PDPNoXCUPyI @ 00:03:02].',
                                     'Split return-code duties by role: the ODFI must ensure transactions '
                                     'are valid, the RDFI must notify if a return is initiated, and '
                                     'merchants must respond and stop billing if required [Jay Get It — '
                                     'Y5ace5WXta4 @ 00:03:04].',
                                     'Store the authorization plus the audit trail that supports it, '
                                     'including timestamps, change history and channel evidence, and use '
                                     'version control to prove what the customer agreed to at the time of '
                                     'the transaction [Jay Get It — p0g4uXQQ2pc @ 00:04:12].']}}],
 'pull_quote': 'If you remember one thing from today, let it be this: ACH debits must be authorized, and '
               'you need proof [Jay Get It — tVBHrseMStc @ 00:02:28].',
 'diagram_id': 'diag-02',
 'action_checklist': ['Apply for ACH alongside the card account and bring business formation documents and '
                      'EIN, ID for every owner with 25% or more, recent bank statements, a sample of your '
                      'authorization language, and your return history if you have processed ACH before '
                      '[High-Risk Merchant Accounts | Adaptiv Payments — PDPNoXCUPyI @ 00:04:11].',
                      'Map every channel to the right Standard Entry Class code before you originate: PPD '
                      'for consumer entries, WEB for online-initiated consumer debits, TEL for '
                      'phone-authorized debits, and CCD for business-to-business payments [Jay Get It — '
                      'tVBHrseMStc @ 00:03:06].',
                      "Validate the customer's account before the first online payment, using instant "
                      "verification through the customer's bank login as the smoothest way or "
                      'micro-deposits as the alternative [High-Risk Merchant Accounts | Adaptiv Payments — '
                      'PDPNoXCUPyI @ 00:02:23].',
                      'Answer the sender self-test with your financial institution: do I originate ACH, do '
                      "I have an agreement with my bank to initiate my client's files, am I using my own "
                      "bank to settle my client's work, do I have the underlying financial obligation "
                      '[Nacha — 5wzW3KaTmLg @ 00:00:58].',
                      'Run reconciliation every day to confirm file acceptance, match settlement to '
                      'expectations, and track NOCs, returns and rejects as they arrive, acting on notices '
                      'of change promptly [Jay Get It — p0g4uXQQ2pc @ 00:06:28].',
                      'When keying an eCheck, toggle from credit card and debit cards to eCheck ACH, then '
                      'provide account owner, routing and account numbers, account type, billing address '
                      'and the email address used to remit an electronic receipt [CARET Legal — '
                      '1vQhNdWgHOM @ 00:01:24].'],
 'statutory_citations': [{'title': 'High-Risk Merchant Accounts | Adaptiv Payments — High-Risk ACH '
                                   'Processing: How to Accept eChecks and Bank Payments (2026) [00:01:27]',
                          'url': 'https://www.youtube.com/watch?v=PDPNoXCUPyI&t=87s',
                          'relevance': 'Primary practitioner testimony on the three monitored return '
                                       'rates, ODFI return liability, and what happens to a high-risk ACH '
                                       'program that goes over them.'},
                         {'title': 'Jay Get It — ACH Rules (NACHA) Explained: Authorization, Returns, SEC '
                                   'Codes & Reg E [00:04:38]',
                          'url': 'https://www.youtube.com/watch?v=X_53_6SnqPU&t=278s',
                          'relevance': 'Primary practitioner testimony on WEB debit account validation for '
                                       'first-use consumer accounts and the extended unauthorized return '
                                       'timeframe.'},
                         {'title': 'Jay Get It — ACH Rules & Regulations Explained (NACHA) | '
                                   'Authorization, Returns & Compliance (2026) [00:02:28]',
                          'url': 'https://www.youtube.com/watch?v=tVBHrseMStc&t=148s',
                          'relevance': 'Primary practitioner testimony on authorization as the root of ACH '
                                       'debit disputes and the need for retrievable proof matching the '
                                       'channel used.'},
                         {'title': 'Nacha — What is a Third Party Sender [00:00:58]',
                          'url': 'https://www.youtube.com/watch?v=5wzW3KaTmLg&t=58s',
                          'relevance': 'Primary practitioner testimony on the self-test that separates an '
                                       'originator from a third-party sender in the ACH network.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'PDPNoXCUPyI',
                       'title': 'High-Risk ACH Processing: How to Accept eChecks and Bank Payments (2026)',
                       'channel': 'High-Risk Merchant Accounts | Adaptiv Payments',
                       'author': 'High-Risk Merchant Accounts | Adaptiv Payments',
                       'text': 'Nacha watches three return rates. Unauthorized returns need to stay under '
                               '0.5%. Administrative returns, like closed or invalid accounts, under 3%. '
                               'And all returns together, under 15%.',
                       'tip': 'Nacha watches three return rates. Unauthorized returns need to stay under '
                              '0.5%. Administrative returns, like closed or invalid accounts, under 3%. '
                              'And all returns together, under 15%.',
                       'timestamp': 87,
                       'timestamp_seconds': 87,
                       'timestamp_label': '[00:01:27]',
                       'url': 'https://www.youtube.com/watch?v=PDPNoXCUPyI&t=87s',
                       'markdown': '[00:01:27](https://www.youtube.com/watch?v=PDPNoXCUPyI&t=87s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PDPNoXCUPyI',
                       'title': 'High-Risk ACH Processing: How to Accept eChecks and Bank Payments (2026)',
                       'channel': 'High-Risk Merchant Accounts | Adaptiv Payments',
                       'author': 'High-Risk Merchant Accounts | Adaptiv Payments',
                       'text': 'And a business has only 2 banking days to return a debit as unauthorized, '
                               'not 60. That makes business-to-business ACH much lower risk than consumer '
                               'debits.',
                       'tip': 'And a business has only 2 banking days to return a debit as unauthorized, '
                              'not 60. That makes business-to-business ACH much lower risk than consumer '
                              'debits.',
                       'timestamp': 197,
                       'timestamp_seconds': 197,
                       'timestamp_label': '[00:03:17]',
                       'url': 'https://www.youtube.com/watch?v=PDPNoXCUPyI&t=197s',
                       'markdown': '[00:03:17](https://www.youtube.com/watch?v=PDPNoXCUPyI&t=197s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5wzW3KaTmLg',
                       'title': 'What is a Third Party Sender',
                       'channel': 'Nacha',
                       'author': 'Nacha',
                       'text': 'Do I originate ACH, do I have an agreement with my bank to initiate my '
                               "client's files, am I using my own bank to settle my client's work, do I "
                               'have the underlying financial obligation.',
                       'tip': 'Do I originate ACH, do I have an agreement with my bank to initiate my '
                              "client's files, am I using my own bank to settle my client's work, do I "
                              'have the underlying financial obligation.',
                       'timestamp': 58,
                       'timestamp_seconds': 58,
                       'timestamp_label': '[00:00:58]',
                       'url': 'https://www.youtube.com/watch?v=5wzW3KaTmLg&t=58s',
                       'markdown': '[00:00:58](https://www.youtube.com/watch?v=5wzW3KaTmLg&t=58s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vELrJwZ8O2I',
                       'title': 'Reduce Fraud with ACH Validation: Nacha Web Debit Rule | Chargent',
                       'channel': 'Chargent',
                       'author': 'Chargent',
                       'text': "If you're a merchant in the US that is collecting a payment for the first "
                               "time from your customer's bank account you must first screen that account "
                               "to ensure that it is real and that it hasn't been flagged for fraud.",
                       'tip': "If you're a merchant in the US that is collecting a payment for the first "
                              "time from your customer's bank account you must first screen that account "
                              "to ensure that it is real and that it hasn't been flagged for fraud.",
                       'timestamp': 81,
                       'timestamp_seconds': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=vELrJwZ8O2I&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=vELrJwZ8O2I&t=81s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vELrJwZ8O2I',
                       'title': 'Reduce Fraud with ACH Validation: Nacha Web Debit Rule | Chargent',
                       'channel': 'Chargent',
                       'author': 'Chargent',
                       'text': "This rule it's currently in effect and as of the filming of this video the "
                               'plan is that it will be fully enforced on March 19 2022.',
                       'tip': "This rule it's currently in effect and as of the filming of this video the "
                              'plan is that it will be fully enforced on March 19 2022.',
                       'timestamp': 29,
                       'timestamp_seconds': 29,
                       'timestamp_label': '[00:00:29]',
                       'url': 'https://www.youtube.com/watch?v=vELrJwZ8O2I&t=29s',
                       'markdown': '[00:00:29](https://www.youtube.com/watch?v=vELrJwZ8O2I&t=29s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'C4Dq0J1_x-U',
                       'title': 'ACH Processing | Direct Bank Payments | Get Paid Faster | Great West Pay '
                                '| #NACHA #ach #usbanks',
                       'channel': 'Great West Pay',
                       'author': 'Great West Pay',
                       'text': 'NACHA governs all ACH transactions. Failing to follow their rules can '
                               'result in penalties, monitoring programs, or even loss of ACH access.',
                       'tip': 'NACHA governs all ACH transactions. Failing to follow their rules can '
                              'result in penalties, monitoring programs, or even loss of ACH access.',
                       'timestamp': 92,
                       'timestamp_seconds': 92,
                       'timestamp_label': '[00:01:32]',
                       'url': 'https://www.youtube.com/watch?v=C4Dq0J1_x-U&t=92s',
                       'markdown': '[00:01:32](https://www.youtube.com/watch?v=C4Dq0J1_x-U&t=92s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'zKbTD2ZQl7c',
                       'title': 'Identifying Third Party Senders',
                       'channel': 'EPCOR - Electronic Payments Core of Knowledge',
                       'author': 'EPCOR - Electronic Payments Core of Knowledge',
                       'text': "It's also important to note that a client can actually be all three types "
                               'of participants.',
                       'tip': "It's also important to note that a client can actually be all three types "
                              'of participants.',
                       'timestamp': 71,
                       'timestamp_seconds': 71,
                       'timestamp_label': '[00:01:11]',
                       'url': 'https://www.youtube.com/watch?v=zKbTD2ZQl7c&t=71s',
                       'markdown': '[00:01:11](https://www.youtube.com/watch?v=zKbTD2ZQl7c&t=71s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'izP_hHHo9g4',
                       'title': 'What Is ACH Payment Processing?',
                       'channel': 'Payment Depot',
                       'author': 'Payment Depot',
                       'text': 'Businesses can also now send up to $100,000 per transaction, making it a '
                               'better option for large B2B payments.',
                       'tip': 'Businesses can also now send up to $100,000 per transaction, making it a '
                              'better option for large B2B payments.',
                       'timestamp': 86,
                       'timestamp_seconds': 86,
                       'timestamp_label': '[00:01:26]',
                       'url': 'https://www.youtube.com/watch?v=izP_hHHo9g4&t=86s',
                       'markdown': '[00:01:26](https://www.youtube.com/watch?v=izP_hHHo9g4&t=86s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'p0g4uXQQ2pc',
                       'title': 'ACH Originators Explained: NACHA Rules, SEC Codes, Authorization & Risk',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'You also monitor returns and anomalies, because return patterns are one of '
                               'the fastest ways a bank decides your program is risky.',
                       'tip': 'You also monitor returns and anomalies, because return patterns are one of '
                              'the fastest ways a bank decides your program is risky.',
                       'timestamp': 169,
                       'timestamp_seconds': 169,
                       'timestamp_label': '[00:02:49]',
                       'url': 'https://www.youtube.com/watch?v=p0g4uXQQ2pc&t=169s',
                       'markdown': '[00:02:49](https://www.youtube.com/watch?v=p0g4uXQQ2pc&t=169s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'o6qVbKUtezc',
                       'title': 'ACH Rules & Regulations Explained | NACHA Compliance Made Simple',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'The National Automated Clearing House Association, also known as NACHA, '
                               'sets the ACH Operating Rules.',
                       'tip': 'The National Automated Clearing House Association, also known as NACHA, '
                              'sets the ACH Operating Rules.',
                       'timestamp': 42,
                       'timestamp_seconds': 42,
                       'timestamp_label': '[00:00:42]',
                       'url': 'https://www.youtube.com/watch?v=o6qVbKUtezc&t=42s',
                       'markdown': '[00:00:42](https://www.youtube.com/watch?v=o6qVbKUtezc&t=42s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tVBHrseMStc',
                       'title': 'ACH Rules & Regulations Explained (NACHA) | Authorization, Returns & '
                                'Compliance (2026)',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'If you remember one thing from today, let it be this: ACH debits must be '
                               'authorized, and you need proof.',
                       'tip': 'If you remember one thing from today, let it be this: ACH debits must be '
                              'authorized, and you need proof.',
                       'timestamp': 148,
                       'timestamp_seconds': 148,
                       'timestamp_label': '[00:02:28]',
                       'url': 'https://www.youtube.com/watch?v=tVBHrseMStc&t=148s',
                       'markdown': '[00:02:28](https://www.youtube.com/watch?v=tVBHrseMStc&t=148s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Y5ace5WXta4',
                       'title': 'What Are ACH Return Codes? | NACHA ACH Return Code Training | Jay Get It',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'ACH return codes are three character identifiers that start with the '
                               'letter R followed by two digits like R01, R07 or R10.',
                       'tip': 'ACH return codes are three character identifiers that start with the letter '
                              'R followed by two digits like R01, R07 or R10.',
                       'timestamp': 59,
                       'timestamp_seconds': 59,
                       'timestamp_label': '[00:00:59]',
                       'url': 'https://www.youtube.com/watch?v=Y5ace5WXta4&t=59s',
                       'markdown': '[00:00:59](https://www.youtube.com/watch?v=Y5ace5WXta4&t=59s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'X_53_6SnqPU',
                       'title': 'ACH Rules (NACHA) Explained: Authorization, Returns, SEC Codes & Reg E',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': 'For consumer accounts, certain unauthorized return reasons can have an '
                               'extended timeframe, commonly up to 60 calendar days, because consumers may '
                               'not notice an issue immediately.',
                       'tip': 'For consumer accounts, certain unauthorized return reasons can have an '
                              'extended timeframe, commonly up to 60 calendar days, because consumers may '
                              'not notice an issue immediately.',
                       'timestamp': 240,
                       'timestamp_seconds': 240,
                       'timestamp_label': '[00:04:00]',
                       'url': 'https://www.youtube.com/watch?v=X_53_6SnqPU&t=240s',
                       'markdown': '[00:04:00](https://www.youtube.com/watch?v=X_53_6SnqPU&t=240s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'X_53_6SnqPU',
                       'title': 'ACH Rules (NACHA) Explained: Authorization, Returns, SEC Codes & Reg E',
                       'channel': 'Jay Get It',
                       'author': 'Jay Get It',
                       'text': "For online consumer debits, WEB debits, Nacha's WEB Debit Account "
                               'Validation requirement became effective March 19, 2021. It requires '
                               'validating first-use consumer account information for online debit '
                               'payments.',
                       'tip': "For online consumer debits, WEB debits, Nacha's WEB Debit Account "
                              'Validation requirement became effective March 19, 2021. It requires '
                              'validating first-use consumer account information for online debit '
                              'payments.',
                       'timestamp': 278,
                       'timestamp_seconds': 278,
                       'timestamp_label': '[00:04:38]',
                       'url': 'https://www.youtube.com/watch?v=X_53_6SnqPU&t=278s',
                       'markdown': '[00:04:38](https://www.youtube.com/watch?v=X_53_6SnqPU&t=278s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v1PI68D5Nl4',
                       'title': 'NACHA Explained: $80 Trillion Worth of Safe Payments in a Year',
                       'channel': 'Stronghold',
                       'author': 'Stronghold',
                       'text': 'Last year more than 31 billion ACH transactions were made with an '
                               'estimated total value of more than $80 trillion.',
                       'tip': 'Last year more than 31 billion ACH transactions were made with an estimated '
                              'total value of more than $80 trillion.',
                       'timestamp': 21,
                       'timestamp_seconds': 21,
                       'timestamp_label': '[00:00:21]',
                       'url': 'https://www.youtube.com/watch?v=v1PI68D5Nl4&t=21s',
                       'markdown': '[00:00:21](https://www.youtube.com/watch?v=v1PI68D5Nl4&t=21s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jR-AvcWzh5Q',
                       'title': 'The ACH Network is Thriving',
                       'channel': 'Nacha',
                       'author': 'Nacha',
                       'text': 'ACH also makes our government more efficient, transferring nearly all '
                               'social security benefit payments and tax refunds.',
                       'tip': 'ACH also makes our government more efficient, transferring nearly all '
                              'social security benefit payments and tax refunds.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=jR-AvcWzh5Q&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=jR-AvcWzh5Q&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'clOx5EaX2kE',
                       'title': 'High Risk ACH Check 21 Processing',
                       'channel': 'hrmerchant',
                       'author': 'hrmerchant',
                       'text': 'According to the National Clearing House Association almost 18.2 billion '
                               'ACH debit payments were made online in 2008.',
                       'tip': 'According to the National Clearing House Association almost 18.2 billion '
                              'ACH debit payments were made online in 2008.',
                       'timestamp': 138,
                       'timestamp_seconds': 138,
                       'timestamp_label': '[00:02:18]',
                       'url': 'https://www.youtube.com/watch?v=clOx5EaX2kE&t=138s',
                       'markdown': '[00:02:18](https://www.youtube.com/watch?v=clOx5EaX2kE&t=138s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'NRkO1EY1kSM',
                       'title': 'High Risk Check 21 Processing',
                       'channel': 'hrmerchant',
                       'author': 'hrmerchant',
                       'text': 'High risk check 21 processing is managed by certain laws regarding checks '
                               'in the uniform commercial code that have nothing to do with the ACH rules.',
                       'tip': 'High risk check 21 processing is managed by certain laws regarding checks '
                              'in the uniform commercial code that have nothing to do with the ACH rules.',
                       'timestamp': 31,
                       'timestamp_seconds': 31,
                       'timestamp_label': '[00:00:31]',
                       'url': 'https://www.youtube.com/watch?v=NRkO1EY1kSM&t=31s',
                       'markdown': '[00:00:31](https://www.youtube.com/watch?v=NRkO1EY1kSM&t=31s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1vQhNdWgHOM',
                       'title': 'How to process an ACH/eCheck payment',
                       'channel': 'CARET Legal',
                       'author': 'CARET Legal',
                       'text': 'Once in the new payment method window toggle from credit card and debit '
                               'cards to eCheck ACH, provide the corresponding account details including '
                               'account owner, routing and account numbers.',
                       'tip': 'Once in the new payment method window toggle from credit card and debit '
                              'cards to eCheck ACH, provide the corresponding account details including '
                              'account owner, routing and account numbers.',
                       'timestamp': 84,
                       'timestamp_seconds': 84,
                       'timestamp_label': '[00:01:24]',
                       'url': 'https://www.youtube.com/watch?v=1vQhNdWgHOM&t=84s',
                       'markdown': '[00:01:24](https://www.youtube.com/watch?v=1vQhNdWgHOM&t=84s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'}]}
