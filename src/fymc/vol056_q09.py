from __future__ import annotations

CHAPTER_9 = {'id': 'Q9',
 'chapter_id': 'Q9',
 'chapter_number': 9,
 'question_number': 9,
 'slug': 'virtual-power-plants-and-distributed-resource-aggregation',
 'question_prompt': 'What is a virtual power plant, how do homeowners get paid for enrolling batteries, '
                    'and what are the catches?',
 'kicker': 'Q9 / THE BIG MONEY PLAYBOOKS',
 'title': 'Virtual Power Plants and Distributed Resource Aggregation',
 'subtitle': 'Aggregating batteries, solar and EVs, VPP enrollment economics, Texas fixed-rate backup '
             'power offers, battery rebate dynamics, and lessons from participating in a VPP',
 'layout_template': 'tool_resource_directory',
 'reading_time_minutes': 15,
 'executive_summary': 'A household battery can serve its owner at sunset and still be available to a '
                      'virtual power plant. Solar Choice puts the distinction in the participation '
                      'agreement: the owner keeps the battery and authorizes an operator to manage an '
                      'agreed portion. Software can tell it to charge, hold energy or discharge alongside '
                      'other participating batteries. AGL advertises a signup credit for an eligible '
                      'battery, event credits when it uses the battery and ongoing credits for staying '
                      'connected. Finn Peacock’s experience shows why a participant needs to inspect both '
                      'directions of an event. His app showed AGL charging his battery from the grid '
                      'before sunset, then exporting little or none of that energy. Peacock paid for the '
                      'charge; AGL did not explain the dispatch. [Solar Choice — cfa3Po4GejU @ 00:01:09] '
                      '[AGL Energy — oNCccLBhfVI @ 00:00:18] [SolarQuotes — xCYDRlpPITE @ 00:02:26]',
 'key_metrics': [{'label': 'Trading advisory horizon',
                  'metric': 'Trading advisory horizon',
                  'value': '24 hours',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "The Singapore project's dashboard shows the services ahead for participating "
                             'assets.',
                  'source': '[Energy Research Institute at NTU — cD9aqekDqng @ 00:03:33]'},
                 {'label': 'Eligible battery signup credit',
                  'metric': 'Eligible battery signup credit',
                  'value': '$200',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'AGL advertises a bonus credit for joining with an eligible battery, separate '
                             'from event and connection credits.',
                  'source': '[AGL Energy — oNCccLBhfVI @ 00:00:18]'},
                 {'label': 'Grid energy charged under AGL control',
                  'metric': 'Grid energy charged under AGL control',
                  'value': '26.1 kilowatt hours',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Finn Peacock reads the cumulative grid charging recorded by his app across '
                             'four years of participation.',
                  'source': '[SolarQuotes — xCYDRlpPITE @ 00:00:54]'},
                 {'label': 'Grid energy discharged under AGL control',
                  'metric': 'Grid energy discharged under AGL control',
                  'value': '32.9 kilowatt hours',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Peacock reports exports separately from grid charging for the same four '
                             'years.',
                  'source': '[SolarQuotes — xCYDRlpPITE @ 00:00:54]'}],
 'sections': [{'title': 'The Practitioner Consensus',
               'paragraphs': ['What makes distributed equipment a power plant is the ability to call on it '
                              'together. The Energy Research Institute at NTU includes solar generators, '
                              'storage, gas generators and building loads in the portfolio. The assets can '
                              'be at residential, commercial and industrial sites; it is the combined '
                              'portfolio that participates as a plant, including in markets for frequency '
                              'regulation and reserve. [Energy Research Institute at NTU — cD9aqekDqng @ '
                              '00:00:25] EV Zone draws a useful distinction between producing electricity '
                              'and controlling when it is used. Electricity still comes from sources such '
                              'as rooftop solar, wind, hydro and traditional stations. What the software '
                              'decides is whether connected batteries and vehicles should charge, '
                              'discharge or stay idle. [EV Zone — MxvtXUuZmEA @ 00:03:41] CPower puts the '
                              'same distinction to work with large energy users. On a signal from the grid '
                              'operator it can ask customers to reduce demand, rather than ask a generator '
                              'to increase output. A business can turn down lighting, adjust its HVAC '
                              'system, pause nonessential operations or shift demand to distributed '
                              'generation. The customer earns an incentive for responding; exporting '
                              'electricity from a battery is not the only way to participate. [CPower '
                              'Energy — PPD8Nq2Oxw4 @ 00:01:17]',
                              'At home, the starting point is what the battery would do for the household '
                              'without a call from the operator. Solar Choice follows rooftop production '
                              'at midday: the panels produce more electricity than the home needs and the '
                              'surplus charges the garage battery. Toward sunset, production falls as '
                              'household use increases. Energy held in the battery can now supply the home '
                              'instead of the owner buying electricity from the grid. Joining a VPP adds '
                              'permission for an operator to manage an agreed portion of that battery; it '
                              'does not transfer ownership. The operator may be a retailer, a battery '
                              'company or a specialist platform. [Solar Choice — cfa3Po4GejU @ 00:00:54] '
                              'Solar Victoria explains why the time of discharge matters beyond the house. '
                              'Demand can fall as people go out and rise on a cold winter night, while '
                              'supply also changes. Sharing stored energy gives the network another way to '
                              'meet that demand. [Solar Victoria — ExbNHmKT2Ng @ 00:00:38] AGL describes '
                              'the corresponding instruction on a hot summer evening: residents return and '
                              'turn on air conditioning, and the platform directs participating batteries '
                              'to release stored energy to the grid. [AGL Energy — oNCccLBhfVI @ 00:00:48]',
                              'Having energy in storage and having permission to use it are different '
                              'conditions. Solar Choice says programs differ in how often the operator may '
                              'use the battery, how much control the owner gives up and what the owner '
                              'receives in return. The internet connection lets the operator issue an '
                              'instruction; the agreement determines what portion of the battery it can '
                              'manage. [Solar Choice — cfa3Po4GejU @ 00:00:36] For a parked vehicle, EV '
                              "Zone describes the limit in terms of the driver's next trip. The owner "
                              'specifies when the vehicle must be ready and the minimum charge it must '
                              'retain. Charging can absorb surplus renewable power, but supplying the home '
                              'or grid from the vehicle requires bidirectional capability. Not every '
                              'vehicle supports it, and a compatible charger and internet connection are '
                              'usually needed. [EV Zone — MxvtXUuZmEA @ 00:10:16] SolarQuotes identifies a '
                              'similar constraint for stationary storage in Australia: the operator may '
                              'want to discharge precisely when the household wants its stored '
                              'electricity. Its example of a larger battery reserves 20kWh for private use '
                              'while leaving 10–20kWh available. Technical compatibility and the capacity '
                              'left for the household both matter to that decision. [SolarQuotes — '
                              'oXknxKsr_po @ 00:03:11]'],
               'table': {'caption': 'What the operator can coordinate, and what stays with the participant '
                                    '[Solar Choice — cfa3Po4GejU @ 00:00:19]',
                         'headers': ['Resource or operating condition',
                                     'How it contributes',
                                     'Expert Source'],
                         'rows': [['Generation and loads distributed across different types of sites',
                                   'The portfolio participates as a plant in grid service markets.',
                                   '[Energy Research Institute at NTU — cD9aqekDqng @ 00:00:25]'],
                                  ['Surplus solar generation at a home around midday',
                                   'The garage battery stores what the household cannot use then.',
                                   '[Solar Choice — cfa3Po4GejU @ 00:00:54]'],
                                  ['Stored electricity available when residents return on hot evenings',
                                   'AGL can direct the battery to share energy with the grid.',
                                   '[AGL Energy — oNCccLBhfVI @ 00:00:48]'],
                                  ['Flexible electricity demand in commercial and industrial operations',
                                   'Customers can pause nonessential work rather than export stored power.',
                                   '[CPower Energy — PPD8Nq2Oxw4 @ 00:01:17]'],
                                  ['A parked vehicle whose owner needs it ready for travel',
                                   'The owner sets a readiness time and minimum battery charge.',
                                   '[EV Zone — MxvtXUuZmEA @ 00:09:10]'],
                                  ['Battery capacity the owner wants to keep for home use',
                                   'A larger battery can leave capacity available after reserving '
                                   'household energy.',
                                   '[SolarQuotes — oXknxKsr_po @ 00:03:11]']]}},
              {'title': 'Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['In Singapore, the dispatch decision starts with a forecast for each kind of '
                              'uncertainty: how much solar generation to expect, what buildings will '
                              'demand and what electricity will cost. The Energy Research Institute at NTU '
                              'uses sky cameras and weather sensors for local solar forecasts and varies '
                              'the forecasting parameters according to how far ahead it needs to look. The '
                              'optimization then computes a future dispatch for each asset. [Energy '
                              'Research Institute at NTU — cD9aqekDqng @ 00:02:17] For storage, buying '
                              'electricity to charge when prices are low and selling when they are high is '
                              'only part of the decision. The trading advisory dashboard lays out the next '
                              '24 hours of services in tables, charts and heat maps. A frequency '
                              'regulation bid depends on both the price profile and the charge in storage. '
                              '[Energy Research Institute at NTU — cD9aqekDqng @ 00:03:33] LeRenzo Malcom '
                              'and Mario Flores of Enpal distinguish a day-ahead commitment from an '
                              'intraday dispatch. Their intraday example calls for 1 MW for 15 minutes: '
                              'the instruction across the fleet becomes 1 kW from each of 1,000 homes. The '
                              'market commitment describes the combined output; the household instruction '
                              'describes the individual contribution. [CNCF [Cloud Native Computing '
                              'Foundation] — 95cFjYJS4ek @ 00:16:18] [VPP Texas - Home Backup Power — '
                              'vOGV1Up5vZ4 @ 00:03:12] [Business Broker Growth — FeaYc6JijTo @ 00:59:33]',
                              "At the device end of Enpal's system, the home energy management system "
                              'controls the inverter, battery, heat pump, panels, wall box and smart-meter '
                              'gateway. Malcom and Flores describe an EMQX message broker and a Dapr actor '
                              'for each home that caches its state. [CNCF [Cloud Native Computing '
                              'Foundation] — 95cFjYJS4ek @ 00:18:12] Their processing tools include Spark '
                              'streaming and Databricks, with DataDog and Grafana for monitoring. [CNCF '
                              '[Cloud Native Computing Foundation] — 95cFjYJS4ek @ 00:19:47] EV Zone '
                              'explains what the state of a device means for dispatch. A platform needs '
                              "the battery charge and available power, as well as the owner's charging "
                              'preferences. It also follows prices, weather and local grid conditions. In '
                              'its example, the platform anticipates high solar production and directs '
                              'batteries and vehicles to charge. When evening demand rises it can slow '
                              'charging; where the equipment supports discharge it can instead supply '
                              'electricity to homes or the grid. [EV Zone — MxvtXUuZmEA @ 00:06:29] For '
                              'Enpal, sending an instruction does not settle the market commitment. '
                              'Delivery is metered, and delivering less than committed incurs what the '
                              'speakers describe as an expensive imbalance fee. [CNCF [Cloud Native '
                              'Computing Foundation] — 95cFjYJS4ek @ 00:28:16]',
                              "On the participant's side, AGL distinguishes the credit for joining from "
                              'the credit for being available and the credit for actual battery use. It '
                              'advertises a $200 signup bonus credit with an eligible battery, quarterly '
                              'credits for staying connected and further bill credits during VPP events. '
                              "Its app lets the owner track events and see the battery's contribution to "
                              'savings on AGL bills. [AGL Energy — oNCccLBhfVI @ 00:00:33] Finn Peacock '
                              'used his app to inspect what AGL actually did with his Powerwall. On 17 May '
                              'it charged 11.1 kilowatt hours from the grid just before sunset, almost '
                              'filling the battery. The discharge trace showed very little going back. '
                              'Another charge delivered 5.7 kilowatt hours and none went back; the point '
                              'was not simply how often AGL called on the battery but which way the energy '
                              'went. [SolarQuotes — xCYDRlpPITE @ 00:01:51] Peacock paid for that '
                              'charging. He suspected AGL wanted energy ready in case it needed it, but '
                              'when he asked, AGL did not explain. For someone comparing a newer offer, '
                              'his test was to consider the cost if that pattern recurred every winter '
                              'night rather than relying on how infrequently it happened to him. '
                              '[SolarQuotes — xCYDRlpPITE @ 00:02:51]'],
               'table': {'caption': 'Dispatch decisions from forecast to household event review [Energy '
                                    'Research Institute at NTU — cD9aqekDqng @ 00:02:57] [SolarQuotes — '
                                    'xCYDRlpPITE @ 00:01:51] [VPP Texas - Home Backup Power — vOGV1Up5vZ4 '
                                    '@ 00:03:12] [NRG Energy — SgGmR9FAUDM @ 00:02:02]',
                         'headers': ['Decision facing the operator or owner',
                                     'Tool, quantity or observed result',
                                     'Expert Source'],
                         'rows': [['Estimate solar generation where the assets will actually operate',
                                   'Sky cameras and weather sensors support localized solar forecasting.',
                                   '[Energy Research Institute at NTU — cD9aqekDqng @ 00:02:17]'],
                                  ['Decide whether to bid storage into frequency regulation',
                                   'Use the price profile together with the charge in storage.',
                                   '[Energy Research Institute at NTU — cD9aqekDqng @ 00:03:52]'],
                                  ['Allocate an intraday commitment across the participating homes',
                                   'Enpal illustrates 1 MW for 15 minutes with 1,000 homes contributing 1 '
                                   'kW each.',
                                   '[CNCF [Cloud Native Computing Foundation] — 95cFjYJS4ek @ 00:16:18]'],
                                  ['Distinguish joining the program from remaining available for dispatch',
                                   'AGL advertises a $200 eligible-battery signup credit and ongoing '
                                   'quarterly connection credits.',
                                   '[AGL Energy — oNCccLBhfVI @ 00:00:18]'],
                                  ['Check how much energy actually returned after a grid charge',
                                   'Peacock observed little discharge after the 11.1 kilowatt hours '
                                   'charged before sunset.',
                                   '[SolarQuotes — xCYDRlpPITE @ 00:01:51]'],
                                  ["Check whether delivery matched the fleet's market commitment",
                                   'Metered underdelivery exposes the operator to an expensive imbalance '
                                   'fee.',
                                   '[CNCF [Cloud Native Computing Foundation] — 95cFjYJS4ek @ 00:28:16]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Read the agreement against the battery trace',
                           'body': 'Peacock could see when AGL charged his battery, how much went in and '
                                   'how little came back out. That visibility mattered because he paid for '
                                   'the grid charge. [SolarQuotes — xCYDRlpPITE @ 00:02:26]',
                           'items': ['Compare the portion under operator control, permitted frequency of '
                                     'use and reward structure across programs. [Solar Choice — '
                                     'cfa3Po4GejU @ 00:00:36]',
                                     'Look at the discharge trace after a pre-sunset charge rather than '
                                     'treating the charge itself as an export. [SolarQuotes — xCYDRlpPITE '
                                     '@ 00:01:51]',
                                     'Read the conditions for changes to feed-in and usage tariffs; '
                                     "Peacock's daily charge also increased. [SolarQuotes — xCYDRlpPITE @ "
                                     '00:04:51]',
                                     'Consider future imports: after buying electric cars, Peacock wanted '
                                     "another retailer's overnight charging plan but remained tied to AGL. "
                                     '[SolarQuotes — xCYDRlpPITE @ 00:05:46]']},
               'sop_steps': [{'step': 1,
                              'title': 'Establish dispatch authority',
                              'action': 'Identify the battery portion available to the operator.',
                              'detail': 'Compare the control surrendered and how often the program can use '
                                        'the battery while the owner continues household use. [Solar '
                                        'Choice — cfa3Po4GejU @ 00:00:36]'},
                             {'step': 2,
                              'title': 'Forecast available energy',
                              'action': 'Estimate solar production, building demand and electricity '
                                        'prices.',
                              'detail': 'Use local sky cameras and weather sensors for the solar forecast; '
                                        'select forecasting parameters according to the look-ahead '
                                        'interval. [Energy Research Institute at NTU — cD9aqekDqng @ '
                                        '00:02:36]'},
                             {'step': 3,
                              'title': 'Choose the storage service',
                              'action': 'Schedule each asset and evaluate the frequency regulation bid.',
                              'detail': 'Read the next 24 hours of services on the advisory dashboard and '
                                        'assess bids against price profiles and storage charge. [Energy '
                                        'Research Institute at NTU — cD9aqekDqng @ 00:03:33]'},
                             {'step': 4,
                              'title': 'Check delivered output',
                              'action': 'Compare the metered delivery with the market commitment.',
                              'detail': 'Enpal reports an expensive imbalance fee when measured delivery '
                                        'falls short of the commitment. [CNCF [Cloud Native Computing '
                                        'Foundation] — 95cFjYJS4ek @ 00:28:16] [Your Energy Answers — '
                                        'gSXfzAjYBYk @ 00:11:22]'}]},
              {'title': '3. Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Who decides whether stored energy is spare? Solar Choice describes an '
                              'agreement covering a portion of the battery: the owner keeps using the '
                              'battery at home, while an electricity retailer, battery company or '
                              'specialist platform can manage the agreed portion. Its comparison starts '
                              'with how often the operator can use the battery, how much control the owner '
                              'gives up and what the owner receives in return. [Solar Choice — cfa3Po4GejU '
                              '@ 00:00:36] AGL offers to make the decisions for the household. It '
                              'distinguishes credits for VPP events from quarterly credits for staying '
                              'connected with an eligible battery. In its summer example, people arrive '
                              'home and turn on air conditioning; AGL instructs batteries to share stored '
                              'energy with the grid. [AGL Energy — oNCccLBhfVI @ 00:00:48] Finn Peacock '
                              'describes a different bargain at Amber Electric. He does not count it as a '
                              'VPP because the owner retains control, but that control comes with exposure '
                              'to wholesale prices. A spike can reward an owner exporting electricity or '
                              'catch an owner with a flat battery who needs to buy it. Peacock recommends '
                              'that approach to advanced users who enjoy daily monitoring, not to someone '
                              'who wants to leave dispatch to the retailer. [SolarQuotes — oXknxKsr_po @ '
                              '00:05:17]',
                              "A grid operator's request need not mean drawing electricity out of a "
                              'household battery. CPower brings large energy users together with '
                              'distributed energy partners, optimizes their loads and responds to signals '
                              'from the grid operator by asking customers to reduce demand. What changes '
                              'at the site can be quite specific: staff can reduce lighting, adjust HVAC, '
                              'pause non-essential operations or shift demand to distributed generation. '
                              'The customer earns an incentive for that response. [CPower Energy — '
                              'PPD8Nq2Oxw4 @ 00:01:17] The Singapore project at NTU starts its dispatch '
                              'decisions with forecasts of solar generation, building demand and '
                              'electricity prices. Sky cameras and weather sensors supply local '
                              'information for the solar forecast; the researchers vary forecast '
                              'parameters according to how far ahead they are looking and compute the '
                              'future dispatch of each asset. [Energy Research Institute at NTU — '
                              'cD9aqekDqng @ 00:02:36] Storage can charge when electricity is cheap and '
                              'sell when it is expensive, but energy trading is not its only use. The '
                              'trading dashboard shows services for the next 24 hours; a '
                              'frequency-regulation bid depends on the price profile and the charge in '
                              'storage. Where CPower describes which operations a customer can change, NTU '
                              'describes which service a battery can offer. [Energy Research Institute at '
                              'NTU — cD9aqekDqng @ 00:03:52]',
                              'EV Zone describes participation as generally voluntary. In its EV example '
                              'the owner specifies when the car must be ready and the minimum charge it '
                              'must retain. A parked car can store surplus renewable electricity and, with '
                              'bidirectional charging, supply the home or grid. The owner still decides '
                              'what charge is needed for driving. [EV Zone — MxvtXUuZmEA @ 00:09:10] Not '
                              'every EV can supply power this way; compatible charging equipment and an '
                              'internet connection are usually needed. [EV Zone — MxvtXUuZmEA @ 00:10:16] '
                              "Ethan Lambert would attach a grid obligation to Australia's battery rebate. "
                              'His own battery charged from the grid in response to storm and blackout '
                              'warnings. He welcomes that protection for his household but asks what '
                              'happens to the grid if hundreds of thousands of batteries receive the '
                              'warning and charge together. [Your Energy Answers — gSXfzAjYBYk @ 00:10:27] '
                              'Lambert proposes requiring rebate recipients to participate in a VPP, as he '
                              'says Western Australia already does. He acknowledges the proposal is '
                              'unpopular. His alternatives concern who receives the rebate and how quickly '
                              'it declines: means-test it rather than treat a millionaire and a nurse '
                              'alike, or reduce it more frequently with enough notice for installers to '
                              'adjust. [Your Energy Answers — gSXfzAjYBYk @ 00:11:22]'],
               'table': {'caption': 'Alternative dispatch arrangements: who acts, and on what terms',
                         'headers': ['Operating choice',
                                     'What the arrangement asks of the participant',
                                     'Expert Source'],
                         'rows': [['Give the operator access to an agreed portion',
                                   'Compare frequency of use, control surrendered and rewards across '
                                   'programs.',
                                   '[Solar Choice — cfa3Po4GejU @ 00:00:36]'],
                                  ['Stay connected even between calls on the battery',
                                   'AGL distinguishes quarterly connection credits from credits during VPP '
                                   'events.',
                                   '[AGL Energy — oNCccLBhfVI @ 00:00:18]'],
                                  ['Retain dispatch control rather than delegate it',
                                   'Amber customers face wholesale prices even when their battery is flat.',
                                   '[SolarQuotes — oXknxKsr_po @ 00:05:17]'],
                                  ['Answer a grid signal by reducing site demand',
                                   'Adjust HVAC or pause non-essential operations instead of drawing as '
                                   'much power.',
                                   '[CPower Energy — PPD8Nq2Oxw4 @ 00:01:17]'],
                                  ["Bid storage into Singapore's frequency-regulation market",
                                   'Consider the price profile alongside the charge available in storage.',
                                   '[Energy Research Institute at NTU — cD9aqekDqng @ 00:03:52]'],
                                  ['Tie battery rebate eligibility to participation in dispatch',
                                   'Lambert proposes a VPP obligation and identifies Western Australia as '
                                   'the precedent.',
                                   '[Your Energy Answers — gSXfzAjYBYk @ 00:10:59]']]}},
              {'title': '4. Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ["Peacock's surprise was not how much energy AGL took but how much it put in "
                              'and left there. His app showed just 26.1 kilowatt hours charged from the '
                              'grid and 32.9 kilowatt hours discharged to the grid across four years. The '
                              'activity was concentrated in the last three weeks. [SolarQuotes — '
                              'xCYDRlpPITE @ 00:00:54] On 17 May, just before sunset, AGL charged 11.1 '
                              'kilowatt hours, nearly filling the battery, then discharged very little. In '
                              'another pre-sundown event it charged 5.7 kilowatt hours and used none. '
                              'Peacock asked AGL why. His best guess was that it wanted energy ready in '
                              'case it needed to call on the battery; AGL did not explain the decision. '
                              '[SolarQuotes — xCYDRlpPITE @ 00:02:10] What he did know was who paid for '
                              'the charge: he did. His suggested economics check was to price the same '
                              'behavior if it happened every night, or every winter night, rather than '
                              'assume that infrequent use would continue. [SolarQuotes — xCYDRlpPITE @ '
                              '00:02:51] AGL describes its app as a way to see each event and its '
                              'contribution to bill savings. Peacock used that visibility to look at both '
                              'directions of flow, including grid energy bought for a discharge that '
                              'barely happened. [AGL Energy — oNCccLBhfVI @ 00:01:03]',
                              'A battery agreement can outlast the consumption pattern that made the '
                              'opening offer attractive. Peacock exported considerable solar electricity, '
                              'so he noticed the effect on his bill when AGL halved his feed-in tariff. He '
                              'had not read the extensive conditions and conceded that he probably missed '
                              'an email. He could restore the original plan on the website, but had '
                              'assumed the initial rates would last for the term. His usage tariff and '
                              'daily charge also rose, and the cost of leaving made switching retailers '
                              'unattractive. [SolarQuotes — xCYDRlpPITE @ 00:04:36] The import price had '
                              'mattered little when his efficient house, solar system and Powerwall left '
                              'him buying very little grid electricity. Two years after getting the '
                              'battery he bought two electric cars. He then imported much more power and '
                              'wanted the cheap overnight charging other retailers offered, but his AGL '
                              'commitment still had another year to run. [SolarQuotes — xCYDRlpPITE @ '
                              '00:05:46] Wright describes a different household balance: his rear-roof '
                              'panels supply the house, unused generation enters his Tesla battery, and '
                              'stored electricity goes back to the grid. He reports that generation '
                              'exceeds household use and his monthly electrical bill is at or near zero. '
                              'His account concerns what his own system produces relative to what his '
                              'household uses. [NBC News — wt5FOX5L7G0 @ 00:01:04]',
                              'A battery ready to answer a short call is not necessarily a battery that '
                              'can carry a home through an outage. David of VPP Texas describes backup for '
                              'Houston households in terms of the loads they keep running: lights, Wi-Fi, '
                              'refrigerators, freezers and air conditioning, rather than laundry or the '
                              'pool during a hurricane. He says the batteries drain in about a day and a '
                              'half; his account of continued backup depends on solar refilling them with '
                              'sun every two to three days. [VPP Texas - Home Backup Power — vOGV1Up5vZ4 @ '
                              '00:07:03] His engineers review prior usage, solar output and battery '
                              'capacity rather than promise that the house can operate fully off grid. '
                              '[VPP Texas - Home Backup Power — vOGV1Up5vZ4 @ 00:14:20] On a fleet, '
                              'LeRenzo Malcom and Mario Flores describe a separate consequence when the '
                              'electricity delivered falls short of the commitment: underdelivery is '
                              'metered and incurs an expensive imbalance fee. [CNCF [Cloud Native '
                              'Computing Foundation] — 95cFjYJS4ek @ 00:28:16] Speed and endurance are '
                              'different limits in their account. Batteries can respond quickly, but the '
                              'speakers say a renewable drought lasting about 100 hours still needs fossil '
                              'backup. That is a limit on sustained supply, not a claim that the batteries '
                              'are slow to respond. [CNCF [Cloud Native Computing Foundation] — '
                              '95cFjYJS4ek @ 00:26:00] [CNCF (Cloud Native Computing Foundation) — '
                              '95cFjYJS4ek @ 00:27:59] [NRG Energy — SgGmR9FAUDM @ 00:02:02]'],
               'table': {'caption': 'What exposed the shortfall in each operating case [NRG Energy — '
                                    'SgGmR9FAUDM @ 00:03:27]',
                         'headers': ['Failure mode',
                                     'Observed consequence or operating limit',
                                     'Expert Source'],
                         'rows': [['Grid charging before sunset without a matching discharge',
                                   'Peacock paid for imported energy that AGL often barely used.',
                                   '[SolarQuotes — xCYDRlpPITE @ 00:02:26]'],
                                  ['Counting on the initial feed-in tariff to continue',
                                   'The reduction mattered because Peacock exported considerable solar '
                                   'energy.',
                                   '[SolarQuotes — xCYDRlpPITE @ 00:04:08]'],
                                  ['Buying electric cars while committed to a retailer',
                                   'Peacock could not take competing offers for cheap overnight charging.',
                                   '[SolarQuotes — xCYDRlpPITE @ 00:05:46]'],
                                  ['Dispatching stored power when the household also needs it',
                                   "Peacock bought replacement electricity under Tesla's plan and "
                                   'eventually left.',
                                   '[SolarQuotes — oXknxKsr_po @ 00:04:08]'],
                                  ['Expecting sustained backup without enough sun to recharge',
                                   "David's Houston backup example depends on sunshine returning to "
                                   'replenish storage.',
                                   '[VPP Texas - Home Backup Power — vOGV1Up5vZ4 @ 00:07:03]'],
                                  ['Delivering less energy than the fleet has committed',
                                   'The measured shortfall exposes the operator to an expensive imbalance '
                                   'fee.',
                                   '[CNCF [Cloud Native Computing Foundation] — 95cFjYJS4ek @ 00:28:16]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Check what the household gives up when the operator dispatches',
                           'body': "Compare the operator's access with the household's own need for stored "
                                   'energy. Peacock found that the operator and the household often wanted '
                                   'it at the same time. [SolarQuotes — oXknxKsr_po @ 00:03:11]',
                           'items': ['A charge command can cost the owner money even when the operator '
                                     'subsequently discharges very little. [SolarQuotes — xCYDRlpPITE @ '
                                     '00:02:26]',
                                     'An opening tariff can change while the cost of leaving still ties '
                                     'the household to the retailer. [SolarQuotes — xCYDRlpPITE @ '
                                     '00:04:36]',
                                     'A plan chosen for an attractive daytime rate can become less '
                                     'attractive after a price increase, as Peacock found with Tesla. '
                                     '[SolarQuotes — oXknxKsr_po @ 00:04:08]',
                                     'Keeping control under Amber also leaves the owner exposed to buying '
                                     'at a wholesale price spike with a flat battery. [SolarQuotes — '
                                     'oXknxKsr_po @ 00:05:17]']}}],
 'pull_quote': "“so if you're doing your maths on the rates that they're offering you initially that may "
               'not work for the lifetime of the vpp plan.” [SolarQuotes — xCYDRlpPITE @ 00:05:06]',
 'diagram_id': 'diag-05',
 'action_checklist': ['Check technical compatibility before comparing what the programs pay. [SolarQuotes '
                      '— oXknxKsr_po @ 00:02:56]',
                      'Compare how often each program can use the battery, how much control it takes and '
                      'how it rewards participation. [Solar Choice — cfa3Po4GejU @ 00:00:36]',
                      'Inspect charging and discharging in the app; check how much of a pre-sundown grid '
                      'charge the operator actually used. [SolarQuotes — xCYDRlpPITE @ 00:01:51]',
                      'Price unwanted grid charging as a nightly or winter-night event before relying on '
                      'the upfront saving. [SolarQuotes — xCYDRlpPITE @ 00:02:51]',
                      'Read the conditions for changes to feed-in and usage tariffs and check the cost of '
                      'leaving. [SolarQuotes — xCYDRlpPITE @ 00:04:36]',
                      'Consider whether an electric car would increase imports and make access to another '
                      "retailer's overnight plan important. [SolarQuotes — xCYDRlpPITE @ 00:05:46]"],
 'statutory_citations': [{'title': 'Energy Research Institute at NTU - Virtual Power Plant [00:00:25]',
                          'url': 'https://www.youtube.com/watch?v=cD9aqekDqng&t=25s',
                          'relevance': 'Primary practitioner testimony on how a portfolio of energy assets '
                                       'operates as a single plant. [Energy Research Institute at NTU — '
                                       'cD9aqekDqng @ 00:00:25]'},
                         {'title': 'CPower Energy - What Is a Virtual Power Plant? Learn from CPower, the '
                                   'Leading VPP Platform [00:01:17]',
                          'url': 'https://www.youtube.com/watch?v=PPD8Nq2Oxw4&t=77s',
                          'relevance': 'Primary practitioner testimony on reducing grid demand by '
                                       'adjusting lighting and HVAC, pausing non-essential operations, or '
                                       'shifting demand to distributed generation. [CPower Energy — '
                                       'PPD8Nq2Oxw4 @ 00:01:17]'},
                         {'title': 'SolarQuotes - 3 Things I Learned Participating In A VPP - Virtual '
                                   'Power Plant [00:05:06]',
                          'url': 'https://www.youtube.com/watch?v=xCYDRlpPITE&t=306s',
                          'relevance': 'Primary practitioner testimony from Finn Peacock on why the rates '
                                       'offered at signup may not hold for the life of a VPP plan. '
                                       '[SolarQuotes — xCYDRlpPITE @ 00:05:06]'}],
 'source_citations': [{'video_id': 'cD9aqekDqng',
                       'timestamp_seconds': 25,
                       'text': 'This portfolio of energy assets combined into a single entity operates '
                               'like a conventional power plant.',
                       'timestamp': 25,
                       'timestamp_label': '[00:00:25]',
                       'url': 'https://www.youtube.com/watch?v=cD9aqekDqng&t=25s',
                       'markdown': '[00:00:25](https://www.youtube.com/watch?v=cD9aqekDqng&t=25s)',
                       'channel': 'Energy Research Institute at NTU',
                       'author': 'Energy Research Institute at NTU',
                       'title': 'Virtual Power Plant',
                       'tip': 'This portfolio of energy assets combined into a single entity operates like '
                              'a conventional power plant.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '95cFjYJS4ek',
                       'timestamp_seconds': 2723,
                       'text': 'It is entirely based on sensor data right now.',
                       'timestamp': 2723,
                       'timestamp_label': '[00:45:23]',
                       'url': 'https://www.youtube.com/watch?v=95cFjYJS4ek&t=2723s',
                       'markdown': '[00:45:23](https://www.youtube.com/watch?v=95cFjYJS4ek&t=2723s)',
                       'channel': 'CNCF [Cloud Native Computing Foundation]',
                       'author': 'CNCF [Cloud Native Computing Foundation]',
                       'title': 'Virtual Power Plants (VPP): How They Work and What They Are - LeRenzo '
                                'Malcom & Mario Flores, Enpal',
                       'tip': 'It is entirely based on sensor data right now.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ExbNHmKT2Ng',
                       'timestamp_seconds': 20,
                       'text': 'And households will be able to make the most of the energy they generate – '
                               'reducing energy bills for everyone.',
                       'timestamp': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=ExbNHmKT2Ng&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=ExbNHmKT2Ng&t=20s)',
                       'channel': 'Solar Victoria',
                       'author': 'Solar Victoria',
                       'title': 'What is a Virtual Power Plant (VPP)? | Solar Victoria',
                       'tip': 'And households will be able to make the most of the energy they generate – '
                              'reducing energy bills for everyone.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'xCYDRlpPITE',
                       'timestamp_seconds': 306,
                       'text': "so if you're doing your maths on the rates that they're offering you "
                               'initially that may not work for the lifetime of the vpp plan.',
                       'timestamp': 306,
                       'timestamp_label': '[00:05:06]',
                       'url': 'https://www.youtube.com/watch?v=xCYDRlpPITE&t=306s',
                       'markdown': '[00:05:06](https://www.youtube.com/watch?v=xCYDRlpPITE&t=306s)',
                       'channel': 'SolarQuotes',
                       'author': 'SolarQuotes',
                       'title': '3 Things I Learned Participating In A VPP - Virtual Power Plant',
                       'tip': "so if you're doing your maths on the rates that they're offering you "
                              'initially that may not work for the lifetime of the vpp plan.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '-KQEt5QqPXU',
                       'timestamp_seconds': 440,
                       'text': 'The grid was really built for energy to flow in one direction, and so '
                               "there's gonna need to be really big investment in upgrading our grid, so "
                               'that it can accommodate more renewable energy.',
                       'timestamp': 440,
                       'timestamp_label': '[00:07:20]',
                       'url': 'https://www.youtube.com/watch?v=-KQEt5QqPXU&t=440s',
                       'markdown': '[00:07:20](https://www.youtube.com/watch?v=-KQEt5QqPXU&t=440s)',
                       'channel': 'Verge Science',
                       'author': 'Verge Science',
                       'title': 'Powering a real city with a virtual power plant',
                       'tip': 'The grid was really built for energy to flow in one direction, and so '
                              "there's gonna need to be really big investment in upgrading our grid, so "
                              'that it can accommodate more renewable energy.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'aYyWEl5lCss',
                       'timestamp_seconds': 70,
                       'text': 'When demand spikes, it releases that energy back to the grid.',
                       'timestamp': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=aYyWEl5lCss&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=aYyWEl5lCss&t=70s)',
                       'channel': 'Renewable_Tek',
                       'author': 'Renewable_Tek',
                       'title': 'What’s a Virtual Power Plant? - Concept Explained in Two Minutes',
                       'tip': 'When demand spikes, it releases that energy back to the grid.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'PPD8Nq2Oxw4',
                       'timestamp_seconds': 77,
                       'text': 'This could involve helping customers reduce lighting, adjusting HVAC '
                               'systems, temporarily halting non-essential operations, or shifting their '
                               'demand to distributed generation assets.',
                       'timestamp': 77,
                       'timestamp_label': '[00:01:17]',
                       'url': 'https://www.youtube.com/watch?v=PPD8Nq2Oxw4&t=77s',
                       'markdown': '[00:01:17](https://www.youtube.com/watch?v=PPD8Nq2Oxw4&t=77s)',
                       'channel': 'CPower Energy',
                       'author': 'CPower Energy',
                       'title': 'What Is a Virtual Power Plant? Learn from CPower, the Leading VPP '
                                'Platform',
                       'tip': 'This could involve helping customers reduce lighting, adjusting HVAC '
                              'systems, temporarily halting non-essential operations, or shifting their '
                              'demand to distributed generation assets.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'MxvtXUuZmEA',
                       'timestamp_seconds': 636,
                       'text': 'Compatible chargers and internet connectivity are also usually required.',
                       'timestamp': 636,
                       'timestamp_label': '[00:10:36]',
                       'url': 'https://www.youtube.com/watch?v=MxvtXUuZmEA&t=636s',
                       'markdown': '[00:10:36](https://www.youtube.com/watch?v=MxvtXUuZmEA&t=636s)',
                       'channel': 'EV Zone',
                       'author': 'EV Zone',
                       'title': 'WHAT IS A Virtual Power Plant? (The Ultimate Future Energy Network)',
                       'tip': 'Compatible chargers and internet connectivity are also usually required.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'vOGV1Up5vZ4',
                       'timestamp_seconds': 192,
                       'text': 'All of our money we make from the grid.',
                       'timestamp': 192,
                       'timestamp_label': '[00:03:12]',
                       'url': 'https://www.youtube.com/watch?v=vOGV1Up5vZ4&t=192s',
                       'markdown': '[00:03:12](https://www.youtube.com/watch?v=vOGV1Up5vZ4&t=192s)',
                       'channel': 'VPP Texas - Home Backup Power',
                       'author': 'VPP Texas - Home Backup Power',
                       'title': 'How Does a Virtual Power Plant in Texas Work?',
                       'tip': 'All of our money we make from the grid.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'E-J5wdAHVqw',
                       'timestamp_seconds': 138,
                       'text': 'Well, the official definition calls it a loose aggregation of individual '
                               'sources that can be turned on or off remotely.',
                       'timestamp': 138,
                       'timestamp_label': '[00:02:18]',
                       'url': 'https://www.youtube.com/watch?v=E-J5wdAHVqw&t=138s',
                       'markdown': '[00:02:18](https://www.youtube.com/watch?v=E-J5wdAHVqw&t=138s)',
                       'channel': 'Energy: Simply Explained',
                       'author': 'Energy: Simply Explained',
                       'title': 'Virtual Power Plants',
                       'tip': 'Well, the official definition calls it a loose aggregation of individual '
                              'sources that can be turned on or off remotely.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'vfPb0NXs8JU',
                       'timestamp_seconds': 97,
                       'text': 'We also have to be able to have observability and recover from failure.',
                       'timestamp': 97,
                       'timestamp_label': '[00:01:37]',
                       'url': 'https://www.youtube.com/watch?v=vfPb0NXs8JU&t=97s',
                       'markdown': '[00:01:37](https://www.youtube.com/watch?v=vfPb0NXs8JU&t=97s)',
                       'channel': 'CNCF [Cloud Native Computing Foundation]',
                       'author': 'CNCF [Cloud Native Computing Foundation]',
                       'title': 'What is a Virtual Power Plant (VPP) ? : Green Tech and the Modernization '
                                'of the Grid- LeRenzo Malcom',
                       'tip': 'We also have to be able to have observability and recover from failure.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'oNCccLBhfVI',
                       'timestamp_seconds': 63,
                       'text': 'That means a more stable grid for your community, bill savings for you, '
                               'and more support for the transition to renewable energy.',
                       'timestamp': 63,
                       'timestamp_label': '[00:01:03]',
                       'url': 'https://www.youtube.com/watch?v=oNCccLBhfVI&t=63s',
                       'markdown': '[00:01:03](https://www.youtube.com/watch?v=oNCccLBhfVI&t=63s)',
                       'channel': 'AGL Energy',
                       'author': 'AGL Energy',
                       'title': 'How a virtual power plant works with your solar battery | AGL VPP',
                       'tip': 'That means a more stable grid for your community, bill savings for you, and '
                              'more support for the transition to renewable energy.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'wt5FOX5L7G0',
                       'timestamp_seconds': 47,
                       'text': 'WHEN IT GETS TO ABOUT 80% OR SO, THEN IT JUST STARTS DUMPING EVERYTHING '
                               'INTO THE GRID TO HELP STABILIZE THE GRID.',
                       'timestamp': 47,
                       'timestamp_label': '[00:00:47]',
                       'url': 'https://www.youtube.com/watch?v=wt5FOX5L7G0&t=47s',
                       'markdown': '[00:00:47](https://www.youtube.com/watch?v=wt5FOX5L7G0&t=47s)',
                       'channel': 'NBC News',
                       'author': 'NBC News',
                       'title': 'How virtual power plants could be the answer to cheaper utility bills',
                       'tip': 'WHEN IT GETS TO ABOUT 80% OR SO, THEN IT JUST STARTS DUMPING EVERYTHING '
                              'INTO THE GRID TO HELP STABILIZE THE GRID.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'cfa3Po4GejU',
                       'timestamp_seconds': 54,
                       'text': 'The solar system is now producing more electricity than the household can '
                               'use, so some of the excess goes towards the battery, and it charges.',
                       'timestamp': 54,
                       'timestamp_label': '[00:00:54]',
                       'url': 'https://www.youtube.com/watch?v=cfa3Po4GejU&t=54s',
                       'markdown': '[00:00:54](https://www.youtube.com/watch?v=cfa3Po4GejU&t=54s)',
                       'channel': 'Solar Choice',
                       'author': 'Solar Choice',
                       'title': 'What is a Virtual Power Plant (VPP) & How Do they Work? | Homeowners '
                                'Guide',
                       'tip': 'The solar system is now producing more electricity than the household can '
                              'use, so some of the excess goes towards the battery, and it charges.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'gSXfzAjYBYk',
                       'timestamp_seconds': 735,
                       'text': 'Get the right size battery, not the biggest.',
                       'timestamp': 735,
                       'timestamp_label': '[00:12:15]',
                       'url': 'https://www.youtube.com/watch?v=gSXfzAjYBYk&t=735s',
                       'markdown': '[00:12:15](https://www.youtube.com/watch?v=gSXfzAjYBYk&t=735s)',
                       'channel': 'Your Energy Answers',
                       'author': 'Your Energy Answers',
                       'title': "The Battery Boom Is OVER? Australia's Rebate Disaster Explained",
                       'tip': 'Get the right size battery, not the biggest.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'oXknxKsr_po',
                       'timestamp_seconds': 353,
                       'text': 'Read the fine print.',
                       'timestamp': 353,
                       'timestamp_label': '[00:05:53]',
                       'url': 'https://www.youtube.com/watch?v=oXknxKsr_po&t=353s',
                       'markdown': '[00:05:53](https://www.youtube.com/watch?v=oXknxKsr_po&t=353s)',
                       'channel': 'SolarQuotes',
                       'author': 'SolarQuotes',
                       'title': 'All About Virtual Power Plants (Australia)',
                       'tip': 'Read the fine print.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
