from __future__ import annotations

CHAPTER_10 = {'id': 'Q10',
 'chapter_id': 'Q10',
 'chapter_number': 10,
 'question_number': 10,
 'slug': 'demand-response-grid-balancing-market-fundamentals-q10',
 'question_prompt': 'How does demand response work alongside VPPs, and how is the grid balanced in Texas '
                    'and beyond?',
 'kicker': 'Q10 / THE BIG MONEY PLAYBOOKS',
 'title': 'Demand Response, Grid Balancing, and Market Fundamentals',
 'subtitle': 'Curtailment programs and utility incentives, ERCOT market structure, grid frequency '
             'balancing, winter storm failure analysis, and renewable integration realities',
 'layout_template': 'expert_commentary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one hard constraint: generation and consumption must '
                      'match instant by instant, and every revenue stream in demand response, brokerage, '
                      'and virtual power plants is priced off that mismatch. Cosmo Explains traces 140 '
                      "years of improvisation to the second-by-second balance rule; Modo Energy's ERCOT "
                      'market lead details nodal settlement across around 177,000 nodes with just under '
                      '900 unique LMP settlement points; Sympower and Southern California Edison describe '
                      'how curtailable load gets paid for availability and activation; Dwayne Caldwell '
                      'reports manufacturers earning upwards of about 50,000 a year from curtailment. '
                      'Practical Engineering counters with Winter Storm Uri, where ERCOT ordered 20,000 MW '
                      'shed and prices stuck at the $9,000/MWh cap. Brokers Drew Gormley and Rick Moore '
                      'monetize the same volatility through supply contracts, not grid events. [Modo '
                      'Energy — XI_jBuTAtB0 @ 00:11:12] [Practical Engineering — 08mwXICY4JM @ 00:14:44] '
                      '[Green Energy Futures — Ir2URby8K-8 @ 00:01:48] [BidPoint — f9jz9SzqmyU @ 00:16:44]',
 'key_metrics': [{'label': 'ERCOT unique-LMP settlement points',
                  'metric': 'ERCOT unique-LMP settlement points',
                  'value': 'around 177,000 nodes, just under 900 with a unique LMP',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Modo Energy's ERCOT market lead states that as of early 2024 ERCOT has "
                             'around 177,000 nodes and just under 900 of them carry a unique locational '
                             'marginal price, which are the settlement points.',
                  'source': '[Modo Energy — XI_jBuTAtB0 @ 00:11:12]'},
                 {'label': 'ERCOT systemwide offer cap in emergency',
                  'metric': 'ERCOT systemwide offer cap in emergency',
                  'value': '$5,000 per megawatt hour at 3 GW reserves or less',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The Modo Energy speaker explains that reserves of 3 GW or less is an '
                             'emergency condition and all prices are set to the systemwide offer cap set '
                             'by the PUCT.',
                  'source': '[Modo Energy — XI_jBuTAtB0 @ 00:28:55]'},
                 {'label': 'Curtailment participation revenue for smaller manufacturers',
                  'metric': 'Curtailment participation revenue for smaller manufacturers',
                  'value': 'upwards of about 50,000 a year in market participation',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Dwayne Caldwell states smaller manufacturers with on-site generator or '
                             'storage assets can see that level of annual participation revenue in the '
                             'market.',
                  'source': '[Green Energy Futures — Ir2URby8K-8 @ 00:01:48]'},
                 {'label': 'Texas residential broker commission per 1,000 kWh',
                  'metric': 'Texas residential broker commission per 1,000 kWh',
                  'value': '$10 commission at one penny per kilowatt hour',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Drew Gormley walks the residential compensation math: a customer using a '
                             'thousand kilowatt hours who pays their bill produces a $10 commission to the '
                             'broker.',
                  'source': '[Energy Ego — K6YKwQ2rFuo @ 00:08:59]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator in this field starts from the same non-negotiable physics: '
                              'supply and demand must match continuously, and nothing in the commercial '
                              'stack escapes it. Cosmo Explains states flatly that at every single moment '
                              'the total amount of electricity being generated across the grid has to '
                              'exactly match the total amount being consumed [Cosmo Explains — GursQUgyeLI '
                              '@ 00:37:33], and Practical Engineering makes the same point in production '
                              'terms, that electricity is produced, transmitted, and consumed all in the '
                              'exact same instant [Practical Engineering — 08mwXICY4JM @ 00:01:42]. Craig, '
                              'director of system operations at NESO, works that constraint in a Berkshire '
                              'control room where generation must match demand pretty much as close as '
                              'possible every single second [Tom Scott — NBXu6Z9Fw_M @ 00:03:35], tracking '
                              'frequency at 50 hertz as the live scoreboard [Tom Scott — NBXu6Z9Fw_M @ '
                              '00:02:40]. The Modo Energy ERCOT market lead reports Texas keeping '
                              'frequency at around 60 HZ across a system serving over 26 million customers '
                              '[Modo Energy — XI_jBuTAtB0 @ 00:03:53] and [Modo Energy — XI_jBuTAtB0 @ '
                              '00:04:34]. That shared baseline is why curtailable load has monetary value '
                              'at all: a megawatt not consumed is physically identical to a megawatt '
                              'generated, and the operators treat it that way.',
                              'The second point of agreement is that flexibility is now purchased from the '
                              'demand side because the old thermal sources of it are being displaced. '
                              "Sympower's position is explicit: coal and gas generators provided the "
                              'flexibility in the past, but as we advance, electricity systems will need '
                              'faster-acting services to allow for the introduction of renewables '
                              '[Sympower — 6XpuBibev4A @ 00:01:27], and the same narration insists that '
                              'demand response, demand side response, and demand side flexibility are one '
                              'concept under different labels, since we do use different terms, but the '
                              'concept is really the same [Sympower — 6XpuBibev4A @ 00:01:46]. Southern '
                              'California Edison describes two live participation modes for the same '
                              'product, where programs empower millions of individuals and businesses to '
                              'lower their energy costs when receiving SCE alerts to reduce electricity '
                              'use, or by allowing us to control their enrolled smart devices when '
                              'temperatures rise [Southern California Edison — egnYRsHh-2Q @ 00:00:20]. '
                              'Craig at NESO confirms the speed argument from the control room, reporting '
                              'automatic services that react in less than a second to bring the frequency '
                              'back up to 50 hertz [Tom Scott — NBXu6Z9Fw_M @ 00:13:28] and batteries that '
                              'come on from zero to full output in half a second [Tom Scott — NBXu6Z9Fw_M '
                              '@ 00:14:02].',
                              'Third, the practitioners agree that aggregation plus a deregulated market '
                              'is the prerequisite, not an optional accelerant. Dwayne Caldwell is blunt '
                              "that you can't just do this anywhere, you need policies that support "
                              'aggregators like uppi, deregulated markets and things like time of use '
                              'pricing [Green Energy Futures — Ir2URby8K-8 @ 00:02:52], naming California, '
                              'Texas and the Northeast areas as the workable territories [Green Energy '
                              'Futures — Ir2URby8K-8 @ 00:03:11]. Cosmo Explains describes the mechanical '
                              'form that takes, one resource offering, say 50 megawatts, assembled from '
                              '8,000 home batteries and 12,000 smart thermostats [Cosmo Explains — '
                              'GursQUgyeLI @ 01:41:50], and reports a Southern California virtual power '
                              'plant coordinating 20,000 home batteries, adjusting their charge and '
                              'discharge in response to price signals from the wholesale market [Cosmo '
                              'Explains — GursQUgyeLI @ 01:56:42]. Sympower describes itself in matching '
                              'terms as an independent aggregator that enables businesses and industries '
                              'to participate in demand response [Sympower — 6XpuBibev4A @ 02:06]. On the '
                              'retail side the same deregulation unlocks brokerage, and Rick Moore counts '
                              'only 16 states that are fully deregulated [BidPoint — f9jz9SzqmyU @ '
                              '00:24:50].'],
               'table': {'caption': 'Baseline balancing and flexibility prerequisites as each practitioner '
                                    'states them [Modo Energy — XI_jBuTAtB0 @ 00:03:53]',
                         'headers': ['Balancing Lever',
                                     'Stated Mechanic',
                                     'Figure or Threshold Spoken',
                                     'Expert Source'],
                         'rows': [['Instantaneous supply-demand match',
                                   'Total generation across the grid must exactly match total consumption '
                                   'at every moment',
                                   'Matched at every single moment, no storage buffer assumed',
                                   '[Cosmo Explains — GursQUgyeLI @ 00:37:33]'],
                                  ['Frequency as the live scoreboard',
                                   'Frequency rises if demand drops and falls if demand spikes, so '
                                   'matching is the critical task',
                                   '60 Hz target, breakers trip to isolate equipment',
                                   '[Practical Engineering — 08mwXICY4JM @ 00:02:50]'],
                                  ['Control room second-by-second dispatch',
                                   'Generation matched to demand as close as possible every second '
                                   'alongside cheapest-price objective',
                                   '50 hertz frequency matched down to the second',
                                   '[Tom Scott — NBXu6Z9Fw_M @ 00:02:29]'],
                                  ['ERCOT scale and jurisdiction',
                                   'Independent nonprofit owning no infrastructure, outside FERC '
                                   'jurisdiction, overseen by the PUCT',
                                   'Around 90% of Texas electricity, over 26 million customers',
                                   '[Modo Energy — XI_jBuTAtB0 @ 00:03:53]'],
                                  ['Demand-side flexibility replacing thermal',
                                   'Faster-acting services required as coal and gas flexibility is '
                                   'displaced by renewables',
                                   'Consumers get paid for both availability and activation',
                                   '[Sympower — 6XpuBibev4A @ 00:02:25]'],
                                  ['Utility-run residential and business DR',
                                   'Alert-based manual curtailment or utility control of enrolled smart '
                                   'devices on temperature rise',
                                   'Carbon neutrality by 2045, demand projected to nearly double in 20 '
                                   'years',
                                   '[Southern California Edison — egnYRsHh-2Q @ 00:00:39]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The ERCOT settlement machinery is where the money is actually made, and the '
                              'Modo Energy market lead lays out the exact arithmetic. QSEs are the '
                              'middlemen between resource entities and ERCOT, submitting bids and offers '
                              'and financially settling both sides [Modo Energy — XI_jBuTAtB0 @ 00:06:32], '
                              'and there is no capacity market, so a plant is only paid for the energy it '
                              'actually generates except for some ancillary services [Modo Energy — '
                              'XI_jBuTAtB0 @ 00:08:38]. Day-ahead bids and offers go in between 6:00 a.m. '
                              'and 10:00 a.m. of the day before the operating day [Modo Energy — '
                              'XI_jBuTAtB0 @ 00:20:08], with a worked gas-plant offer of 100 MW if the LMP '
                              'lands between $30 and $40 per MWh [Modo Energy — XI_jBuTAtB0 @ 00:19:52]. '
                              'Nodal pricing is then built off a system lambda of $200 per megawatt hour '
                              'in his example, with a shadow price of $100 per MW multiplied by a 0.5 '
                              'shift factor producing $150 per MWh on the export side [Modo Energy — '
                              'XI_jBuTAtB0 @ 00:17:16] and $250 per MWh on the import side [Modo Energy — '
                              'XI_jBuTAtB0 @ 00:17:38]. SCED dispatches every 5 minutes while settlement '
                              'happens on a 15-minute basis [Modo Energy — XI_jBuTAtB0 @ 00:25:54].',
                              "On the curtailment side, Dwayne Caldwell's execution sequence is specific "
                              "and repeatable. It all starts with an analysis of a company's energy use, "
                              'monitoring of their energy use, and an inventory of their energy generation '
                              'and storage resources, with an ultimate goal of a 20 to 30% reduction in '
                              'consumption for customers [Green Energy Futures — Ir2URby8K-8 @ 00:01:27]. '
                              "The dispatch call is literal: when there's a grid event, if the grid needs "
                              '50,000 kilowatt hours, his team calls on manufacturers to reduce that '
                              'energy as a curtailment and delivers it to the grid during peak demand, '
                              'coordinated through an AI platform that tracks the reduction and optimizes '
                              'operations for those specific events [Green Energy Futures — Ir2URby8K-8 @ '
                              '00:01:05]. Smaller manufacturers with on-site generator or storage assets '
                              'can see upwards of about 50,000 a year in market participation [Green '
                              'Energy Futures — Ir2URby8K-8 @ 00:01:48], and he cites research that '
                              'virtual power plants can supply the grid at rates 40% cheaper than peaking '
                              'power plants, with a projection of 60 billion dollars saved for ratepayers '
                              'by 2030 [Green Energy Futures — Ir2URby8K-8 @ 00:02:10] and [Green Energy '
                              'Futures — Ir2URby8K-8 @ 00:02:29]. Sympower monetizes the same asset base '
                              'through payment for both availability and activation [Sympower — '
                              '6XpuBibev4A @ 00:02:25].',
                              'Retail-side brokers run a completely different monetization of the same '
                              'volatility, and Drew Gormley gives the unit economics line by line. His '
                              'baseline is a penny per kilowatt hour for residential and commercial '
                              'starting at three mills and going up to fifteen mills, with the broker '
                              'positioned as the middleman between the electric provider and the customer '
                              '[Energy Ego — K6YKwQ2rFuo @ 00:06:33] and [Energy Ego — K6YKwQ2rFuo @ '
                              '00:06:52]. In commercial language, ten mills is equal to one penny per '
                              'kilowatt hour, so three mills is a third of a penny [Energy Ego — '
                              'K6YKwQ2rFuo @ 00:19:06]. The markup is layered onto the matrix supply rate '
                              'directly: a 6.743 cents matrix price plus three mills becomes 7.043, and '
                              'plus ten mills becomes 7.7 cents [Energy Ego — K6YKwQ2rFuo @ 00:20:55]. He '
                              'drives the fundamentals from gas, noting about 60 65% of the power in Texas '
                              'is generated from natural gas power plants [Energy Ego — K6YKwQ2rFuo @ '
                              '00:02:20], and reports about 85% of the market sitting with TXU Reliant or '
                              'one of their valuebased brands [Energy Ego — K6YKwQ2rFuo @ 00:37:06]. Rick '
                              'Moore attacks the same market with volume conversations instead of rate '
                              'math [BidPoint — f9jz9SzqmyU @ 00:04:31].'],
               'table': {'caption': 'Street-level pricing, commission, and dispatch numbers exactly as '
                                    'spoken [Energy Ego — K6YKwQ2rFuo @ 00:19:06]',
                         'headers': ['Mechanic',
                                     'Exact Structure Taught',
                                     'Figure Spoken',
                                     'Expert Source'],
                         'rows': [['Residential supply commission',
                                   'Penny per kilowatt hour paid only after the customer pays their '
                                   'electric bill',
                                   'A thousand kilowatt hours produces a $10 commission',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:08:59]'],
                                  ['Commercial mills markup',
                                   'Base three mills sits in every matrix price, negotiable up to a total '
                                   'of fifteen mills',
                                   '10 mills equals one penny per kilowatt hour, three mills is a third of '
                                   'a penny',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:19:06]'],
                                  ['Matrix-to-contract rate stacking',
                                   'Markup is added on top of the supplier matrix price and the customer '
                                   'sees only the contract price',
                                   '6.743 cents plus three mills goes to 7.043 cents',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:20:55]'],
                                  ['Curtailment dispatch call',
                                   'Aggregator calls manufacturers to cut load and delivers that reduction '
                                   'to the grid at peak',
                                   'Grid request of 50,000 kilowatt hours answered as curtailment',
                                   '[Green Energy Futures — Ir2URby8K-8 @ 00:01:05]'],
                                  ['ERCOT day-ahead submission window',
                                   'Hourly granularity, continuous dispatch for the whole hour, offers '
                                   'co-optimized for least cost',
                                   'Bids and offers submitted between 6:00 a.m. and 10:00 a.m. of the '
                                   'prior day',
                                   '[Modo Energy — XI_jBuTAtB0 @ 00:20:08]'],
                                  ['Commercial broker prospecting cadence',
                                   'Field agents sell exposure, not procurement depth, by asking the same '
                                   'short question repeatedly',
                                   'Whole conversation was probably 60 seconds',
                                   '[BidPoint — f9jz9SzqmyU @ 00:17:36]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator shortcuts the practitioners actually use',
                           'body': 'These are the specific habits the speakers teach on camera: price the '
                                   'markup before you quote, read gas before you read electricity, and '
                                   'treat ERCOT price adders as mostly worthless so you underwrite energy '
                                   'revenue instead [Energy Ego — K6YKwQ2rFuo @ 00:25:32] [Modo Energy — '
                                   'XI_jBuTAtB0 @ 00:30:15].',
                           'items': ['Quote the rate with your markup already baked in, because Gormley '
                                     'warns that if you add a penny, make sure you quote the price with '
                                     "the penny in it and don't quote a 6.7 rate and then go add 10 mills "
                                     'later [Energy Ego — K6YKwQ2rFuo @ 00:25:32].',
                                     'Read natural gas first as the leading indicator, since Gormley calls '
                                     'gas the number one commodity that drives electricity prices and '
                                     'reports about 60 65% of Texas power generated from natural gas power '
                                     'plants [Energy Ego — K6YKwQ2rFuo @ 00:02:20].',
                                     'Do not underwrite scarcity adders into a model, because the Modo '
                                     'Energy market lead notes the majority of the time these price adders '
                                     'both have a value of $0 per megawatt hour [Modo Energy — XI_jBuTAtB0 '
                                     '@ 00:30:15].',
                                     'Lead with the short question rather than collateral, since Rick '
                                     'Moore reports a full field conversation running about 60 seconds to '
                                     'get it done and insists the material is not going to trump the '
                                     'conversation [BidPoint — f9jz9SzqmyU @ 00:17:36].']},
               'sop_steps': [{'step': 1,
                              'title': 'Inventory the load before promising anything',
                              'action': 'Audit consumption, monitor it live, and catalogue every '
                                        'generation and storage asset on site.',
                              'detail': "Caldwell's stated opening move is that it all starts with an "
                                        "analysis of a company's energy use, monitoring of their energy "
                                        'use, and an inventory of their energy generation and storage '
                                        'resources, targeting a 20 to 30% reduction in consumption [Green '
                                        'Energy Futures — Ir2URby8K-8 @ 00:01:27].'},
                             {'step': 2,
                              'title': 'Register and qualify to transact',
                              'action': 'Complete the state broker registration before touching a single '
                                        'quote or enrollment.',
                              'detail': 'Gormley reports the Texas PUC requires an active broker '
                                        'registration, a three to four page application that costs '
                                        'absolutely zero dollars, with approval running about three to '
                                        'four days and the registration good for three years [Energy Ego — '
                                        'K6YKwQ2rFuo @ 00:26:25] [Energy Ego — K6YKwQ2rFuo @ 00:30:11].'},
                             {'step': 3,
                              'title': 'Price the supply contract with the markup embedded',
                              'action': 'Pull the matrix rate, add your mills, and present only the '
                                        'contract price with the term attached.',
                              'detail': 'Gormley demonstrates picking a 12 month 6.685 matrix price and '
                                        'selling a 7.685 cent rate, with five mills giving 7.185 and three '
                                        'mills giving 6.985, and confirms the customer is only going to '
                                        'see the contract price and does not see the matrix price [Energy '
                                        'Ego — K6YKwQ2rFuo @ 00:22:49] [Energy Ego — K6YKwQ2rFuo @ '
                                        '00:23:21].'},
                             {'step': 4,
                              'title': 'Stack the curtailment and flexibility revenue on top',
                              'action': 'Enroll the qualified load into demand response so the same meter '
                                        'earns standby and dispatch payments.',
                              'detail': 'Sympower states consumers get paid for both availability and '
                                        'activation while also saving on energy costs, and Caldwell prices '
                                        'the output at rates 40% cheaper than peaking power plants '
                                        '[Sympower — 6XpuBibev4A @ 00:02:25] [Green Energy Futures — '
                                        'Ir2URby8K-8 @ 00:02:10].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in retail energy monetization is whether the money sits '
                              'in residual supply commissions or in curtailment revenue. Drew Gormley at '
                              'Energy Ego builds everything off the supply contract: a penny per kilowatt '
                              'hour on residential, so a customer burning 1,000 kWh pays a $10 commission, '
                              '3,000 kWh pays $30, and 5,000 kWh at a penny pays $50 per month, every '
                              'single month rather than a one-time payment [Energy Ego — K6YKwQ2rFuo @ '
                              '00:08:59], [Energy Ego — K6YKwQ2rFuo @ 00:09:34]. Dwayne Caldwell of '
                              'Inspired Technologies works the opposite side of the meter, telling '
                              'manufacturers to cut load and sell the reduction: when the grid needs '
                              '50,000 kilowatt hours he calls on manufacturers to curtail and delivers '
                              'that as the product during peak demand [Green Energy Futures — Ir2URby8K-8 '
                              '@ 00:01:05]. Sympower frames the same mechanic as paid flexibility rather '
                              'than brokered supply, insisting consumers get paid for both availability '
                              'and activation while also saving on energy costs by unlocking process '
                              'flexibility [Sympower — 6XpuBibev4A @ 00:02:25]. Neither camp disputes the '
                              "other's revenue exists; they disagree about which side of the bill an "
                              'operator should camp on, and Caldwell is blunt that his model has a '
                              "geographic precondition Gormley's penny does not.",
                              'The second fault line is compensation architecture. Gormley came out of '
                              'Ambit Energy, an MLM-based company, and names its core defect precisely: '
                              'the number one problem with Ambit is they could not keep consultants in the '
                              'business, because the guy at the top commissioned off of everyone at the '
                              'bottom while people signing 10, 20, 30, 40, 50 customers were making '
                              'peanuts [Energy Ego — K6YKwQ2rFuo @ 00:11:55], [Energy Ego — K6YKwQ2rFuo @ '
                              '00:12:13]. His counter-design caps the override: only customer payments two '
                              'through six feed the upline, those five network customers pay the broker '
                              '0.2 cents while the other 80% goes to the levels above, and anything from '
                              'customer six or seven onward is kept at 100% [Energy Ego — K6YKwQ2rFuo @ '
                              '00:13:52], [Energy Ego — K6YKwQ2rFuo @ 00:12:47]. Rick Moore at BidPoint '
                              'rejects override math entirely and sells supplier breadth instead, pointing '
                              'to 70 plus suppliers where most companies stop at 10 or 20, and a 91% '
                              'renewal rate as the retention proof [BidPoint — f9jz9SzqmyU @ 00:21:54], '
                              '[BidPoint — f9jz9SzqmyU @ 00:26:07]. One playbook engineers the comp plan; '
                              'the other engineers the bid stack.',
                              'The third disagreement is about which asset class actually delivers '
                              'balancing speed. Craig at NESO reports that automatic services react in '
                              'less than a second to bring frequency back to 50 hertz, services developed '
                              'over the last five or six years to allow operation of the system at zero '
                              'carbon, with batteries coming on from zero to full output in half a second '
                              '[Tom Scott — NBXu6Z9Fw_M @ 00:13:28], [Tom Scott — NBXu6Z9Fw_M @ 00:14:02]. '
                              'Sympower argues the displacement explicitly: coal and gas generators '
                              'provided the flexibility in the past, but as systems advance they will need '
                              'faster-acting services to allow for the introduction of renewables '
                              '[Sympower — 6XpuBibev4A @ 00:01:27]. Cosmo Explains supplies the '
                              'counterweight that fast is not the same as inertial, noting a rotor might '
                              'weigh 200 tons or more spinning at 3,600 rpm, and that a solar panel has no '
                              'rotor at all [Cosmo Explains — GursQUgyeLI @ 00:42:10], [Cosmo Explains — '
                              'GursQUgyeLI @ 00:44:10]. The reconciliation offered is grid-forming '
                              'inverters with tunable synthetic inertia, which AEMO required for new South '
                              'Australian batteries in 2020 [Cosmo Explains — GursQUgyeLI @ 01:35:54]. '
                              'Southern California Edison, meanwhile, bets on neither iron nor inverter '
                              'but on enrolled devices, letting the utility control enrolled smart devices '
                              'when temperatures rise [Southern California Edison — egnYRsHh-2Q @ '
                              '00:00:20].'],
               'table': {'caption': 'Competing playbooks for monetizing demand, supply, and flexibility as '
                                    'taught by the speakers',
                         'headers': ['Playbook',
                                     'Core Revenue Mechanic',
                                     'Stated Constraint or Precondition',
                                     'Expert Source'],
                         'rows': [['Residential supply commission on REP contracts',
                                   'A penny per kilowatt hour, so 1,000 kWh pays a $10 commission monthly',
                                   'Broker is paid only once the customer actually pays their electric '
                                   'bill',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:08:59]'],
                                  ['Commercial supply commission negotiated in mills',
                                   'Base three mills in every price, negotiable up to 12 mills for 15 '
                                   'mills total',
                                   '10 mills equals one penny per kilowatt hour, so quoting must include '
                                   'the adder',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:26:12]'],
                                  ['Industrial curtailment aggregation into a virtual power plant',
                                   'Call manufacturers to shed 50,000 kilowatt hours and deliver it during '
                                   'peak demand',
                                   'Needs policies supporting aggregators, deregulated markets, and time '
                                   'of use pricing',
                                   '[Green Energy Futures — Ir2URby8K-8 @ 00:01:05]'],
                                  ['Independent aggregator demand response enrollment for businesses',
                                   'Consumers get paid for both availability and activation on flexible '
                                   'assets',
                                   'Requires finding hidden flexibility in assets and processes before it '
                                   'pays',
                                   '[Sympower — 6XpuBibev4A @ 00:02:25]'],
                                  ['Utility-run residential and business demand response programs',
                                   'Alert-based curtailment or utility control of enrolled smart devices',
                                   'Device eligibility list keeps expanding, so participants must recheck '
                                   'the DR page',
                                   '[Southern California Edison — egnYRsHh-2Q @ 00:00:56]'],
                                  ['Wide-supplier reverse auction brokerage on commercial accounts',
                                   '70 plus suppliers bid, with winners like Liberty Power at a 5.2 price',
                                   'Only 16 states are fully deregulated, bounding where the auction runs',
                                   '[BidPoint — f9jz9SzqmyU @ 00:24:12]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive retail failure the speakers describe is leaving a '
                              'heavy-usage household on a variable supply rate. Gormley sorts his book by '
                              'kilowatt hours precisely to hunt these down, flagging an 8,000 kWh variable '
                              'customer as scary and a good way to lose a customer really quick, and '
                              'pointing at a 7,000 kilowatt hour account with the instruction not to let '
                              'her go variable and to make sure they are on a fixed energy rate [Energy '
                              'Ego — K6YKwQ2rFuo @ 00:49:02], [Energy Ego — K6YKwQ2rFuo @ 00:49:26]. Grady '
                              'at Practical Engineering documented exactly what variable exposure did in '
                              'February 2021: normal wholesale prices of $30 to $50 per MWh hit the $9,000 '
                              'per MWh cap for days, some providers sold wholesale-rate plans for a '
                              'monthly fee, customers were misled, and bills reached the thousands of '
                              'dollars [Practical Engineering — 08mwXICY4JM @ 00:13:16], [Practical '
                              'Engineering — 08mwXICY4JM @ 00:14:24]. He separates the two layers cleanly, '
                              'noting fixed or tiered retail rates are hedged while one utility has filed '
                              'for bankruptcy [Practical Engineering — 08mwXICY4JM @ 00:13:35], [Practical '
                              'Engineering — 08mwXICY4JM @ 00:13:52]. The economics check is simple: the '
                              'fixed-term supply contract is the hedge, and the operator who skips it eats '
                              'the reversal.',
                              'The second failure mode is pricing collapse at the quote stage. Gormley '
                              'warns that if you add a penny, you must quote the price with the penny in '
                              'it, and specifically not quote a 6.7 cent rate and then go in and add 10 '
                              'mills later, because a matrix price of 6.743 cents becomes 7.043 cents with '
                              'three mills and 7.7 cents with 10 mills [Energy Ego — K6YKwQ2rFuo @ '
                              '00:25:32], [Energy Ego — K6YKwQ2rFuo @ 00:20:55]. The customer never sees '
                              'the gap, since the customer is only going to see the contract price and '
                              'does not see the matrix price, which makes a misquote a pure credibility '
                              'loss rather than a disclosure problem [Energy Ego — K6YKwQ2rFuo @ '
                              '00:23:21]. Rick Moore attacks the same risk from the conversation side, '
                              'keeping the opener to roughly 60 seconds and refusing to walk into a '
                              "business without the decision maker's name, and treating collateral "
                              'material as a leave behind, not a present with [BidPoint — f9jz9SzqmyU @ '
                              '00:17:36], [BidPoint — f9jz9SzqmyU @ 00:28:35]. Both agree income tracks '
                              'conversations, with Moore stating income is directly proportional to the '
                              'number of conversations you are having [BidPoint — f9jz9SzqmyU @ 00:04:31].',
                              'On the grid side, the failure modes are physical and correlated. Grady '
                              'reports about a quarter of capacity was already out before the worst of the '
                              'storm, those outages were half wind and half gas, winter peak demand '
                              'reached nearly 70,000 MW against a previous peak of 66,000 MW, and 15,000 '
                              'MW of gas capacity went offline within eight hours as gas prices exceeded '
                              '100 times normal [Practical Engineering — 08mwXICY4JM @ 00:06:27], '
                              '[Practical Engineering — 08mwXICY4JM @ 00:07:55]. At the peak, ERCOT '
                              'ordered 20,000 MW of load to be shed, and only four minutes and 37 seconds '
                              'separated Texas from a complete grid collapse [Practical Engineering — '
                              '08mwXICY4JM @ 00:14:44], [Practical Engineering — 08mwXICY4JM @ 00:11:21]. '
                              "Modo Energy's market lead adds the settlement trap that catches flexibility "
                              'sellers: dispatch occurs every 5 minutes but settlement happens on a '
                              '15-minute basis, and the majority of the time the price adders both have a '
                              'value of $0 per megawatt hour [Modo Energy — XI_jBuTAtB0 @ 00:25:54], [Modo '
                              'Energy — XI_jBuTAtB0 @ 00:30:15]. Scarcity revenue is real but rare, and '
                              'Cosmo Explains notes distribution-level assets sometimes are not regulated '
                              'for cyber security at all [Cosmo Explains — GursQUgyeLI @ 01:52:07].'],
               'table': {'caption': 'Firsthand traps, reversals, and the economics check each practitioner '
                                    'applied',
                         'headers': ['Failure Mode',
                                     'What Actually Went Wrong',
                                     'Practitioner Economics Check',
                                     'Expert Source'],
                         'rows': [['Heavy-usage residential account parked on variable supply',
                                   'An 8,000 kWh variable customer is scary and a fast way to lose them',
                                   'Sort the book by kWh and move the top users onto a fixed energy rate',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:49:02]'],
                                  ['Wholesale-indexed retail plans during a scarcity event',
                                   'Prices hit the $9,000 per MWh cap for days and bills reached the '
                                   'thousands',
                                   'Fixed or tiered retail rates are hedged, so the term contract is the '
                                   'protection',
                                   '[Practical Engineering — 08mwXICY4JM @ 00:13:35]'],
                                  ['Quoting a matrix rate then adding commission afterward',
                                   'A 6.7 cent quote becomes 7.7 cents once 10 mills is layered in',
                                   'Quote the price with the penny already inside it, never after the fact',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:25:32]'],
                                  ['Non-payment risk sitting underneath every residual commission',
                                   'If a customer does not pay their electric bill, brokers do not get '
                                   'paid',
                                   'Billing chain runs meter read to provider to payment before any '
                                   'commission',
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:29:00]'],
                                  ['Correlated generation loss across fuel types in extreme cold',
                                   '15,000 MW of gas capacity went offline within 8 hours as roads became '
                                   'impassable',
                                   'Treat a quarter of capacity already out as the starting condition, not '
                                   'the shock',
                                   '[Practical Engineering — 08mwXICY4JM @ 00:07:55]'],
                                  ['Overpricing scarcity adders in a flexibility revenue model',
                                   'Most of the time both ERCOT price adders sit at $0 per megawatt hour',
                                   'Reserves must fall below 7 GW before an ORDC adder attaches to all '
                                   'LMPs',
                                   '[Modo Energy — XI_jBuTAtB0 @ 00:28:37]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Six Checks Before You Sell Load Reduction Or A Supply '
                                    'Contract',
                           'body': 'Every speaker who has actually been paid describes a gate in front of '
                                   'the revenue: Gormley cannot enroll anyone until the Texas PUC approves '
                                   'an active broker registration, which takes about three to four days on '
                                   'a three to four page application that costs absolutely zero dollars '
                                   '[Energy Ego — K6YKwQ2rFuo @ 00:26:25], and Caldwell cannot run '
                                   'curtailment at all without policies that support aggregators, '
                                   'deregulated markets, and time of use pricing [Green Energy Futures — '
                                   'Ir2URby8K-8 @ 00:02:52].',
                           'items': ['Registration lapse trap: the PUC broker registration is good for '
                                     'three years, and failing to renew can force an entirely new BR '
                                     'number [Energy Ego — K6YKwQ2rFuo @ 00:30:11].',
                                     'Network-customer trap: brokers must hold five network customers to '
                                     'keep the system whole and cannot just recruit brokers underneath '
                                     'them and sit back [Energy Ego — K6YKwQ2rFuo @ 00:27:40].',
                                     'Geography trap: the field reality is that only 16 states are fully '
                                     'deregulated, and supplier counts swing from all seven licensed '
                                     'suppliers in Hartford to 16 or 20 in South Philadelphia [BidPoint — '
                                     'f9jz9SzqmyU @ 00:23:32].',
                                     'Asset-eligibility trap: curtailment upside of upwards of about '
                                     '50,000 a year for smaller manufacturers depends on having generator '
                                     'or storage assets on site [Green Energy Futures — Ir2URby8K-8 @ '
                                     '00:01:48].']}}],
 'pull_quote': 'The number one problem with Ambit is they could not keep consultants in the business. '
               '[Energy Ego — K6YKwQ2rFuo @ 00:11:55]',
 'diagram_id': 'diag-02',
 'action_checklist': ['File the three to four page Texas PUC broker application, which costs absolutely '
                      'zero dollars, and expect approval in about three to four days [Energy Ego — '
                      'K6YKwQ2rFuo @ 00:26:25].',
                      'Check the natural gas curve before quoting any term, since about 60 to 65% of the '
                      'power in Texas is generated from natural gas power plants [Energy Ego — K6YKwQ2rFuo '
                      '@ 00:02:20].',
                      'Sort your residential book by usage and move any 7,000 to 8,000 kilowatt hour '
                      'variable account onto a fixed energy rate immediately [Energy Ego — K6YKwQ2rFuo @ '
                      '00:49:26].',
                      'Open commercial prospects with the free bill-review question, keeping the whole '
                      'conversation to about 60 seconds before asking for the bills [BidPoint — '
                      'f9jz9SzqmyU @ 00:17:36].',
                      "Start every curtailment engagement with an analysis of the company's energy use and "
                      'an inventory of generation and storage resources, targeting a 20 to 30% reduction '
                      'in consumption [Green Energy Futures — Ir2URby8K-8 @ 00:01:27].',
                      'Price flexibility revenue off both streams, since consumers get paid for both '
                      'availability and activation and also save on energy costs [Sympower — 6XpuBibev4A @ '
                      '00:02:25].'],
 'statutory_citations': [{'title': 'Modo Energy - Texas Energy System 101 - The Energy Academy: ERCOT '
                                   '[00:28:37]',
                          'url': 'https://www.youtube.com/watch?v=XI_jBuTAtB0&t=1717s',
                          'relevance': 'Primary practitioner testimony on ERCOT nodal settlement points, '
                                       'ORDC scarcity price adders, the $5,000 per megawatt hour '
                                       'systemwide offer cap set by the PUCT, and 5-minute SCED dispatch '
                                       'versus 15-minute settlement.'},
                         {'title': 'Energy Ego - 10/30 Meeting 12/10/2026 [00:19:06]',
                          'url': 'https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=1146s',
                          'relevance': 'Primary practitioner testimony on Texas REP broker compensation in '
                                       'mills and pennies per kilowatt hour, matrix-versus-contract supply '
                                       'pricing, PUC broker registration, and natural gas as the commodity '
                                       'driving Texas electricity prices.'},
                         {'title': 'Green Energy Futures - How Virtual Power Plants Will Change the Energy '
                                   'Sector Forever [00:01:05]',
                          'url': 'https://www.youtube.com/watch?v=Ir2URby8K-8&t=65s',
                          'relevance': 'Primary practitioner testimony on aggregating manufacturer '
                                       'curtailment into a virtual power plant, demand response '
                                       'participation revenue, and the deregulated-market and time-of-use '
                                       'policy prerequisites.'},
                         {'title': 'Practical Engineering - What Really Happened During the Texas Power '
                                   'Grid Outage? [00:13:16]',
                          'url': 'https://www.youtube.com/watch?v=08mwXICY4JM&t=796s',
                          'relevance': 'Primary practitioner testimony on the ERCOT energy-only market, '
                                       'normal $30-$50 per megawatt hour pricing versus the $9,000 per '
                                       'megawatt hour cap, wholesale-rate retail plans, and 20,000 MW of '
                                       'ordered load shed.'}],
 'source_citations': [{'video_id': 'K6YKwQ2rFuo',
                       'timestamp_seconds': 140,
                       'text': 'So about 60 65% of the power in Texas is generated from natural gas power '
                               'plants.',
                       'timestamp': 140,
                       'timestamp_label': '[00:02:20]',
                       'url': 'https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=140s',
                       'markdown': '[00:02:20](https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=140s)',
                       'channel': 'Energy Ego',
                       'author': 'Energy Ego',
                       'title': '10/30 Meeting 12/10/2026',
                       'tip': 'So about 60 65% of the power in Texas is generated from natural gas power '
                              'plants.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'K6YKwQ2rFuo',
                       'timestamp_seconds': 539,
                       'text': 'If you use a thousand kilowatt hours, customer pays their bill at one '
                               "penny per kilowatt hour, that's a $10 commission.",
                       'timestamp': 539,
                       'timestamp_label': '[00:08:59]',
                       'url': 'https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=539s',
                       'markdown': '[00:08:59](https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=539s)',
                       'channel': 'Energy Ego',
                       'author': 'Energy Ego',
                       'title': '10/30 Meeting 12/10/2026',
                       'tip': 'If you use a thousand kilowatt hours, customer pays their bill at one penny '
                              "per kilowatt hour, that's a $10 commission.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'K6YKwQ2rFuo',
                       'timestamp_seconds': 1146,
                       'text': 'Uh quite simply put instead of saying a penny per kilowatt hour on the '
                               'commercial side people like to talk in terms of mills uh 10 mills is equal '
                               'to one penny per kilowatt hour.',
                       'timestamp': 1146,
                       'timestamp_label': '[00:19:06]',
                       'url': 'https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=1146s',
                       'markdown': '[00:19:06](https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=1146s)',
                       'channel': 'Energy Ego',
                       'author': 'Energy Ego',
                       'title': '10/30 Meeting 12/10/2026',
                       'tip': 'Uh quite simply put instead of saying a penny per kilowatt hour on the '
                              'commercial side people like to talk in terms of mills uh 10 mills is equal '
                              'to one penny per kilowatt hour.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'K6YKwQ2rFuo',
                       'timestamp_seconds': 2226,
                       'text': 'Uh about 85% of the market is with TXU Reliant or one of their valuebased '
                               'brands.',
                       'timestamp': 2226,
                       'timestamp_label': '[00:37:06]',
                       'url': 'https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=2226s',
                       'markdown': '[00:37:06](https://www.youtube.com/watch?v=K6YKwQ2rFuo&t=2226s)',
                       'channel': 'Energy Ego',
                       'author': 'Energy Ego',
                       'title': '10/30 Meeting 12/10/2026',
                       'tip': 'Uh about 85% of the market is with TXU Reliant or one of their valuebased '
                              'brands.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'XI_jBuTAtB0',
                       'timestamp_seconds': 233,
                       'text': 'Urcot oversees the delivery of around 90% of all electricity used by '
                               'people and businesses in Texas serving over 26 million customers.',
                       'timestamp': 233,
                       'timestamp_label': '[00:03:53]',
                       'url': 'https://www.youtube.com/watch?v=XI_jBuTAtB0&t=233s',
                       'markdown': '[00:03:53](https://www.youtube.com/watch?v=XI_jBuTAtB0&t=233s)',
                       'channel': 'Modo Energy',
                       'author': 'Modo Energy',
                       'title': 'Texas Energy System 101 - The Energy Academy: ERCOT',
                       'tip': 'Urcot oversees the delivery of around 90% of all electricity used by people '
                              'and businesses in Texas serving over 26 million customers.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'XI_jBuTAtB0',
                       'timestamp_seconds': 672,
                       'text': 'As of early 2024 there are around 177,000 nodes in Urcot and just under '
                               '900 of these have a unique LMP and these nodes with a unique LMP are known '
                               'as settlement points.',
                       'timestamp': 672,
                       'timestamp_label': '[00:11:12]',
                       'url': 'https://www.youtube.com/watch?v=XI_jBuTAtB0&t=672s',
                       'markdown': '[00:11:12](https://www.youtube.com/watch?v=XI_jBuTAtB0&t=672s)',
                       'channel': 'Modo Energy',
                       'author': 'Modo Energy',
                       'title': 'Texas Energy System 101 - The Energy Academy: ERCOT',
                       'tip': 'As of early 2024 there are around 177,000 nodes in Urcot and just under 900 '
                              'of these have a unique LMP and these nodes with a unique LMP are known as '
                              'settlement points.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'XI_jBuTAtB0',
                       'timestamp_seconds': 1717,
                       'text': 'When system reserves fall below 7 gigawatts Urcot attaches a price adder '
                               'to all LMPs across the system based on the ORDC.',
                       'timestamp': 1717,
                       'timestamp_label': '[00:28:37]',
                       'url': 'https://www.youtube.com/watch?v=XI_jBuTAtB0&t=1717s',
                       'markdown': '[00:28:37](https://www.youtube.com/watch?v=XI_jBuTAtB0&t=1717s)',
                       'channel': 'Modo Energy',
                       'author': 'Modo Energy',
                       'title': 'Texas Energy System 101 - The Energy Academy: ERCOT',
                       'tip': 'When system reserves fall below 7 gigawatts Urcot attaches a price adder to '
                              'all LMPs across the system based on the ORDC.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'XI_jBuTAtB0',
                       'timestamp_seconds': 1554,
                       'text': 'Even though dispatch occurs every 5 minutes settlement actually happens on '
                               'a 15-minute basis.',
                       'timestamp': 1554,
                       'timestamp_label': '[00:25:54]',
                       'url': 'https://www.youtube.com/watch?v=XI_jBuTAtB0&t=1554s',
                       'markdown': '[00:25:54](https://www.youtube.com/watch?v=XI_jBuTAtB0&t=1554s)',
                       'channel': 'Modo Energy',
                       'author': 'Modo Energy',
                       'title': 'Texas Energy System 101 - The Energy Academy: ERCOT',
                       'tip': 'Even though dispatch occurs every 5 minutes settlement actually happens on '
                              'a 15-minute basis.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '08mwXICY4JM',
                       'timestamp_seconds': 749,
                       'text': 'That means if you put power on the grid, you get paid for it.',
                       'timestamp': 749,
                       'timestamp_label': '[00:12:29]',
                       'url': 'https://www.youtube.com/watch?v=08mwXICY4JM&t=749s',
                       'markdown': '[00:12:29](https://www.youtube.com/watch?v=08mwXICY4JM&t=749s)',
                       'channel': 'Practical Engineering',
                       'author': 'Practical Engineering',
                       'title': 'What Really Happened During the Texas Power Grid Outage?',
                       'tip': 'That means if you put power on the grid, you get paid for it.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '08mwXICY4JM',
                       'timestamp_seconds': 884,
                       'text': 'During the peak of the event, ERCOT ordered 20,000 MW of load to be shed '
                               'from the system.',
                       'timestamp': 884,
                       'timestamp_label': '[00:14:44]',
                       'url': 'https://www.youtube.com/watch?v=08mwXICY4JM&t=884s',
                       'markdown': '[00:14:44](https://www.youtube.com/watch?v=08mwXICY4JM&t=884s)',
                       'channel': 'Practical Engineering',
                       'author': 'Practical Engineering',
                       'title': 'What Really Happened During the Texas Power Grid Outage?',
                       'tip': 'During the peak of the event, ERCOT ordered 20,000 MW of load to be shed '
                              'from the system.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Ir2URby8K-8',
                       'timestamp_seconds': 65,
                       'text': "When there's a grid event, if the grid needs 50,000 kilowatt hours we will "
                               'call on our manufacturers to reduce that energy as a curtailment and we '
                               'deliver it to the grid during peak demand.',
                       'timestamp': 65,
                       'timestamp_label': '[00:01:05]',
                       'url': 'https://www.youtube.com/watch?v=Ir2URby8K-8&t=65s',
                       'markdown': '[00:01:05](https://www.youtube.com/watch?v=Ir2URby8K-8&t=65s)',
                       'channel': 'Green Energy Futures',
                       'author': 'Green Energy Futures',
                       'title': 'How Virtual Power Plants Will Change the Energy Sector Forever',
                       'tip': "When there's a grid event, if the grid needs 50,000 kilowatt hours we will "
                              'call on our manufacturers to reduce that energy as a curtailment and we '
                              'deliver it to the grid during peak demand.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Ir2URby8K-8',
                       'timestamp_seconds': 172,
                       'text': "But you can't just do this anywhere, you need policies that support "
                               'aggregators like uppi, deregulated markets and things like time of use '
                               'pricing.',
                       'timestamp': 172,
                       'timestamp_label': '[00:02:52]',
                       'url': 'https://www.youtube.com/watch?v=Ir2URby8K-8&t=172s',
                       'markdown': '[00:02:52](https://www.youtube.com/watch?v=Ir2URby8K-8&t=172s)',
                       'channel': 'Green Energy Futures',
                       'author': 'Green Energy Futures',
                       'title': 'How Virtual Power Plants Will Change the Energy Sector Forever',
                       'tip': "But you can't just do this anywhere, you need policies that support "
                              'aggregators like uppi, deregulated markets and things like time of use '
                              'pricing.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '6XpuBibev4A',
                       'timestamp_seconds': 145,
                       'text': 'Consumers get paid for both availability and activation.',
                       'timestamp': 145,
                       'timestamp_label': '[00:02:25]',
                       'url': 'https://www.youtube.com/watch?v=6XpuBibev4A&t=145s',
                       'markdown': '[00:02:25](https://www.youtube.com/watch?v=6XpuBibev4A&t=145s)',
                       'channel': 'Sympower',
                       'author': 'Sympower',
                       'title': 'What is Demand Response? | Sympower',
                       'tip': 'Consumers get paid for both availability and activation.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '6XpuBibev4A',
                       'timestamp_seconds': 106,
                       'text': 'We do use different terms, but the concept is really the same.',
                       'timestamp': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=6XpuBibev4A&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=6XpuBibev4A&t=106s)',
                       'channel': 'Sympower',
                       'author': 'Sympower',
                       'title': 'What is Demand Response? | Sympower',
                       'tip': 'We do use different terms, but the concept is really the same.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'egnYRsHh-2Q',
                       'timestamp_seconds': 20,
                       'text': 'Our demand response programs empower millions of individuals and '
                               'businesses to lower their energy costs when receiving SCE alerts to reduce '
                               'electricity use, or by allowing us to control their enrolled smart devices '
                               'when temperatures rise.',
                       'timestamp': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=egnYRsHh-2Q&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=egnYRsHh-2Q&t=20s)',
                       'channel': 'Southern California Edison',
                       'author': 'Southern California Edison',
                       'title': 'Demand Response Explained',
                       'tip': 'Our demand response programs empower millions of individuals and businesses '
                              'to lower their energy costs when receiving SCE alerts to reduce electricity '
                              'use, or by allowing us to control their enrolled smart devices when '
                              'temperatures rise.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'egnYRsHh-2Q',
                       'timestamp_seconds': 39,
                       'text': 'It lowers stress on the electricity grid during emergencies to help keep '
                               'the power on for everyone when the supply of electricity is limited.',
                       'timestamp': 39,
                       'timestamp_label': '[00:00:39]',
                       'url': 'https://www.youtube.com/watch?v=egnYRsHh-2Q&t=39s',
                       'markdown': '[00:00:39](https://www.youtube.com/watch?v=egnYRsHh-2Q&t=39s)',
                       'channel': 'Southern California Edison',
                       'author': 'Southern California Edison',
                       'title': 'Demand Response Explained',
                       'tip': 'It lowers stress on the electricity grid during emergencies to help keep '
                              'the power on for everyone when the supply of electricity is limited.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'f9jz9SzqmyU',
                       'timestamp_seconds': 1004,
                       'text': "I don't know if I can help you or not but if you get me your bills I can "
                               "submit it, we'll take a look, it's free and we'll find out if you're being "
                               'overcharged.',
                       'timestamp': 1004,
                       'timestamp_label': '[00:16:44]',
                       'url': 'https://www.youtube.com/watch?v=f9jz9SzqmyU&t=1004s',
                       'markdown': '[00:16:44](https://www.youtube.com/watch?v=f9jz9SzqmyU&t=1004s)',
                       'channel': 'BidPoint',
                       'author': 'BidPoint',
                       'title': 'Energy Broker Training | Stories of Success in Commercial Energy | '
                                'BidPoint',
                       'tip': "I don't know if I can help you or not but if you get me your bills I can "
                              "submit it, we'll take a look, it's free and we'll find out if you're being "
                              'overcharged.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'f9jz9SzqmyU',
                       'timestamp_seconds': 1567,
                       'text': "Well our 91% renewal rate, that's real life companies that have used this "
                               'over and over and over because what we do is incomparable out there.',
                       'timestamp': 1567,
                       'timestamp_label': '[00:26:07]',
                       'url': 'https://www.youtube.com/watch?v=f9jz9SzqmyU&t=1567s',
                       'markdown': '[00:26:07](https://www.youtube.com/watch?v=f9jz9SzqmyU&t=1567s)',
                       'channel': 'BidPoint',
                       'author': 'BidPoint',
                       'title': 'Energy Broker Training | Stories of Success in Commercial Energy | '
                                'BidPoint',
                       'tip': "Well our 91% renewal rate, that's real life companies that have used this "
                              'over and over and over because what we do is incomparable out there.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'GursQUgyeLI',
                       'timestamp_seconds': 2253,
                       'text': 'At every single moment, the total amount of electricity being generated '
                               'across the grid has to exactly match the total amount of electricity being '
                               'consumed.',
                       'timestamp': 2253,
                       'timestamp_label': '[00:37:33]',
                       'url': 'https://www.youtube.com/watch?v=GursQUgyeLI&t=2253s',
                       'markdown': '[00:37:33](https://www.youtube.com/watch?v=GursQUgyeLI&t=2253s)',
                       'channel': 'Cosmo Explains',
                       'author': 'Cosmo Explains',
                       'title': 'Every Confusing Thing About Power Grids Explained Slowly (For Sleep)',
                       'tip': 'At every single moment, the total amount of electricity being generated '
                              'across the grid has to exactly match the total amount of electricity being '
                              'consumed.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'GursQUgyeLI',
                       'timestamp_seconds': 7002,
                       'text': 'A virtual power plant in Southern California is coordinating 20,000 home '
                               'batteries, adjusting their charge and discharge in response to price '
                               'signals from the wholesale market.',
                       'timestamp': 7002,
                       'timestamp_label': '[01:56:42]',
                       'url': 'https://www.youtube.com/watch?v=GursQUgyeLI&t=7002s',
                       'markdown': '[01:56:42](https://www.youtube.com/watch?v=GursQUgyeLI&t=7002s)',
                       'channel': 'Cosmo Explains',
                       'author': 'Cosmo Explains',
                       'title': 'Every Confusing Thing About Power Grids Explained Slowly (For Sleep)',
                       'tip': 'A virtual power plant in Southern California is coordinating 20,000 home '
                              'batteries, adjusting their charge and discharge in response to price '
                              'signals from the wholesale market.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'NBXu6Z9Fw_M',
                       'timestamp_seconds': 842,
                       'text': "So, what you find is the batteries come on, and they're on the system from "
                               'zero to full output in half a second.',
                       'timestamp': 842,
                       'timestamp_label': '[00:14:02]',
                       'url': 'https://www.youtube.com/watch?v=NBXu6Z9Fw_M&t=842s',
                       'markdown': '[00:14:02](https://www.youtube.com/watch?v=NBXu6Z9Fw_M&t=842s)',
                       'channel': 'Tom Scott',
                       'author': 'Tom Scott',
                       'title': "It's getting harder to balance the power grid. Here's why.",
                       'tip': "So, what you find is the batteries come on, and they're on the system from "
                              'zero to full output in half a second.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'NBXu6Z9Fw_M',
                       'timestamp_seconds': 612,
                       'text': 'We plan for a 1 in 20 cold snap, along with a loss, a big loss of '
                               'infrastructure.',
                       'timestamp': 612,
                       'timestamp_label': '[00:10:12]',
                       'url': 'https://www.youtube.com/watch?v=NBXu6Z9Fw_M&t=612s',
                       'markdown': '[00:10:12](https://www.youtube.com/watch?v=NBXu6Z9Fw_M&t=612s)',
                       'channel': 'Tom Scott',
                       'author': 'Tom Scott',
                       'title': "It's getting harder to balance the power grid. Here's why.",
                       'tip': 'We plan for a 1 in 20 cold snap, along with a loss, a big loss of '
                              'infrastructure.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'KtQ9nt2ZeGM',
                       'timestamp_seconds': 1575,
                       'text': 'See, all a solar farm operator needs to do is sell their electricity for '
                               'slightly less than it costs a competing natural gas plant to make it.',
                       'timestamp': 1575,
                       'timestamp_label': '[00:26:15]',
                       'url': 'https://www.youtube.com/watch?v=KtQ9nt2ZeGM&t=1575s',
                       'markdown': '[00:26:15](https://www.youtube.com/watch?v=KtQ9nt2ZeGM&t=1575s)',
                       'channel': 'Technology Connections',
                       'author': 'Technology Connections',
                       'title': 'You are being misled about renewable energy technology.',
                       'tip': 'See, all a solar farm operator needs to do is sell their electricity for '
                              'slightly less than it costs a competing natural gas plant to make it.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'KtQ9nt2ZeGM',
                       'timestamp_seconds': 1157,
                       'text': 'This website sells pallets with 32 of these 500 watt panels for $5,600.',
                       'timestamp': 1157,
                       'timestamp_label': '[00:19:17]',
                       'url': 'https://www.youtube.com/watch?v=KtQ9nt2ZeGM&t=1157s',
                       'markdown': '[00:19:17](https://www.youtube.com/watch?v=KtQ9nt2ZeGM&t=1157s)',
                       'channel': 'Technology Connections',
                       'author': 'Technology Connections',
                       'title': 'You are being misled about renewable energy technology.',
                       'tip': 'This website sells pallets with 32 of these 500 watt panels for $5,600.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'GK2pZ_oVU1o',
                       'timestamp_seconds': 594,
                       'text': 'So the antenna array is at 12.5 ohms, and the transmission line is at 50.',
                       'timestamp': 594,
                       'timestamp_label': '[00:09:54]',
                       'url': 'https://www.youtube.com/watch?v=GK2pZ_oVU1o&t=594s',
                       'markdown': '[00:09:54](https://www.youtube.com/watch?v=GK2pZ_oVU1o&t=594s)',
                       'channel': 'Veritasium',
                       'author': 'Veritasium',
                       'title': 'The Scariest Chart in Electrical Engineering',
                       'tip': 'So the antenna array is at 12.5 ohms, and the transmission line is at 50.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'j2e2Gvex6QQ',
                       'timestamp_seconds': 1095,
                       'text': "You've never paid for electrons.",
                       'timestamp': 1095,
                       'timestamp_label': '[00:18:15]',
                       'url': 'https://www.youtube.com/watch?v=j2e2Gvex6QQ&t=1095s',
                       'markdown': '[00:18:15](https://www.youtube.com/watch?v=j2e2Gvex6QQ&t=1095s)',
                       'channel': 'Superluminal',
                       'author': 'Superluminal',
                       'title': 'Electricity (Finally) Explained in Depth',
                       'tip': "You've never paid for electrons.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Dhg5TE2BVno',
                       'timestamp_seconds': 996,
                       'text': 'So heat only runs uphill when something is paying to push it.',
                       'timestamp': 996,
                       'timestamp_label': '[00:16:36]',
                       'url': 'https://www.youtube.com/watch?v=Dhg5TE2BVno&t=996s',
                       'markdown': '[00:16:36](https://www.youtube.com/watch?v=Dhg5TE2BVno&t=996s)',
                       'channel': 'The Sleeping Physicist',
                       'author': 'The Sleeping Physicist',
                       'title': 'How Does Energy Actually Get Transfered?',
                       'tip': 'So heat only runs uphill when something is paying to push it.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'aeaQpuYPsy8',
                       'timestamp_seconds': 1026,
                       'text': "Carnot's crucial insight was to show that to make any heat engine more "
                               'efficient all you had to do was to increase the difference in temperature '
                               'between the heat source and the cooler surroundings, this idea has guided '
                               'engineers for 200 years.',
                       'timestamp': 1026,
                       'timestamp_label': '[00:17:06]',
                       'url': 'https://www.youtube.com/watch?v=aeaQpuYPsy8&t=1026s',
                       'markdown': '[00:17:06](https://www.youtube.com/watch?v=aeaQpuYPsy8&t=1026s)',
                       'channel': 'Spark',
                       'author': 'Spark',
                       'title': 'Professor Jim Al-Khalili Explains What Energy Really Is | Order And '
                                'Disorder | Spark',
                       'tip': "Carnot's crucial insight was to show that to make any heat engine more "
                              'efficient all you had to do was to increase the difference in temperature '
                              'between the heat source and the cooler surroundings, this idea has guided '
                              'engineers for 200 years.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'jzsObdPmM3E',
                       'timestamp_seconds': 20,
                       'text': 'At over $100 per kilowatt hour, a 1,000-pound EV battery pack costs '
                               'roughly $10,000, yet still trails gasoline by nearly 50 times.',
                       'timestamp': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=jzsObdPmM3E&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=jzsObdPmM3E&t=20s)',
                       'channel': 'EGG MAN',
                       'author': 'EGG MAN',
                       'title': 'Every Type of FUEL Ranked by ENERGY DENSITY',
                       'tip': 'At over $100 per kilowatt hour, a 1,000-pound EV battery pack costs roughly '
                              '$10,000, yet still trails gasoline by nearly 50 times.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'sKRMan192w4',
                       'timestamp_seconds': 957,
                       'text': 'Those things simply fade away when our energy, our time, our attention, '
                               'our money dries up from these false systems, see how fast they crumble.',
                       'timestamp': 957,
                       'timestamp_label': '[00:15:57]',
                       'url': 'https://www.youtube.com/watch?v=sKRMan192w4&t=957s',
                       'markdown': '[00:15:57](https://www.youtube.com/watch?v=sKRMan192w4&t=957s)',
                       'channel': 'EARTH1111',
                       'author': 'EARTH1111',
                       'title': 'DECEMBER ENERGY!  HUGE "5D" ASCENSION ENERGY WAVE slamming EARTH!  "GREAT '
                                'SOLAR FLASH"?  - EARTH1111',
                       'tip': 'Those things simply fade away when our energy, our time, our attention, our '
                              'money dries up from these false systems, see how fast they crumble.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
