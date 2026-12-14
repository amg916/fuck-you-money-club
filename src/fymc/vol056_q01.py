from __future__ import annotations

CHAPTER_1 = {'id': 'Q1',
 'chapter_id': 'Q1',
 'chapter_number': 1,
 'question_number': 1,
 'slug': 'power-to-choose-shopping-texas-retail-electricity-market',
 'question_prompt': 'How does the Texas deregulated electricity market actually work, and how do I shop '
                    'Power to Choose to pick a provider and plan?',
 'kicker': 'Q1 / THE BIG MONEY PLAYBOOKS',
 'title': 'Power to Choose: Shopping the Texas Retail Electricity Market',
 'subtitle': 'Deregulation basics, provider comparison sites, plan shopping workflows, PUCT and ERCOT '
             'oversight, and what Texans should know before signing up',
 'layout_template': 'opportunity_overview',
 'reading_time_minutes': 15,
 'executive_summary': 'Texas retail shoppers face a split bill: a competitive REP supply rate they choose '
                      'and a regulated TDU delivery charge they cannot. Practitioners converge on one move '
                      '— ignore the advertised headline cents/kWh and read the Electricity Facts Label at '
                      '500, 1,000 and 2,000 kWh. Power Grid Charted charts one Oncor-territory 12-month '
                      'label where the official average is 19.2 cents at 500 kWh and 6.3 cents at 1,000 '
                      'kWh because a 125-dollar credit only lands at 1,000 kWh. Jeff Garrett rebuilt a '
                      'year of bills in Excel and found a flat Champion rate beat a Jexa 100-dollar-credit '
                      'plan. Leslie Don Wilson digs into Terms of Service hunting dollar signs and '
                      'percentage signs. They split hard on brokers: Power Wizard charges upfront, WFAA '
                      'warns brokerage sites show only paying providers [Power Grid Charted — qtFMxz3rAPQ '
                      '@ 00:05:37] [Smithfield Methodist Church — wPDN40uEs7Y @ 00:10:32] [Power Wizard — '
                      'YqCfxkkQt8w @ 00:02:28].',
 'key_metrics': [{'label': 'Official average price swing at 500 kWh vs 1,000 kWh on one Oncor-territory '
                           '12-month fixed label',
                  'metric': 'Official average price swing at 500 kWh vs 1,000 kWh on one Oncor-territory '
                            '12-month fixed label',
                  'value': '19.2 cents at 500 kWh, 6.3 cents at 1,000 kWh, 12.3 cents at 2,000 kWh',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Power Grid Charted reads the three required usage-level averages straight '
                             'off the APG and E SimpleSaver 12 Electricity Facts Label in Oncor territory, '
                             'listed for Dallas ZIP code 75201',
                  'source': '[Power Grid Charted — qtFMxz3rAPQ @ 00:05:37]'},
                 {'label': 'Oncor regulated delivery charges passed through on the same label',
                  'metric': 'Oncor regulated delivery charges passed through on the same label',
                  'value': '6.8673 cents per kilowatt-hour plus 4.06 dollars a month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Power Grid Charted shows the identical Oncor delivery line on two different '
                             "retailers' labels, passed through without markup, to prove the wires charge "
                             'is not shoppable',
                  'source': '[Power Grid Charted — qtFMxz3rAPQ @ 00:07:43]'},
                 {'label': 'Annual overpay Jeff Garrett measured choosing a bill-credit plan over a flat '
                           'rate on his own 12 months of usage',
                  'metric': 'Annual overpay Jeff Garrett measured choosing a bill-credit plan over a flat '
                            'rate on his own 12 months of usage',
                  'value': 'almost 350 dollars cheaper a year on the flat rate Champion plan',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Garrett graphed his actual bills and found the straight Champion rate was '
                             'cheaper in nine out of twelve months versus the Jexa plan with the '
                             '100-dollar credit at 1,000 kWh',
                  'source': '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:10:32]'},
                 {'label': 'Annual overpay Chum calculated on a Houston CenterPoint bill-credit plan '
                           'versus a low-energy-charge plan',
                  'metric': 'Annual overpay Chum calculated on a Houston CenterPoint bill-credit plan '
                            'versus a low-energy-charge plan',
                  'value': 'about 506 dollars overpaid for the year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Chum built a spreadsheet of the TXU Smart 1000 Select 10 plan with '
                             'CenterPoint delivery and all bill credits, landing at roughly 173 dollars a '
                             'month versus 130 dollars on the cheaper energy charge',
                  'source': '[Chum — yMzcF-qDw2c @ 00:10:33]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator working this market starts from the same structural fact: '
                              'the bill has two halves and you only shop one of them. Rhythm Energy frames '
                              'it plainly — Texas deregulated electricity in 2002, power to choose is your '
                              'legal right to select your provider, but your local utility still handles '
                              'the poles, wires, and outages while your provider sets your rate, sends '
                              'your bill, and manages your plan [Rhythm Energy — vRz6dowAfZY @ 00:00:00]. '
                              'Power Grid Charted sharpens the same split into three named actors: you '
                              'choose a retail electric provider that buys power and bills you, a '
                              'transmission and distribution utility owns the poles, the lines, and the '
                              'meter and is set by where you live, and ERCOT runs the wholesale market and '
                              'administers the switch when you change providers [Power Grid Charted — '
                              'qtFMxz3rAPQ @ 00:00:42]. Jennifer at Texas Power Agents kills the '
                              'brand-name myth that flows from this: people assume a legacy provider keeps '
                              'their lights on in a storm, but the lines and poles are maintained by the '
                              'utilities — in the Houston area, CenterPoint — and that has nothing to do '
                              'with who you pay for electricity [KPRC 2 Click2Houston — fcgcKTs-RBA @ '
                              '00:01:43]. Leslie Don Wilson operationalizes it: when the power is out, do '
                              'not call your electric company, call your delivery service provider '
                              '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:04:57].',
                              'The second consensus point is that the advertised cents/kWh on any shopping '
                              'screen is not a price — it is the output of a calculation at one assumed '
                              'usage level. David Lee, a certified energy consultant with Ambit Energy, '
                              'says the big mistake is assuming a 9.8 cents number applies no matter how '
                              'many kilowatt hours you use; what you are actually looking at is an '
                              'average, bundled, all-in rate that factors in charges and fees from the '
                              'retail electricity provider and from the delivery company, which in his '
                              'Oncor-territory example is Oncor [JoinAmbitiousEnergy — e2v5JZysY54 @ '
                              '00:02:41]. The remedy every speaker names is the same document. Rhythm '
                              'calls the Electricity Facts Label basically the nutrition label for your '
                              'plan, where the real details live [Rhythm Energy — vRz6dowAfZY @ 00:00:51]. '
                              'Just Energy says EFLs let you compare plans apples to apples and tells '
                              'shoppers to look not only at rates but also at contract length, '
                              'cancellation fees, and any additional monthly charges [Just Energy United '
                              "States — eb9whCYj9vk @ 00:01:04]. BKV Energy's six-step shopping routine "
                              'says always check the label because it explains the average price you will '
                              'pay at 500, 1,000, and 2,000 kilowatt hours, the energy charge and delivery '
                              'charges, as well as any fees [BKV Energy — 4ORonxG24nA @ 00:00:20].',
                              'Third, the baseline prerequisite is your own usage curve, pulled before you '
                              'open a single comparison site. ElectricityRates.com states the most '
                              'important factor is understanding how much electricity your home uses on a '
                              'monthly basis, because some plans suit larger homes and others favor '
                              'smaller homes or apartments that use less energy, and reward benefits may '
                              "not apply if you miss the provider's minimum usage requirements "
                              '[ElectricityRates.com — nS43Q7je3gA @ 00:03:25]. All Rankings by Gabi gives '
                              'the same instruction as a pre-enrollment step: take your last 12 months of '
                              'electricity bills, check your normal kilowatt-hour usage, then compare each '
                              'plan at those consumption levels rather than on the cheapest advertised '
                              'rate [All Rankings by Gabi — ZJMFQB6TSl4 @ 00:03:16]. Jeff Garrett did '
                              'exactly that by hand — he pulled his actual bill for basically August of '
                              'last year through July of this year and graphed it, noting almost 2000 in '
                              'August, 1650 in September, 1050 in October, then mostly in the 900s through '
                              'the winter because he runs gas heat [Smithfield Methodist Church — '
                              'wPDN40uEs7Y @ 00:10:00]. Power Grid Charted points to where the data lives: '
                              'check past bills, or Smart Meter Texas, then read the label and Terms of '
                              'Service, not just the first number on the list [Power Grid Charted — '
                              'qtFMxz3rAPQ @ 00:04:22].'],
               'table': {'caption': 'Consensus split between regulated TDU delivery and competitive REP '
                                    'supply, as each operator states it [Power Grid Charted — qtFMxz3rAPQ '
                                    '@ 00:00:42] [Rhythm Energy — vRz6dowAfZY @ 00:00:00]',
                         'headers': ['Consensus Point',
                                     'Regulated TDU / Wires Side',
                                     'Competitive REP / Supply Side',
                                     "Shopper's Required Action",
                                     'Expert Source'],
                         'rows': [['Bill is structurally two separate charges',
                                   'Utility handles poles, wires, and outages on every plan',
                                   'Provider you choose sets your rate, sends bill, manages plan',
                                   'Treat the supply rate as the only shoppable half of the bill',
                                   '[Rhythm Energy — vRz6dowAfZY @ 00:00:18]'],
                                  ['You cannot choose the wires company',
                                   'TDU owns the poles, lines, and meter; set by where you live',
                                   'Retail electric provider buys power and sets your plan',
                                   'Confirm your territory before comparing any listed plan',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:01:00]'],
                                  ['Delivery line is identical across retailers',
                                   'Oncor charges 6.8673 cents per kilowatt-hour plus 4.06 dollars a '
                                   'month, passed through without markup',
                                   "Same Oncor line appears on two different retailers' labels",
                                   'Verify the delivery line matches before trusting a price gap',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:07:43]'],
                                  ['Houston-area delivery is CenterPoint on every plan',
                                   'CenterPoint base charge of 4.9 is very normal to see on labels',
                                   'Champion Energy energy charge of 5.22 cents per kilowatt hour',
                                   'Enter TDU base and per-kWh charges separately in a spreadsheet',
                                   '[Chum — yMzcF-qDw2c @ 00:02:16]'],
                                  ['Outage calls go to the wires company, not the REP',
                                   'CenterPoint Energy is who you call for a power outage in Houston',
                                   'One listed REP charges 5 dollars for a customer call',
                                   'Never burn a billable REP support call on an outage',
                                   '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:05:31]'],
                                  ['Brand name does not buy better restoration',
                                   'The lines and poles are maintained by the utilities, CenterPoint in '
                                   'Houston',
                                   'An unknown-brand REP delivers the same physical service',
                                   'Price the supply contract, ignore storm-reliability marketing',
                                   '[KPRC 2 Click2Houston — fcgcKTs-RBA @ 00:01:43]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The mechanical core is label arithmetic, and David Lee shows it line by '
                              'line on a Lone Star classic six plan in Oncor territory. The label breaks '
                              'out a base charge from the retail energy company of 9.95 dollars, an energy '
                              'charge of 5.32 cents per kilowatt hour, plus two Oncor charges — a per '
                              'month flat base fee of three dollars and 42 cents and a per kilowatt hour '
                              'charge of 3.8447 cents [JoinAmbitiousEnergy — e2v5JZysY54 @ 00:04:54]. He '
                              'adds the two per-kWh components to 0.091647, multiplies by 1,500 kilowatt '
                              'hours for 137 dollars and 47 cents, adds the combined base charges of 13 '
                              'dollars and 37 cents for a total of 150 dollars and 84 cents, then divides '
                              'by 1,500 to land at 10.1 cents per kilowatt hour [JoinAmbitiousEnergy — '
                              'e2v5JZysY54 @ 00:07:06]. Run the same plan at 3,000 kilowatt hours and the '
                              'average drops to 9.6 cents; run it at 100 kilowatt hours and the average '
                              'explodes to 22.5 cents per kilowatt hour because the base fee does not move '
                              '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:09:34]. That is why BKV tells '
                              'shoppers to compare on the lowest energy charge, the price per kilowatt '
                              'hour before delivery charges are included, as the truest measure [BKV '
                              'Energy — 4ORonxG24nA @ 00:01:58].',
                              'Chum runs the same math as a Houston spreadsheet build and produces hard '
                              'unit economics. On Champion Energy he enters 5.22 cents per kilowatt hour '
                              "as the energy charge, confirms no base fees, then adds CenterPoint's 4.9 "
                              'base charge and 6.533 per kilowatt hour charge, producing an average bill '
                              'of about 130 dollars across his own twelve months [Chum — yMzcF-qDw2c @ '
                              '00:02:16]. On Rhythm Energy the base charge is zero per month with a 6.346 '
                              'energy charge and a 5-dollar-a-month autopay credit, landing at 139 dollars '
                              '— about 9 dollars more each month, or roughly 100 bucks more per year [Chum '
                              '— yMzcF-qDw2c @ 00:05:30]. Then he dismantles the plan that looked '
                              "cheapest: TXU's Smart 1000 Select 10 advertises 10.9 cents against 12 "
                              'cents, but the label shows a 9.95 base charge and a 13.6 energy charge, '
                              "which he notes is a little over double Champion's [Chum — yMzcF-qDw2c @ "
                              '00:07:20]. Even after crediting 100 dollars in every month above 1,000 '
                              'kilowatt hours and 20 dollars extra in July, August and September, the '
                              'average bill lands around 173 dollars — about 506 dollars overpaid for the '
                              'year [Chum — yMzcF-qDw2c @ 00:10:11].',
                              'Power Grid Charted supplies the threshold-cliff mechanic that makes those '
                              'credits dangerous, and the market-wide spread that makes a single headline '
                              'number useless. On the SimpleSaver 12 label the energy rate is 11.527 cents '
                              'per kilowatt-hour with a zero monthly base charge, Oncor delivery of 6.8673 '
                              'cents plus 4.06 dollars a month, and a 125-dollar credit when usage is at '
                              'least 1,000 kilowatt-hours in a billing cycle — so a 500-kWh month comes to '
                              'about 96 dollars while a 1,000-kWh month, after the credit, comes to about '
                              '63 dollars [Power Grid Charted — qtFMxz3rAPQ @ 00:06:04]. Applying the '
                              "label's own formula at 900 kilowatt-hours with no credit yields about 170 "
                              'dollars, meaning using less electricity than 1,000 kilowatt-hours produces '
                              'a higher bill than using 1,000 [Power Grid Charted — qtFMxz3rAPQ @ '
                              '00:06:54]. Across the Dallas 75201 Oncor listing that day, 173 plans from '
                              '42 companies were posted, with 159 fixed-rate, and among the 153 '
                              'non-time-of-use fixed plans the 1,000-kWh averages ran from 6.2 cents to '
                              '17.5 cents with a median of 13.1 [Power Grid Charted — qtFMxz3rAPQ @ '
                              '00:08:31]. Jeff Garrett hit the same cliff manually: at 999 kilowatt hours '
                              'his modeled bill was like 220 bucks versus 120 at one kilowatt hour more '
                              '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:06:46].'],
               'table': {'caption': 'Label-level supply and delivery components the operators entered into '
                                    'their own models, by named territory and contract term [Chum — '
                                    'yMzcF-qDw2c @ 00:02:16] [Power Grid Charted — qtFMxz3rAPQ @ 00:06:04] '
                                    '[Power Grid Charted — qtFMxz3rAPQ @ 00:08:31]',
                         'headers': ['Plan / Model Studied',
                                     'Competitive REP Supply Component',
                                     'Regulated TDU Delivery Component',
                                     'Term & Threshold Mechanics',
                                     'Modeled Outcome',
                                     'Expert Source'],
                         'rows': [['Champion Energy label, Houston CenterPoint territory',
                                   'Energy charge 5.22 cents per kilowatt hour with no base fees',
                                   'CenterPoint base charge 4.9 plus 6.533 per kilowatt hour charge',
                                   'Looked at fixed rate plan, contracts for about a year',
                                   'Average bill about 130 dollars across his own usage year',
                                   '[Chum — yMzcF-qDw2c @ 00:02:16]'],
                                  ['Rhythm Energy 12-month label, CenterPoint territory',
                                   'Base charge zero per month, energy charge 6.346 per kilowatt hour',
                                   'CenterPoint charge shown at 4.9, consistent per company',
                                   'Autopay credit of 5 dollars a month applied every month',
                                   'Monthly bill 139, about 9 dollars more each month than Champion',
                                   '[Chum — yMzcF-qDw2c @ 00:05:30]'],
                                  ['TXU Smart 1000 Select 10, CenterPoint territory',
                                   'Base charge 9.95 and energy charge 13.6 per kilowatt hour',
                                   'CenterPoint 4.9 base plus the same per kilowatt hour delivery line',
                                   '100-dollar credit above 1,000 kWh plus 25 credit all summer long',
                                   'Average bill around 173 dollars after all discounts applied',
                                   '[Chum — yMzcF-qDw2c @ 00:06:59]'],
                                  ['APG and E SimpleSaver 12 label, Dallas 75201 Oncor territory',
                                   'Energy rate 11.527 cents per kilowatt-hour, monthly base charge zero',
                                   'Oncor 6.8673 cents per kilowatt-hour plus 4.06 dollars a month',
                                   'Term is 12 months, termination fee 150 dollars, 125-dollar credit at '
                                   '1,000 kWh',
                                   'About 96 dollars at 500 kWh versus about 63 dollars at 1,000 kWh',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:06:04]'],
                                  ['Energy Texas No Bull 12 label, same Dallas ZIP code',
                                   'Official averages 12.2 cents at 500, 12.2 at 1,000, 12.3 at 2,000 kWh',
                                   'Same Oncor 6.8673 cents per kilowatt-hour and 4.06 dollars a month',
                                   'Fine print: 5-dollar monthly credit for autopay and paperless billing',
                                   'Those three averages barely move across usage levels',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:07:17]'],
                                  ['Lone Star classic six plan, Oncor delivery territory',
                                   'Retail base charge 9.95 dollars, energy charge 5.32 cents per kilowatt '
                                   'hour',
                                   'Oncor flat base fee three dollars and 42 cents plus 3.8447 cents per '
                                   'kilowatt hour',
                                   'Advertised at nine point eight cents before any usage math',
                                   '10.1 cents per kilowatt hour at 1,500 kWh of actual usage',
                                   '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:04:54]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Filter Settings, Fee Hunts & Label Tricks the Operators Actually Use',
                           'body': 'These are the exact screen-level moves the practitioners run before '
                                   'they enroll: hard filters on the state site, a '
                                   'dollar-sign-and-percent-sign sweep of the Terms of Service, and a '
                                   'rebuild of the label math at your own usage rather than the posted '
                                   '1,000-kWh column [Houston Real Estate BOSS Leslie Don Wilson — '
                                   'BAO2isAuBpc @ 00:02:51] [Power Grid Charted — qtFMxz3rAPQ @ 00:09:47]',
                           'items': ['Set the filters before you read a single price: Leslie Don Wilson '
                                     'wants at least 12 months and a maximum 24 on contract length, shows '
                                     'plans without a minimum usage, no free credit plans and no tiered '
                                     'pricing, fixed rate only, and no prepaid plans — while noting he is '
                                     'personally on a 60 month plan at a really good rate [Houston Real '
                                     'Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:02:51]',
                                     'Read the Terms of Service by hunting symbols, not sentences: Wilson '
                                     'scrolls for dollar signs and percentage signs and surfaces a 30 '
                                     'dollar return payment fee, 20 dollar disconnect notice charge, 30 '
                                     'dollar disconnect charge, 30 dollar reconnect charge, 5 dollars for '
                                     'a customer call, 5 dollars for phone card payment processing, 20 '
                                     'dollars for mailed paper copies and a 20 dollar one-time account '
                                     'maintenance fee [Houston Real Estate BOSS Leslie Don Wilson — '
                                     'BAO2isAuBpc @ 00:05:31]',
                                     'Never shop on the 1,000-kWh column alone: Power Grid Charted says to '
                                     'look at the average price at all three usage levels, especially the '
                                     'one closest to your use, and to read whether a credit or a '
                                     'minimum-usage fee depends on crossing a threshold, plus the term and '
                                     'termination fee — on that example label the term is 12 months and '
                                     'the termination fee is 150 dollars [Power Grid Charted — qtFMxz3rAPQ '
                                     '@ 00:09:47]',
                                     'Treat free-hours and bill-credit products as pricing structures, not '
                                     'discounts: BKV says base charges are an extra monthly fee usually '
                                     'ranging from about 5 dollars to 10 dollars, bill credits only pay if '
                                     'you hit a specific usage range and going above or below can double '
                                     'what you would pay on a plan without them, and free nights or '
                                     'weekends plans charge higher daytime rates while most Texans use the '
                                     'majority of their electricity during the day [BKV Energy — '
                                     '4ORonxG24nA @ 00:00:39]']},
               'sop_steps': [{'step': 1,
                              'title': 'Pull Your Own Twelve-Month kWh Curve First',
                              'action': 'Reconstruct month-by-month usage from past bills or Smart Meter '
                                        'Texas before opening any comparison screen.',
                              'detail': 'All Rankings by Gabi says to take your last 12 months of '
                                        'electricity bills and check your normal kilowatt-hour usage, then '
                                        'compare each plan at those consumption levels rather than on the '
                                        'cheapest advertised rate [All Rankings by Gabi — ZJMFQB6TSl4 @ '
                                        '00:03:16]. Power Grid Charted points to past bills or Smart Meter '
                                        'Texas as the source and says to start with your own usage [Power '
                                        'Grid Charted — qtFMxz3rAPQ @ 00:04:22]. Jeff Garrett graphed his '
                                        'actual bill from August of last year through July of this year, '
                                        'showing almost 2000 in August and mostly the 900s through winter '
                                        'on gas heat [Smithfield Methodist Church — wPDN40uEs7Y @ '
                                        '00:10:00]'},
                             {'step': 2,
                              'title': 'Filter the State Site Down to Comparable Supply Contracts',
                              'action': 'Enter your ZIP on powertochoose.org, then strip out '
                                        'minimum-usage, bill-credit, tiered, variable and prepaid '
                                        'products.',
                              'detail': "Just Energy's step one is to visit power2choose.org and plug in "
                                        'your zip code to find plans in your area, with a sidebar '
                                        'drop-down to select your average use [Just Energy United States — '
                                        'eb9whCYj9vk @ 00:00:32]. Leslie Don Wilson filters to at least 12 '
                                        'months and a maximum 24, no minimum usage, no free credit plans, '
                                        'no tiered pricing, fixed rate, and no prepaid plans [Houston Real '
                                        'Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:02:51]. BKV says '
                                        'always start by looking for a fixed rate plan so your price per '
                                        'kilowatt hour stays the same for your entire contract, and avoid '
                                        'variable rate plans [BKV Energy — 4ORonxG24nA @ 00:00:01]'},
                             {'step': 3,
                              'title': 'Split the Label Into REP Supply and TDU Delivery Lines',
                              'action': 'Open the Electricity Facts Label and enter the energy charge, any '
                                        'REP base charge, and the TDU base plus per-kWh delivery charge as '
                                        'separate cells.',
                              'detail': 'Chum enters the base charges and the per month kilowatt hour '
                                        "charge separately, logging Champion Energy's 5.22 cents per "
                                        "kilowatt hour and CenterPoint's 4.9 base charge with the 6.533 "
                                        'per kilowatt hour charge [Chum — yMzcF-qDw2c @ 00:02:16]. David '
                                        'Lee breaks out a retail base charge of 9.95 dollars, an energy '
                                        "charge of 5.32 cents per kilowatt hour, and Oncor's three dollars "
                                        'and 42 cents flat base fee plus 3.8447 cents per kilowatt hour '
                                        '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:04:54]. Power Grid '
                                        "Charted confirms Oncor's 6.8673 cents per kilowatt-hour plus 4.06 "
                                        'dollars a month are passed through without markup on both labels '
                                        '[Power Grid Charted — qtFMxz3rAPQ @ 00:07:43]'},
                             {'step': 4,
                              'title': 'Recompute the All-In Average at Your Real Usage, Then Verify '
                                       'Direct',
                              'action': 'Multiply combined per-kWh charges by your actual monthly kWh, add '
                                        'fixed base charges, subtract only credits you will truly earn, '
                                        "then confirm the plan on the provider's own site.",
                              'detail': 'David Lee adds the per-kWh components to 0.091647, multiplies by '
                                        '1,500 kilowatt hours for 137 dollars and 47 cents, adds 13 '
                                        'dollars and 37 cents of base charges for 150 dollars and 84 '
                                        'cents, then divides by 1,500 to get 10.1 cents per kilowatt hour '
                                        '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:07:06]. WFAA says look up '
                                        "that same plan on the provider's website and make sure the terms "
                                        'match up, or call and ask what that plan would charge for your '
                                        'actual usage [WFAA — iVhpb9QgQ1w @ 00:02:06]. Jeff Garrett adds '
                                        'that rates change fast, so always go to the electric company '
                                        'itself to make sure the rate is still current [Smithfield '
                                        'Methodist Church — wPDN40uEs7Y @ 00:01:41]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in the Texas shopping game is where you actually pull '
                              'the plan list from. Power Grid Charted treats powertochoose.org as the '
                              'baseline of record, calling it the official comparison site run by the '
                              'Public Utility Commission of Texas where every provider can list offers for '
                              'free, and reports that for Dallas ZIP code 75201 in Oncor territory the '
                              'site listed 173 plans from 42 companies on November 26, 2026 [Power Grid '
                              'Charted — qtFMxz3rAPQ @ 00:03:53]. ElectricityRates.com works the opposite '
                              'angle, arguing the state site has so many options it can be downright '
                              'confusing and that it compares using only average rates at certain levels '
                              "that may or may not reflect your home's actual usage profile "
                              '[ElectricityRates.com — nS43Q7je3gA @ 00:01:36]. Texas Electricity Ratings '
                              'goes further and says the site has come under scrutiny and has been abused '
                              'by retailers over the years, called rigged, misleading, and deceptive by '
                              'the Houston Chronicle, Dallas Morning News and Houston Public Media [Texas '
                              'Electricity Ratings — zrYQc8uhc_k @ 00:00:38]. Jeff Garrett splits the '
                              'difference from the buyer seat: none of the websites contain all of the '
                              'electric companies, and the one with 42 electric companies, '
                              'powertochoose.org, still is not completely 100 percent there but seems to '
                              'be the most comprehensive of all of them [Smithfield Methodist Church — '
                              'wPDN40uEs7Y @ 00:00:31].',
                              'The second disagreement is who pays the shopper. Jason Wheeler at WFAA '
                              'flags that brokerage sites sell many of the same offerings listed on the '
                              'state site and you might find different deals there, but warns those '
                              'brokerages may only be showing you plans from providers who pay them [WFAA '
                              '— iVhpb9QgQ1w @ 00:02:24]. Jeff Cocking of Power Wizard turns that into a '
                              'business model argument: the first results that pop up are really affiliate '
                              'sites, and these companies are getting $200, $300 for getting you to sign '
                              'up [Power Wizard — YqCfxkkQt8w @ 00:02:02]. His alternative is to charge '
                              'the customer directly, $89 a year for the full-service product, claiming '
                              'their prices run anywhere from maybe a penny to 2 cents cheaper than a lot '
                              'of the comparison sites because they are not getting kickbacks from the '
                              'electricity companies [Power Wizard — YqCfxkkQt8w @ 00:02:28]. '
                              'ChooseTexasPower openly runs the partner model instead, saying it partners '
                              'with the best Texas energy companies across over 15 leading energy '
                              'providers including TXU Energy, Jexa Energy, and Tri Eagle Energy '
                              '[ChooseTexasPower — VLdkHFzaJ6Q @ 00:00:38]. Leslie Don Wilson adds the '
                              'street version of the same tension: powertochoose.org does not have all the '
                              'electric companies, just the brands basically paying to be there [Houston '
                              'Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:01:55].',
                              'The third fault line is bill-credit plans versus flat energy-charge plans. '
                              'BKV Energy says steer clear of bill credits outright, because they look '
                              'like discounts but you only earn them if you hit a specific usage range, '
                              'and going above or below that range often doubles what you would pay on a '
                              'plan without bill credits [BKV Energy — 4ORonxG24nA @ 00:01:00]. Jeff '
                              'Garrett actually modeled it and found the threshold can win if you live '
                              'inside it, saying a hundred dollars at a thousand kilowatt hours is a ten '
                              'cent difference and if you could stay between a thousand and fifteen '
                              'hundred kilowatts that is probably a good deal for you [Smithfield '
                              'Methodist Church — wPDN40uEs7Y @ 00:03:36]. He then showed his own '
                              'twelve-month result going the other direction, where the straight Champion '
                              'flat rate was cheaper nine out of 12 months and almost 350 dollars cheaper '
                              'a year than the Jexa plan with the 100 discount [Smithfield Methodist '
                              'Church — wPDN40uEs7Y @ 00:10:32]. David Lee declines to blacklist either '
                              'structure and instead sells the analysis itself, noting tiered plans are '
                              'really popular in Texas because they are more customized, with a lower '
                              'price per kilowatt hour from 1,000 to 1,500 kilowatt hours as an example '
                              '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:11:21].'],
               'table': {'caption': 'Side-by-side: competing shopping playbooks, as each practitioner '
                                    'frames them',
                         'headers': ['Playbook',
                                     'Core Claim',
                                     'Stated Numbers / Terms',
                                     'Where It Conflicts',
                                     'Expert Source'],
                         'rows': [['Shop the PUCT state site first',
                                   'Official, unbiased site where any provider can list offers for free',
                                   'Dallas ZIP 75201, Oncor territory: 173 plans from 42 companies, 159 '
                                   'fixed-rate, 14 variable',
                                   'Conflicts with brokers who say the list is incomplete and gamed',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:03:53]'],
                                  ['Treat the state site as gimmick-prone',
                                   'Site has been abused by retailers and filters nothing out for you',
                                   'Called rigged, misleading, and deceptive by Houston Chronicle, Dallas '
                                   'Morning News, Houston Public Media',
                                   'Conflicts with the PUCT-affiliation trust argument used by other '
                                   'comparison sites',
                                   '[Texas Electricity Ratings — zrYQc8uhc_k @ 00:00:38]'],
                                  ['Licensed comparison marketplace with address-level projection',
                                   'Take the address, project monthly usage, calculate the average bill '
                                   'with credits and fees included',
                                   'Sign up online in only a few minutes through a simple and secure '
                                   'process',
                                   'Conflicts with the warning that marketplaces only show providers who '
                                   'pay them',
                                   '[ElectricityRates.com — nS43Q7je3gA @ 00:04:08]'],
                                  ['Customer-paid concierge instead of affiliate commission',
                                   'If you are not paying them, the retailers are, via ongoing '
                                   'percentage-of-bill commissions',
                                   '$89 a year full-service; prices a penny to 2 cents cheaper than '
                                   'comparison sites',
                                   'Conflicts directly with free partner marketplaces that take provider '
                                   'compensation',
                                   '[Power Wizard — YqCfxkkQt8w @ 00:02:28]'],
                                  ['Avoid bill-credit structures entirely',
                                   'Credits only pay if you land inside a usage range, and missing it is '
                                   'punishing',
                                   'Go above or below the range and you often double what you would pay '
                                   'without bill credits',
                                   'Conflicts with practitioners who say the threshold is the cheapest '
                                   'slot if you live in it',
                                   '[BKV Energy — 4ORonxG24nA @ 00:01:00]'],
                                  ['Model the credit against your own twelve-month curve',
                                   'The threshold plan can win, but only for households that sit in the '
                                   'window',
                                   'Flat Champion rate cheaper nine out of 12 months, almost 350 dollars '
                                   'cheaper a year',
                                   'Conflicts with blanket advice to chase the advertised 1,000 kWh '
                                   'headline number',
                                   '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:10:32]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive failure mode reported is the threshold cliff on '
                              'bill-credit plans. Power Grid Charted ran the printed charges on the APG '
                              'and E SimpleSaver 12 label in Oncor territory and found official averages '
                              'of 19.2 cents at 500 kilowatt-hours, 6.3 cents at 1,000, and 12.3 cents at '
                              '2,000, driven entirely by a 125-dollar credit when usage is at least 1,000 '
                              'kilowatt-hours in a billing cycle [Power Grid Charted — qtFMxz3rAPQ @ '
                              "00:05:37]. Applying that label's own formula to a 900-kilowatt-hour month "
                              'with no credit produces about 170 dollars, against about 63 dollars for a '
                              '1,000-kilowatt-hour month after the credit, so using less electricity '
                              'produces a higher bill [Power Grid Charted — qtFMxz3rAPQ @ 00:06:54]. Jeff '
                              'Garrett hit the same wall in Oncor territory and described it in cash '
                              'terms: at 999 kilowatt hours the bill is over 200 bucks, like 220 bucks, '
                              'versus 120 at one kilowatt hour more [Smithfield Methodist Church — '
                              'wPDN40uEs7Y @ 00:06:46]. He added that the Jexa plan he graphed sat at 22 '
                              'cents a kilowatt hour at 750, climbed back to almost 17 cents by 2000 '
                              'kilowatts, and about 18 cents at 3,000 kilowatts [Smithfield Methodist '
                              'Church — wPDN40uEs7Y @ 00:07:07].',
                              'The second trap is the quiet rollover. Leslie Don Wilson reports that 30 '
                              'days prior to your contract ending the retailer is legally required to send '
                              'you a postcard notifying you the contract is coming up, but they purposely '
                              'make those postcards look like trash, so it goes in the garbage and you '
                              'wake up with your 12 cent per kilowatt hour now at 19 cents per kilowatt '
                              'hour on a month to month where they can charge whatever the market rate is '
                              '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:11:00]. '
                              "Jason Wheeler's counter-habit is mechanical: look at the term, whether you "
                              'sign up for three months or 36 months, and set a reminder for yourself '
                              'close to the end of that time period, otherwise you may be automatically '
                              'kicked to a much higher rate, particularly with the longer terms [WFAA — '
                              'iVhpb9QgQ1w @ 00:01:12]. Jennifer at Texas Power Agents calls loyalty not '
                              'rewarded and says her shop moves customers to a new supplier when the '
                              'contract expires [KPRC 2 Click2Houston — fcgcKTs-RBA @ 00:01:03]. Jeff '
                              'Garrett warns these contracts usually do not auto renew to the same rate, '
                              'they auto renew to a default which may be a lot more expensive [Smithfield '
                              'Methodist Church — wPDN40uEs7Y @ 00:18:43].',
                              'The third bottleneck is cost structure you cannot shop away plus fee stacks '
                              'buried in terms of service. Power Grid Charted shows the same Oncor '
                              'delivery charges of 6.8673 cents per kilowatt-hour plus 4.06 dollars a '
                              'month passed through without markup on both labels, and both fixed-rate '
                              'labels say the price can still change if the wires company changes its '
                              'charges [Power Grid Charted — qtFMxz3rAPQ @ 00:07:43]. Jeff Garrett lived '
                              'that squeeze on a 24-month Champion contract, reading a TDU delivery fee of '
                              '3.42 cents per month and 4.4076 cents a kilowatt hour, subject to change '
                              'without notice from Oncor, which has been going up and up with no control '
                              'on his side [Smithfield Methodist Church — wPDN40uEs7Y @ 00:16:37]. Leslie '
                              "Don Wilson dug the retailer-side fees out of Frontier's terms of service "
                              'and found a $30 return payment fee, a $20 disconnect notice charge, a $30 '
                              'disconnect charge, a $30 reconnect charge, and $5 for a customer call '
                              '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:05:31]. '
                              "David Lee's fix is arithmetic, not vibes: add the retail and delivery "
                              'per-kilowatt-hour charges, multiply by usage, add the base charges, then '
                              'divide back out [JoinAmbitiousEnergy — e2v5JZysY54 @ 00:07:06].'],
               'table': {'caption': 'Failure modes practitioners hit firsthand, with the number that '
                                    'exposed them',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Reported Figure / Term',
                                     'Operator Fix',
                                     'Expert Source'],
                         'rows': [['Usage-threshold cliff on bill credits',
                                   'Credit vanishes one kilowatt-hour under the trigger and the bill '
                                   'nearly doubles',
                                   '999 kWh is over 200 bucks, like 220 bucks, versus 120 at one kWh more',
                                   'Graph your own twelve months before signing a credit plan',
                                   '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:06:46]'],
                                  ['Headline average price hides the threshold',
                                   'Official 1,000 kWh average looks like a third of the 500 kWh average '
                                   'on the same label',
                                   '19.2 cents at 500 kWh, 6.3 cents at 1,000, 12.3 cents at 2,000 on '
                                   'SimpleSaver 12, Oncor territory',
                                   'Read the average at all three usage levels, especially the one nearest '
                                   'your use',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:05:37]'],
                                  ['Default rollover after contract expiry',
                                   'Expiry postcard is designed to look like junk mail and gets thrown '
                                   'away',
                                   '12 cent per kWh plan becomes 19 cents per kWh on month to month',
                                   'Calendar the end date yourself rather than trusting the mailed notice',
                                   '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:11:00]'],
                                  ['Retailer fee stack buried in terms of service',
                                   'Service and communication fees sit outside the EFL price box entirely',
                                   '$30 return payment fee, $20 disconnect notice, $30 disconnect, $30 '
                                   'reconnect, $5 per customer call',
                                   'Scan terms of service for dollar signs and percentage signs before '
                                   'enrolling',
                                   '[Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ 00:05:31]'],
                                  ['Unshoppable regulated wire delivery charges',
                                   'TDU charges ride along on every plan and can move during a fixed term',
                                   'Oncor 6.8673 cents per kWh plus 4.06 dollars a month, passed through '
                                   'without markup',
                                   'Compare the retail energy charge only; treat delivery as a constant',
                                   '[Power Grid Charted — qtFMxz3rAPQ @ 00:07:43]'],
                                  ['Early termination fee priced per remaining month',
                                   'Flat exit fees are survivable; per-month exit fees punish early '
                                   'switches hardest',
                                   'Jexa and Champion flat at 295 or 250; one three-year contract charged '
                                   '20 for every month remaining',
                                   'Price the exit fee against the rate drop before breaking a contract',
                                   '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:23:03]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Gate Checks Before You Enroll a Texas Supply Contract',
                           'body': 'Every practitioner who actually ran the math hit the same gate: the '
                                   'advertised cents-per-kilowatt-hour is a calculation result, not a '
                                   'price tag, and Jennifer at Texas Power Agents calls the shopping '
                                   'experience the Wild West where you have no idea what you are looking '
                                   'at [KPRC 2 Click2Houston — fcgcKTs-RBA @ 00:00:16]. Clear these four '
                                   'checks or expect the failure modes above [JoinAmbitiousEnergy — '
                                   'e2v5JZysY54 @ 00:03:50].',
                           'items': ['Confirm whether your ZIP code is even in the competitive market: '
                                     'Power to Choose returned no plans for Austin 78701 and none for San '
                                     'Antonio 78205 on November 26, 2026, while Lubbock 79401 in Lubbock '
                                     'Power and Light territory listed 101 plans [Power Grid Charted — '
                                     'qtFMxz3rAPQ @ 00:02:59].',
                                     'Separate the two per-kilowatt-hour charges before comparing '
                                     'anything: on the Lone Star Classic Six label the retail base charge '
                                     'is $9.95 and the energy charge is 5.32 cents per kilowatt hour, '
                                     'while Oncor adds a flat $3.42 per month plus 3.8447 cents per '
                                     'kilowatt hour [JoinAmbitiousEnergy — e2v5JZysY54 @ 00:04:54].',
                                     'Price the strings attached, not just the rate: plans requiring '
                                     'autopay or a connected thermostat charge extra fees or raise your '
                                     'rate if the autopay fails or the thermostat disconnects, and base '
                                     'charges usually run about $5 to $10 a month [BKV Energy — '
                                     '4ORonxG24nA @ 00:01:38].',
                                     'Do not confuse the wires company with the brand on your bill: in the '
                                     'Houston area the lines and poles are maintained by CenterPoint and '
                                     'that has nothing to do with who you are paying for your electricity, '
                                     'so a legacy brand name does not mean better service in a storm [KPRC '
                                     '2 Click2Houston — fcgcKTs-RBA @ 00:01:34].']}}],
 'pull_quote': 'So if you hit 999 kilowatt hours the bill is over 200 bucks, like 220 bucks, versus at a '
               "thousand one kilowatt hour more you'd be at 120 [Smithfield Methodist Church — wPDN40uEs7Y "
               '@ 00:06:46].',
 'diagram_id': 'diag-01',
 'action_checklist': ['Pull your last 12 months of electricity bills and check your normal kilowatt-hour '
                      'usage, then compare each plan at those consumption levels rather than on the '
                      'cheapest advertised rate [All Rankings by Gabi — ZJMFQB6TSl4 @ 00:03:16].',
                      'Open the Electricity Facts Label for every plan you consider and read the average '
                      'price at all three usage levels, 500, 1,000, and 2,000 kilowatt-hours a month, not '
                      'only the 1,000-kilowatt-hour column [Power Grid Charted — qtFMxz3rAPQ @ 00:04:44].',
                      'Filter the state site to fixed rate, no prepaid plans, no minimum usage, no free '
                      'credit plans and no tiered pricing, and set contract length to at least 12 months '
                      'and a maximum 24 [Houston Real Estate BOSS Leslie Don Wilson — BAO2isAuBpc @ '
                      '00:02:33].',
                      "Add the retailer's per-kilowatt-hour charge to the delivery company's "
                      'per-kilowatt-hour charge, multiply by your monthly kilowatt hours, add both base '
                      'charges, then divide by kilowatt hours used to get your real average rate '
                      '[JoinAmbitiousEnergy — e2v5JZysY54 @ 00:07:06].',
                      "After shopping a comparison site, go to the electric company's own website or call "
                      'the provider and confirm the rate is still current and the terms match, because '
                      'rates change fast [Smithfield Methodist Church — wPDN40uEs7Y @ 00:01:41].',
                      'Start shopping at the 30-day mark before your contract ends, since the electricity '
                      'facts label typically lets you switch in the last 30 days without the termination '
                      'fee and the new provider notifies the old one [Smithfield Methodist Church — '
                      'wPDN40uEs7Y @ 00:19:37].'],
 'statutory_citations': [{'title': 'Power Grid Charted - How to Compare Electricity Plans in Texas '
                                   '[00:06:04]',
                          'url': 'https://www.youtube.com/watch?v=qtFMxz3rAPQ&t=364s',
                          'relevance': 'Primary practitioner testimony on reading the Electricity Facts '
                                       'Label line by line - separating the retail energy rate from '
                                       "Oncor's pass-through delivery charges and showing how a 125-dollar "
                                       'usage-threshold credit distorts the official average price at 500 '
                                       'versus 1,000 kilowatt-hours in Oncor territory.'},
                         {'title': 'Chum - Houston Electricity Plans: How to Read a Texas Electricity '
                                   'Facts Label (EFL) [00:01:51]',
                          'url': 'https://www.youtube.com/watch?v=yMzcF-qDw2c&t=111s',
                          'relevance': 'Primary practitioner testimony on spreadsheet-modeling a Houston '
                                       'CenterPoint Energy bill - entering the supplier energy charge, the '
                                       'TDU delivery charge, base charges, and bill credits separately to '
                                       'compute an average monthly bill instead of trusting the advertised '
                                       'cents per kilowatt hour.'},
                         {'title': 'Smithfield Methodist Church - Choosing a Texas Electricity Provider - '
                                   'Jeff Garrett September 2022 [00:10:47]',
                          'url': 'https://www.youtube.com/watch?v=wPDN40uEs7Y&t=647s',
                          'relevance': 'Primary practitioner testimony on a 12-month back-test of real '
                                       'household usage against two plans in Oncor territory, including '
                                       'the switching window, early termination fees, and the Encore '
                                       'delivery charges the speaker could not control.'},
                         {'title': 'JoinAmbitiousEnergy - Sick of Confusing TEXAS Electric Rates & Plans? '
                                   'WATCH THIS! [00:04:54]',
                          'url': 'https://www.youtube.com/watch?v=e2v5JZysY54&t=294s',
                          'relevance': 'Primary practitioner testimony on the arithmetic behind the '
                                       'bundled average rate in the Encore delivery territory - breaking '
                                       'out the retail base charge, retail energy charge, and the delivery '
                                       "company's flat and per-kilowatt-hour charges."}],
 'source_citations': [{'video_id': 'nS43Q7je3gA',
                       'timestamp_seconds': 60,
                       'text': 'You can lock in a fixed energy rate for anywhere from one month to four '
                               'years, depending on how good of a deal you find and how important peace of '
                               'mind is to you when paying your monthly bills.',
                       'timestamp': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=nS43Q7je3gA&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=nS43Q7je3gA&t=60s)',
                       'channel': 'ElectricityRates.com',
                       'author': 'ElectricityRates.com',
                       'title': 'Power to Choose: The Ultimate Guide to Finding Your Ideal Texas '
                                'Electricity Company!',
                       'tip': 'You can lock in a fixed energy rate for anywhere from one month to four '
                              'years, depending on how good of a deal you find and how important peace of '
                              'mind is to you when paying your monthly bills.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'nS43Q7je3gA',
                       'timestamp_seconds': 116,
                       'text': 'The site also lacks transparency when it comes to some providers using '
                               'gimmicks to appear cheaper than their competitors. So while an electricity '
                               'company appears to be a deal on powertochoose.org, there may be hidden '
                               'fees included when signing up for their services.',
                       'timestamp': 116,
                       'timestamp_label': '[00:01:56]',
                       'url': 'https://www.youtube.com/watch?v=nS43Q7je3gA&t=116s',
                       'markdown': '[00:01:56](https://www.youtube.com/watch?v=nS43Q7je3gA&t=116s)',
                       'channel': 'ElectricityRates.com',
                       'author': 'ElectricityRates.com',
                       'title': 'Power to Choose: The Ultimate Guide to Finding Your Ideal Texas '
                                'Electricity Company!',
                       'tip': 'The site also lacks transparency when it comes to some providers using '
                              'gimmicks to appear cheaper than their competitors. So while an electricity '
                              'company appears to be a deal on powertochoose.org, there may be hidden fees '
                              'included when signing up for their services.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'eb9whCYj9vk',
                       'timestamp_seconds': 84,
                       'text': 'EFLs allow you to compare plans apples to apples; make sure that you look '
                               'not only at rates but also at contract length, cancellation fees and any '
                               'additional monthly charges.',
                       'timestamp': 84,
                       'timestamp_label': '[00:01:24]',
                       'url': 'https://www.youtube.com/watch?v=eb9whCYj9vk&t=84s',
                       'markdown': '[00:01:24](https://www.youtube.com/watch?v=eb9whCYj9vk&t=84s)',
                       'channel': 'Just Energy United States',
                       'author': 'Just Energy United States',
                       'title': 'Power to Choose TX How-to Guide',
                       'tip': 'EFLs allow you to compare plans apples to apples; make sure that you look '
                              'not only at rates but also at contract length, cancellation fees and any '
                              'additional monthly charges.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'iVhpb9QgQ1w',
                       'timestamp_seconds': 53,
                       'text': 'One complaint that plans displayed the price if you use 500, a 1000 or '
                               "2000 kilowatts in a month, but they didn't tell you that if you use 501 or "
                               '998, or 2100 kilowatts, the rate spiked.',
                       'timestamp': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=iVhpb9QgQ1w&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=iVhpb9QgQ1w&t=53s)',
                       'channel': 'WFAA',
                       'author': 'WFAA',
                       'title': "How 2 in '22: How to shop for electricity rates and choose your electric "
                                'company in Texas',
                       'tip': 'One complaint that plans displayed the price if you use 500, a 1000 or 2000 '
                              "kilowatts in a month, but they didn't tell you that if you use 501 or 998, "
                              'or 2100 kilowatts, the rate spiked.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'iVhpb9QgQ1w',
                       'timestamp_seconds': 159,
                       'text': 'Just know that those brokerages may only be showing you plans from '
                               'providers who pay them.',
                       'timestamp': 159,
                       'timestamp_label': '[00:02:39]',
                       'url': 'https://www.youtube.com/watch?v=iVhpb9QgQ1w&t=159s',
                       'markdown': '[00:02:39](https://www.youtube.com/watch?v=iVhpb9QgQ1w&t=159s)',
                       'channel': 'WFAA',
                       'author': 'WFAA',
                       'title': "How 2 in '22: How to shop for electricity rates and choose your electric "
                                'company in Texas',
                       'tip': 'Just know that those brokerages may only be showing you plans from '
                              'providers who pay them.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'BAO2isAuBpc',
                       'timestamp_seconds': 331,
                       'text': "So fees in addition, there's a $30 return payment fee, a $20 disconnect "
                               'notice charge, a $30 disconnect charge, a $30 reconnect charge, $5 for '
                               'customer call, so if you call them they charge you $5.',
                       'timestamp': 331,
                       'timestamp_label': '[00:05:31]',
                       'url': 'https://www.youtube.com/watch?v=BAO2isAuBpc&t=331s',
                       'markdown': '[00:05:31](https://www.youtube.com/watch?v=BAO2isAuBpc&t=331s)',
                       'channel': 'Houston Real Estate BOSS Leslie Don Wilson',
                       'author': 'Houston Real Estate BOSS Leslie Don Wilson',
                       'title': 'How To Choose Your Texas Electricity Provider',
                       'tip': "So fees in addition, there's a $30 return payment fee, a $20 disconnect "
                              'notice charge, a $30 disconnect charge, a $30 reconnect charge, $5 for '
                              'customer call, so if you call them they charge you $5.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'BAO2isAuBpc',
                       'timestamp_seconds': 660,
                       'text': 'If your contract does come up, 30 days prior to your contract ending they '
                               'are legally required to send you a postcard notifying that your current '
                               'contract is coming up, however they make it look like junk mail and then '
                               'it goes in the trash.',
                       'timestamp': 660,
                       'timestamp_label': '[00:11:00]',
                       'url': 'https://www.youtube.com/watch?v=BAO2isAuBpc&t=660s',
                       'markdown': '[00:11:00](https://www.youtube.com/watch?v=BAO2isAuBpc&t=660s)',
                       'channel': 'Houston Real Estate BOSS Leslie Don Wilson',
                       'author': 'Houston Real Estate BOSS Leslie Don Wilson',
                       'title': 'How To Choose Your Texas Electricity Provider',
                       'tip': 'If your contract does come up, 30 days prior to your contract ending they '
                              'are legally required to send you a postcard notifying that your current '
                              'contract is coming up, however they make it look like junk mail and then it '
                              'goes in the trash.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'yMzcF-qDw2c',
                       'timestamp_seconds': 285,
                       'text': 'Base charge zero per month, so Rhythm Energy, they charge no fixed fee. '
                               'They do have their energy charge, so this is how much you will be paying '
                               'Rhythm Energy per month on that kilowatt-hour usage, 6.346.',
                       'timestamp': 285,
                       'timestamp_label': '[00:04:45]',
                       'url': 'https://www.youtube.com/watch?v=yMzcF-qDw2c&t=285s',
                       'markdown': '[00:04:45](https://www.youtube.com/watch?v=yMzcF-qDw2c&t=285s)',
                       'channel': 'Chum',
                       'author': 'Chum',
                       'title': 'Houston Electricity Plans: How to Read a Texas Electricity Facts Label '
                                '(EFL)',
                       'tip': 'Base charge zero per month, so Rhythm Energy, they charge no fixed fee. '
                              'They do have their energy charge, so this is how much you will be paying '
                              'Rhythm Energy per month on that kilowatt-hour usage, 6.346.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'yMzcF-qDw2c',
                       'timestamp_seconds': 633,
                       'text': 'So you would overpay about $506 for the year just by choosing something '
                               'like TXU.',
                       'timestamp': 633,
                       'timestamp_label': '[00:10:33]',
                       'url': 'https://www.youtube.com/watch?v=yMzcF-qDw2c&t=633s',
                       'markdown': '[00:10:33](https://www.youtube.com/watch?v=yMzcF-qDw2c&t=633s)',
                       'channel': 'Chum',
                       'author': 'Chum',
                       'title': 'Houston Electricity Plans: How to Read a Texas Electricity Facts Label '
                                '(EFL)',
                       'tip': 'So you would overpay about $506 for the year just by choosing something '
                              'like TXU.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '4ORonxG24nA',
                       'timestamp_seconds': 60,
                       'text': 'When comparing electricity facts labels, steer clear of plans with base '
                               'charges, an extra monthly fee, usually ranging from about $5 to $10.',
                       'timestamp': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=4ORonxG24nA&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=4ORonxG24nA&t=60s)',
                       'channel': 'BKV Energy',
                       'author': 'BKV Energy',
                       'title': 'How to Find the Best Texas Electricity Provider and Plan',
                       'tip': 'When comparing electricity facts labels, steer clear of plans with base '
                              'charges, an extra monthly fee, usually ranging from about $5 to $10.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'e2v5JZysY54',
                       'timestamp_seconds': 294,
                       'text': "Here are all the charges broken out: we've got a base charge from the "
                               'retail energy company of $9.95, we have an energy charge from the retail '
                               'energy company per kilowatt hour of five point three two cents per '
                               'kilowatt hour.',
                       'timestamp': 294,
                       'timestamp_label': '[00:04:54]',
                       'url': 'https://www.youtube.com/watch?v=e2v5JZysY54&t=294s',
                       'markdown': '[00:04:54](https://www.youtube.com/watch?v=e2v5JZysY54&t=294s)',
                       'channel': 'JoinAmbitiousEnergy',
                       'author': 'JoinAmbitiousEnergy',
                       'title': 'Sick of Confusing TEXAS Electric Rates & Plans? WATCH THIS!',
                       'tip': "Here are all the charges broken out: we've got a base charge from the "
                              'retail energy company of $9.95, we have an energy charge from the retail '
                              'energy company per kilowatt hour of five point three two cents per kilowatt '
                              'hour.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'e2v5JZysY54',
                       'timestamp_seconds': 319,
                       'text': "Now we've got two different charges from Encore: we have a per month flat "
                               'base fee of three dollars and 42 cents no matter how many kilowatt hours '
                               "you're using, we also have a per kilowatt hour charge of three point eight "
                               'four four seven cents per kilowatt hour used.',
                       'timestamp': 319,
                       'timestamp_label': '[00:05:19]',
                       'url': 'https://www.youtube.com/watch?v=e2v5JZysY54&t=319s',
                       'markdown': '[00:05:19](https://www.youtube.com/watch?v=e2v5JZysY54&t=319s)',
                       'channel': 'JoinAmbitiousEnergy',
                       'author': 'JoinAmbitiousEnergy',
                       'title': 'Sick of Confusing TEXAS Electric Rates & Plans? WATCH THIS!',
                       'tip': "Now we've got two different charges from Encore: we have a per month flat "
                              'base fee of three dollars and 42 cents no matter how many kilowatt hours '
                              "you're using, we also have a per kilowatt hour charge of three point eight "
                              'four four seven cents per kilowatt hour used.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'zrYQc8uhc_k',
                       'timestamp_seconds': 14,
                       'text': 'The Texas Legislature deregulated the Texas electricity market in 1999, '
                               'giving Texans the Power to Choose their electricity provider.',
                       'timestamp': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=zrYQc8uhc_k&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=zrYQc8uhc_k&t=14s)',
                       'channel': 'Texas Electricity Ratings',
                       'author': 'Texas Electricity Ratings',
                       'title': 'Power To Choose Texas - How to Get The Best Electricity Rate',
                       'tip': 'The Texas Legislature deregulated the Texas electricity market in 1999, '
                              'giving Texans the Power to Choose their electricity provider.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'qtFMxz3rAPQ',
                       'timestamp_seconds': 364,
                       'text': "Oncor's delivery charges, passed through without markup, are 6.8673 cents "
                               'per kilowatt-hour plus 4.06 dollars a month. And there is a 125-dollar '
                               'credit when usage is at least 1,000 kilowatt-hours in a billing cycle.',
                       'timestamp': 364,
                       'timestamp_label': '[00:06:04]',
                       'url': 'https://www.youtube.com/watch?v=qtFMxz3rAPQ&t=364s',
                       'markdown': '[00:06:04](https://www.youtube.com/watch?v=qtFMxz3rAPQ&t=364s)',
                       'channel': 'Power Grid Charted',
                       'author': 'Power Grid Charted',
                       'title': 'How to Compare Electricity Plans in Texas',
                       'tip': "Oncor's delivery charges, passed through without markup, are 6.8673 cents "
                              'per kilowatt-hour plus 4.06 dollars a month. And there is a 125-dollar '
                              'credit when usage is at least 1,000 kilowatt-hours in a billing cycle.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'qtFMxz3rAPQ',
                       'timestamp_seconds': 587,
                       'text': 'On the SimpleSaver 12 example, the term is 12 months and the termination '
                               'fee is 150 dollars.',
                       'timestamp': 587,
                       'timestamp_label': '[00:09:47]',
                       'url': 'https://www.youtube.com/watch?v=qtFMxz3rAPQ&t=587s',
                       'markdown': '[00:09:47](https://www.youtube.com/watch?v=qtFMxz3rAPQ&t=587s)',
                       'channel': 'Power Grid Charted',
                       'author': 'Power Grid Charted',
                       'title': 'How to Compare Electricity Plans in Texas',
                       'tip': 'On the SimpleSaver 12 example, the term is 12 months and the termination '
                              'fee is 150 dollars.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'fcgcKTs-RBA',
                       'timestamp_seconds': 85,
                       'text': 'Moving providers may mean you have to pay to break the contract. Do the '
                               'math, because even paying an early termination fee may save you money in '
                               'the long run if you can switch to a lower rate.',
                       'timestamp': 85,
                       'timestamp_label': '[00:01:25]',
                       'url': 'https://www.youtube.com/watch?v=fcgcKTs-RBA&t=85s',
                       'markdown': '[00:01:25](https://www.youtube.com/watch?v=fcgcKTs-RBA&t=85s)',
                       'channel': 'KPRC 2 Click2Houston',
                       'author': 'KPRC 2 Click2Houston',
                       'title': "Here's how you could save HUNDREDS on electricity | What to know when you "
                                'get a new plan',
                       'tip': 'Moving providers may mean you have to pay to break the contract. Do the '
                              'math, because even paying an early termination fee may save you money in '
                              'the long run if you can switch to a lower rate.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ZJMFQB6TSl4',
                       'timestamp_seconds': 196,
                       'text': 'Take your last 12 months of electricity bills and check your normal '
                               'kilowatt-hour usage, then compare each plan at those consumption levels '
                               'rather than on the cheapest advertised rate.',
                       'timestamp': 196,
                       'timestamp_label': '[00:03:16]',
                       'url': 'https://www.youtube.com/watch?v=ZJMFQB6TSl4&t=196s',
                       'markdown': '[00:03:16](https://www.youtube.com/watch?v=ZJMFQB6TSl4&t=196s)',
                       'channel': 'All Rankings by Gabi',
                       'author': 'All Rankings by Gabi',
                       'title': 'The 3 Best Electricity Providers in Texas in 2026',
                       'tip': 'Take your last 12 months of electricity bills and check your normal '
                              'kilowatt-hour usage, then compare each plan at those consumption levels '
                              'rather than on the cheapest advertised rate.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'vRz6dowAfZY',
                       'timestamp_seconds': 51,
                       'text': 'No matter who you choose, part of your bill will always include charges '
                               'from the utility for delivery. The rest comes from your provider, your '
                               'energy rate plus any fees.',
                       'timestamp': 51,
                       'timestamp_label': '[00:00:51]',
                       'url': 'https://www.youtube.com/watch?v=vRz6dowAfZY&t=51s',
                       'markdown': '[00:00:51](https://www.youtube.com/watch?v=vRz6dowAfZY&t=51s)',
                       'channel': 'Rhythm Energy',
                       'author': 'Rhythm Energy',
                       'title': 'Rhythm Energy | Power to Choose in Texas Explained: Understanding Your '
                                'Electric Choice in Texas',
                       'tip': 'No matter who you choose, part of your bill will always include charges '
                              'from the utility for delivery. The rest comes from your provider, your '
                              'energy rate plus any fees.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'YqCfxkkQt8w',
                       'timestamp_seconds': 148,
                       'text': 'Our prices are anywhere from maybe a penny to 2 cents cheaper than a lot '
                               "of the comparison sites because we're not getting kickbacks from the "
                               'electricity companies. We just charge you that money up front for $89 a '
                               'year for our full-service product.',
                       'timestamp': 148,
                       'timestamp_label': '[00:02:28]',
                       'url': 'https://www.youtube.com/watch?v=YqCfxkkQt8w&t=148s',
                       'markdown': '[00:02:28](https://www.youtube.com/watch?v=YqCfxkkQt8w&t=148s)',
                       'channel': 'Power Wizard',
                       'author': 'Power Wizard',
                       'title': 'How do you find the best electricity plan in Texas?',
                       'tip': 'Our prices are anywhere from maybe a penny to 2 cents cheaper than a lot of '
                              "the comparison sites because we're not getting kickbacks from the "
                              'electricity companies. We just charge you that money up front for $89 a '
                              'year for our full-service product.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'VLdkHFzaJ6Q',
                       'timestamp_seconds': 38,
                       'text': 'Our marketplace can help you secure some of the cheapest rates in the Lone '
                               'Star State from over 15 leading energy providers, including TXU Energy, '
                               'Jexa Energy, and Tri Eagle Energy.',
                       'timestamp': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=VLdkHFzaJ6Q&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=VLdkHFzaJ6Q&t=38s)',
                       'channel': 'ChooseTexasPower',
                       'author': 'ChooseTexasPower',
                       'title': 'Choose Texas Power: Compare Electricity Plans and Save in the Texas '
                                'Energy Market',
                       'tip': 'Our marketplace can help you secure some of the cheapest rates in the Lone '
                              'Star State from over 15 leading energy providers, including TXU Energy, '
                              'Jexa Energy, and Tri Eagle Energy.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'eq3U9_00ero',
                       'timestamp_seconds': 23,
                       'text': 'The PUCT, the Public Utility Commission of Texas, is the state agency '
                               'overseeing electricity and telecommunications. It is led by five '
                               'commissioners, appointed by the governor with the consent of the Senate.',
                       'timestamp': 23,
                       'timestamp_label': '[00:00:23]',
                       'url': 'https://www.youtube.com/watch?v=eq3U9_00ero&t=23s',
                       'markdown': '[00:00:23](https://www.youtube.com/watch?v=eq3U9_00ero&t=23s)',
                       'channel': 'US Energy Weekly',
                       'author': 'US Energy Weekly',
                       'title': 'Who Really Runs Texas Power? PUCT Explained | US Energy ESSENTIALS',
                       'tip': 'The PUCT, the Public Utility Commission of Texas, is the state agency '
                              'overseeing electricity and telecommunications. It is led by five '
                              'commissioners, appointed by the governor with the consent of the Senate.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wPDN40uEs7Y',
                       'timestamp_seconds': 647,
                       'text': 'When I looked at it against the 100 discount bill I had three months that '
                               'was cheapest, whereas the straight champion rate at nine out of 12 months '
                               'was cheaper, and overall it was almost 350 dollars cheaper a year going '
                               'with a flat rate champion than it was for the Jexa with the 100 discount.',
                       'timestamp': 647,
                       'timestamp_label': '[00:10:47]',
                       'url': 'https://www.youtube.com/watch?v=wPDN40uEs7Y&t=647s',
                       'markdown': '[00:10:47](https://www.youtube.com/watch?v=wPDN40uEs7Y&t=647s)',
                       'channel': 'Smithfield Methodist Church',
                       'author': 'Smithfield Methodist Church',
                       'title': 'Choosing a Texas Electricity Provider - Jeff Garrett September 2022',
                       'tip': 'When I looked at it against the 100 discount bill I had three months that '
                              'was cheapest, whereas the straight champion rate at nine out of 12 months '
                              'was cheaper, and overall it was almost 350 dollars cheaper a year going '
                              'with a flat rate champion than it was for the Jexa with the 100 discount.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wPDN40uEs7Y',
                       'timestamp_seconds': 1194,
                       'text': "It's in the electricity facts label, but it's like the 30 days before the "
                               "end of your contract you can change without the termination fee, but it's "
                               'only like the last 30 days that you can change out a termination fee.',
                       'timestamp': 1194,
                       'timestamp_label': '[00:19:54]',
                       'url': 'https://www.youtube.com/watch?v=wPDN40uEs7Y&t=1194s',
                       'markdown': '[00:19:54](https://www.youtube.com/watch?v=wPDN40uEs7Y&t=1194s)',
                       'channel': 'Smithfield Methodist Church',
                       'author': 'Smithfield Methodist Church',
                       'title': 'Choosing a Texas Electricity Provider - Jeff Garrett September 2022',
                       'tip': "It's in the electricity facts label, but it's like the 30 days before the "
                              "end of your contract you can change without the termination fee, but it's "
                              'only like the last 30 days that you can change out a termination fee.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
