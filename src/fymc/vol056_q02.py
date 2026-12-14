from __future__ import annotations

CHAPTER_2 = {'id': 'Q2',
 'chapter_id': 'Q2',
 'chapter_number': 2,
 'question_number': 2,
 'slug': 'decoding-the-electricity-facts-label',
 'question_prompt': 'How do I read an Electricity Facts Label and avoid usage-tier pricing traps that make '
                    'a cheap advertised rate produce a huge bill?',
 'kicker': 'Q2 / THE BIG MONEY PLAYBOOKS',
 'title': 'Decoding the Electricity Facts Label',
 'subtitle': 'Average price tiers, bill credits, usage cliffs, EFL inspection tools, TDU charges, and '
             'comparing real cost per kilowatt-hour',
 'layout_template': 'executive_summary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners who shop Texas power for a living converge on one point: the headline '
                      'cents-per-kWh on an Electricity Facts Label is only true at one usage level, so the '
                      'label must be read at your own kWh. Katherine at Energy Texas walks the arithmetic '
                      'that stacks a base charge, an energy charge, CenterPoint delivery, and a '
                      'securitization fee into a 13.54 cents average rate at 1,000 kWh. BKV Energy teaches '
                      'shopping the energy charge rather than the average price, flagging base charges up '
                      'to $14.95 per month. FindEnergyRates shows one Houston-area plan where 999 kWh '
                      'bills about $185 while 1,000 kWh bills about $60. Where they split: Matt Overly '
                      'calls the three-tier table a bulk-buying analogy, Mark at Clear Energy Facts calls '
                      'low averages gimmick structures to reject outright [FindEnergyRates — fBYRVnlyUI4 @ '
                      '00:00:00] [Energy Texas — F4mG4F5KAl4 @ 00:03:30] [BKV Energy — j8zecHOKEJU @ '
                      '00:01:42].',
 'key_metrics': [{'label': 'Average rate computed from stacked EFL line items at 1,000 kWh',
                  'metric': 'Average rate computed from stacked EFL line items at 1,000 kWh',
                  'value': '13.54 cents',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Katherine at Energy Texas adds base charge, energy charge, CenterPoint '
                             'per-billing-cycle and per-kWh delivery, plus the securitization fee, then '
                             'divides by 1,000 kWh to land on 13.54 cents.',
                  'source': '[Energy Texas — F4mG4F5KAl4 @ 00:03:30]'},
                 {'label': 'One-kilowatt-hour bill gap on a single Houston-area plan',
                  'metric': 'One-kilowatt-hour bill gap on a single Houston-area plan',
                  'value': 'about $185 at 999 kWh versus about $60 at 1,000 kWh',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'FindEnergyRates opens by showing the same plan, same house, one kWh apart, '
                             'producing about $125 of difference while the headline says six cents per '
                             'kWh.',
                  'source': '[FindEnergyRates — fBYRVnlyUI4 @ 00:00:00]'},
                 {'label': 'Monthly base charge ceiling flagged as a watch-out on EFLs',
                  'metric': 'Monthly base charge ceiling flagged as a watch-out on EFLs',
                  'value': 'sometimes up to $14.95 per month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'BKV Energy warns that base charges are added regardless of usage and that '
                             'minimum usage fees can apply under 800 kilowatt hours.',
                  'source': '[BKV Energy — j8zecHOKEJU @ 00:01:42]'},
                 {'label': 'Same-plan EFL spread between two TDU territories on the same day',
                  'metric': 'Same-plan EFL spread between two TDU territories on the same day',
                  'value': 'CenterPoint 19.0, 6.0, 12.0 cents versus Oncor 19.2, 6.3, 12.4 cents',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'FindEnergyRates compares the identical plan on the identical day across '
                             'Houston-area CenterPoint wires and Dallas-area Oncor wires at the three '
                             'required usage levels.',
                  'source': '[FindEnergyRates — fBYRVnlyUI4 @ 00:01:44]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every operator who reads these labels for a living starts from the same '
                              'structural fact: the EFL is a standardized disclosure, not a marketing '
                              'sheet, and it is the only document that lets two plans be compared apples '
                              'to apples. Katherine at Energy Texas frames it as a document mandated by '
                              'the Public Utility Commission of Texas that must be read before selecting a '
                              'plan, and she splits it into the electricity price section and the '
                              'disclosures section covering fixed versus variable, early termination fee, '
                              'and contract length [Energy Texas — F4mG4F5KAl4 @ 00:00:01] [Energy Texas — '
                              'F4mG4F5KAl4 @ 00:00:33]. BKV Energy calls it a nutrition facts label for '
                              'power, a standardized document explaining how a plan works including '
                              'charges and contract terms, and the best plan comparison tool available '
                              'once you know what to look for [BKV Energy — j8zecHOKEJU @ 00:00:03]. '
                              'BounceEnergy, writing from inside a retail electric provider, states flatly '
                              'that every retail electricity provider is required to provide an EFL to '
                              'customers whenever they sign up, and groups the content into four areas: '
                              'electricity price, other key terms and questions, disclosure chart, and '
                              'company information [BounceEnergy — dMPpnSnFg4Q @ 00:00:07] [BounceEnergy — '
                              'dMPpnSnFg4Q @ 00:00:30].',
                              'The second consensus point is that the price on the label is a composite, '
                              'never a single rate, and the composite behaves differently at different '
                              'usage levels. Matt Overly at Texas Electricity Ratings calls the EFL the '
                              'most complicated price tag you will ever see and points at the fine-print '
                              'block as the part that actually matters, because the electricity price is '
                              'made up of a base charge that is a monthly recurring charge anywhere from '
                              '$0 to $20 a month, an energy charge for the power itself, and delivery '
                              'charges paid to the companies that maintain the power lines like '
                              'CenterPoint and Oncor [Texas Electricity Ratings — t4c2j79mxvA @ 00:00:00] '
                              '[Texas Electricity Ratings — t4c2j79mxvA @ 00:00:43]. FindEnergyRates '
                              'reduces the read to three things — the three prices, the term, and the '
                              'cancellation fee — and specifies that the Public Utility Commission rule '
                              'requires the average price per kilowatt-hour with all recurring charges '
                              'included at 500, 1,000, and 2,000 kilowatt-hours a month, with taxes not '
                              'included [FindEnergyRates — fBYRVnlyUI4 @ 00:00:44]. Overly shows a label '
                              'reading 12.9 at 500 or less and 12.2 at over 2,000 [Texas Electricity '
                              'Ratings — t4c2j79mxvA @ 00:01:43].',
                              'Third, the wires are separated from the power, and no shopper controls the '
                              'wires. BKV Energy states that TDU delivery fees are charged by your local '
                              'utility — Oncor, CenterPoint, AEP North, AEP Central, Texas New Mexico '
                              'Power, or Lubbock Power & Light — that these fees are the same regardless '
                              'of provider, and that they cannot be avoided [BKV Energy — j8zecHOKEJU @ '
                              '00:00:39]. FindEnergyRates makes the same split operationally: the supplier '
                              'sells you the electricity, your utility owns the wires and delivers it no '
                              'matter who you pick, and its charges are baked into the label, which is why '
                              'one plan shows different numbers in different cities [FindEnergyRates — '
                              'fBYRVnlyUI4 @ 00:01:25]. Wright at The Yield puts a number on the wires '
                              'side: at two of those companies, delivery came to about seven cents a unit, '
                              'and the average Texas home paid about sixteen cents a unit in August 2026, '
                              'so the delivery charge alone was a bit under half [The Yield — OThLZ5_fSWY '
                              '@ 00:05:26]. BounceEnergy adds that TDU delivery charges vary for each '
                              'territory and break into fixed monthly recurring fees plus usage-based fees '
                              '[BounceEnergy — dMPpnSnFg4Q @ 00:01:06].'],
               'table': {'caption': 'Consensus anatomy of the EFL as taught by Texas retail and brokerage '
                                    'practitioners [Energy Texas — F4mG4F5KAl4 @ 00:00:33] [BKV Energy — '
                                    'j8zecHOKEJU @ 00:00:20].',
                         'headers': ['EFL Element',
                                     'What the Speaker Says It Contains',
                                     'Why It Changes the Read',
                                     'Expert Source'],
                         'rows': [['Electricity price section with three usage columns',
                                   'Average price shown at 500, 1,000, and 2,000 kWh per month',
                                   'Companies charge different rates depending on how much electricity you '
                                   'actually use',
                                   '[Texas Electricity Ratings — t4c2j79mxvA @ 00:01:29]'],
                                  ['Base charge line in the price breakdown',
                                   'Monthly recurring charge from $0 to $20 a month just for cost of '
                                   'service',
                                   'It varies from provider to provider and plan to plan, lifting the '
                                   'average',
                                   '[Texas Electricity Ratings — t4c2j79mxvA @ 00:00:43]'],
                                  ['Energy charge line set by the retail electric provider',
                                   "What you pay per kWh, described as the plan's core rate",
                                   'Shop for a low energy charge, not just a low average price',
                                   '[BKV Energy — j8zecHOKEJU @ 00:00:20]'],
                                  ['TDU delivery charges from the regulated wires company',
                                   'Charged by Oncor, CenterPoint, AEP North, AEP Central, Texas New '
                                   'Mexico Power, or Lubbock Power & Light',
                                   'These fees are the same regardless of provider and cannot be avoided',
                                   '[BKV Energy — j8zecHOKEJU @ 00:00:39]'],
                                  ['Pass-through fee lines inside the price breakdown',
                                   'TDSP and ERCOT fees passed through at no additional markup by the '
                                   'utility or ERCOT',
                                   'Includes the market securitization debt financing fee tied to Winter '
                                   'Storm Uri',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:01:44]'],
                                  ['Disclosure chart at the bottom of the label',
                                   'Product type fixed or variable, contract term, termination fees, price '
                                   'changes, other fees',
                                   'Price changes in term only with changes in law, regulatory, TDU or '
                                   'ERCOT charges approved by the PUC',
                                   '[BounceEnergy — dMPpnSnFg4Q @ 00:02:49]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["The mechanical core is Katherine's hand calculation, and it is the only way "
                              'to prove a label rather than trust it. She pulls usage from a prior bill, '
                              'then builds the stack: add the $4.95 base charge, add the energy charge of '
                              '8.8256 times usage, add the $4.39 per-billing-cycle CenterPoint fee that '
                              'does not vary with usage, add the CenterPoint per-kilowatt charge of 3.562 '
                              'cents for every kilowatt-hour used, add the market securitization debt '
                              'financing per-kWh charge, then divide the whole total by usage [Energy '
                              'Texas — F4mG4F5KAl4 @ 00:02:05] [Energy Texas — F4mG4F5KAl4 @ 00:02:44]. '
                              'Run at 1,000 kWh, that stack resolves to 13.54 cents, and she is explicit '
                              'that it takes a calculator [Energy Texas — F4mG4F5KAl4 @ 00:03:08]. Overly '
                              "describes the same addition from the shopper's side: all the charges are "
                              'added together and averaged, and voila, you get the electricity price '
                              'listed above [Texas Electricity Ratings — t4c2j79mxvA @ 00:01:13].',
                              'The second mechanic is structural triage — reading the three-number row as '
                              'a shape, not three prices. Mark at Clear Energy Facts built EFL Inspector '
                              'at clearenergyfacts.com to extract the 500, 1,000, and 2,000 kilowatt hour '
                              'rates, because those numbers are the best way to recognize a gimmick plan; '
                              'the tool auto-categorizes true fixed plans versus bill credit, free nights, '
                              'free weekends, and variable structures, and returns an answer in about 10 '
                              'seconds from an uploaded PDF or phone screenshot [Clear Energy Facts — '
                              'wNtkQ5YdofI @ 00:00:53] [Clear Energy Facts — wNtkQ5YdofI @ 00:01:58]. His '
                              'price analysis bands are hard-coded: within 5% of the best available price '
                              'reads very competitive, within 10% reads fair rate, and more than 10% '
                              'higher reads overpriced [Clear Energy Facts — wNtkQ5YdofI @ 00:03:43]. BKV '
                              'Energy gives the no-software version of the same triage: one unusually low '
                              'average price is likely a bill credit plan with a high energy charge [BKV '
                              'Energy — j8zecHOKEJU @ 00:02:02].',
                              'Third, the term and exit cost are priced as hard line items, and territory '
                              'is never generalized. BKV Energy states contract terms commonly run 12, 24, '
                              'or 36 months, though some run up to 5 years, and that an early termination '
                              'fee may be a flat fee like $250 or decrease over time such as $20 per '
                              "remaining month [BKV Energy — j8zecHOKEJU @ 00:01:02]. Overly's sample "
                              'label is for 24 months, two years [Texas Electricity Ratings — t4c2j79mxvA '
                              '@ 00:00:14]. FindEnergyRates proves why territory cannot be ported: same '
                              'plan, same day, CenterPoint around Houston shows 19.0, 6.0, and 12.0 cents '
                              'while Oncor around Dallas shows 19.2, 6.3, and 12.4 — same plan, different '
                              'wires, different numbers [FindEnergyRates — fBYRVnlyUI4 @ 00:01:44]. Wright '
                              'adds the legal floor under every Texas term: a term lasts at least three '
                              'months, and since September 2021 a Texas retailer may not offer a home a '
                              'plan that passes the real-time wholesale price straight through [The Yield '
                              '— OThLZ5_fSWY @ 00:04:45].'],
               'table': {'caption': 'Line-item mechanics and exact figures the practitioners read off real '
                                    'labels [Energy Texas — F4mG4F5KAl4 @ 00:02:05] [FindEnergyRates — '
                                    'fBYRVnlyUI4 @ 00:01:44].',
                         'headers': ['Mechanic or Line Item',
                                     'Exact Figure as Spoken',
                                     'Execution Note From the Speaker',
                                     'Expert Source'],
                         'rows': [['Retail provider base charge per billing cycle',
                                   '$4.95 added once per billing cycle',
                                   'Assessed by the retail electricity provider per billing cycle '
                                   'regardless of kWh used',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:01:27]'],
                                  ['Retail provider energy charge multiplied by usage',
                                   '8.8256 times the kWh used in the month',
                                   'This is the rate the retail electricity provider is charging for the '
                                   'power itself',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:02:44]'],
                                  ['CenterPoint fixed delivery charge per billing cycle',
                                   '$4.39 per billing cycle, does not vary with usage',
                                   'Passed through with no additional markup by the utility, separate from '
                                   'the energy charge',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:02:05]'],
                                  ['CenterPoint volumetric delivery charge per kWh',
                                   '3.562 cents assessed for every kilowatt-hour used',
                                   'Multiply by usage, then include it in the divided total to get the '
                                   'average rate',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:02:05]'],
                                  ['Early termination fee structures on fixed plans',
                                   'Flat fee like $250, or $20 per remaining month',
                                   'Applies to most fixed rate plans if you cancel before the contract '
                                   'term ends',
                                   '[BKV Energy — j8zecHOKEJU @ 00:01:02]'],
                                  ['Same-plan label spread across two TDU territories',
                                   'CenterPoint 19.0, 6.0, 12.0 cents; Oncor 19.2, 6.3, 12.4 cents',
                                   "Same plan and same day, so never carry one territory's numbers into "
                                   'another',
                                   '[FindEnergyRates — fBYRVnlyUI4 @ 00:01:44]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Reading the label the way the desk operators actually read it',
                           'body': 'The operators do not read the big number first. They read the energy '
                                   'charge, then the term, then the exit fee, then they rebuild the '
                                   "average by hand to confirm it. BKV Energy's instruction is to shop for "
                                   'a low energy charge, not just a low average price [BKV Energy — '
                                   'j8zecHOKEJU @ 00:00:20], and FindEnergyRates reduces the whole read to '
                                   'three prices, the term, and the cancellation fee with monthly charges '
                                   'already folded into those prices [FindEnergyRates — fBYRVnlyUI4 @ '
                                   '00:00:44].',
                           'items': ['Read the price at your own kilowatt-hours, not the headline, then '
                                     'check the term and the cancellation fee, then put your end date on a '
                                     'calendar [FindEnergyRates — fBYRVnlyUI4 @ 00:01:44].',
                                     "Treat one unusually low average price as a tell: it's likely a bill "
                                     'credit plan with a high energy charge, and base charges can run up '
                                     'to $14.95 per month with minimum usage fees under 800 kilowatt hours '
                                     '[BKV Energy — j8zecHOKEJU @ 00:01:42].',
                                     'Pull usage off a prior bill before you compare anything, because the '
                                     'average rate only exists relative to a usage number — Katherine runs '
                                     'the stack at 1,000 kWh to reach 13.54 cents [Energy Texas — '
                                     'F4mG4F5KAl4 @ 00:03:30].',
                                     'Upload the label rather than eyeball it: EFL Inspector extracts the '
                                     '500, 1,000, and 2,000 kilowatt hour rates and flags gimmick '
                                     'structures, with no need to send your bill or EFL to anyone [Clear '
                                     'Energy Facts — wNtkQ5YdofI @ 00:01:58].']},
               'sop_steps': [{'step': 1,
                              'title': 'Pull the label and locate the two sections that matter',
                              'action': 'Open the EFL attached to the plan and split it into the '
                                        'electricity price block and the disclosure block.',
                              'detail': 'Katherine finds the electricity price section first because it '
                                        'details what actually makes up the rate, then the disclosures '
                                        'section for fixed versus variable, early termination fee, and '
                                        'contract length [Energy Texas — F4mG4F5KAl4 @ 00:00:33]. Overly '
                                        'points specifically at the fine-print block showing base charge, '
                                        'energy charge, and delivery charges [Texas Electricity Ratings — '
                                        't4c2j79mxvA @ 00:00:43].'},
                             {'step': 2,
                              'title': 'Separate the competitive supply rate from the regulated wires '
                                       'charges',
                              'action': 'Tag every line as either retail provider supply or TDU delivery '
                                        'pass-through before doing any math.',
                              'detail': 'BKV Energy pins TDU delivery fees to Oncor, CenterPoint, AEP '
                                        'North, AEP Central, Texas New Mexico Power, or Lubbock Power & '
                                        'Light and states they are the same regardless of provider [BKV '
                                        'Energy — j8zecHOKEJU @ 00:00:39]. BounceEnergy splits those '
                                        'delivery charges into fixed monthly recurring fees and fees based '
                                        'off your energy usage, varying by territory [BounceEnergy — '
                                        'dMPpnSnFg4Q @ 00:01:06].'},
                             {'step': 3,
                              'title': 'Rebuild the average rate by hand at your real usage',
                              'action': 'Stack base charge plus energy charge times usage plus both '
                                        'delivery components plus the securitization fee, then divide by '
                                        'usage.',
                              'detail': 'Katherine adds $4.95 plus the 8.8256 energy charge times 1,000 '
                                        'kWh, plus the $4.39 per billing cycle fee, plus 3.562 times '
                                        'usage, plus the securitization per-kWh charge, divides by 1,000 '
                                        'kWh and lands on 13.54 cents [Energy Texas — F4mG4F5KAl4 @ '
                                        '00:02:44] [Energy Texas — F4mG4F5KAl4 @ 00:03:30].'},
                             {'step': 4,
                              'title': 'Classify the structure and benchmark it before enrolling',
                              'action': 'Run the label through structural triage, then compare against the '
                                        'cheapest true fixed options in your area.',
                              'detail': 'Mark uploads the label to EFL Inspector, which flags true fixed '
                                        'versus bill credit structures and reads very competitive within '
                                        '5%, fair rate within 10%, and overpriced above 10% of the best '
                                        'available price [Clear Energy Facts — wNtkQ5YdofI @ 00:03:43]. '
                                        "BounceEnergy's rule is to ignore the hype, get the facts, and "
                                        'always read the EFL and compare it with other plans you are '
                                        'considering [BounceEnergy — dMPpnSnFg4Q @ 00:03:29].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The first open split is which number on the label you actually shop. BKV '
                              "Energy says to ignore the headline and go after the plan's core rate: "
                              '"Energy charge is what you pay per kWh. This is the plan\'s core rate. Shop '
                              'for a low energy charge, not just a low average price" [BKV Energy — '
                              'j8zecHOKEJU @ 00:00:39]. FindEnergyRates takes the opposite tack and tells '
                              'shoppers to read the average price at their own consumption level instead, '
                              "because the label's three posted prices already fold in the recurring "
                              'charges: "read the price at your kilowatt-hours, not just the headline" '
                              '[FindEnergyRates — fBYRVnlyUI4 @ 00:01:44]. Energy Texas sits in the '
                              'middle, teaching subscribers to rebuild the average themselves from the '
                              'component lines rather than trusting either figure, adding the base charge '
                              'plus energy charge times usage plus the delivery lines, then dividing by '
                              'usage to land on 13.54 cents at 1,000 kWh [Energy Texas — F4mG4F5KAl4 @ '
                              '00:03:08]. Texas Electricity Ratings frames the same three-price grid as a '
                              'volume-discount illusion and warns the per-unit discount does not shrink '
                              'the total: at 500 or less the rate shown is 12.9 and at over 2,000 it is '
                              '12.2, "but at the end of the day that carton is still going to cost you '
                              'more money than just a dozen of eggs" [Texas Electricity Ratings — '
                              't4c2j79mxvA @ 00:01:43].',
                              'The second disagreement is how hard to treat bill-credit and threshold '
                              'plans. Clear Energy Facts takes the absolutist line after running labels '
                              'through EFL Inspector: "Almost never is a bill credit plan cheaper than a '
                              'true fixed plan, regardless of your consumption" [Clear Energy Facts — '
                              'wNtkQ5YdofI @ 00:05:29]. BKV Energy stops short of that, offering a '
                              'detection heuristic rather than a blanket rejection: "if you see one '
                              "unusually low average price, it's likely a bill credit plan with a high "
                              'energy charge. Be cautious" [BKV Energy — j8zecHOKEJU @ 00:02:02]. '
                              'FindEnergyRates refuses to call the headline a lie at all and instead pins '
                              'down exactly where it is true, walking a real Houston-area plan where 999 '
                              'kilowatt-hours bills about $185 and 1,000 bills about $60 - about $125 of '
                              'difference one kilowatt-hour apart - and conceding the advertised six cents '
                              '"is real. It\'s real at exactly one usage level" [FindEnergyRates — '
                              "fBYRVnlyUI4 @ 00:00:00]. BounceEnergy's playbook is pure documentation "
                              'discipline over structural judgment, pushing customers to confirm the thing '
                              'they want is printed on the label itself: "Ignore the hype get the facts" '
                              'and compare each label against the other plans under consideration '
                              '[BounceEnergy — dMPpnSnFg4Q @ 00:03:29].',
                              'The third fork is whether shopping is the lever at all. Calmly Panicking '
                              'argues the retail label is a secondary battle because the cost stack moved '
                              'underneath everyone, with the average home paying about 13 cents per '
                              'kilowatt hour in 2020 and about 18 cents this year through August, up 38%, '
                              'and researchers at Lawrence Berkeley National Laboratory finding '
                              'transmission and distribution spending pushed prices up from 2019 to 2024 '
                              'while generation cost fell nationally [Calmly Panicking — i-tHvg_MFGQ @ '
                              '00:01:06]. That same channel still concedes the Texas lever exists: "If you '
                              'live in a state where you can choose your electricity supplier, like Texas, '
                              'compare plans every time your contract ends and read the fees" [Calmly '
                              'Panicking — i-tHvg_MFGQ @ 00:04:57]. The Yield reframes shopping as timing '
                              'rather than price-hunting, since a fixed-rate plan keeps its price for the '
                              'whole term and "the day your contract ends is the day the market gets a say '
                              'in your price" [The Yield — OThLZ5_fSWY @ 00:05:46]. The House Explained '
                              "goes further on structure, noting Texas requires every retail plan's facts "
                              'label to show the average price at 500, 1,000, and 2,000 kilowatt hours a '
                              'month precisely because a fixed charge weighs more when you use less [The '
                              'House Explained — ZypN7BQ-30s @ 00:06:53].'],
               'table': {'caption': 'Side-by-side: which label number each practitioner actually shops, '
                                    'and why',
                         'headers': ['Playbook',
                                     'What the speaker shops first',
                                     'Stated reasoning or counter-position',
                                     'Expert Source'],
                         'rows': [['Core-rate first',
                                   "The energy charge per kWh, treated as the plan's core rate",
                                   'Low average price can mask a high per-kWh energy charge under it',
                                   '[BKV Energy — j8zecHOKEJU @ 00:00:39]'],
                                  ['Your-usage price',
                                   'The posted average price at your own kilowatt-hours, not the headline',
                                   'Monthly charges are already folded into the three posted prices',
                                   '[FindEnergyRates — fBYRVnlyUI4 @ 00:01:44]'],
                                  ['Rebuild it yourself',
                                   'Base charge plus energy charge times usage plus delivery lines, '
                                   'divided by usage',
                                   'At 1,000 kWh the components recompute to 13.54 cents on that label',
                                   '[Energy Texas — F4mG4F5KAl4 @ 00:03:08]'],
                                  ['Bulk-pricing skeptic',
                                   'The spread between the three thresholds on the price grid',
                                   'Shown rate is 12.9 at 500 or less and 12.2 at over 2,000, yet total '
                                   'still rises',
                                   '[Texas Electricity Ratings — t4c2j79mxvA @ 00:01:43]'],
                                  ['Structure screen',
                                   'Whether the label is a true fixed plan or a flagged bill credit '
                                   'structure',
                                   'Almost never is a bill credit plan cheaper than a true fixed plan',
                                   '[Clear Energy Facts — wNtkQ5YdofI @ 00:05:29]'],
                                  ['Contract-clock timing',
                                   'The term length and the day the fixed price stops holding',
                                   'A fixed-rate plan keeps its price for the whole term, which lasts at '
                                   'least three months',
                                   '[The Yield — OThLZ5_fSWY @ 00:04:45]']]},
               'key_metrics': [{'label': 'Same-plan bill swing across one kilowatt-hour',
                                'metric': 'Same-plan bill swing across one kilowatt-hour',
                                'value': 'about $185 at 999 kWh versus about $60 at 1,000 kWh',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'One real Houston-area plan, same house, one kilowatt-hour '
                                           'apart, about $125 of difference',
                                'source': '[FindEnergyRates — fBYRVnlyUI4 @ 00:00:00]'},
                               {'label': 'Posted rate spread between label thresholds',
                                'metric': 'Posted rate spread between label thresholds',
                                'value': '12.9 at 500 or less and 12.2 at over 2,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Matt Overly's eggs-at-Costco framing of why three rates appear "
                                           'on one label',
                                'source': '[Texas Electricity Ratings — t4c2j79mxvA @ 00:01:43]'},
                               {'label': 'Recomputed average rate at 1,000 kWh',
                                'metric': 'Recomputed average rate at 1,000 kWh',
                                'value': '13.54 cents',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Katherine's hand calculation adding base charge, energy "
                                           'charge, CenterPoint delivery and securitization lines, then '
                                           'dividing by usage',
                                'source': '[Energy Texas — F4mG4F5KAl4 @ 00:03:30]'},
                               {'label': 'Clear Energy Facts price-analysis bands',
                                'metric': 'Clear Energy Facts price-analysis bands',
                                'value': 'within 5% very competitive, within 10% fair rate, more than 10% '
                                         'higher overpriced',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Mark's thresholds for grading an uploaded label against the "
                                           'market best rate',
                                'source': '[Clear Energy Facts — wNtkQ5YdofI @ 00:03:43]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive firsthand failure reported is a threshold miss. '
                              'FindEnergyRates walks the Houston-area plan where 999 kilowatt-hours bills '
                              'about $185 and 1,000 bills about $60 - the entire gap being one '
                              'kilowatt-hour - and warns the advertised six cents per kilowatt-hour is '
                              'only real at exactly one usage level [FindEnergyRates — fBYRVnlyUI4 @ '
                              '00:00:00]. BKV Energy names the mirror-image trap on the low side: minimum '
                              'usage fees that apply if you don\'t use enough electricity, "for example, '
                              'under 800 kilowatt hours," plus base charges added regardless of usage, '
                              '"sometimes up to $14.95 per month" [BKV Energy — j8zecHOKEJU @ 00:01:42]. '
                              'Clear Energy Facts, running real labels through its inspector, reports the '
                              'bill-credit card flags the structure immediately and "highlights the rates '
                              'that fall outside the bill credit window," then summarizes why it\'s so '
                              'difficult to consistently receive the credit every single month [Clear '
                              'Energy Facts — wNtkQ5YdofI @ 00:05:10]. Texas Electricity Ratings concedes '
                              'the whole document defeats people by design, calling it "the most '
                              'complicated price tag you will ever see" [Texas Electricity Ratings — '
                              't4c2j79mxvA @ 00:00:00].',
                              'The second failure mode is mistaking a usage spike for a price problem, or '
                              'the reverse. The Fixit Shed got a bill showing about three times the normal '
                              'kilowatt hours - 1,387 kilowatt hours over the course of the month, about '
                              '46 kilowatts per day against a normal 16 kilowatts per day - then verified '
                              'consumption was still live by reading the meter and watching it climb a '
                              'kilowatt hour every 30 minutes before flipping breakers to isolate the load '
                              '[The Fixit Shed — 0yiLtWl4W6g @ 00:00:14]. The culprit was a failed '
                              'pressure switch leaving the pump running 24 hours a day for a month, and '
                              'the December bill came back at 462 kilowatt hours [The Fixit Shed — '
                              '0yiLtWl4W6g @ 00:03:40]. Calmly Panicking documents the inverse: same '
                              'apartment, same thermostat, same 900 kilowatt hours a month, a bill of '
                              'about $118 in 2020 versus about $164 this year, "that\'s $45 more a month. '
                              '$544 a year, and you didn\'t plug in a single new thing" [Calmly Panicking '
                              '— i-tHvg_MFGQ @ 00:00:00]. The House Explained adds the billing-period '
                              'trap, where a 33 day period comes to about 949 kilowatt hours and a 28 day '
                              'period about 805, roughly $25 of difference with no change in habits [The '
                              'House Explained — ZypN7BQ-30s @ 00:01:29].',
                              'The third trap set is structural: charges that exist outside the energy '
                              "line entirely. Energy Texas separates CenterPoint's $4.39 per billing "
                              'cycle, which does not vary based on usage, from its 3.562 cents per '
                              'kilowatt-hour, plus the market securitization debt financing fee passed '
                              'through in relation to Winter Storm Uri [Energy Texas — F4mG4F5KAl4 @ '
                              '00:02:05]. BounceEnergy warns of charges the posted average never shows at '
                              'all: "some customers may be subject to special charges for underground '
                              'service" or a charge applying in part of their TDU service area "that is '
                              'not reflected in the total average price" [BounceEnergy — dMPpnSnFg4Q @ '
                              '00:02:02]. The Yield pins the delivery share, reporting that at two of '
                              'those wires companies delivery came to about seven cents a unit while the '
                              'average Texas home paid about sixteen cents a unit in August 2026, so '
                              'delivery alone was a bit under half [The Yield — OThLZ5_fSWY @ 00:05:26]. '
                              'This Old House flags the demand-charge model, where a heavy draw inside a '
                              '15 minute window moves you into a different tier for the whole month: "You '
                              'could be penalizing in a big way for having a bad couple of minutes" [This '
                              'Old House — wvD0Ahx3l4Q @ 00:01:26].'],
               'table': {'caption': "Firsthand traps, what triggered them, and the practitioner's check "
                                    '[Calmly Panicking — i-tHvg_MFGQ @ 00:01:06]',
                         'headers': ['Failure mode',
                                     'Trigger reported on the label or bill',
                                     'Check the speaker ran',
                                     'Expert Source'],
                         'rows': [['Threshold cliff on a credit plan',
                                   '999 kilowatt-hours bills about $185 while 1,000 bills about $60',
                                   'Read the price at your own kilowatt-hours before signing anything',
                                   '[FindEnergyRates — fBYRVnlyUI4 @ 00:00:00]'],
                                  ['Minimum usage and base charge drag',
                                   'Minimum usage fee under 800 kilowatt hours; base charge sometimes up '
                                   'to $14.95 per month',
                                   'Hunt the watch-out charges section before comparing average prices',
                                   '[BKV Energy — j8zecHOKEJU @ 00:01:42]'],
                                  ['Dead pressure switch masquerading as a rate hike',
                                   '1,387 kilowatt hours in a month, about 46 kilowatts per day versus a '
                                   'normal 16',
                                   'Meter reading every 30 minutes, then breaker-by-breaker isolation with '
                                   'a spotter',
                                   '[The Fixit Shed — 0yiLtWl4W6g @ 00:00:14]'],
                                  ['Flat usage, rising unit price',
                                   'Same 900 kilowatt hours a month moving from about $118 to about $164',
                                   'Divide the bill by the kilowatt hours on it and compare to the state '
                                   'average',
                                   '[Calmly Panicking — i-tHvg_MFGQ @ 00:04:37]'],
                                  ['Charges hidden outside the posted average',
                                   'Special charges for underground service not reflected in the total '
                                   'average price',
                                   "Confirm the item you want is actually printed on that plan's own label",
                                   '[BounceEnergy — dMPpnSnFg4Q @ 00:02:02]'],
                                  ['Delivery share swamping the supply line',
                                   'About seven cents a unit delivery against about sixteen cents a unit '
                                   'statewide in August 2026',
                                   'Ask which line on the bill is the energy and which is the wires',
                                   '[The Yield — OThLZ5_fSWY @ 00:05:26]']]},
               'key_metrics': [{'label': 'Flat-usage bill escalation at 900 kWh per month',
                                'metric': 'Flat-usage bill escalation at 900 kWh per month',
                                'value': 'about $118 in 2020 to about $164 this year, $45 more a month and '
                                         '$544 a year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Monty's same apartment, same thermostat teardown with nothing "
                                           'new plugged in',
                                'source': '[Calmly Panicking — i-tHvg_MFGQ @ 00:00:00]'},
                               {'label': 'Pump-failure usage spike and recovery',
                                'metric': 'Pump-failure usage spike and recovery',
                                'value': '1,387 kilowatt hours in the spike month, back to 462 kilowatt '
                                         'hours in December',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'A bad pressure switch ran the water pump 24 hours a day for a '
                                           'month before breaker isolation found it',
                                'source': '[The Fixit Shed — 0yiLtWl4W6g @ 00:04:32]'},
                               {'label': 'CenterPoint delivery lines split on one label',
                                'metric': 'CenterPoint delivery lines split on one label',
                                'value': '$4.39 per billing cycle plus 3.562 cents per kilowatt-hour',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Katherine separates the non-varying cycle fee from the per-kWh '
                                           'wire charge passed through at no additional markup',
                                'source': '[Energy Texas — F4mG4F5KAl4 @ 00:02:05]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear these five label checks before you sign or renew',
                           'body': 'Every retail electric provider in Texas has to hand you a label before '
                                   'you enroll, and the operators who read them for a living all gate on '
                                   'the same handful of lines: the three prices, the term, and the '
                                   'cancellation fee, with the monthly charges already folded into those '
                                   'prices [FindEnergyRates — fBYRVnlyUI4 @ 00:00:44]. Miss any one of '
                                   'them and the headline rate stops describing your bill [Clear Energy '
                                   'Facts — wNtkQ5YdofI @ 00:00:37].',
                           'items': ["Do not stop at the average price - the energy charge is the plan's "
                                     "core rate, and BKV Energy's rule is to shop for a low energy charge, "
                                     'not just a low average price [BKV Energy — j8zecHOKEJU @ 00:00:39].',
                                     'Price the exit before the entry: the early termination fee may be a '
                                     'flat fee like $250, or decrease over time such as $20 per remaining '
                                     'month [BKV Energy — j8zecHOKEJU @ 00:01:23].',
                                     'Treat one unusually low average price as a bill credit tell, since '
                                     'the credit window is hard to hit every single month and the rates '
                                     'outside it get flagged [Clear Energy Facts — wNtkQ5YdofI @ '
                                     '00:05:29].',
                                     'Confirm the territory before trusting any number, because the same '
                                     'plan on the same day shows CenterPoint around Houston at 19.0, 6.0 '
                                     'and 12.0 cents and Oncor around Dallas at 19.2, 6.3 and 12.4 '
                                     '[FindEnergyRates — fBYRVnlyUI4 @ 00:01:25].']}}],
 'pull_quote': "One kilowatt-hour. That's the whole gap. Use 999 kilowatt-hours in a month, and your bill "
               "is about $185. Use 1,000, and it's about $60 [FindEnergyRates — fBYRVnlyUI4 @ 00:00:00].",
 'diagram_id': 'diag-04',
 'action_checklist': ['Pull the label for the exact plan and territory you are being quoted, then read the '
                      'price at your own kilowatt-hours instead of the headline, check the term and the '
                      'cancellation fee, and put your end date on a calendar [FindEnergyRates — '
                      'fBYRVnlyUI4 @ 00:01:44].',
                      'Rebuild the average yourself: add the base charge, plus the energy charge times '
                      'your prior-bill usage, plus the per-billing-cycle delivery fee, plus the '
                      'per-kilowatt-hour delivery charge and the securitization line, then divide by usage '
                      '[Energy Texas — F4mG4F5KAl4 @ 00:02:27].',
                      'Scan the watch-out charges before comparing anything - base charges added '
                      'regardless of usage, sometimes up to $14.95 per month, and minimum usage fees that '
                      'apply under 800 kilowatt hours [BKV Energy — j8zecHOKEJU @ 00:01:42].',
                      'Upload the label to the EFL Inspector at clearenergyfacts.com under tools and read '
                      'the structural analysis card to confirm true fixed versus a flagged bill credit '
                      'plan before you enroll [Clear Energy Facts — wNtkQ5YdofI @ 00:00:53].',
                      'Divide your bill by the kilowatt hours printed on it to find your real rate, '
                      "compare that to your state's average, and compare plans every time your contract "
                      'ends [Calmly Panicking — i-tHvg_MFGQ @ 00:04:37].',
                      'Before blaming price, verify the load: take a meter reading, check it again in a '
                      'half an hour to see whether it increased, then flip the breakers with the bars on '
                      'them first since those are the large consumers of electricity [The Fixit Shed — '
                      '0yiLtWl4W6g @ 00:00:33].'],
 'statutory_citations': [{'title': 'Energy Texas - Learn how to take control of your energy bills with '
                                   'EFL! [00:01:44]',
                          'url': 'https://www.youtube.com/watch?v=F4mG4F5KAl4&t=104s',
                          'relevance': 'Primary practitioner testimony on separating the REP base charge '
                                       'and energy charge from pass-through CenterPoint TDSP delivery '
                                       'charges and ERCOT fees on a Texas Electricity Facts Label.'},
                         {'title': 'FindEnergyRates - Texas Electricity Facts Label Explained: Why 6 cents '
                                   'Can Mean $185 [00:00:00]',
                          'url': 'https://www.youtube.com/watch?v=fBYRVnlyUI4&t=0s',
                          'relevance': 'Primary practitioner testimony on how a headline cents-per-kWh '
                                       'figure on an EFL is real at exactly one usage level, and how one '
                                       'kilowatt-hour of usage changes the bill.'},
                         {'title': 'Clear Energy Facts - Stop Overpaying for Electricity (Check Your EFL '
                                   'in Seconds) [00:01:15]',
                          'url': 'https://www.youtube.com/watch?v=wNtkQ5YdofI&t=75s',
                          'relevance': 'Primary practitioner testimony on extracting the 500, 1,000 and '
                                       '2,000 kWh rates off the label to detect gimmick and bill credit '
                                       'plan structures.'},
                         {'title': 'BKV Energy - How to Read an Electricity Facts Label (EFL) for Your '
                                   'Texas Energy Plan [00:00:39]',
                          'url': 'https://www.youtube.com/watch?v=j8zecHOKEJU&t=39s',
                          'relevance': 'Primary practitioner testimony on shopping the energy charge '
                                       'rather than the average price, and on TDU delivery fees being '
                                       'identical regardless of provider.'}],
 'source_citations': [{'video_id': 'F4mG4F5KAl4',
                       'timestamp_seconds': 1,
                       'text': "Today I'm going to explain to you what your electricity facts label is, a "
                               "document that's mandated by the Public Utility Commission of Texas, and "
                               "it's very important to look at so that you can fully understand what all "
                               "your pricing is when you're selecting an electricity plan.",
                       'timestamp': 1,
                       'timestamp_label': '[00:00:01]',
                       'url': 'https://www.youtube.com/watch?v=F4mG4F5KAl4&t=1s',
                       'markdown': '[00:00:01](https://www.youtube.com/watch?v=F4mG4F5KAl4&t=1s)',
                       'channel': 'Energy Texas',
                       'author': 'Energy Texas',
                       'title': 'Learn how to take control of your energy bills with EFL!',
                       'tip': "Today I'm going to explain to you what your electricity facts label is, a "
                              "document that's mandated by the Public Utility Commission of Texas, and "
                              "it's very important to look at so that you can fully understand what all "
                              "your pricing is when you're selecting an electricity plan.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'F4mG4F5KAl4',
                       'timestamp_seconds': 125,
                       'text': 'Right here you have this one, $4.39, that is per billing cycle, that does '
                               'not vary based on your usage; however, right here you have your per '
                               'kilowatt charge of 3.562, so for every kilowatt-hour you used, you are '
                               'assessed an additional 3.562 cents.',
                       'timestamp': 125,
                       'timestamp_label': '[00:02:05]',
                       'url': 'https://www.youtube.com/watch?v=F4mG4F5KAl4&t=125s',
                       'markdown': '[00:02:05](https://www.youtube.com/watch?v=F4mG4F5KAl4&t=125s)',
                       'channel': 'Energy Texas',
                       'author': 'Energy Texas',
                       'title': 'Learn how to take control of your energy bills with EFL!',
                       'tip': 'Right here you have this one, $4.39, that is per billing cycle, that does '
                              'not vary based on your usage; however, right here you have your per '
                              'kilowatt charge of 3.562, so for every kilowatt-hour you used, you are '
                              'assessed an additional 3.562 cents.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'F4mG4F5KAl4',
                       'timestamp_seconds': 210,
                       'text': 'Add all that up and then divide it by your usage, so 1,000 kWh is my '
                               "example, and you will come out to 13.54 cents, and that's how you "
                               'calculate your average rate.',
                       'timestamp': 210,
                       'timestamp_label': '[00:03:30]',
                       'url': 'https://www.youtube.com/watch?v=F4mG4F5KAl4&t=210s',
                       'markdown': '[00:03:30](https://www.youtube.com/watch?v=F4mG4F5KAl4&t=210s)',
                       'channel': 'Energy Texas',
                       'author': 'Energy Texas',
                       'title': 'Learn how to take control of your energy bills with EFL!',
                       'tip': 'Add all that up and then divide it by your usage, so 1,000 kWh is my '
                              "example, and you will come out to 13.54 cents, and that's how you calculate "
                              'your average rate.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'j8zecHOKEJU',
                       'timestamp_seconds': 39,
                       'text': "Energy charge is what you pay per kWh; this is the plan's core rate, so "
                               'shop for a low energy charge, not just a low average price, and TDU '
                               'delivery fees are charged by your local utility, Oncor, CenterPoint, AEP '
                               'North, AEP Central, Texas New Mexico Power, or Lubbock Power & Light.',
                       'timestamp': 39,
                       'timestamp_label': '[00:00:39]',
                       'url': 'https://www.youtube.com/watch?v=j8zecHOKEJU&t=39s',
                       'markdown': '[00:00:39](https://www.youtube.com/watch?v=j8zecHOKEJU&t=39s)',
                       'channel': 'BKV Energy',
                       'author': 'BKV Energy',
                       'title': 'How to Read an Electricity Facts Label (EFL) for Your Texas Energy Plan',
                       'tip': "Energy charge is what you pay per kWh; this is the plan's core rate, so "
                              'shop for a low energy charge, not just a low average price, and TDU '
                              'delivery fees are charged by your local utility, Oncor, CenterPoint, AEP '
                              'North, AEP Central, Texas New Mexico Power, or Lubbock Power & Light.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'j8zecHOKEJU',
                       'timestamp_seconds': 83,
                       'text': 'Early termination fee, ETF, applies to most fixed rate plans if you cancel '
                               'early; it may be a flat fee, like $250, or decrease over time, such as $20 '
                               'per remaining month.',
                       'timestamp': 83,
                       'timestamp_label': '[00:01:23]',
                       'url': 'https://www.youtube.com/watch?v=j8zecHOKEJU&t=83s',
                       'markdown': '[00:01:23](https://www.youtube.com/watch?v=j8zecHOKEJU&t=83s)',
                       'channel': 'BKV Energy',
                       'author': 'BKV Energy',
                       'title': 'How to Read an Electricity Facts Label (EFL) for Your Texas Energy Plan',
                       'tip': 'Early termination fee, ETF, applies to most fixed rate plans if you cancel '
                              'early; it may be a flat fee, like $250, or decrease over time, such as $20 '
                              'per remaining month.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'j8zecHOKEJU',
                       'timestamp_seconds': 102,
                       'text': 'Base charges are monthly fees added regardless of usage, sometimes up to '
                               "$14.95 per month, and minimum usage fees apply if you don't use enough "
                               'electricity, for example, under 800 kilowatt hours.',
                       'timestamp': 102,
                       'timestamp_label': '[00:01:42]',
                       'url': 'https://www.youtube.com/watch?v=j8zecHOKEJU&t=102s',
                       'markdown': '[00:01:42](https://www.youtube.com/watch?v=j8zecHOKEJU&t=102s)',
                       'channel': 'BKV Energy',
                       'author': 'BKV Energy',
                       'title': 'How to Read an Electricity Facts Label (EFL) for Your Texas Energy Plan',
                       'tip': 'Base charges are monthly fees added regardless of usage, sometimes up to '
                              "$14.95 per month, and minimum usage fees apply if you don't use enough "
                              'electricity, for example, under 800 kilowatt hours.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 't4c2j79mxvA',
                       'timestamp_seconds': 43,
                       'text': 'The base charge is a monthly recurring charge and can be anywhere from $0 '
                               'to $20 a month just for the cost of service; it varies from provider to '
                               'provider and plan to plan.',
                       'timestamp': 43,
                       'timestamp_label': '[00:00:43]',
                       'url': 'https://www.youtube.com/watch?v=t4c2j79mxvA&t=43s',
                       'markdown': '[00:00:43](https://www.youtube.com/watch?v=t4c2j79mxvA&t=43s)',
                       'channel': 'Texas Electricity Ratings',
                       'author': 'Texas Electricity Ratings',
                       'title': 'How to Read Your Texas Electricity EFL',
                       'tip': 'The base charge is a monthly recurring charge and can be anywhere from $0 '
                              'to $20 a month just for the cost of service; it varies from provider to '
                              'provider and plan to plan.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 't4c2j79mxvA',
                       'timestamp_seconds': 103,
                       'text': "The rate on the EFL we're showing you right here at 500 or less, that's "
                               "12.9, at over 2,000 it's 12.2.",
                       'timestamp': 103,
                       'timestamp_label': '[00:01:43]',
                       'url': 'https://www.youtube.com/watch?v=t4c2j79mxvA&t=103s',
                       'markdown': '[00:01:43](https://www.youtube.com/watch?v=t4c2j79mxvA&t=103s)',
                       'channel': 'Texas Electricity Ratings',
                       'author': 'Texas Electricity Ratings',
                       'title': 'How to Read Your Texas Electricity EFL',
                       'tip': "The rate on the EFL we're showing you right here at 500 or less, that's "
                              "12.9, at over 2,000 it's 12.2.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'dMPpnSnFg4Q',
                       'timestamp_seconds': 66,
                       'text': 'If you are on a variable or month to month plan your energy charge may '
                               'fluctuate depending on the market, and every time your energy charge '
                               'changes, a new EFL takes effect.',
                       'timestamp': 66,
                       'timestamp_label': '[00:01:06]',
                       'url': 'https://www.youtube.com/watch?v=dMPpnSnFg4Q&t=66s',
                       'markdown': '[00:01:06](https://www.youtube.com/watch?v=dMPpnSnFg4Q&t=66s)',
                       'channel': 'BounceEnergy',
                       'author': 'BounceEnergy',
                       'title': 'Understanding EFLs Electricity Facts Labels (Texas)',
                       'tip': 'If you are on a variable or month to month plan your energy charge may '
                              'fluctuate depending on the market, and every time your energy charge '
                              'changes, a new EFL takes effect.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'dMPpnSnFg4Q',
                       'timestamp_seconds': 169,
                       'text': 'Price changes during the contract term may only occur with changes in law, '
                               'regulatory charges, TDU charges or fees imposed by ERCOT or the Texas '
                               'Regional Entity, and these changes must be approved by the PUC.',
                       'timestamp': 169,
                       'timestamp_label': '[00:02:49]',
                       'url': 'https://www.youtube.com/watch?v=dMPpnSnFg4Q&t=169s',
                       'markdown': '[00:02:49](https://www.youtube.com/watch?v=dMPpnSnFg4Q&t=169s)',
                       'channel': 'BounceEnergy',
                       'author': 'BounceEnergy',
                       'title': 'Understanding EFLs Electricity Facts Labels (Texas)',
                       'tip': 'Price changes during the contract term may only occur with changes in law, '
                              'regulatory charges, TDU charges or fees imposed by ERCOT or the Texas '
                              'Regional Entity, and these changes must be approved by the PUC.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'fBYRVnlyUI4',
                       'timestamp_seconds': 0,
                       'text': 'On one real Houston-area plan, use 999 kilowatt-hours in a month, and your '
                               "bill is about $185; use 1,000, and it's about $60, same plan, same house, "
                               'one kilowatt-hour apart, about $125 of difference.',
                       'timestamp': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=fBYRVnlyUI4&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=fBYRVnlyUI4&t=0s)',
                       'channel': 'FindEnergyRates',
                       'author': 'FindEnergyRates',
                       'title': 'Texas Electricity Facts Label Explained: Why 6¢ Can Mean $185',
                       'tip': 'On one real Houston-area plan, use 999 kilowatt-hours in a month, and your '
                              "bill is about $185; use 1,000, and it's about $60, same plan, same house, "
                              'one kilowatt-hour apart, about $125 of difference.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'fBYRVnlyUI4',
                       'timestamp_seconds': 104,
                       'text': 'Same plan, same day: CenterPoint, around Houston, 19.0, 6.0, and 12.0 '
                               'cents; Oncor, around Dallas, 19.2, 6.3, and 12.4.',
                       'timestamp': 104,
                       'timestamp_label': '[00:01:44]',
                       'url': 'https://www.youtube.com/watch?v=fBYRVnlyUI4&t=104s',
                       'markdown': '[00:01:44](https://www.youtube.com/watch?v=fBYRVnlyUI4&t=104s)',
                       'channel': 'FindEnergyRates',
                       'author': 'FindEnergyRates',
                       'title': 'Texas Electricity Facts Label Explained: Why 6¢ Can Mean $185',
                       'tip': 'Same plan, same day: CenterPoint, around Houston, 19.0, 6.0, and 12.0 '
                              'cents; Oncor, around Dallas, 19.2, 6.3, and 12.4.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wNtkQ5YdofI',
                       'timestamp_seconds': 118,
                       'text': 'Even a fraction of a cent difference in the rate can add up to hundreds of '
                               "dollars per year, and there's no need to send your bill or EFL to anyone, "
                               'you just have to upload it.',
                       'timestamp': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=wNtkQ5YdofI&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=wNtkQ5YdofI&t=118s)',
                       'channel': 'Clear Energy Facts',
                       'author': 'Clear Energy Facts',
                       'title': 'Stop Overpaying for Electricity (Check Your EFL in Seconds)',
                       'tip': 'Even a fraction of a cent difference in the rate can add up to hundreds of '
                              "dollars per year, and there's no need to send your bill or EFL to anyone, "
                              'you just have to upload it.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wNtkQ5YdofI',
                       'timestamp_seconds': 240,
                       'text': "If it's within 5% of the best available price, it will say very "
                               "competitive here; if it's within 10%, it will say fair rate; and if it's "
                               'more than 10% higher, it will say overpriced.',
                       'timestamp': 240,
                       'timestamp_label': '[00:04:00]',
                       'url': 'https://www.youtube.com/watch?v=wNtkQ5YdofI&t=240s',
                       'markdown': '[00:04:00](https://www.youtube.com/watch?v=wNtkQ5YdofI&t=240s)',
                       'channel': 'Clear Energy Facts',
                       'author': 'Clear Energy Facts',
                       'title': 'Stop Overpaying for Electricity (Check Your EFL in Seconds)',
                       'tip': "If it's within 5% of the best available price, it will say very competitive "
                              "here; if it's within 10%, it will say fair rate; and if it's more than 10% "
                              'higher, it will say overpriced.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wNtkQ5YdofI',
                       'timestamp_seconds': 346,
                       'text': 'For example, if you are paying around $200 at 800 kilowatt hours in a '
                               "small apartment, you shouldn't be paying that much, and with the right "
                               'true fixed plan, you would pay significantly less.',
                       'timestamp': 346,
                       'timestamp_label': '[00:05:46]',
                       'url': 'https://www.youtube.com/watch?v=wNtkQ5YdofI&t=346s',
                       'markdown': '[00:05:46](https://www.youtube.com/watch?v=wNtkQ5YdofI&t=346s)',
                       'channel': 'Clear Energy Facts',
                       'author': 'Clear Energy Facts',
                       'title': 'Stop Overpaying for Electricity (Check Your EFL in Seconds)',
                       'tip': 'For example, if you are paying around $200 at 800 kilowatt hours in a small '
                              "apartment, you shouldn't be paying that much, and with the right true fixed "
                              'plan, you would pay significantly less.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'i-tHvg_MFGQ',
                       'timestamp_seconds': 0,
                       'text': 'Same apartment, same thermostat, same 900 kilowatt hours a month; in 2020, '
                               "that electric bill cost about $118, this year, about $164, that's $45 more "
                               'a month, $544 a year.',
                       'timestamp': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=i-tHvg_MFGQ&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=i-tHvg_MFGQ&t=0s)',
                       'channel': 'Calmly Panicking',
                       'author': 'Calmly Panicking',
                       'title': "Why Your Electric Bill Keeps Going Up (It's Not Your AC)",
                       'tip': 'Same apartment, same thermostat, same 900 kilowatt hours a month; in 2020, '
                              "that electric bill cost about $118, this year, about $164, that's $45 more "
                              'a month, $544 a year.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'i-tHvg_MFGQ',
                       'timestamp_seconds': 297,
                       'text': 'Move one, find your real rate: divide your bill by the kilowatt hours on '
                               "it and compare that to your state's average, and if you're way above it, "
                               'find out why.',
                       'timestamp': 297,
                       'timestamp_label': '[00:04:57]',
                       'url': 'https://www.youtube.com/watch?v=i-tHvg_MFGQ&t=297s',
                       'markdown': '[00:04:57](https://www.youtube.com/watch?v=i-tHvg_MFGQ&t=297s)',
                       'channel': 'Calmly Panicking',
                       'author': 'Calmly Panicking',
                       'title': "Why Your Electric Bill Keeps Going Up (It's Not Your AC)",
                       'tip': 'Move one, find your real rate: divide your bill by the kilowatt hours on it '
                              "and compare that to your state's average, and if you're way above it, find "
                              'out why.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wvD0Ahx3l4Q',
                       'timestamp_seconds': 73,
                       'text': "One of the models that they've adopted is called demand charges or peak "
                               "pricing, where you're charging homeowners a fixed rate of electricity "
                               "that's tiered based on how much electricity you used in a 15 minute window "
                               'for the month.',
                       'timestamp': 73,
                       'timestamp_label': '[00:01:13]',
                       'url': 'https://www.youtube.com/watch?v=wvD0Ahx3l4Q&t=73s',
                       'markdown': '[00:01:13](https://www.youtube.com/watch?v=wvD0Ahx3l4Q&t=73s)',
                       'channel': 'This Old House',
                       'author': 'This Old House',
                       'title': 'How To Understand Electricity Bills | Ask This Old House',
                       'tip': "One of the models that they've adopted is called demand charges or peak "
                              "pricing, where you're charging homeowners a fixed rate of electricity "
                              "that's tiered based on how much electricity you used in a 15 minute window "
                              'for the month.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '-PcSIsngL-M',
                       'timestamp_seconds': 26,
                       'text': 'Mr. Jones paid a fixed charge of $12.50 plus thirty five cents for each '
                               'kilowatt of electricity used; how much did he pay for using 75 kilowatt of '
                               'electricity.',
                       'timestamp': 26,
                       'timestamp_label': '[00:00:26]',
                       'url': 'https://www.youtube.com/watch?v=-PcSIsngL-M&t=26s',
                       'markdown': '[00:00:26](https://www.youtube.com/watch?v=-PcSIsngL-M&t=26s)',
                       'channel': 'Mathematics Resource Centre',
                       'author': 'Mathematics Resource Centre',
                       'title': 'Calculating electricity bill given fixed charge and cost for each kwh',
                       'tip': 'Mr. Jones paid a fixed charge of $12.50 plus thirty five cents for each '
                              'kilowatt of electricity used; how much did he pay for using 75 kilowatt of '
                              'electricity.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'FyAVtuyT3Yo',
                       'timestamp_seconds': 34,
                       'text': 'Your bill charges are divided into two categories, supply and delivery; '
                               "your supply charge reflects the cost of the energy you've used during the "
                               'billing period, and delivery charges reflect the cost of safely operating '
                               'and maintaining our electricity and natural gas systems.',
                       'timestamp': 34,
                       'timestamp_label': '[00:00:34]',
                       'url': 'https://www.youtube.com/watch?v=FyAVtuyT3Yo&t=34s',
                       'markdown': '[00:00:34](https://www.youtube.com/watch?v=FyAVtuyT3Yo&t=34s)',
                       'channel': 'NationalGridUS',
                       'author': 'NationalGridUS',
                       'title': 'How to Read Your Electric Bill | National Grid',
                       'tip': 'Your bill charges are divided into two categories, supply and delivery; '
                              "your supply charge reflects the cost of the energy you've used during the "
                              'billing period, and delivery charges reflect the cost of safely operating '
                              'and maintaining our electricity and natural gas systems.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '0yiLtWl4W6g',
                       'timestamp_seconds': 14,
                       'text': 'I had used 1,387 kilowatt hours over the course of the month, which if you '
                               "figure that out, it's about 46 kilowatts per day or two kilowatts per "
                               'hour, and my normal usage is about 16 kilowatts per day.',
                       'timestamp': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=0yiLtWl4W6g&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=0yiLtWl4W6g&t=14s)',
                       'channel': 'The Fixit Shed',
                       'author': 'The Fixit Shed',
                       'title': "My Electric Bill Skyrocketed! Let's Find Out Why | The Fixit Shed",
                       'tip': 'I had used 1,387 kilowatt hours over the course of the month, which if you '
                              "figure that out, it's about 46 kilowatts per day or two kilowatts per hour, "
                              'and my normal usage is about 16 kilowatts per day.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ct9BNGDUb8Y',
                       'timestamp_seconds': 176,
                       'text': 'The heater used 6 kilowatt hours and if we assume our supplier charges 10 '
                               'cents per kilowatt hour, we simply multiply 6 by $0.1 to get a total cost '
                               'of 60 cents.',
                       'timestamp': 176,
                       'timestamp_label': '[00:02:56]',
                       'url': 'https://www.youtube.com/watch?v=ct9BNGDUb8Y&t=176s',
                       'markdown': '[00:02:56](https://www.youtube.com/watch?v=ct9BNGDUb8Y&t=176s)',
                       'channel': 'ElectroDecoded',
                       'author': 'ElectroDecoded',
                       'title': 'How to Calculate Electricity Usage & kWh Step by Step',
                       'tip': 'The heater used 6 kilowatt hours and if we assume our supplier charges 10 '
                              'cents per kilowatt hour, we simply multiply 6 by $0.1 to get a total cost '
                              'of 60 cents.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'vcsINpvD27k',
                       'timestamp_seconds': 98,
                       'text': 'Make sure to caulk and weather strip your window and door frames to plug '
                               "any air leaks; this will improve your house's energy efficiency up to 20%.",
                       'timestamp': 98,
                       'timestamp_label': '[00:01:38]',
                       'url': 'https://www.youtube.com/watch?v=vcsINpvD27k&t=98s',
                       'markdown': '[00:01:38](https://www.youtube.com/watch?v=vcsINpvD27k&t=98s)',
                       'channel': 'Pan The Organizer',
                       'author': 'Pan The Organizer',
                       'title': 'HOW TO LOWER YOUR UTILITY BILLS AND SAVE MONEY !!!',
                       'tip': 'Make sure to caulk and weather strip your window and door frames to plug '
                              "any air leaks; this will improve your house's energy efficiency up to 20%.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'OThLZ5_fSWY',
                       'timestamp_seconds': 285,
                       'text': 'A term lasts at least three months, and the price can still change for '
                               "delivery charges, the grid operator's fees and changes in law.",
                       'timestamp': 285,
                       'timestamp_label': '[00:04:45]',
                       'url': 'https://www.youtube.com/watch?v=OThLZ5_fSWY&t=285s',
                       'markdown': '[00:04:45](https://www.youtube.com/watch?v=OThLZ5_fSWY&t=285s)',
                       'channel': 'The Yield',
                       'author': 'The Yield',
                       'title': "The Last Power Plant to Switch On Sets Everyone's Price",
                       'tip': 'A term lasts at least three months, and the price can still change for '
                              "delivery charges, the grid operator's fees and changes in law.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'OThLZ5_fSWY',
                       'timestamp_seconds': 326,
                       'text': 'At two of those companies, delivery came to about seven cents a unit, and '
                               'the average Texas home paid about sixteen cents a unit in August 2026, so '
                               'their delivery charge alone was a bit under half.',
                       'timestamp': 326,
                       'timestamp_label': '[00:05:26]',
                       'url': 'https://www.youtube.com/watch?v=OThLZ5_fSWY&t=326s',
                       'markdown': '[00:05:26](https://www.youtube.com/watch?v=OThLZ5_fSWY&t=326s)',
                       'channel': 'The Yield',
                       'author': 'The Yield',
                       'title': "The Last Power Plant to Switch On Sets Everyone's Price",
                       'tip': 'At two of those companies, delivery came to about seven cents a unit, and '
                              'the average Texas home paid about sixteen cents a unit in August 2026, so '
                              'their delivery charge alone was a bit under half.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ZypN7BQ-30s',
                       'timestamp_seconds': 391,
                       'text': 'Spread $12.50 over 282 kilowatt hours, and it adds about 4.4 cents to '
                               'every kilowatt hour; spread it over 874, and it adds about 1.4 cents, and '
                               "that's why Texas requires every retail electricity plan's facts label to "
                               'show the average price at 500, 1,000, and 2,000 kilowatt hours a month.',
                       'timestamp': 391,
                       'timestamp_label': '[00:06:31]',
                       'url': 'https://www.youtube.com/watch?v=ZypN7BQ-30s&t=391s',
                       'markdown': '[00:06:31](https://www.youtube.com/watch?v=ZypN7BQ-30s&t=391s)',
                       'channel': 'The House Explained',
                       'author': 'The House Explained',
                       'title': 'How to Read Your Electric Bill, Line by Line, in 3D',
                       'tip': 'Spread $12.50 over 282 kilowatt hours, and it adds about 4.4 cents to every '
                              "kilowatt hour; spread it over 874, and it adds about 1.4 cents, and that's "
                              "why Texas requires every retail electricity plan's facts label to show the "
                              'average price at 500, 1,000, and 2,000 kilowatt hours a month.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ZypN7BQ-30s',
                       'timestamp_seconds': 548,
                       'text': 'On the Pennsylvania sample, supply was about 9.2 cents and transmission '
                               'about 2.25 cents per kilowatt hour; together, they make the 11.45 cent '
                               'price to compare printed on the bill.',
                       'timestamp': 548,
                       'timestamp_label': '[00:09:08]',
                       'url': 'https://www.youtube.com/watch?v=ZypN7BQ-30s&t=548s',
                       'markdown': '[00:09:08](https://www.youtube.com/watch?v=ZypN7BQ-30s&t=548s)',
                       'channel': 'The House Explained',
                       'author': 'The House Explained',
                       'title': 'How to Read Your Electric Bill, Line by Line, in 3D',
                       'tip': 'On the Pennsylvania sample, supply was about 9.2 cents and transmission '
                              'about 2.25 cents per kilowatt hour; together, they make the 11.45 cent '
                              'price to compare printed on the bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'aoqfqD3iyos',
                       'timestamp_seconds': 80,
                       'text': 'Demand response is a type of utility incentive program that will pay '
                               'usually large utility customers to reduce their electricity usage during '
                               'times of peak demand.',
                       'timestamp': 80,
                       'timestamp_label': '[00:01:20]',
                       'url': 'https://www.youtube.com/watch?v=aoqfqD3iyos&t=80s',
                       'markdown': '[00:01:20](https://www.youtube.com/watch?v=aoqfqD3iyos&t=80s)',
                       'channel': 'Rob Freeman | Insuring The Built Environment',
                       'author': 'Rob Freeman | Insuring The Built Environment',
                       'title': 'What is Demand Response?',
                       'tip': 'Demand response is a type of utility incentive program that will pay '
                              'usually large utility customers to reduce their electricity usage during '
                              'times of peak demand.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
