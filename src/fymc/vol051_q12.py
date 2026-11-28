from __future__ import annotations

CHAPTER_12 = {'id': 'Q12',
 'chapter_id': 'Q12',
 'chapter_number': 12,
 'question_number': 12,
 'slug': 'underwriting-profit-captive-taxation-irs-micro-captive-rules',
 'question_prompt': 'How does money flow through a captive and back out to the parent, how is it taxed, '
                    'and what does current IRS micro-captive scrutiny mean for the arrangement?',
 'kicker': 'Q12 / THE BIG MONEY PLAYBOOKS',
 'title': 'Underwriting Profit, Captive Taxation, and the IRS Micro-Captive Rules',
 'subtitle': 'Captive underwriting profit and insurance treaty years, taxation of 831(b) companies and '
             'underwriting profit tax, how money comes back out of a captive to the parent, self-funded '
             'captive programs, the tax advantages advisors actually claim, year-end premium deduction '
             'pitches, the dirty dozen listing and final micro-captive regulations with penalty exposure, '
             "audits and litigation from a former IRS trial attorney's view, and how practitioners "
             'distinguish legitimate micro-captives from abusive arrangements',
 'layout_template': 'action_worksheet_summary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners agree on the core engine: the operating company deducts premium as an '
                      'ordinary expense, the captive elects 831(b) and pays tax only on investment income, '
                      'and underwriting profit accumulates inside the insurer until an actuary releases '
                      'it. Wes Sierk frames the self-insured contrast — $1,000,000 premium against '
                      '$500,000 of claims deducts only $500,000 without a captive [Ash Brokerage — '
                      '1Xcfk7JaIhk @ 00:01:25]. Risk Management Advisors shows a $1.5M underwriting profit '
                      'taxed only on $100,000 of investment earnings, yielding $21,000 of tax [Risk '
                      'Management Advisors — buUoAlZp2jo @ 00:03:44]. Phil Haloka insists the arithmetic '
                      'collapses below roughly $1,000,000 of premium. Where they split: Rick Woods tells '
                      'clients to avoid 831(b) entirely, Matt Carlson calls IRS letters scare tactics, and '
                      'The Money Rules prices the downside at a 40% penalty [Cherry Bekaert — vz1thcFbUkU '
                      '@ 00:24:06]. [The Money Rules — ghWNFv2r1sk @ 00:02:33]',
 'key_metrics': [{'label': '2026 small-insurer premium ceiling',
                  'metric': '2026 small-insurer premium ceiling',
                  'value': '$2.9 million of premiums in 2026',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The Money Rules states the election cap for 2026, above which the captive '
                             'loses tax only on investment income treatment.',
                  'source': '[The Money Rules — ghWNFv2r1sk @ 00:00:42]'},
                 {'label': 'Tax on investment earnings inside an 831(b)',
                  'metric': 'Tax on investment earnings inside an 831(b)',
                  'value': '$21,000 in taxes, not tax on the entire $1.5 million underwriting profit',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Risk Management Advisors walks a $2M premium / $500k claims year with 5% '
                             'growth on $1.5M retained, producing $100,000 of earnings.',
                  'source': '[Risk Management Advisors — buUoAlZp2jo @ 00:03:44]'},
                 {'label': 'Group captive break-even premium',
                  'metric': 'Group captive break-even premium',
                  'value': 'about a million dollars a premium, roughly 50 Grand of profit to distribute',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Phil Haloka's rebuild after a $450,000-premium group captive ran $24,000 "
                             'upside down on fixed service-provider costs.',
                  'source': '[Complete Captive — _W9-tSu09Mc @ 00:08:02] [Complete Captive — _W9-tSu09Mc @ '
                            '00:06:12]'},
                 {'label': 'Listed-transaction loss ratio trigger',
                  'metric': 'Listed-transaction loss ratio trigger',
                  'value': 'loss ratio less than 30% over a 10-year period',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Rick Woods explains the second prong that, combined with a financing factor, '
                             'trips the listed transaction threshold.',
                  'source': '[Cherry Bekaert — vz1thcFbUkU @ 00:14:53]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every speaker builds from the same two-entity skeleton. Roundstone '
                              'describes captive insurance as a form of self-insurance where companies '
                              'establish their own insurance company for specified risks, an in-house '
                              'insurer owned by a single company or a group [Roundstone Insurance — '
                              '3bzvCnyNSXY @ 00:00:18]. The Trained Advisor presenter sharpens it to a '
                              'private insurance company structured to provide insurance or reinsurance to '
                              'its related entities — a licensed property and casualty company, not a '
                              'bookkeeping entry [Trained Advisor — LinkedIn for Financial Advisors — '
                              '3HKEO7t-4sk @ 00:01:36]. Brooks Nelson and Rick Woods lay out the same fact '
                              'pattern from the tax side: owners of an operating business plus a '
                              'third-party sponsor or manager create a captive taxed as a C corporation, '
                              'the operating business takes an ordinary premium deduction, and the captive '
                              'makes the 831(b) election so it is taxed only on investment income [Cherry '
                              'Bekaert — vz1thcFbUkU @ 00:02:50]. Solomon Fadun grounds the whole field '
                              'historically and refuses to romanticize it, stating that captives are '
                              'neither inherently mysterious nor illegal but neither are they suitable for '
                              'all situations [Solomon Fadun - Risk Management of Everything — 8SU1YgoOspE '
                              '@ 00:05:59]. That sentence is the consensus floor every other speaker in '
                              'this chapter builds on top of.',
                              'The deduction mechanics draw the tightest agreement. Wes Sierk contrasts '
                              'the two worlds directly: when you are a self-insured group you take a '
                              'deduction for the claims that you pay, so a company collecting $1,000,000 '
                              'and paying $500,000 of claims deducts only the $500,000 [Ash Brokerage — '
                              '1Xcfk7JaIhk @ 00:01:25], whereas as a captive insurance company you can '
                              'actually pay the million dollars to your own captive and hold reserves for '
                              'later claims [Ash Brokerage — 1Xcfk7JaIhk @ 00:01:41]. Risk Management '
                              'Advisors runs the same logic to the tax line — that money is deductible for '
                              'your business over to your insurance company [Risk Management Advisors — '
                              'buUoAlZp2jo @ 00:03:07] — and notes 831(b) insurance companies only pay tax '
                              'on their investment earnings [Risk Management Advisors — buUoAlZp2jo @ '
                              '00:02:32]. Shauna at Tax Goddess states the premiums paid to your captive '
                              'are deductible for your business and they are not income [Tax Goddess - Top '
                              '1% Tax Strategist in USA — hjFCoZlqkyE @ 00:03:45]. The Trained Advisor '
                              'presenter adds the congressional rationale: the premium is not treated as '
                              'income to the captive because the goal is businesses building reserves to '
                              'handle downturns and protect jobs [Trained Advisor — LinkedIn for Financial '
                              'Advisors — 3HKEO7t-4sk @ 00:03:42].',
                              'The second consensus block is the four-part test and the prerequisite of '
                              'real risk. The Money Rules recites the court test as risk shifting, risk '
                              'distribution across unrelated risks, insurable risk, and commonly accepted '
                              'notions of insurance, with a Tax Court sub-list demanding the entity be '
                              'regulated and run as an insurer, adequately capitalized, charging '
                              "arm's-length reasonable premiums, and actually paying claims [The Money "
                              'Rules — ghWNFv2r1sk @ 00:02:33]. Van Carlson tells Jackie Meyer the '
                              'structure must be a sole or separate C corporation meeting that four-part '
                              'test, administered by a third-party administrator the way a 401(k) is '
                              '[Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:05:49]. Shauna warns '
                              'that if you are doing it just for the tax benefits, the IRS calls that a '
                              'straw man [Tax Goddess - Top 1% Tax Strategist in USA — hjFCoZlqkyE @ '
                              "00:05:26]. Matt Carlson's version is operational: he acts as fiduciary to "
                              "the pools, clients participate in other people's losses, and risk-sharing "
                              'is the basis of the deduction [SRA 831(b) Admin — 27KMJlp0vlU @ 00:11:55]. '
                              'Chris Sheldon confirms the audit mirror image, reporting agents examine '
                              'pricing, adequate risk distribution, and adequate risk shifting [Silver Law '
                              'PLC — YVMb6vLwMdc @ 00:03:06].'],
               'table': {'caption': 'Consensus pillars of the 831(b) underwriting-profit engine as taught '
                                    'by the speakers [Cherry Bekaert — vz1thcFbUkU @ 00:02:50]',
                         'headers': ['Consensus Pillar',
                                     'What The Speaker Actually Stated',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['Entity shape and election',
                                   'Captive taxed as a C corp makes the 831(b) election and is taxed only '
                                   'on investment income, excluding underwriting income',
                                   'Underwriting profit compounds inside the insurer rather than hitting '
                                   "the owner's return",
                                   '[Cherry Bekaert — vz1thcFbUkU @ 00:02:50]'],
                                  ['Deduction asymmetry versus self-insurance',
                                   'A self-insured group deducts only the claims it pays, so $500,000 of '
                                   'claims on $1,000,000 of exposure deducts $500,000',
                                   'Captive route converts the full funded premium into a current ordinary '
                                   'deduction',
                                   '[Ash Brokerage — 1Xcfk7JaIhk @ 00:01:25]'],
                                  ['Tax reaches only investment earnings',
                                   '831(b) insurance companies only pay tax on their investment earnings, '
                                   'not on released reserves',
                                   'Model the tax drag against portfolio yield, not against premium volume',
                                   '[Risk Management Advisors — buUoAlZp2jo @ 00:02:32]'],
                                  ['Premium ceiling is the hard gate',
                                   'If it takes in no more than $2.9 million of premiums in 2026, it pays '
                                   'tax only on its investment income',
                                   'Premium sizing is a cap exercise before it is an actuarial exercise',
                                   '[The Money Rules — ghWNFv2r1sk @ 00:00:42]'],
                                  ['No stacking around the cap',
                                   'It is not as if you can set up multiple captives and get around that '
                                   'limitation because it is a control group test',
                                   'One economic family, one ceiling; parallel captives do not multiply '
                                   'capacity',
                                   '[Cherry Bekaert — vz1thcFbUkU @ 00:06:31]'],
                                  ['Risk must genuinely exist',
                                   'If you are doing it just for the tax benefits, the IRS calls that a '
                                   'straw man',
                                   'Coverage selection has to track actual uninsurable exposure, not the '
                                   'deduction target',
                                   '[Tax Goddess - Top 1% Tax Strategist in USA — hjFCoZlqkyE @ '
                                   '00:05:26]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Phil Haloka runs the unit economics most operators never see. He starts '
                              'from the observation that it is very common that an expense load for a '
                              'commercial carrier is roughly 20 percent [Complete Captive — _W9-tSu09Mc @ '
                              '00:01:20], then builds a group captive collecting $450,000 of premium with '
                              '$92,000 of SG&A and $270,000 of losses: 450 minus 92 minus 270 yields '
                              '$88,000 of underwriting profits [Complete Captive — _W9-tSu09Mc @ '
                              '00:02:48]. Apply the 21% income tax and about $69,500 survives. Then the '
                              'fixed costs land — a captive manager fee floor near $50,000, actuary and '
                              'auditor costs that show no delta between four policies and forty, and a '
                              'domicile premium tax of 0.4% on 450 producing $1,800 — and the program '
                              'flips: that leaves you upside down if you are a group captive collecting '
                              '$450,000 of premium, upside down 24 Grand [Complete Captive — _W9-tSu09Mc @ '
                              '00:05:23]. His rebuilt threshold is blunt: basically that boils down to '
                              'about a million dollars a premium, where $800,000 of claims and admin plus '
                              'roughly $150,000 of service providers leaves about 50 Grand of profit to '
                              'distribute to the members [Complete Captive — _W9-tSu09Mc @ 00:08:02].',
                              'Release timing is the second mechanic the speakers price out. Captive '
                              'Insurance Partners describes the gate: at the end of every policy year the '
                              'actuary asks whether the house burned down, and in the 831(b) space, once '
                              'the actuary says you are good to go, you then just dividend out the money '
                              'however you see fit [Captive Insurance Partners — opEoYk6-yKI @ 00:01:26]. '
                              'Property is a short tail; casualty is not — in medical malpractice you '
                              'could have a tail that goes 5 to 10 years [Captive Insurance Partners — '
                              'opEoYk6-yKI @ 00:01:09]. Phil Haloka converts that into cash-flow reality '
                              'on a $1,000,000 premium year with $800,000 of SG&A and claims leaving a '
                              '$200,000 profit and $158,000 after federal tax [Complete Captive — '
                              '2uE1Ey-ormE @ 00:02:00]; the regulator defers release, so you are going to '
                              'get that $158,000 at some point roughly three years and two months later '
                              '[Complete Captive — 2uE1Ey-ormE @ 00:06:18], and generally the regulator is '
                              'not going to allow it for two or three years after each of the treaty years '
                              '[Complete Captive — 2uE1Ey-ormE @ 00:07:02]. Because it sat more than 12 '
                              'months, that $158,000 draws long-term capital gains treatment [Complete '
                              'Captive — 2uE1Ey-ormE @ 00:07:24].',
                              'Fronting, float and investment rules complete the operating picture. '
                              'Solomon Fadun prices the fronting carrier at somewhere between 6 and 10 '
                              'percent of gross written premium — for every one dollar in premium, six '
                              'cents to ten cents goes to the fronting company [Solomon Fadun - Risk '
                              'Management of Everything — 8SU1YgoOspE @ 00:37:13] — plus collateral of '
                              'anywhere from 125 to 150 percent of the projected loss fund [Solomon Fadun '
                              '- Risk Management of Everything — 8SU1YgoOspE @ 00:38:04], and warns that '
                              'moving from fronting company to fronting company on an annual basis is not '
                              'advisable [Solomon Fadun - Risk Management of Everything — 8SU1YgoOspE @ '
                              "00:38:24]. Phil Haloka's Part 2 shows why the carrier holds the cash: year "
                              'one collects $1,000,000 of premium against $800,000 of losses and expenses '
                              'leaving $200,000 of profit, but the captive has no cash because the '
                              'fronting carrier is holding the cash [Complete Captive — 7-OxIUaUZz0 @ '
                              '00:07:47]. On the asset side Wes Sierk tells clients conservatively 25 to '
                              '33% of the premiums they put in must sit in cash or cash equivalents, with '
                              'the remainder free for funds and equities [Ash Brokerage — 1Xcfk7JaIhk @ '
                              '00:07:23].'],
               'table': {'caption': 'Line-item street economics and release mechanics as priced by the '
                                    'speakers [Complete Captive — _W9-tSu09Mc @ 00:05:23]',
                         'headers': ['Mechanic', 'Stated Figure', 'How It Was Modeled', 'Expert Source'],
                         'rows': [['Commercial carrier expense load benchmark',
                                   'An expense load for a commercial carrier is roughly 20 percent',
                                   'Used as the baseline SG&A the captive must beat before any profit '
                                   'exists',
                                   '[Complete Captive — _W9-tSu09Mc @ 00:01:20]'],
                                  ['Underwriting profit on a small group book',
                                   '450 minus 92 minus 270 yields $88,000 of underwriting profits',
                                   'A $450,000 premium year carrying $92,000 SG&A and $270,000 of losses',
                                   '[Complete Captive — _W9-tSu09Mc @ 00:02:48]'],
                                  ['Break-even premium volume for distributions',
                                   'About a million dollars a premium yielding roughly 50 Grand of profit '
                                   'to distribute',
                                   'Fixed actuary, auditor and manager costs do not scale down with policy '
                                   'count',
                                   '[Complete Captive — _W9-tSu09Mc @ 00:08:02]'],
                                  ["Release lag on a treaty year's profit",
                                   'That $158,000 arrives roughly three years and two months later',
                                   '$1,000,000 premium less $800,000 of SG&A and claims, taxed, then '
                                   'regulator-deferred',
                                   '[Complete Captive — 2uE1Ey-ormE @ 00:06:18]'],
                                  ['Fronting carrier load on premium',
                                   'For every one dollar in premium, six cents to ten cents goes to the '
                                   'fronting company',
                                   'Six to ten percent of gross written premium depending on services '
                                   'provided',
                                   '[Solomon Fadun - Risk Management of Everything — 8SU1YgoOspE @ '
                                   '00:37:13]'],
                                  ['Required liquidity sleeve inside the insurer',
                                   'Conservatively 25 to 33% of the premiums they put in held liquid',
                                   'Cash and cash equivalents kept fungible so the domicile regulator '
                                   'stays satisfied',
                                   '[Ash Brokerage — 1Xcfk7JaIhk @ 00:07:23]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the managers check before a dollar of premium moves',
                           'body': 'The operators who run these books daily audit ownership, release '
                                   'language and treaty-year length before they audit the tax math, '
                                   'because the underwriting profit belongs to whoever the agreements say '
                                   'it belongs to — simply put, the owners of the captive [Complete '
                                   'Captive — 7-OxIUaUZz0 @ 00:01:18].',
                           'items': ['Pull the subscription, membership or operating agreement and reject '
                                     'open-ended discretion: you should stay away from an open-ended type '
                                     "of who's due underwriting profits [Complete Captive — 7-OxIUaUZz0 @ "
                                     '00:02:44].',
                                     'Test the exit clause for forfeiture, because some group captives say '
                                     'you will earn underwriting profits until you leave and then hold '
                                     'your underwriting profits as Ransom [Complete Captive — 7-OxIUaUZz0 '
                                     '@ 00:03:26].',
                                     'Measure the real treaty year before committing capital — a policy '
                                     'issued late in a calendar year stretches the window to 26 months '
                                     'long [Complete Captive — 7-OxIUaUZz0 @ 00:06:19].',
                                     'Demand the bordereau and the captive audit: if you are looking to '
                                     'join a group captive you need to look at the borderware report '
                                     '[Complete Captive — _W9-tSu09Mc @ 00:06:12].']},
               'sop_steps': [{'step': 1,
                              'title': 'Size the premium against the ceiling and the control group',
                              'action': 'Set the funding target under the statutory cap for the filing '
                                        'year before any actuary is engaged.',
                              'detail': 'The election holds if the captive takes in no more than $2.9 '
                                        'million of premiums in 2026 [The Money Rules — ghWNFv2r1sk @ '
                                        '00:00:42], and parallel entities do not help because it is a '
                                        'control group test [Cherry Bekaert — vz1thcFbUkU @ 00:06:31].'},
                             {'step': 2,
                              'title': 'Let the actuary, not the deduction target, set the number',
                              'action': 'Classify exposures into commercially insurable versus '
                                        'captive-suited, then take the lower of the statutory maximum and '
                                        'the actuarial maximum.',
                              'detail': 'Actuaries identify the risks and set the premium, and the lower '
                                        'of those two amounts is the amount that we can take for the tax '
                                        'deduction this year for the business [Trained Advisor — LinkedIn '
                                        'for Financial Advisors — 3HKEO7t-4sk @ 00:06:11].'},
                             {'step': 3,
                              'title': 'Verify the program clears its own fixed cost base',
                              'action': 'Stack manager, actuary, auditor and premium-tax costs against '
                                        'projected premium before signing a subscription agreement.',
                              'detail': 'A group captive collecting $450,000 of premium ends up upside '
                                        'down 24 Grand once fixed service providers land [Complete Captive '
                                        '— _W9-tSu09Mc @ 00:05:23], which is why the workable floor is '
                                        'about a million dollars a premium [Complete Captive — _W9-tSu09Mc '
                                        '@ 00:07:16].'},
                             {'step': 4,
                              'title': 'Plan the release and the disclosure calendar together',
                              'action': 'Build the distribution schedule around actuarial sign-off and '
                                        'keep Form 8886 attached every year the structure exists.',
                              'detail': 'Once the actuary says you are good to go, you then just dividend '
                                        'out the money however you see fit [Captive Insurance Partners — '
                                        "opEoYk6-yKI @ 00:01:26], while the administrator's standing "
                                        'instruction is to keep attaching Forms 8886 to the personal and '
                                        'operating company returns [SRA 831(b) Admin — 27KMJlp0vlU @ '
                                        '00:01:13]. [The Money Rules — ghWNFv2r1sk @ 00:04:12]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this trade is whether the 831(b) election is worth '
                              'touching at all. Rick Woods, a national tax partner, tells clients outright '
                              'that "it\'s probably a good idea to stay away from 831B is my feeling, but '
                              'that\'s not necessarily a reason not to set up a captive" [Cherry Bekaert — '
                              'vz1thcFbUkU @ 00:24:06], and he grounds that in client psychology rather '
                              'than theory: "nine out of 10 clients, they don\'t want any contact from the '
                              'IRS" [Cherry Bekaert — vz1thcFbUkU @ 00:25:23]. His alternative playbook is '
                              'to form the captive but leave it taxed as a regular insurer, where '
                              'non-electing companies pay tax at a 21% rate [Cherry Bekaert — vz1thcFbUkU '
                              '@ 00:05:14]. Matt Carlson takes the opposite stance from the '
                              'administrator\'s chair, arguing the IRS letter campaign "was a fishing '
                              'expedition in our opinion to find people that were potentially involved in '
                              'abusive type situations" [SRA 831(b) Admin — 27KMJlp0vlU @ 00:00:54] and '
                              'that the right remedy is guidance, not retreat: "what the IRS should be '
                              'doing is providing guidance they should be telling business owners how to '
                              'do this the right way rather than sending this letter and trying to scare '
                              'people into not doing" [SRA 831(b) Admin — 27KMJlp0vlU @ 00:10:58]. Chris '
                              "Sheldon sits between them, conceding the agency's shelter framing exists "
                              'while rejecting it: "we believe that the captive insurance is a legitimate '
                              'method for mitigating risk" [Silver Law PLC — YVMb6vLwMdc @ 00:01:56].',
                              'The second fault line is the exit math — how profit actually leaves the '
                              "structure, and at what rate. Cherry Bekaert's team describes the classic "
                              'arbitrage where "the money stays in the captive basically doesn\'t get '
                              'taxed until it gets pulled back out in which at which time it is taxed as a '
                              '15% qualified dividend" [Cherry Bekaert — vz1thcFbUkU @ 00:03:45]. The '
                              'Trained Advisor presenter teaches a different terminal route entirely: once '
                              'exposure ends, the reinsurance company is "treated like any other C '
                              'corporation" and the owner can make loans, with related-party loans '
                              'required to "meet the IRS minimums applicable federal rates" [Trained '
                              'Advisor — LinkedIn for Financial Advisors — 3HKEO7t-4sk @ 00:07:51], then '
                              'liquidate at capital gains rates [Trained Advisor — LinkedIn for Financial '
                              'Advisors — 3HKEO7t-4sk @ 00:08:11]. Wes Sierk flatly forecloses the loan '
                              'leg: "the IRS says you can\'t loan money back to the entity that the '
                              'deduction that\'s very clear that\'s one of their Cardinal rules" [Ash '
                              'Brokerage — 1Xcfk7JaIhk @ 00:08:22]. Captive Insurance Partners frames '
                              'release as an actuarial question rather than a tax one — "in the 831B '
                              "space, once the actuary says that you're good to go, you then just dividend "
                              'out the money however you see fit" [Captive Insurance Partners — '
                              'opEoYk6-yKI @ 00:01:26].',
                              'Group captives versus single-parent structures produce a third '
                              'disagreement, and here the fight is over who owns the upside. Roundstone '
                              'pitches the pooled route plainly: "a stop-loss captive allows you to join '
                              'with other self-insured companies in the ownership of a captive insurance '
                              'company" [Roundstone Insurance — 3bzvCnyNSXY @ 00:00:49]. Phil Haloka '
                              'attacks that same pooling from inside the economics, warning that "the '
                              'owners of the captive" hold the underwriting profits [Complete Captive — '
                              '7-OxIUaUZz0 @ 00:01:18], that members should "stay away from an open-ended '
                              'type of who\'s do underwriting profits" [Complete Captive — 7-OxIUaUZz0 @ '
                              '00:02:44], and that some programs "hold your underwriting profits as Ransom '
                              'or not pay them out to you" on exit [Complete Captive — 7-OxIUaUZz0 @ '
                              "00:03:26]. Wes Sierk's alternative is wholesale access rather than pooling, "
                              'quantifying reinsurance-market pricing at "15 to 20% off the top" [Ash '
                              'Brokerage — 1Xcfk7JaIhk @ 00:03:48] versus retail specific-and-aggregate '
                              "layers. Solomon Fadun's counterweight for fronted programs is the toll: "
                              '"for every one dollar in premium six cents to ten cents of that will be '
                              'sent to the fronting company" [Solomon Fadun - Risk Management of '
                              'Everything — 8SU1YgoOspE @ 00:37:13].'],
               'table': {'caption': 'Competing playbooks on election, exit route, and structure as argued '
                                    'by named practitioners [Cherry Bekaert — vz1thcFbUkU @ 00:24:06].',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Whether to make the 831(b) election',
                                   'Avoid the election; non-electing insurers pay tax at a 21% rate',
                                   'Elect and keep the premium below the cap',
                                   '[Cherry Bekaert — vz1thcFbUkU @ 00:05:14]'],
                                  ['Response to the IRS micro-captive letter',
                                   'Treat it as a fishing expedition; no client action required',
                                   'Retain experienced legal representation before responding',
                                   '[SRA 831(b) Admin — 27KMJlp0vlU @ 00:00:54]'],
                                  ['Getting cash back out of the captive',
                                   'Hold until the actuary signs off, then dividend it out',
                                   'Pull it out taxed as a 15% qualified dividend',
                                   '[Captive Insurance Partners — opEoYk6-yKI @ 00:01:26]'],
                                  ['Loans back to the deducting operating company',
                                   'Cardinal rule violation; the IRS says you cannot do it',
                                   'Permitted if related-party loans meet applicable federal rates',
                                   '[Ash Brokerage — 1Xcfk7JaIhk @ 00:08:22]'],
                                  ['Group pooling versus single-parent ownership',
                                   'Join other self-insured companies in captive ownership',
                                   'Avoid open-ended discretion over underwriting profits',
                                   '[Complete Captive — 7-OxIUaUZz0 @ 00:02:44]'],
                                  ['Life insurance held inside the captive',
                                   'Never sell life insurance inside these structures',
                                   'Fine where a buy-sell or estate reason exists',
                                   '[Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:31:44]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The first failure mode is arithmetic, not enforcement. Phil walks a group '
                              'captive collecting $450,000 of premium against $92,000 of SG&A and $270,000 '
                              'of losses, and shows "450 minus 92 minus 270 yields eighty eight thousand '
                              'dollars of underwriting profits" [Complete Captive — _W9-tSu09Mc @ '
                              '00:02:48] — then loads in the real service stack and concludes "that leaves '
                              "you upside down if you're a group captive collecting four hundred and fifty "
                              'thousand dollars a premium you\'re upside down 24 Grand" [Complete Captive '
                              '— _W9-tSu09Mc @ 00:05:23]. His break-even marker is blunt: "basically that '
                              'boils down to about a million dollars a premium" [Complete Captive — '
                              '_W9-tSu09Mc @ 00:07:16], at which point "if you\'re collecting million '
                              'dollars you should look forward to something about 50 Grand of profit to '
                              'distribute to the members" [Complete Captive — _W9-tSu09Mc @ 00:08:02]. '
                              "Solomon Fadun's scale comparison explains why the small programs starve: "
                              '"estimates for the expensive components of captives often range between 15 '
                              'and 30 percent" [Solomon Fadun - Risk Management of Everything — '
                              '8SU1YgoOspE @ 00:10:02], and he adds that "captives are neither inherently '
                              'mysterious nor illegal but neither are they suitable for all situations" '
                              '[Solomon Fadun - Risk Management of Everything — 8SU1YgoOspE @ 00:05:59].',
                              'The second trap is liquidity timing — owners budget for a distribution that '
                              "the regulator and the fronting carrier simply will not release. Phil's tax "
                              'walkthrough starts with "at the end of the year you have a two hundred '
                              'thousand dollar profit" [Complete Captive — 2uE1Ey-ormE @ 00:02:00], then '
                              'shows the release slipping: "you\'re going to get that 158 000 at some '
                              'point roughly one two three three years and two months later" [Complete '
                              'Captive — 2uE1Ey-ormE @ 00:06:18], because "the regulator is not going to '
                              'allow you generally for two or three years after each of the treaty years" '
                              '[Complete Captive — 2uE1Ey-ormE @ 00:07:02]. The sting is the rate change '
                              'on the delay — "you\'re going to be taxed that long-term capital gains for '
                              'that hundred and fifty eight thousand dollars because it has sat in your '
                              'captive for more than 12 months" [Complete Captive — 2uE1Ey-ormE @ '
                              '00:07:24]. In the fronted group version, the same $200,000 of profit is '
                              'earned but the carrier holds it, and Phil explains why: "well the captive '
                              'has no cash because the fronting carrier is holding the cash" [Complete '
                              'Captive — 7-OxIUaUZz0 @ 00:07:47]. Treaty-year drift compounds it, since '
                              'the window tied to the last policy issued in a calendar year runs "26 '
                              'months long" [Complete Captive — 7-OxIUaUZz0 @ 00:06:19].',
                              'The third failure mode is enforcement, and the practitioners who have lived '
                              'through it describe it as systematic rather than random. Chris Sheldon '
                              'reports the IRS "appears to be systematically auditing, virtually every '
                              'captive insurance company and it\'s related insured" [Silver Law PLC — '
                              'YVMb6vLwMdc @ 00:00:29], with each revenue agent "specifically trained in '
                              "the area of captive insurance by the IRS's attorneys at the Office of Chief "
                              'Counsel" [Silver Law PLC — YVMb6vLwMdc @ 00:00:47], and warns there is "no '
                              'one size fits all approach with respect to resolving a captive insurance '
                              'audit" [Silver Law PLC — YVMb6vLwMdc @ 00:02:21]. The Money Rules prices '
                              'the downside on a reported ruling: "For 2015 alone, that\'s $180,633 of '
                              'tax, plus a $72,253 penalty, plus interest" [The Money Rules — ghWNFv2r1sk '
                              '@ 00:04:12], and on the modeled case, "Add up just the tax and the bigger '
                              'penalty, and a premium that saved $370,000 turns into $518,000 owed, before '
                              'interest" [The Money Rules — ghWNFv2r1sk @ 00:05:25]. Stuart Feldman\'s '
                              'firsthand account adds vendor risk — the IRS "has sued the Midwest based '
                              'broker in the United States District Court to enforce the subpoena" [Auto '
                              'insurance — ArlI3oZjFXM @ 00:02:04].'],
               'table': {'caption': 'Firsthand failure modes with the economics or penalty each '
                                    'practitioner measured [Complete Captive — _W9-tSu09Mc @ 00:05:23]. '
                                    '[Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:31:44]',
                         'headers': ['Failure Mode',
                                     'What Went Wrong',
                                     'Measured Consequence',
                                     'Expert Source'],
                         'rows': [['Group captive premium base too small',
                                   'Fixed service-provider costs swamped the underwriting profit',
                                   'Upside down 24 Grand on $450,000 of premium',
                                   '[Complete Captive — _W9-tSu09Mc @ 00:05:23]'],
                                  ['Expecting profit release in year one',
                                   'Regulator deferred the release after each treaty year',
                                   'Cash arrived roughly three years and two months later',
                                   '[Complete Captive — 2uE1Ey-ormE @ 00:06:18]'],
                                  ['Fronted program cash control',
                                   'Carrier held the earned profit to protect itself',
                                   'Captive had no cash despite $200,000 of profit',
                                   '[Complete Captive — 7-OxIUaUZz0 @ 00:06:41]'],
                                  ['Thin capital plus life policy inside captive',
                                   'Captive formed with just $50,000 of capital, zero early claims',
                                   'Deductions thrown out and a 40% penalty applied',
                                   '[The Money Rules — ghWNFv2r1sk @ 00:03:13]'],
                                  ['Administrative-only captive vendor',
                                   'No legal, tax or CPA services delivered to the client',
                                   'District Court subpoena enforcement against the broker',
                                   '[Auto insurance — ArlI3oZjFXM @ 00:01:22]'],
                                  ['Promoter-level exposure for the administrator',
                                   'Section 6700 promoter audit consumed firm resources',
                                   'Roughly $250,000 spent complying before the no-change letter',
                                   '[Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:05:49]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Economics and Exposure Checks Before You Fund a Captive',
                           'body': 'Every gate below comes from a loss, audit, or blown distribution the '
                                   'speakers lived through — including the carrier that held the cash '
                                   'while the captive had none [Complete Captive — 7-OxIUaUZz0 @ 00:07:47] '
                                   'and the systematic audit posture reported from the defense side '
                                   '[Silver Law PLC — YVMb6vLwMdc @ 00:00:29].',
                           'items': ['Confirm the premium base clears the break-even Phil puts at about a '
                                     'million dollars a premium before paying any manager fee [Complete '
                                     'Captive — _W9-tSu09Mc @ 00:07:16].',
                                     'Read the bordereau report before joining a group captive, because '
                                     'that is where the real loss and expense allocation shows up '
                                     '[Complete Captive — _W9-tSu09Mc @ 00:06:12].',
                                     'Price the ten-year loss-ratio test: a ratio less than 30% over a '
                                     '10-year period trips the listed-transaction threshold [Cherry '
                                     'Bekaert — vz1thcFbUkU @ 00:14:53].',
                                     'Keep life insurance out of the structure, since the administrator '
                                     'refuses to sell life insurance inside these things because the IRS '
                                     'does not like it [Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ '
                                     '00:31:44].']}}],
 'pull_quote': '"Despite the IRS\'s assertion that captive insurance as a, some type of tax shelter, we '
               'believe that the captive insurance is a legitimate method for mitigating risk." [Silver '
               'Law PLC — YVMb6vLwMdc @ 00:01:56]',
 'diagram_id': 'diag-08',
 'action_checklist': ['Verify the election ceiling before funding: the small-insurer cap is $2.9 million '
                      'of premiums in 2026, with tax only on investment income [The Money Rules — '
                      'ghWNFv2r1sk @ 00:00:42].',
                      'Run the fronting toll into your model, since six cents to ten cents of every '
                      'premium dollar goes to the fronting company [Solomon Fadun - Risk Management of '
                      'Everything — 8SU1YgoOspE @ 00:37:13].',
                      'Hold 25 to 33% of premiums in cash or cash-equivalents so the domicile regulator '
                      'sees liquidity [Ash Brokerage — 1Xcfk7JaIhk @ 00:07:23].',
                      'Commit to the runway: do not contribute every year, but plan to commit to at least '
                      'over five years [Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:43:54].',
                      'Budget the dormant-year carrying cost — it costs $6,000 to maintain the plan during '
                      'a year you do not fund [Jackie Meyer, The Concierge CPA — fHdgOgu-ClE @ 00:42:22].',
                      'Engage a reputable manager and reputable consultants rather than a headline-driven '
                      'promoter [Cherry Bekaert — vz1thcFbUkU @ 00:27:24].'],
 'statutory_citations': [{'title': 'Cherry Bekaert — Micro-Captives and IRS Final Rules Explained '
                                   '[00:14:53]',
                          'url': 'https://www.youtube.com/watch?v=vz1thcFbUkU&t=893s',
                          'relevance': 'Primary practitioner testimony on the loss-ratio thresholds '
                                       'separating listed transactions from transactions of interest.'},
                         {'title': 'Complete Captive — Tax - Part 3 Underwriting Profit Tax [00:07:02]',
                          'url': 'https://www.youtube.com/watch?v=2uE1Ey-ormE&t=422s',
                          'relevance': 'Primary practitioner testimony on regulator-driven delay in '
                                       'releasing underwriting profit after each treaty year.'},
                         {'title': 'The Money Rules — Micro-Captive Insurance in 2026: The Tax Break, the '
                                   'IRS Rules and the 40% Penalty [00:04:12]',
                          'url': 'https://www.youtube.com/watch?v=ghWNFv2r1sk&t=252s',
                          'relevance': 'Primary practitioner testimony on measured tax and penalty '
                                       'outcomes in a reported micro-captive ruling.'},
                         {'title': 'Silver Law PLC — Captive Insurance Audits and Litigation | Silver Law '
                                   'PLC [00:00:29]',
                          'url': 'https://www.youtube.com/watch?v=YVMb6vLwMdc&t=29s',
                          'relevance': 'Primary practitioner testimony on the systematic audit posture '
                                       'facing captives and their related insureds.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '3bzvCnyNSXY',
                       'title': 'Self-Funded Captive Insurance Explained',
                       'channel': 'Roundstone Insurance',
                       'author': 'Roundstone Insurance',
                       'text': 'A stop-loss captive allows you to join with other self-insured companies '
                               'in the ownership of a captive insurance company.',
                       'tip': 'A stop-loss captive allows you to join with other self-insured companies in '
                              'the ownership of a captive insurance company.',
                       'timestamp': 49,
                       'timestamp_seconds': 49,
                       'timestamp_label': '[00:00:49]',
                       'url': 'https://www.youtube.com/watch?v=3bzvCnyNSXY&t=49s',
                       'markdown': '[00:00:49](https://www.youtube.com/watch?v=3bzvCnyNSXY&t=49s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8SU1YgoOspE',
                       'title': 'Captive Insurance and Captive Insurance Plans (Captive, Captive Insurer & '
                                'Captive Insurance Company)',
                       'channel': 'Solomon Fadun - Risk Management of Everything',
                       'author': 'Solomon Fadun - Risk Management of Everything',
                       'text': 'For every one dollar in premium six cents to ten cents of that will be '
                               'sent to the fronting company.',
                       'tip': 'For every one dollar in premium six cents to ten cents of that will be sent '
                              'to the fronting company.',
                       'timestamp': 2233,
                       'timestamp_seconds': 2233,
                       'timestamp_label': '[00:37:13]',
                       'url': 'https://www.youtube.com/watch?v=8SU1YgoOspE&t=2233s',
                       'markdown': '[00:37:13](https://www.youtube.com/watch?v=8SU1YgoOspE&t=2233s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8SU1YgoOspE',
                       'title': 'Captive Insurance and Captive Insurance Plans (Captive, Captive Insurer & '
                                'Captive Insurance Company)',
                       'channel': 'Solomon Fadun - Risk Management of Everything',
                       'author': 'Solomon Fadun - Risk Management of Everything',
                       'text': 'Estimates for the expensive components of captives often range between 15 '
                               'and 30 percent.',
                       'tip': 'Estimates for the expensive components of captives often range between 15 '
                              'and 30 percent.',
                       'timestamp': 602,
                       'timestamp_seconds': 602,
                       'timestamp_label': '[00:10:02]',
                       'url': 'https://www.youtube.com/watch?v=8SU1YgoOspE&t=602s',
                       'markdown': '[00:10:02](https://www.youtube.com/watch?v=8SU1YgoOspE&t=602s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_W9-tSu09Mc',
                       'title': "Captive's Underwriting Profits | Part 1",
                       'channel': 'Complete Captive',
                       'author': 'Complete Captive',
                       'text': "That leaves you upside down if you're a group captive collecting four "
                               "hundred and fifty thousand dollars a premium you're upside down 24 Grand.",
                       'tip': "That leaves you upside down if you're a group captive collecting four "
                              "hundred and fifty thousand dollars a premium you're upside down 24 Grand.",
                       'timestamp': 323,
                       'timestamp_seconds': 323,
                       'timestamp_label': '[00:05:23]',
                       'url': 'https://www.youtube.com/watch?v=_W9-tSu09Mc&t=323s',
                       'markdown': '[00:05:23](https://www.youtube.com/watch?v=_W9-tSu09Mc&t=323s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_W9-tSu09Mc',
                       'title': "Captive's Underwriting Profits | Part 1",
                       'channel': 'Complete Captive',
                       'author': 'Complete Captive',
                       'text': "If you're collecting million dollars you should look forward to something "
                               'about 50 Grand of profit to distribute to the members.',
                       'tip': "If you're collecting million dollars you should look forward to something "
                              'about 50 Grand of profit to distribute to the members.',
                       'timestamp': 482,
                       'timestamp_seconds': 482,
                       'timestamp_label': '[00:08:02]',
                       'url': 'https://www.youtube.com/watch?v=_W9-tSu09Mc&t=482s',
                       'markdown': '[00:08:02](https://www.youtube.com/watch?v=_W9-tSu09Mc&t=482s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2uE1Ey-ormE',
                       'title': 'Tax - Part 3 Underwriting Profit Tax',
                       'channel': 'Complete Captive',
                       'author': 'Complete Captive',
                       'text': 'The regulator is not going to allow you generally for two or three years '
                               'after each of the treaty years.',
                       'tip': 'The regulator is not going to allow you generally for two or three years '
                              'after each of the treaty years.',
                       'timestamp': 422,
                       'timestamp_seconds': 422,
                       'timestamp_label': '[00:07:02]',
                       'url': 'https://www.youtube.com/watch?v=2uE1Ey-ormE&t=422s',
                       'markdown': '[00:07:02](https://www.youtube.com/watch?v=2uE1Ey-ormE&t=422s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'buUoAlZp2jo',
                       'title': 'Understanding the Taxation of 831(b) Insurance Companies',
                       'channel': 'Risk Management Advisors',
                       'author': 'Risk Management Advisors',
                       'text': "Your insurance company it's a c-corp remember it only pays twenty one "
                               'thousand dollars in taxes not tax on your entire 1.5 million dollar '
                               'underwriting profit.',
                       'tip': "Your insurance company it's a c-corp remember it only pays twenty one "
                              'thousand dollars in taxes not tax on your entire 1.5 million dollar '
                              'underwriting profit.',
                       'timestamp': 224,
                       'timestamp_seconds': 224,
                       'timestamp_label': '[00:03:44]',
                       'url': 'https://www.youtube.com/watch?v=buUoAlZp2jo&t=224s',
                       'markdown': '[00:03:44](https://www.youtube.com/watch?v=buUoAlZp2jo&t=224s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hjFCoZlqkyE',
                       'title': 'Unlock Hidden Tax Savings: How Captive Insurance Can Protect Your Wealth',
                       'channel': 'Tax Goddess - Top 1% Tax Strategist in USA',
                       'author': 'Tax Goddess - Top 1% Tax Strategist in USA',
                       'text': "If you're doing it just for the tax benefits, the IRS calls that a straw "
                               'man.',
                       'tip': "If you're doing it just for the tax benefits, the IRS calls that a straw "
                              'man.',
                       'timestamp': 326,
                       'timestamp_seconds': 326,
                       'timestamp_label': '[00:05:26]',
                       'url': 'https://www.youtube.com/watch?v=hjFCoZlqkyE&t=326s',
                       'markdown': '[00:05:26](https://www.youtube.com/watch?v=hjFCoZlqkyE&t=326s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'opEoYk6-yKI',
                       'title': 'How Does Money Come Back out of a Captive to the Parent Company',
                       'channel': 'Captive Insurance Partners',
                       'author': 'Captive Insurance Partners',
                       'text': "In the 831B space, once the actuary says that you're good to go, you then "
                               'just dividend out the money however you see fit.',
                       'tip': "In the 831B space, once the actuary says that you're good to go, you then "
                              'just dividend out the money however you see fit.',
                       'timestamp': 101,
                       'timestamp_seconds': 101,
                       'timestamp_label': '[00:01:41]',
                       'url': 'https://www.youtube.com/watch?v=opEoYk6-yKI&t=101s',
                       'markdown': '[00:01:41](https://www.youtube.com/watch?v=opEoYk6-yKI&t=101s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ArlI3oZjFXM',
                       'title': 'Captive insurance - What are the tax advantages?',
                       'channel': 'Auto insurance',
                       'author': 'Auto insurance',
                       'text': 'The IRS has sued the Midwest based broker in the United States District '
                               'Court to enforce the subpoena.',
                       'tip': 'The IRS has sued the Midwest based broker in the United States District '
                              'Court to enforce the subpoena.',
                       'timestamp': 124,
                       'timestamp_seconds': 124,
                       'timestamp_label': '[00:02:04]',
                       'url': 'https://www.youtube.com/watch?v=ArlI3oZjFXM&t=124s',
                       'markdown': '[00:02:04](https://www.youtube.com/watch?v=ArlI3oZjFXM&t=124s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fHdgOgu-ClE',
                       'title': 'Captive Insurance: Navigating the 831(b) "Secret" Tax Strategy with Trump '
                                'Back in Office',
                       'channel': 'Jackie Meyer, The Concierge CPA',
                       'author': 'Jackie Meyer, The Concierge CPA',
                       'text': "And we don't sell life insurance inside these things cuz that's another "
                               "big thing the IRS doesn't like, which is understandable.",
                       'tip': "And we don't sell life insurance inside these things cuz that's another big "
                              "thing the IRS doesn't like, which is understandable.",
                       'timestamp': 1904,
                       'timestamp_seconds': 1904,
                       'timestamp_label': '[00:31:44]',
                       'url': 'https://www.youtube.com/watch?v=fHdgOgu-ClE&t=1904s',
                       'markdown': '[00:31:44](https://www.youtube.com/watch?v=fHdgOgu-ClE&t=1904s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fHdgOgu-ClE',
                       'title': 'Captive Insurance: Navigating the 831(b) "Secret" Tax Strategy with Trump '
                                'Back in Office',
                       'channel': 'Jackie Meyer, The Concierge CPA',
                       'author': 'Jackie Meyer, The Concierge CPA',
                       'text': "It's going to cost $6,000 to maintain the plan during that year that you "
                               "don't fund.",
                       'tip': "It's going to cost $6,000 to maintain the plan during that year that you "
                              "don't fund.",
                       'timestamp': 2542,
                       'timestamp_seconds': 2542,
                       'timestamp_label': '[00:42:22]',
                       'url': 'https://www.youtube.com/watch?v=fHdgOgu-ClE&t=2542s',
                       'markdown': '[00:42:22](https://www.youtube.com/watch?v=fHdgOgu-ClE&t=2542s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ghWNFv2r1sk',
                       'title': 'Micro-Captive Insurance in 2026: The Tax Break, the IRS Rules and the 40% '
                                'Penalty',
                       'channel': 'The Money Rules',
                       'author': 'The Money Rules',
                       'text': 'Add up just the tax and the bigger penalty, and a premium that saved '
                               '$370,000 turns into $518,000 owed, before interest.',
                       'tip': 'Add up just the tax and the bigger penalty, and a premium that saved '
                              '$370,000 turns into $518,000 owed, before interest.',
                       'timestamp': 325,
                       'timestamp_seconds': 325,
                       'timestamp_label': '[00:05:25]',
                       'url': 'https://www.youtube.com/watch?v=ghWNFv2r1sk&t=325s',
                       'markdown': '[00:05:25](https://www.youtube.com/watch?v=ghWNFv2r1sk&t=325s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1Xcfk7JaIhk',
                       'title': 'What are the tax advantages? | Captive Insurance Companies',
                       'channel': 'Ash Brokerage',
                       'author': 'Ash Brokerage',
                       'text': "The IRS says you can't loan money back to the entity that the deduction "
                               "that's very clear that's one of their Cardinal rules.",
                       'tip': "The IRS says you can't loan money back to the entity that the deduction "
                              "that's very clear that's one of their Cardinal rules.",
                       'timestamp': 502,
                       'timestamp_seconds': 502,
                       'timestamp_label': '[00:08:22]',
                       'url': 'https://www.youtube.com/watch?v=1Xcfk7JaIhk&t=502s',
                       'markdown': '[00:08:22](https://www.youtube.com/watch?v=1Xcfk7JaIhk&t=502s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1Xcfk7JaIhk',
                       'title': 'What are the tax advantages? | Captive Insurance Companies',
                       'channel': 'Ash Brokerage',
                       'author': 'Ash Brokerage',
                       'text': 'I tell clients conservatively 25 to 33% of the premiums they put in.',
                       'tip': 'I tell clients conservatively 25 to 33% of the premiums they put in.',
                       'timestamp': 443,
                       'timestamp_seconds': 443,
                       'timestamp_label': '[00:07:23]',
                       'url': 'https://www.youtube.com/watch?v=1Xcfk7JaIhk&t=443s',
                       'markdown': '[00:07:23](https://www.youtube.com/watch?v=1Xcfk7JaIhk&t=443s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7-OxIUaUZz0',
                       'title': 'Captive Underwriting Profits | Part 2',
                       'channel': 'Complete Captive',
                       'author': 'Complete Captive',
                       'text': "You're going to earn underwriting profits until you leave and then if you "
                               "leave we're going to hold your underwriting profits as Ransom or not pay "
                               'them out to you.',
                       'tip': "You're going to earn underwriting profits until you leave and then if you "
                              "leave we're going to hold your underwriting profits as Ransom or not pay "
                              'them out to you.',
                       'timestamp': 206,
                       'timestamp_seconds': 206,
                       'timestamp_label': '[00:03:26]',
                       'url': 'https://www.youtube.com/watch?v=7-OxIUaUZz0&t=206s',
                       'markdown': '[00:03:26](https://www.youtube.com/watch?v=7-OxIUaUZz0&t=206s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vz1thcFbUkU',
                       'title': 'Micro-Captives and IRS Final Rules Explained',
                       'channel': 'Cherry Bekaert',
                       'author': 'Cherry Bekaert',
                       'text': "So they're looking at the loss ratio and if the loss ratio is less than "
                               "30% over a 10-year period, that's that's when you trip the listed "
                               'transaction threshold.',
                       'tip': "So they're looking at the loss ratio and if the loss ratio is less than 30% "
                              "over a 10-year period, that's that's when you trip the listed transaction "
                              'threshold.',
                       'timestamp': 893,
                       'timestamp_seconds': 893,
                       'timestamp_label': '[00:14:53]',
                       'url': 'https://www.youtube.com/watch?v=vz1thcFbUkU&t=893s',
                       'markdown': '[00:14:53](https://www.youtube.com/watch?v=vz1thcFbUkU&t=893s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YVMb6vLwMdc',
                       'title': 'Captive Insurance Audits and Litigation | Silver Law PLC',
                       'channel': 'Silver Law PLC',
                       'author': 'Silver Law PLC',
                       'text': 'Presently, the IRS appears to be systematically auditing, virtually every '
                               "captive insurance company and it's related insured.",
                       'tip': 'Presently, the IRS appears to be systematically auditing, virtually every '
                              "captive insurance company and it's related insured.",
                       'timestamp': 29,
                       'timestamp_seconds': 29,
                       'timestamp_label': '[00:00:29]',
                       'url': 'https://www.youtube.com/watch?v=YVMb6vLwMdc&t=29s',
                       'markdown': '[00:00:29](https://www.youtube.com/watch?v=YVMb6vLwMdc&t=29s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '27KMJlp0vlU',
                       'title': 'Unlocking the Mystery of IRS Micro Captive Letter!  831b Admin',
                       'channel': 'SRA 831(b) Admin',
                       'author': 'SRA 831(b) Admin',
                       'text': 'This was a fishing expedition in our opinion to find people that were '
                               'potentially involved in abusive type situations.',
                       'tip': 'This was a fishing expedition in our opinion to find people that were '
                              'potentially involved in abusive type situations.',
                       'timestamp': 54,
                       'timestamp_seconds': 54,
                       'timestamp_label': '[00:00:54]',
                       'url': 'https://www.youtube.com/watch?v=27KMJlp0vlU&t=54s',
                       'markdown': '[00:00:54](https://www.youtube.com/watch?v=27KMJlp0vlU&t=54s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3HKEO7t-4sk',
                       'title': 'What are Captive Insurance and Micro Captives?',
                       'channel': 'Trained Advisor — LinkedIn for Financial Advisors',
                       'author': 'Trained Advisor — LinkedIn for Financial Advisors',
                       'text': "These loans if they're related party loans we have to meet the IRS "
                               'minimums applicable federal rates.',
                       'tip': "These loans if they're related party loans we have to meet the IRS minimums "
                              'applicable federal rates.',
                       'timestamp': 471,
                       'timestamp_seconds': 471,
                       'timestamp_label': '[00:07:51]',
                       'url': 'https://www.youtube.com/watch?v=3HKEO7t-4sk&t=471s',
                       'markdown': '[00:07:51](https://www.youtube.com/watch?v=3HKEO7t-4sk&t=471s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'}]}
