from __future__ import annotations

CHAPTER_3 = {'id': 'Q3',
 'chapter_id': 'Q3',
 'chapter_number': 3,
 'question_number': 3,
 'slug': 'dispensary-buildout-registration-280e-margin',
 'question_prompt': 'What does it actually take to open and run a dispensary or cultivation site, and how '
                    'do 280E and federal registration reshape the retail and grow P&L?',
 'kicker': 'Q3 / THE BIG MONEY PLAYBOOKS',
 'title': 'Opening the Store: Dispensary Buildout, Registration, and Margin Under the Federal Tax Rules',
 'subtitle': 'Dispensary business plans and lender-ready projections, licensing and site selection steps, '
             'DEA Form 225 registration for medical operators, cost-of-goods-only deductions for retailers '
             'and cultivators, allocating payroll and overhead into inventory, state excise revenue and '
             'where the tax money goes, storefront effects on surrounding local business, and operator '
             'accounts of running a shop',
 'layout_template': 'financial_analysis',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one hard fact about opening a store: the federal '
                      'deduction ban decides the business model before the first sale rings. Chip '
                      'Schweiger teaches that cannabis firms are taxed on gross profit rather than net '
                      'profit; the National Cannabis Industry Association puts dispensary and cultivator '
                      "effective rates at 70% or higher against the 21% corporate rate; GreenGrowth's Jim "
                      'runs identical books where the ordinary business pays $35,000 and the cannabis '
                      'business pays $210,000. From there the work is mechanical: inventory valuation '
                      'under 471-3 and 471-11, practical-capacity cost accounting, labor pushed into '
                      'inventory by hours and facilities by square footage. The fights are real too, over '
                      'which non-cannabis structures survive examination, how much electricity and freight '
                      'belongs in product cost, and whether federal registration changes retail margin at '
                      'all. [National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:53] [GreenGrowth '
                      'CPAs — e0KVwNkoV_Q @ 00:01:56] [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:05:36] '
                      '[WCCO - CBS Minnesota — ZmSEzZZ2sEo @ 00:00:36]',
 'key_metrics': [{'label': 'Effective tax rate carried by dispensaries and cultivators',
                  'metric': 'Effective tax rate carried by dispensaries and cultivators',
                  'value': '70% or higher, versus the 21% corporate rate',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The National Cannabis Industry Association states dispensaries and '
                             'cultivators pay an effective rate of 70% or higher while the corporate rate '
                             'established by the Tax Cuts and Jobs Act of 2017 is 21%, which is why stores '
                             'skip capital improvements, raises and hiring.',
                  'source': '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:53]'},
                 {'label': 'Tax bill on identical sales and cost structures',
                  'metric': 'Tax bill on identical sales and cost structures',
                  'value': '$210,000 for the cannabis business versus $35,000 for the ordinary business',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jim at GreenGrowth CPAs walks two companies with $1,000,000 in sales, '
                             '$400,000 of COGS and $500,000 of sales and marketing, then shows the '
                             'ordinary business paying $35,000 while the cannabis business pays $210,000 '
                             'because the marketing spend is disallowed.',
                  'source': '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:01:56]'},
                 {'label': 'Government recovery per hour spent on a cannabis audit',
                  'metric': 'Government recovery per hour spent on a cannabis audit',
                  'value': 'over $4,700 per hour spent, against closer to $600 an hour on a mainstream '
                           'audit',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Chip Schweiger pairs the Harborside case with the examination economics: '
                             'average recovery to the government from a cannabis 280E audit is over $4,700 '
                             'per hour spent on it, versus closer to $600 an hour for a mainstream '
                             'business, which he calls clearly a money maker for the IRS.',
                  'source': '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:52]'},
                 {'label': 'Medical dispensaries holding federal registration in the first phase',
                  'metric': 'Medical dispensaries holding federal registration in the first phase',
                  'value': 'more than 900 dispensaries across seven different states',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Cough Country News reports the DEA granted federal registration to more than '
                             '900 medical cannabis dispensaries across seven different states and labels '
                             'it the first phase of a federal registration structure rather than full '
                             'federal legality.',
                  'source': '[Cough Country News — t4GJ9LGAcVo @ 00:00:20]'}],
 'sections': [{'number': 1,
               'heading': 'The Practitioner Consensus',
               'paragraphs': ['Every practitioner teaching retail cannabis opens with the same arithmetic, '
                              'and none of them argue about the mechanism. Chip Schweiger of the Green '
                              'Leaf CPA states flatly that cannabis businesses are taxed on gross profit '
                              'rather than net profit, so the costs that actually run a store never reach '
                              'the return [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:00:59]. The National '
                              "Cannabis Industry Association frames the same denial from the operator's "
                              'seat: imagine paying an effective tax rate 3.5 times higher than the '
                              'business next door because you are forbidden from taking normal business '
                              'deductions such as payroll, rent and other common costs of doing business '
                              '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:36]. It then '
                              'lands the number operators actually feel, saying dispensaries and '
                              'cultivators are paying an effective tax rate of 70% or higher while the '
                              'corporate tax rate established by the Tax Cuts and Jobs Act of 2017 is 21% '
                              '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:53]. Jim at '
                              'GreenGrowth CPAs arrives from the statute rather than the story: because '
                              'cannabis sits on Schedule I of the Controlled Substances Act, payroll, '
                              'marketing and rent are all barred for a business connected to the plant '
                              '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:01:13]. The consensus is not whether '
                              'the ban applies to a licensed store. It is how much legitimate cost an '
                              'operator can route into inventory before the rate bites the till.',
                              'The second agreement is that this is an enforcement market, not a paperwork '
                              'market, so the buildout plan has to assume examination. Schweiger cites the '
                              'Harborside case and then the number that explains agency behavior: the '
                              'average recovery to the government from a cannabis 280E audit is over '
                              '$4,700 per hour spent on it, while the average mainstream business audit '
                              'recovery is closer to $600 an hour, which makes these exams clearly a money '
                              'maker for the IRS [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:52]. Jim '
                              'supplies the frequency side from Colorado, reporting anecdotal evidence '
                              'that one in five cannabis based businesses are experiencing audits, context '
                              'he describes as ten times the average of ordinary based businesses '
                              "[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:36]. Schweiger's verdict on "
                              'shortcuts is blunt: there is no way to beat it that he knows of, any tricks '
                              'an operator hears about will quickly get shut down and shut down with a '
                              'vengeance, and the penalties and fines can easily put a store out of '
                              'business even if a CPA or lawyer said it was fine [Ask The Green Leaf CPA — '
                              'iEj-f-m3gXY @ 00:11:18]. The NCIA adds the asymmetry practitioners keep '
                              'repeating, calling it a cruel irony that these provisions apply to no other '
                              'illegal business, since even a bank robber could write off the cost of '
                              'their getaway vehicle [National Cannabis Industry Association — ecSfsIGqEdo '
                              '@ 00:03:12].',
                              'Consensus on prerequisites is just as tight: the license and the '
                              'registration come before any margin math, and both are won on paper. Tom at '
                              'Cannabis Legalization News describes the first wall as the application '
                              'itself, where you write an 800-page instruction manual for your cannabis '
                              'business and its operations even before stepping foot in the business, and '
                              'you have 6 weeks to do it [Cannabis Legalization News — Xoy-bEvCzWg @ '
                              '00:00:49]. Cough Country News reports the newer federal layer sitting on '
                              'top of those state files, with the DEA granting federal registration to '
                              'more than 900 medical cannabis dispensaries across seven different states '
                              'in what it calls the first phase [Cough Country News — t4GJ9LGAcVo @ '
                              '00:00:20]. Red Lake Nation demonstrates the sovereign route around the '
                              'state queue entirely, opening retail without waiting for the state '
                              'regulatory agency while Minneapolis and St. Paul operators have to wait for '
                              'the state Office of Cannabis Management [WCCO - CBS Minnesota — ZmSEzZZ2sEo '
                              "@ 00:00:36]. Jimmy Plunkett's floor-level version of the same prerequisite "
                              'is shorter and cheaper to execute: check IDs, use child-proof packaging, '
                              'and keep all the paperwork in order from the day the doors open [Sergeant’s '
                              'Corner: The Off Post Podcast — 5qGeaPvXqJM @ 00:02:24].'],
               'pull_quote': '"There is no way to beat it, at least no way that I know, and as active as '
                             'the IRS is in this area any tricks you may hear about will quickly get shut '
                             'down and shut down with a vengeance." — Chip Schweiger [Ask The Green Leaf '
                             'CPA — iEj-f-m3gXY @ 00:11:18]',
               'table': {'caption': 'Baseline agreements across the practitioners on rate, exam risk and '
                                    'the paper required before a store opens [National Cannabis Industry '
                                    'Association — ecSfsIGqEdo @ 00:00:53] [Ask The Green Leaf CPA — '
                                    'iEj-f-m3gXY @ 00:03:52]',
                         'headers': ['Consensus Point',
                                     'Figure or Mechanic Stated',
                                     'What It Does To The Store',
                                     'Expert Source'],
                         'rows': [['Effective federal rate carried by licensed retail',
                                   'An effective tax rate of 70% or higher versus the 21% corporate rate',
                                   'No capital improvements, no raises or benefits, no hiring and no '
                                   'expansion',
                                   '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:53]'],
                                  ['Scope of the deduction denial on ordinary store costs',
                                   'Payroll, rent and other common costs of doing business are forbidden',
                                   'Produces an effective rate 3.5 times higher than the business next '
                                   'door',
                                   '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:00:36]'],
                                  ['Tax bill comparison on matched sales and cost structures',
                                   'Ordinary business pays $35,000 while the cannabis business pays '
                                   '$210,000',
                                   'Same revenue and same spend, but the cash left for buildout collapses',
                                   '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:01:56]'],
                                  ['Examination yield that drives agency attention',
                                   'Over $4,700 per hour recovered versus closer to $600 an hour '
                                   'mainstream',
                                   'Treat audit-readiness as a standing operating cost rather than an '
                                   'option',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:52]'],
                                  ['Frequency of examination reported out of Colorado',
                                   'One in five cannabis based businesses audited, ten times the ordinary '
                                   'average',
                                   'Documentation quality decides the outcome long before the notice lands',
                                   '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:36]'],
                                  ['Federal registration footprint now live for medical operators',
                                   'More than 900 medical dispensaries registered across seven different '
                                   'states',
                                   'Registration becomes the new federal paper layer stacked on state '
                                   'licensing',
                                   '[Cough Country News — t4GJ9LGAcVo @ 00:00:20]']]}},
              {'number': 2,
               'heading': 'Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["The mechanics all run through inventory. Schweiger's answer to the "
                              'deduction ban is IRC 471, which he reads as a requirement that the method '
                              'clearly reflect income and conform to the financial statements under GAAP '
                              'at the lower of cost or market [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                              '00:05:00]. He splits the stack by vertical: 471-2 values inventory for all '
                              'companies, 471-3 governs retailers and dispensaries, and 471-11 covers '
                              'cultivators, edible producers and extractors or processors, where GAAP is '
                              'used to maximize cost of goods sold through a burden rate, standard cost or '
                              'practical capacity [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:05:36]. His '
                              'own shop picks one of those three on purpose, saying they use a practical '
                              'capacity approach for their clients in order to do cost accounting '
                              'correctly and effectively [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                              '00:05:55]. The tooling is unglamorous and specific: a cannabis chart of '
                              'accounts that is QuickBooks- or Xero-ready, an inventory template built for '
                              'monthly or quarterly counts capturing weights, estimated yields and percent '
                              'complete, and cost accounting templates to carry the allocation [Ask The '
                              'Green Leaf CPA — iEj-f-m3gXY @ 00:06:30]. A dispensary that opens on a '
                              'generic retail chart of accounts has already surrendered the only lever the '
                              'practitioners believe exists. [WCCO - CBS Minnesota — ZmSEzZZ2sEo @ '
                              '00:00:36]',
                              'Allocation is where the money actually moves, and the drivers are fixed '
                              "rather than negotiated. Schweiger's workflow pulls costs off the profit and "
                              'loss statement into inventory and then into cost of goods sold, worked off '
                              'the trial balance at period end, with allocation percentages set once or '
                              'twice a year and always applied to the total year-to-date; items related to '
                              'labor, including direct labor, indirect labor and payroll taxes, are '
                              'allocated using hours, while facilities items like rent and utilities use '
                              'square footage percentages [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                              '00:07:57]. He then closes the period with an adjusting journal entry that '
                              'considers opening inventory and values the result at the lower of cost or '
                              'market [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:08:27]. Jim draws the '
                              'same line at the retail level with the detail that trips most stores: you '
                              'can deduct the electrical bills for the designated inventory areas but not '
                              'electricity in the sales areas [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:38]. '
                              'He keeps product cost tight too, allowing invoice price less trade or other '
                              'discounts plus transportation, shipping and travel to purchase cannabis, '
                              'while payroll, office supplies and anything not directly related to product '
                              'cost stay out [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:57].',
                              'On the sales floor, potency rules, purchase ceilings and traffic set the '
                              'revenue line. Jimmy Plunkett built his hemp store around the federal '
                              'measurement, saying that by dry weight it has to be less than 0.3% THC, and '
                              'notes the irony that Mitch McConnell was a leader in proposing the 2018 '
                              'hemp bill that passed [Sergeant’s Corner: The Off Post Podcast — '
                              '5qGeaPvXqJM @ 00:08:40]. His margin risk is a single legislative line: he '
                              'carries a 30 mg drink made locally in North Carolina while proposed caps '
                              'would hold products to 4 mg per package no matter what it is, a change he '
                              'attributes to pressure from big pharma and big alcohol [Sergeant’s Corner: '
                              'The Off Post Podcast — 5qGeaPvXqJM @ 00:12:11]. At Red Lake, the ceiling is '
                              'written into the sale itself, with gummies, merch and cannabis flower on '
                              'the shelf and customers able to purchase up to two ounces in one visit '
                              '[WCCO - CBS Minnesota — ZmSEzZZ2sEo @ 00:01:42]. The upside case comes from '
                              'Nevada, where retailers made about 530 million dollars with marijuana one '
                              'year in the market and the Nevada Dispensary Association counted 8300 jobs '
                              'created in the first year, even while tourists had no place legally to '
                              'consume what they bought [KTNV Channel 13 Las Vegas — gAQ7EJ05yOQ @ '
                              '00:00:50].'],
               'table': {'caption': 'Line-by-line mechanics the practitioners actually run on dispensary '
                                    'and cultivation books [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                    '00:05:36] [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:38]',
                         'headers': ['Mechanic or Line Item',
                                     'Exact Method Taught',
                                     'Where The Cost Lands',
                                     'Expert Source'],
                         'rows': [['Inventory valuation authority chosen by vertical',
                                   '471-3 for retailers and dispensaries, 471-11 for cultivators and '
                                   'processors',
                                   'Determines how much spend can legitimately ride inside cost of goods '
                                   'sold',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:05:36]'],
                                  ['Cost accounting method selected for client files',
                                   'A practical capacity approach rather than burden rate or standard cost',
                                   'Drives absorbed overhead into inventory correctly and effectively',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:05:55]'],
                                  ['Labor and facility allocation drivers',
                                   'Hours for direct labor, indirect labor and payroll taxes; square '
                                   'footage for rent',
                                   'Moves wage and occupancy cost from the profit and loss into inventory',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:07:57]'],
                                  ['Real estate and funding structure for the buildout',
                                   'Commercial real estate controlled and leased long-term to the cannabis '
                                   'operating LLC',
                                   'Investors hold ownership and the depreciation offsets outside the '
                                   'licensed entity',
                                   '[Cannabis Legalization News — Xoy-bEvCzWg @ 00:06:51]'],
                                  ['Utility treatment inside a retail footprint',
                                   'Electrical bills for designated inventory areas, but not sales-area '
                                   'electricity',
                                   'Splits one utility invoice into a deductible portion and a dead '
                                   'portion',
                                   '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:38]'],
                                  ['Product cost inclusions accepted at the register',
                                   'Invoice price less trade or other discounts, transportation, shipping '
                                   'and travel to purchase',
                                   'Builds the landed cost figure that carries the only allowed deductions',
                                   '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:57]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Operators Run Before The Examiner Shows Up',
                           'body': 'Schweiger prices the exam risk directly, saying average recovery to '
                                   'the government from a cannabis 280E audit is over $4,700 per hour '
                                   'spent on it against closer to $600 an hour for a mainstream business, '
                                   'which is why the back office gets built before the sales floor [Ask '
                                   'The Green Leaf CPA — iEj-f-m3gXY @ 00:03:52].',
                           'items': ['Close the books monthly, because doing accounting once a year or '
                                     'quarterly does not work for cannabis cost allocation [Ask The Green '
                                     'Leaf CPA — iEj-f-m3gXY @ 00:09:36].',
                                     'Do not use 263A, it is not allowed, and read the Harborside case if '
                                     'you do not believe it [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                     '00:10:09].',
                                     'Meter and document the designated inventory areas separately, since '
                                     'inventory-area electricity rides in cost of goods sold while '
                                     'sales-area electricity does not [GreenGrowth CPAs — e0KVwNkoV_Q @ '
                                     '00:05:38].',
                                     'Install a security system with video surveillance and keep a good '
                                     'relationship with police, because robberies are common in this '
                                     'industry [Retail Cannabis Business Services — q87Bvltym2M @ '
                                     '00:01:52].']},
               'sop_steps': [{'step': 1,
                              'title': 'Win the paper before you touch the lease',
                              'action': 'Treat the application as the product and staff it like one.',
                              'detail': 'Tom warns you have to write an 800-page instruction manual for '
                                        'your cannabis business and its operations even before stepping '
                                        'foot in the business, with 6 weeks to do it [Cannabis '
                                        'Legalization News — Xoy-bEvCzWg @ 00:00:49], and that New '
                                        "Jersey's 140-page application is cheaper than Florida or "
                                        'Illinois, where the real trick is snagging the real estate '
                                        '[Cannabis Legalization News — Xoy-bEvCzWg @ 00:02:11].'},
                             {'step': 2,
                              'title': 'Install the cannabis chart of accounts and inventory templates on '
                                       'day one',
                              'action': 'Stand up QuickBooks or Xero with cannabis-specific accounts and '
                                        'count sheets.',
                              'detail': "Schweiger's stack is a cannabis chart of accounts that is "
                                        'QuickBooks- or Xero-ready plus an inventory template for monthly '
                                        'or quarterly counts capturing weights, estimated yields and '
                                        'percent complete [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                        '00:06:30], backed by operational templates for stage of '
                                        'completion per strain, estimated yields per strain, direct and '
                                        'indirect labor and facility allocations [Ask The Green Leaf CPA — '
                                        'iEj-f-m3gXY @ 00:06:49].'},
                             {'step': 3,
                              'title': 'Allocate by hours and square footage, then close the period',
                              'action': 'Push labor and occupancy into inventory, then into cost of goods '
                                        'sold.',
                              'detail': 'Use hours for direct labor, indirect labor and payroll taxes and '
                                        'square footage percentages for rent and utilities, with '
                                        'percentages set once or twice a year and always applied to the '
                                        'total year-to-date [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                        '00:07:57], then post the adjusting journal entry considering '
                                        'opening inventory and value at the lower of cost or market [Ask '
                                        'The Green Leaf CPA — iEj-f-m3gXY @ 00:08:27].'},
                             {'step': 4,
                              'title': 'File the federal registration and build the supply chain to the '
                                       'deadline',
                              'action': 'Get registered, then wire up suppliers against the stated date.',
                              'detail': 'More than 6,000 cannabis operators submitted timely applications '
                                        'for federal registration, so the vast majority are still waiting '
                                        'while the DEA has instructed registered medical operators and '
                                        'applicants with pending registrations to begin establishing '
                                        'compliant supply chains [Cough Country News — t4GJ9LGAcVo @ '
                                        '00:01:16], with the next major deadline at November 29th and a '
                                        'very short window to get there [Cough Country News — t4GJ9LGAcVo '
                                        '@ 00:01:35].'}]},
              {'number': 3,
               'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'title': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Chip Schweiger of the Green Leaf CPA shuts the door on clever structuring: '
                              'there is no way to beat 280E, at least no way that he knows, and as active '
                              'as the IRS is in this area, any tricks you may hear about will quickly get '
                              'shut down [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:11:18]. GreenGrowth '
                              'CPAs runs the opposite play, not beating the rule but mining it, claiming '
                              'its experts have helped cannabis businesses save at least a minimum of two '
                              'million dollars on their taxes over the past few years [GreenGrowth CPAs — '
                              'e0KVwNkoV_Q @ 00:02:35]. The mechanical difference is granular enough to '
                              'live in the floor plan: GreenGrowth tells operators they can deduct the '
                              'electrical bills for the designated inventory areas but not electricity in '
                              'the sales areas, which turns square footage itself into the tax instrument '
                              '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:05:38]. The National Cannabis Industry '
                              'Association rejects both engineering routes and argues the fix is '
                              'legislative, telling operators that reforming section 280E would result in '
                              'a net increase in federal tax receipts over 10 years [National Cannabis '
                              'Industry Association — ecSfsIGqEdo @ 00:02:37]. Three camps, one statute: '
                              'lobby it out, allocate against it, or price it in as a fixed cost of '
                              'holding the license.',
                              'The entry path splits by jurisdiction and by appetite for paperwork. Tom of '
                              'Cannabis Legalization News describes a licensing gauntlet where you have to '
                              'write an 800-page instruction manual for your cannabis business and its '
                              'operations even before stepping foot in the business, and you have 6 weeks '
                              'to do it [Cannabis Legalization News — Xoy-bEvCzWg @ 00:00:49]. He '
                              'contrasts that with New Jersey, a 140-page application where the real trick '
                              'is snagging the real estate rather than out-writing rivals, and cheaper to '
                              'chase than Florida or Illinois [Cannabis Legalization News — Xoy-bEvCzWg @ '
                              '00:02:11]. Jimmy Plunkett skipped the scored-application economy '
                              'altogether, opening a 2018 Farm Bill compliant hemp dispensary with a '
                              'middle and high school friend 4 months before he sat down to talk, with his '
                              'compliance stack built from checking IDs, child-proof packaging and all the '
                              'paperwork [Sergeant’s Corner: The Off Post Podcast — 5qGeaPvXqJM @ '
                              '00:01:44]. The third playbook is sovereignty. At Red Lake the retail doors '
                              'opened without waiting on a state regulatory agency, while Minneapolis and '
                              'St. Paul businesses have to wait for the state Office of Cannabis '
                              'Management, a timing gap tribal leaders openly called one of the few '
                              'advantages tribal nations have had on everybody else [WCCO - CBS Minnesota '
                              '— ZmSEzZZ2sEo @ 00:00:36].',
                              'The federal registration track is now a live alternative, and it does not '
                              'cover everyone. Cough Country News reports the DEA has granted federal '
                              'registration to more than 900 medical cannabis dispensaries across seven '
                              'different states as a first phase, with more than 6,000 operators having '
                              'submitted timely applications, so the vast majority are still waiting while '
                              'the DEA instructs registered and pending operators to begin establishing '
                              'compliant supply chains by November 29th [Cough Country News — t4GJ9LGAcVo '
                              '@ 00:00:57]. The same report draws the hard line: this does not mean every '
                              'cannabis dispensary in America is now federally legal, and recreational '
                              'adult use businesses are not automatically covered by the change [Cough '
                              'Country News — t4GJ9LGAcVo @ 00:02:12]. Operators weighing state politics '
                              'instead hear a different pitch in Nevada, where retailers made about 530 '
                              'million dollars with marijuana one year in the market and the Nevada '
                              'Dispensary Association counted 8300 jobs created in that first year [KTNV '
                              'Channel 13 Las Vegas — gAQ7EJ05yOQ @ 00:00:15]. GreenGrowth CPAs disputes '
                              'the civic payoff argument outright, saying there is no evidence the extra '
                              'dollars pulled from cannabis operators are actually spent on schools or '
                              'police [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:03:51].'],
               'key_metrics': [{'label': 'Federally registered medical dispensaries in the first DEA phase',
                                'metric': 'Federally registered medical dispensaries in the first DEA '
                                          'phase',
                                'value': 'more than 900 dispensaries across seven different states',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Cough Country News frames this as phase one of a federal '
                                           'registration structure, not full federal legality.',
                                'source': '[Cough Country News — t4GJ9LGAcVo @ 00:00:20]'},
                               {'label': 'Writing load for a scored dispensary application',
                                'metric': 'Writing load for a scored dispensary application',
                                'value': '800-page operations manual drafted in 6 weeks',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Tom of Cannabis Legalization News describes the manual being '
                                           'due before you ever step foot in the business.',
                                'source': '[Cannabis Legalization News — Xoy-bEvCzWg @ 00:00:49]'},
                               {'label': 'Nevada retailer revenue one year into the market',
                                'metric': 'Nevada retailer revenue one year into the market',
                                'value': 'about 530 million dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Presented at a Nevada Dispensary Association conference '
                                           'alongside 8300 jobs created in the first year.',
                                'source': '[KTNV Channel 13 Las Vegas — gAQ7EJ05yOQ @ 00:00:15]'}],
               'table': {'caption': 'Side-by-side splits in how practitioners open and tax a store, '
                                    'anchored to spoken testimony [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                    '00:11:18]',
                         'headers': ['Contested Decision', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Can 280E be engineered around at all',
                                   'Chip Schweiger says there is no way to beat it and tricks get shut '
                                   'down fast',
                                   'GreenGrowth mines allowable COGS, taking designated inventory area '
                                   'electricity but not sales area power',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:11:18]; [GreenGrowth CPAs — '
                                   'e0KVwNkoV_Q @ 00:05:38]'],
                                  ['Where the extra cannabis tax dollars actually land',
                                   'Nevada senator says the money is there and it is going to help schools',
                                   'GreenGrowth says there is no evidence those dollars are spent on '
                                   'schools or police',
                                   '[KTNV Channel 13 Las Vegas — gAQ7EJ05yOQ @ 00:00:33]; [GreenGrowth '
                                   'CPAs — e0KVwNkoV_Q @ 00:03:51]'],
                                  ['How you acquire the right to sell at retail',
                                   'Scored application economy: 800-page operations manual written inside '
                                   '6 weeks',
                                   'Hemp storefront opened under the 2018 Farm Bill 4 months before the '
                                   'interview',
                                   '[Cannabis Legalization News — Xoy-bEvCzWg @ 00:00:49]; [Sergeant’s '
                                   'Corner: The Off Post Podcast — 5qGeaPvXqJM @ 00:01:44]'],
                                  ['Who actually controls your opening date',
                                   'Minneapolis and St. Paul operators have to wait for the state Office '
                                   'of Cannabis Management',
                                   'Red Lake Nation opened retail without waiting, calling it one of the '
                                   'few tribal advantages',
                                   '[WCCO - CBS Minnesota — ZmSEzZZ2sEo @ 00:00:36]'],
                                  ['Does federal registration change your position',
                                   'More than 900 medical dispensaries registered across seven states in '
                                   'the first phase',
                                   'Recreational adult use cannabis businesses are not automatically '
                                   'covered by the change',
                                   '[Cough Country News — t4GJ9LGAcVo @ 00:00:20]; [Cough Country News — '
                                   't4GJ9LGAcVo @ 00:02:12]'],
                                  ['Spend the next dollar on lobbying or cost accounting',
                                   'NCIA argues reform produces a net increase in federal tax receipts '
                                   'over 10 years',
                                   'Green Leaf CPA runs a practical capacity approach under 471-11 for its '
                                   'clients instead',
                                   '[National Cannabis Industry Association — ecSfsIGqEdo @ 00:02:37]; '
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:05:55]']]}},
              {'number': 4,
               'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'title': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Chip Schweiger prices the enforcement risk rather than merely describing '
                              'it: the biggest case is the Harborside case, and the average recovery to '
                              'the government from a cannabis 280E audit is over forty seven hundred '
                              'dollars per hour spent on it, against closer to 600 an hour for a '
                              'mainstream business audit, which makes the sector, in his words, clearly a '
                              'money maker for the IRS [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:32]. '
                              'GreenGrowth CPAs puts frequency behind that math, citing anecdotal evidence '
                              'out of Colorado that one in five cannabis based businesses are experiencing '
                              'audits by the IRS, ten times the average of ordinary based businesses '
                              '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17]. Schweiger then names the '
                              'specific entries that invite an examiner: do not use 263A because it is not '
                              'allowed, and he points doubters straight at the Harborside case, warning '
                              'the penalties and fines can easily put a store out of business [Ask The '
                              'Green Leaf CPA — iEj-f-m3gXY @ 00:10:09]. He is equally blunt about '
                              'shortcuts circulating among new owners, including combining cannabis and '
                              'non-cannabis operations into one legal entity and setting up membership '
                              'fees while giving the weed away, which he says will not work [Ask The Green '
                              'Leaf CPA — iEj-f-m3gXY @ 00:01:30].',
                              'Build-out is where the cash dies. Tom of Cannabis Legalization News '
                              'describes step three bluntly: you get a license and have no idea what you '
                              'are building, and the clock to open runs about a year though it gets '
                              'routinely extended, which is why he asks how anyone builds a financial '
                              'model for something they cannot yet describe [Cannabis Legalization News — '
                              'Xoy-bEvCzWg @ 00:04:46]. By inspection time the grading is procedural '
                              'rather than product quality, and he warns that regulators will hold you to '
                              'what is in the rules and also what is in your application, so the operator '
                              'discipline reduces to one line: make sure you do not run out of money '
                              'before you get your doors open [Cannabis Legalization News — Xoy-bEvCzWg @ '
                              '00:07:55]. Retail Cannabis Business Services adds the physical loss vector '
                              'learned the hard way, with stories of people breaking into the back wall '
                              'with axes, a cat burglar working the roofs, and cars crashed into buildings '
                              'to snatch stock, concluding the best thing you can have is a security '
                              'system with video surveillance [Retail Cannabis Business Services — '
                              'q87Bvltym2M @ 00:01:22]. Their flat verdict: robberies are common in this '
                              'industry [Retail Cannabis Business Services — q87Bvltym2M @ 00:01:52].',
                              "The last traps sit at the counter. Jimmy Plunkett's intake rule is that you "
                              "just need to be 21 and up and we check everybody's ID, and he says those "
                              'shops get targeted because they choose to sell to people without IDing, '
                              'pointing to Union County raiding tobacco shops over exactly that '
                              '[Sergeant’s Corner: The Off Post Podcast — 5qGeaPvXqJM @ 00:20:59]. His '
                              'inventory risk is legislative rather than criminal: he stocks a 30 mg drink '
                              'from a North Carolina maker while proposals would have them capped at no '
                              'matter what it is, 4 mg per package, a change that would strand shelf stock '
                              'overnight [Sergeant’s Corner: The Off Post Podcast — 5qGeaPvXqJM @ '
                              '00:12:11]. At Red Lake the ceiling is written into every transaction, with '
                              'gummies, merch and cannabis flower sold up to two ounces in one visit [WCCO '
                              '- CBS Minnesota — ZmSEzZZ2sEo @ 00:01:42]. The National Cannabis Industry '
                              'Association supplies the margin check that ties the whole floor together: '
                              'the disadvantages are numerous, from high turnover to higher prices, which '
                              'drives customers back into the criminal market [National Cannabis Industry '
                              'Association — ecSfsIGqEdo @ 00:01:15].'],
               'key_metrics': [{'label': 'Government recovery per hour on a cannabis 280E audit',
                                'metric': 'Government recovery per hour on a cannabis 280E audit',
                                'value': 'over forty seven hundred dollars per hour spent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Chip Schweiger contrasts it with closer to 600 an hour on a '
                                           'mainstream business audit.',
                                'source': '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:32]'},
                               {'label': 'Colorado cannabis audit frequency',
                                'metric': 'Colorado cannabis audit frequency',
                                'value': 'one in five businesses audited, ten times the ordinary average',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'GreenGrowth CPAs cites anecdotal Colorado evidence as the '
                                           'reason shaky deductions get caught.',
                                'source': '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17]'},
                               {'label': 'Red Lake per-visit purchase ceiling',
                                'metric': 'Red Lake per-visit purchase ceiling',
                                'value': 'up to two ounces in one visit',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'NativeCare sells gummies, merch and cannabis flower against '
                                           'that transaction cap.',
                                'source': '[WCCO - CBS Minnesota — ZmSEzZZ2sEo @ 00:01:42]'}],
               'table': {'caption': 'Failure modes the speakers lived through, with the economics check '
                                    'each one forces [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17]',
                         'headers': ['Failure Mode',
                                     'Firsthand Consequence',
                                     'Operator Economics Check',
                                     'Expert Source'],
                         'rows': [['Being treated as an audit profit center',
                                   'Average government recovery over forty seven hundred dollars per hour '
                                   'on a 280E audit',
                                   'Mainstream audits recover closer to 600 an hour, so examiners chase '
                                   'cannabis files first',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:03:32]'],
                                  ['Audit frequency in a mature state market',
                                   'Colorado anecdotal evidence shows one in five cannabis businesses '
                                   'experiencing IRS audits',
                                   'Ten times the average of ordinary based businesses, so budget for '
                                   'examination work',
                                   '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17]'],
                                  ['Padding cost of goods with disallowed methods',
                                   'Using 263A is not allowed and the Harborside case settles the argument',
                                   'Unbelievable COGS entries flag the return and the fines can put you '
                                   'out of business',
                                   '[Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:10:09]'],
                                  ['Winning a license with no build plan behind it',
                                   'Holder has no idea what they are building while the clock runs about a '
                                   'year',
                                   'Build the financial model before funding, since extensions buy time '
                                   'but not cash',
                                   '[Cannabis Legalization News — Xoy-bEvCzWg @ 00:04:46]'],
                                  ['Physical theft of inventory and cash on site',
                                   'Robbers breaking through back walls with axes and cars driven into the '
                                   'building',
                                   'Security system with video surveillance, an optional guard, and a '
                                   'working police relationship',
                                   '[Retail Cannabis Business Services — q87Bvltym2M @ 00:01:22]'],
                                  ['Selling without checking identification at the door',
                                   'Union County raided tobacco shops that chose to sell to people without '
                                   'IDing',
                                   'Every buyer must be 21 and up with ID checked on every single '
                                   'transaction',
                                   '[Sergeant’s Corner: The Off Post Podcast — 5qGeaPvXqJM @ 00:20:59]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four checks before the doors open',
                           'body': 'Run these four before you sign the lease, the build contract, or the '
                                   'first vendor invoice, because the speakers priced each failure in '
                                   'hours of examiner time and in lost stores [Ask The Green Leaf CPA — '
                                   'iEj-f-m3gXY @ 00:03:32]. [Cannabis Legalization News — Xoy-bEvCzWg @ '
                                   '00:06:51]',
                           'items': ['Do not file a cost of goods position you cannot defend: 263A is not '
                                     'allowed and Harborside is the proof, and the fines can easily put a '
                                     'store out of business [Ask The Green Leaf CPA — iEj-f-m3gXY @ '
                                     '00:10:09].',
                                     'Assume examiner attention: one in five Colorado cannabis businesses '
                                     'are experiencing IRS audits, ten times the ordinary business average '
                                     '[GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17].',
                                     'Do not open until the money survives the build, because regulators '
                                     'will hold you to what is in the rules and also to what is in your '
                                     'application [Cannabis Legalization News — Xoy-bEvCzWg @ 00:07:55].',
                                     'ID every customer at the counter, since shops that choose to sell to '
                                     'people without IDing are the ones that get targeted [Sergeant’s '
                                     'Corner: The Off Post Podcast — 5qGeaPvXqJM @ 00:20:59].']}}],
 'pull_quote': 'There is no way to beat 280E, at least no way that I know, and as active as the IRS is in '
               'this area, any tricks you may hear about will quickly get shut down [Ask The Green Leaf '
               'CPA — iEj-f-m3gXY @ 00:11:18].',
 'diagram_id': 'diag-03',
 'action_checklist': ['Stand up a cannabis chart of accounts that is QuickBooks or Xero ready before the '
                      'first retail sale posts [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:06:30].',
                      'Allocate direct labor, indirect labor and payroll taxes using hours, and allocate '
                      'rent and utilities using square footage percentages [Ask The Green Leaf CPA — '
                      'iEj-f-m3gXY @ 00:07:57].',
                      'Route packaging, labeling, transportation and designated inventory area electricity '
                      'through COGS, and keep payroll and sales area power out of it [GreenGrowth CPAs — '
                      'e0KVwNkoV_Q @ 00:05:38].',
                      'Install a security system with video surveillance, consider hiring a guard, and '
                      'keep a good relationship with the police [Retail Cannabis Business Services — '
                      'q87Bvltym2M @ 00:01:36].',
                      'Run the storefront compliance stack daily: check IDs, child-proof packaging, and '
                      'keep all of the paperwork on site [Sergeant’s Corner: The Off Post Podcast — '
                      '5qGeaPvXqJM @ 00:02:24].',
                      'Snag and control the real estate before the application window closes, as with the '
                      '140-page New Jersey filing [Cannabis Legalization News — Xoy-bEvCzWg @ 00:02:11].'],
 'statutory_citations': [{'title': 'Ask The Green Leaf CPA — How to Beat IRS Section 280E and Save Serious '
                                   'Cash Taxes For Your Cannabis Business [00:03:32]',
                          'url': 'https://www.youtube.com/watch?v=iEj-f-m3gXY&t=212s',
                          'relevance': 'Primary practitioner testimony on cannabis 280E audit recovery '
                                       'economics and the Harborside outcome.'},
                         {'title': 'GreenGrowth CPAs — IRC 280E - Impact on Cannabis Business Taxes '
                                   '[Cannabis Accounting] [00:06:17]',
                          'url': 'https://www.youtube.com/watch?v=e0KVwNkoV_Q&t=377s',
                          'relevance': 'Primary practitioner testimony on Colorado audit frequency and '
                                       'allowable inventory-area deductions.'},
                         {'title': 'Cough Country News — 900+ Medical Cannabis Dispensaries Are Now '
                                   'Federally Registered With the DEA [00:00:20]',
                          'url': 'https://www.youtube.com/watch?v=t4GJ9LGAcVo&t=20s',
                          'relevance': 'Primary practitioner testimony on federal medical registration '
                                       'phases and the November 29th supply chain instruction.'},
                         {'title': 'WCCO - CBS Minnesota — Red Lake Reservation opens first marijuana '
                                   'dispensary in Minnesota [00:00:36]',
                          'url': 'https://www.youtube.com/watch?v=ZmSEzZZ2sEo&t=36s',
                          'relevance': 'Primary practitioner testimony on sovereign first-mover retail '
                                       'timing versus state regulator queues.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'ecSfsIGqEdo',
                       'title': 'What is Section 280E of the IRS Tax Code, and how does it affect Cannabis '
                                'Businesses?',
                       'channel': 'National Cannabis Industry Association',
                       'author': 'National Cannabis Industry Association',
                       'text': 'Cannabis dispensaries and cultivators are paying an effective tax rate of '
                               '70% or higher; by comparison the corporate tax rate established by the Tax '
                               'Cuts and Jobs Act of 2017 is 21%.',
                       'tip': 'Cannabis dispensaries and cultivators are paying an effective tax rate of '
                              '70% or higher; by comparison the corporate tax rate established by the Tax '
                              'Cuts and Jobs Act of 2017 is 21%.',
                       'timestamp': 53,
                       'timestamp_seconds': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=ecSfsIGqEdo&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=ecSfsIGqEdo&t=53s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ecSfsIGqEdo',
                       'title': 'What is Section 280E of the IRS Tax Code, and how does it affect Cannabis '
                                'Businesses?',
                       'channel': 'National Cannabis Industry Association',
                       'author': 'National Cannabis Industry Association',
                       'text': 'The disadvantages are numerous, from high turnover to higher prices which '
                               'drives customers back into the criminal market.',
                       'tip': 'The disadvantages are numerous, from high turnover to higher prices which '
                              'drives customers back into the criminal market.',
                       'timestamp': 75,
                       'timestamp_seconds': 75,
                       'timestamp_label': '[00:01:15]',
                       'url': 'https://www.youtube.com/watch?v=ecSfsIGqEdo&t=75s',
                       'markdown': '[00:01:15](https://www.youtube.com/watch?v=ecSfsIGqEdo&t=75s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'e0KVwNkoV_Q',
                       'title': 'IRC 280E - Impact on Cannabis Business Taxes [Cannabis Accounting]',
                       'channel': 'GreenGrowth CPAs',
                       'author': 'GreenGrowth CPAs',
                       'text': 'But the ordinary business only pays $35,000 in taxes while the cannabis '
                               'business pays two hundred and ten thousand dollars in taxes.',
                       'tip': 'But the ordinary business only pays $35,000 in taxes while the cannabis '
                              'business pays two hundred and ten thousand dollars in taxes.',
                       'timestamp': 116,
                       'timestamp_seconds': 116,
                       'timestamp_label': '[00:01:56]',
                       'url': 'https://www.youtube.com/watch?v=e0KVwNkoV_Q&t=116s',
                       'markdown': '[00:01:56](https://www.youtube.com/watch?v=e0KVwNkoV_Q&t=116s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'e0KVwNkoV_Q',
                       'title': 'IRC 280E - Impact on Cannabis Business Taxes [Cannabis Accounting]',
                       'channel': 'GreenGrowth CPAs',
                       'author': 'GreenGrowth CPAs',
                       'text': 'From anecdotal evidence coming out of Colorado over the past few years, '
                               'one in five cannabis based businesses are experiencing audits by the IRS, '
                               'and this is ten times the average of ordinary based businesses.',
                       'tip': 'From anecdotal evidence coming out of Colorado over the past few years, one '
                              'in five cannabis based businesses are experiencing audits by the IRS, and '
                              'this is ten times the average of ordinary based businesses.',
                       'timestamp': 377,
                       'timestamp_seconds': 377,
                       'timestamp_label': '[00:06:17]',
                       'url': 'https://www.youtube.com/watch?v=e0KVwNkoV_Q&t=377s',
                       'markdown': '[00:06:17](https://www.youtube.com/watch?v=e0KVwNkoV_Q&t=377s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iEj-f-m3gXY',
                       'title': 'How to Beat IRS Section 280E and Save Serious Cash Taxes For Your '
                                'Cannabis Business',
                       'channel': 'Ask The Green Leaf CPA',
                       'author': 'Ask The Green Leaf CPA',
                       'text': 'Yes, the biggest is the Harborside case, but did you know that the average '
                               'recovery to the government from a cannabis 280E audit is over forty seven '
                               'hundred dollars per hour spent on it.',
                       'tip': 'Yes, the biggest is the Harborside case, but did you know that the average '
                              'recovery to the government from a cannabis 280E audit is over forty seven '
                              'hundred dollars per hour spent on it.',
                       'timestamp': 212,
                       'timestamp_seconds': 212,
                       'timestamp_label': '[00:03:32]',
                       'url': 'https://www.youtube.com/watch?v=iEj-f-m3gXY&t=212s',
                       'markdown': '[00:03:32](https://www.youtube.com/watch?v=iEj-f-m3gXY&t=212s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iEj-f-m3gXY',
                       'title': 'How to Beat IRS Section 280E and Save Serious Cash Taxes For Your '
                                'Cannabis Business',
                       'channel': 'Ask The Green Leaf CPA',
                       'author': 'Ask The Green Leaf CPA',
                       'text': 'Allocations for items related to labor like direct labor and indirect '
                               'labor and payroll taxes use hours, and for allocations related to '
                               'facilities like rent and utilities use square footage percentages.',
                       'tip': 'Allocations for items related to labor like direct labor and indirect labor '
                              'and payroll taxes use hours, and for allocations related to facilities like '
                              'rent and utilities use square footage percentages.',
                       'timestamp': 477,
                       'timestamp_seconds': 477,
                       'timestamp_label': '[00:07:57]',
                       'url': 'https://www.youtube.com/watch?v=iEj-f-m3gXY&t=477s',
                       'markdown': '[00:07:57](https://www.youtube.com/watch?v=iEj-f-m3gXY&t=477s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iEj-f-m3gXY',
                       'title': 'How to Beat IRS Section 280E and Save Serious Cash Taxes For Your '
                                'Cannabis Business',
                       'channel': 'Ask The Green Leaf CPA',
                       'author': 'Ask The Green Leaf CPA',
                       'text': "Also don't use 263A as it's not allowed and you need to see the Harborside "
                               "case if you don't believe me.",
                       'tip': "Also don't use 263A as it's not allowed and you need to see the Harborside "
                              "case if you don't believe me.",
                       'timestamp': 609,
                       'timestamp_seconds': 609,
                       'timestamp_label': '[00:10:09]',
                       'url': 'https://www.youtube.com/watch?v=iEj-f-m3gXY&t=609s',
                       'markdown': '[00:10:09](https://www.youtube.com/watch?v=iEj-f-m3gXY&t=609s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Qawrf3_46rs',
                       'title': 'Illegal Income Is Still Taxed? Cannabis and Section 280E, Explained by '
                                'Dogs',
                       'channel': 'TaxDawgs',
                       'author': 'TaxDawgs',
                       'text': 'Illegal income is still taxed, and that is where cannabis and Section 280E '
                               'come in.',
                       'tip': 'Illegal income is still taxed, and that is where cannabis and Section 280E '
                              'come in.',
                       'timestamp': 10,
                       'timestamp_seconds': 10,
                       'timestamp_label': '[00:00:10]',
                       'url': 'https://www.youtube.com/watch?v=Qawrf3_46rs&t=10s',
                       'markdown': '[00:00:10](https://www.youtube.com/watch?v=Qawrf3_46rs&t=10s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eoKYuFWvQwE',
                       'title': 'How to Maximize 280E Deductions for Cannabis Dispensaries [GreenGrowth '
                                'CPAs]',
                       'channel': 'GreenGrowth CPAs',
                       'author': 'GreenGrowth CPAs',
                       'text': 'Here is how to maximize your 280E deductions as a cannabis dispensary.',
                       'tip': 'Here is how to maximize your 280E deductions as a cannabis dispensary.',
                       'timestamp': 15,
                       'timestamp_seconds': 15,
                       'timestamp_label': '[00:00:15]',
                       'url': 'https://www.youtube.com/watch?v=eoKYuFWvQwE&t=15s',
                       'markdown': '[00:00:15](https://www.youtube.com/watch?v=eoKYuFWvQwE&t=15s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LkaN5CYmZn0',
                       'title': '280 Deductions for Cannabis Cultivators [How to Lower Your Cannabis Tax '
                                'Burden]',
                       'channel': 'GreenGrowth CPAs',
                       'author': 'GreenGrowth CPAs',
                       'text': 'These are the 280 deductions available to cannabis cultivators to lower '
                               'your cannabis tax burden.',
                       'tip': 'These are the 280 deductions available to cannabis cultivators to lower '
                              'your cannabis tax burden.',
                       'timestamp': 15,
                       'timestamp_seconds': 15,
                       'timestamp_label': '[00:00:15]',
                       'url': 'https://www.youtube.com/watch?v=LkaN5CYmZn0&t=15s',
                       'markdown': '[00:00:15](https://www.youtube.com/watch?v=LkaN5CYmZn0&t=15s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'C3j0n_ayDn0',
                       'title': 'DEA Form 225 Explained: Medical Cannabis Registration, Schedule III & '
                                '280E Tax Relief',
                       'channel': 'Cannaspire',
                       'author': 'Cannaspire',
                       'text': 'This is DEA Form 225 explained, covering medical cannabis registration, '
                               'schedule three, and 280E tax relief.',
                       'tip': 'This is DEA Form 225 explained, covering medical cannabis registration, '
                              'schedule three, and 280E tax relief.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=C3j0n_ayDn0&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=C3j0n_ayDn0&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cHWfTc2IWtk',
                       'title': '280E: Why Legal Weed Stores Are Taxed Like Drug Dealers',
                       'channel': 'Rollout Investor',
                       'author': 'Rollout Investor',
                       'text': 'Section 280E is why legal weed stores are taxed like drug dealers.',
                       'tip': 'Section 280E is why legal weed stores are taxed like drug dealers.',
                       'timestamp': 5,
                       'timestamp_seconds': 5,
                       'timestamp_label': '[00:00:05]',
                       'url': 'https://www.youtube.com/watch?v=cHWfTc2IWtk&t=5s',
                       'markdown': '[00:00:05](https://www.youtube.com/watch?v=cHWfTc2IWtk&t=5s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_lazTEoT-hg',
                       'title': 'Cannabis Dispensary Openings Safer Streets, Stronger Local Business',
                       'channel': 'Suncoast NORML (Home of the Rotation)',
                       'author': 'Suncoast NORML (Home of the Rotation)',
                       'text': 'Cannabis dispensary openings mean safer streets and stronger local '
                               'business.',
                       'tip': 'Cannabis dispensary openings mean safer streets and stronger local '
                              'business.',
                       'timestamp': 10,
                       'timestamp_seconds': 10,
                       'timestamp_label': '[00:00:10]',
                       'url': 'https://www.youtube.com/watch?v=_lazTEoT-hg&t=10s',
                       'markdown': '[00:00:10](https://www.youtube.com/watch?v=_lazTEoT-hg&t=10s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 't-lILpjUmdU',
                       'title': 'Dispensary Business Plan: 5 Keys to Loan Approval (+ Free Template)',
                       'channel': 'ProjectionHub',
                       'author': 'ProjectionHub',
                       'text': 'These are the keys to loan approval for your dispensary business plan.',
                       'tip': 'These are the keys to loan approval for your dispensary business plan.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=t-lILpjUmdU&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=t-lILpjUmdU&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5qGeaPvXqJM',
                       'title': 'Jimmy Plunkett: Pressure Goat Cannabis dispensary',
                       'channel': 'Sergeant’s Corner: The Off Post Podcast',
                       'author': 'Sergeant’s Corner: The Off Post Podcast',
                       'text': "You just need to be 21 and up and we check everybody's ID.",
                       'tip': "You just need to be 21 and up and we check everybody's ID.",
                       'timestamp': 1243,
                       'timestamp_seconds': 1243,
                       'timestamp_label': '[00:20:43]',
                       'url': 'https://www.youtube.com/watch?v=5qGeaPvXqJM&t=1243s',
                       'markdown': '[00:20:43](https://www.youtube.com/watch?v=5qGeaPvXqJM&t=1243s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 't4GJ9LGAcVo',
                       'title': '900+ Medical Cannabis Dispensaries Are Now Federally Registered With the '
                                'DEA 🌿🇺🇸',
                       'channel': 'Cough Country News',
                       'author': 'Cough Country News',
                       'text': 'The Drug Enforcement Administration has granted federal registration to '
                               'more than 900 medical cannabis dispensaries across seven different states.',
                       'tip': 'The Drug Enforcement Administration has granted federal registration to '
                              'more than 900 medical cannabis dispensaries across seven different states.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=t4GJ9LGAcVo&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=t4GJ9LGAcVo&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'q87Bvltym2M',
                       'title': 'How to open a cannabis dispensary',
                       'channel': 'Retail Cannabis Business Services',
                       'author': 'Retail Cannabis Business Services',
                       'text': 'Robberies are common in this industry.',
                       'tip': 'Robberies are common in this industry.',
                       'timestamp': 112,
                       'timestamp_seconds': 112,
                       'timestamp_label': '[00:01:52]',
                       'url': 'https://www.youtube.com/watch?v=q87Bvltym2M&t=112s',
                       'markdown': '[00:01:52](https://www.youtube.com/watch?v=q87Bvltym2M&t=112s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Xoy-bEvCzWg',
                       'title': 'How to Start a Cannabis Dispensary | How to Start a Marijuana Business | '
                                'cannabis business plan',
                       'channel': 'Cannabis Legalization News',
                       'author': 'Cannabis Legalization News',
                       'text': 'You have to write an 800-page instruction manual for your cannabis '
                               'business and its operations even before stepping foot in the business and '
                               'you have 6 weeks to do it.',
                       'tip': 'You have to write an 800-page instruction manual for your cannabis business '
                              'and its operations even before stepping foot in the business and you have 6 '
                              'weeks to do it.',
                       'timestamp': 49,
                       'timestamp_seconds': 49,
                       'timestamp_label': '[00:00:49]',
                       'url': 'https://www.youtube.com/watch?v=Xoy-bEvCzWg&t=49s',
                       'markdown': '[00:00:49](https://www.youtube.com/watch?v=Xoy-bEvCzWg&t=49s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ZmSEzZZ2sEo',
                       'title': 'Red Lake Reservation opens first marijuana dispensary in Minnesota',
                       'channel': 'WCCO - CBS Minnesota',
                       'author': 'WCCO - CBS Minnesota',
                       'text': 'For sale, gummies, merch and cannabis flour, you can purchase up to two '
                               'ounces in one visit.',
                       'tip': 'For sale, gummies, merch and cannabis flour, you can purchase up to two '
                              'ounces in one visit.',
                       'timestamp': 102,
                       'timestamp_seconds': 102,
                       'timestamp_label': '[00:01:42]',
                       'url': 'https://www.youtube.com/watch?v=ZmSEzZZ2sEo&t=102s',
                       'markdown': '[00:01:42](https://www.youtube.com/watch?v=ZmSEzZZ2sEo&t=102s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gAQ7EJ05yOQ',
                       'title': "Senator: Cannabis sales benefiting Nevada's education system",
                       'channel': 'KTNV Channel 13 Las Vegas',
                       'author': 'KTNV Channel 13 Las Vegas',
                       'text': 'Retailers made about 530 million dollars now with marijuana one year in '
                               'the market.',
                       'tip': 'Retailers made about 530 million dollars now with marijuana one year in the '
                              'market.',
                       'timestamp': 15,
                       'timestamp_seconds': 15,
                       'timestamp_label': '[00:00:15]',
                       'url': 'https://www.youtube.com/watch?v=gAQ7EJ05yOQ&t=15s',
                       'markdown': '[00:00:15](https://www.youtube.com/watch?v=gAQ7EJ05yOQ&t=15s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'}]}
