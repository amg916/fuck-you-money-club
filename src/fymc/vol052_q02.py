from __future__ import annotations

CHAPTER_2 = {'id': 'Q2',
 'chapter_id': 'Q2',
 'chapter_number': 2,
 'question_number': 2,
 'slug': 'tribal-microgrid-architecture-bess-practitioner-consensus-street-mechanics',
 'question_prompt': 'How do you size and engineer the microgrid itself — generation, battery energy '
                    'storage, inverters, and islanding controls — so it holds load and stays '
                    'incentive-eligible?',
 'kicker': 'Q2 / THE BIG MONEY PLAYBOOKS',
 'title': 'Microgrid Architecture and Battery Energy Storage Systems',
 'subtitle': 'BESS sizing and optimization, distributed energy resources and seamless islanding, '
             'solar-plus-battery commissioning, recombiners and balance-of-system, lead and lithium '
             'chemistries, duck-curve and grid-stability duty cycles, swarm and shared-solar approaches, '
             'emerging storage technologies, and FEOC compliance for storage projects',
 'layout_template': 'executive_summary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one architecture: generation, a battery, and a controller '
                      'that senses grid loss and forms an island, because grid-tied solar alone goes dark '
                      "with the neighbor's. Bad River installed over 500 kW of solar with over a thousand "
                      'kilowatt hours of battery storage at three tribal facilities for resiliency that '
                      "lasts days if not weeks; Generac's residential field trial rode 116 hours out of a "
                      'potential 168 in one week on 18 kilowatt hours of storage and 9.3 kW on the roof. '
                      'Street economics hinge on demand charges that can represent up to 50 to 60% of a '
                      'utility bill, roughly $500 a kilowatt hour of system cost, and the 30% ITC. '
                      'Disagreements run hot on diesel integration, grid charging, and whether BESS '
                      'replaces gensets at all [U.S. Department of Energy — jdbEfUD9tR4 @ 01:33:19] '
                      '[GreenHome Institute — LUDtiMlNKhk @ 00:24:48] [GreenHome Institute — LUDtiMlNKhk @ '
                      '00:32:23]. [Rising Renewables — P2cckjfUqq4 @ 00:09:15]',
 'key_metrics': [{'label': 'Tribal multi-facility microgrid build',
                  'metric': 'Tribal multi-facility microgrid build',
                  'value': 'over 500 kW of solar with over a thousand kilowatt hours of battery storage at '
                           'three tribal facilities',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Daniel Wiggins Jr. states exactly what the Bad River Band installed after '
                             'the 2016 flood, delivering resiliency that can last days if not weeks',
                  'source': '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:33:19]'},
                 {'label': 'Residential islanding endurance measured in one week',
                  'metric': 'Residential islanding endurance measured in one week',
                  'value': '116 hours out of a potential 168 on 18 kilowatt hours of storage and 9.3 kW on '
                           'the roof',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'JB Brangan reports his own self-supply field-trial result from his Maine '
                             'house running inverter, battery cabinet and SDS',
                  'source': '[GreenHome Institute — LUDtiMlNKhk @ 00:24:48]'},
                 {'label': 'Behind-the-meter battery system budget rule of thumb',
                  'metric': 'Behind-the-meter battery system budget rule of thumb',
                  'value': 'roughly $500 a kilowatt hour for the whole system, with ITC 30% applying in '
                           'commercial and industrial',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Laura, Generac commercial and industrial application engineer, gives the '
                             'number she hands customers covering inverters, batteries and transformer',
                  'source': '[GreenHome Institute — LUDtiMlNKhk @ 01:13:44]'},
                 {'label': 'Demand-charge share of a commercial utility bill',
                  'metric': 'Demand-charge share of a commercial utility bill',
                  'value': "up to 50 60% of a customer's utility bill",
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Laura explains why adding a battery to existing solar unlocks the '
                             'dollar-per-kW power charge reduction that solar alone cannot touch',
                  'source': '[GreenHome Institute — LUDtiMlNKhk @ 00:32:23]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every operator working trust-land and mission-critical sites lands on the '
                              'same three-part architecture, and they all state the same negative case '
                              "first. Generac's JB Brangan is blunt that solar by itself is a dead asset "
                              'in an outage: "If you have solar without some form of resiliency plan and '
                              'the grid goes down, you\'re going to lose power just like your neighbor" '
                              '[GreenHome Institute — LUDtiMlNKhk @ 00:08:11], and moderator Brett Little '
                              'reduces grid-tied PV to "a useless application when the grid is down" for '
                              'line-worker safety reasons [GreenHome Institute — LUDtiMlNKhk @ 00:41:19]. '
                              'The fix in every account is an interconnection device plus storage that '
                              "forms a local grid: JB's stack is inverter, battery cabinet, and an SDS "
                              'smart disconnect switch that senses grid drop and bumplessly cuts to solar '
                              'plus battery [GreenHome Institute — LUDtiMlNKhk @ 00:07:54]. PowerSecure '
                              'teaches the identical split at commercial scale, where switchgear and '
                              'controllers are "the micro grid\'s brain" managing flow and switching '
                              'between parallel and island mode [PowerSecure, Inc. — ZX9OHQGlU7Y @ '
                              '00:01:11], and where sites with batteries have the batteries instantly form '
                              'the microgrid and take the connected load while sites without storage wait '
                              'on generators that supply power within seconds [PowerSecure, Inc. — '
                              'ZX9OHQGlU7Y @ 00:02:03].',
                              'The second consensus point is that reliability, not arbitrage, is what gets '
                              'these systems built. Sandia\'s Dr. Stan Atcitty states flatly that "most '
                              'microgrids that are installed today uh are installed for reliability '
                              'enhancement reason when the grid goes out how can i keep my power" [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 00:24:14], and Thair Shakir reports '
                              'the same finding from a Microgrid Knowledge-type customer survey where most '
                              'respondents named reliability as the major reason, alongside Hurricane '
                              'Sandy in New York as proof that microgrids held supply when main supply '
                              'failed [Thair Shakir — AHgEH8fLRf8 @ 00:08:11]. On the ground at Bad River, '
                              'Daniel Wiggins Jr. ranks the motives explicitly as the right thing to do '
                              'first, resiliency second, financial benefits third [U.S. Department of '
                              'Energy — jdbEfUD9tR4 @ 01:43:48], driven by the 2016 flood that northern '
                              'Wisconsin had and by sitting on a radial line where outages are frequent '
                              'and long [U.S. Department of Energy — jdbEfUD9tR4 @ 01:33:01]. Glenn Lodge '
                              'of the Chemehuevi describes the baseline his tribe of about 1100 members '
                              'lived with: outages "as much as four or five days at a time without power '
                              'because of the age of the infrastructure" in Mojave Desert heat [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 00:53:57].',
                              'Third, the speakers agree the battery is non-optional once you island, and '
                              "that a controller must co-optimize everything behind the meter. Shakir's "
                              'conclusion from his sizing work is that the battery is required because a '
                              'microgrid cannot be built without it, while its type remains optional, and '
                              'the optimum is a combination of size plus operation rules [Thair Shakir — '
                              'AHgEH8fLRf8 @ 00:53:02]; he notes that a grid-connected microgrid can lean '
                              'on the network service provider for frequency and voltage, but once fully '
                              'islanded the controller and battery must hold both [Thair Shakir — '
                              'AHgEH8fLRf8 @ 00:15:35]. Laura at Generac places the microgrid controller '
                              'and EMS at the center, communicating to solar, battery, generators, EV '
                              'charger and utility and performing autonomous co-optimization [GreenHome '
                              'Institute — LUDtiMlNKhk @ 00:35:24]. Cummins frames the same component as '
                              '"the heart of the solution," with a critical display giving operators '
                              'visibility into system status, performance and energy flows at its Phaltan '
                              'Master Rebuild Center installation [Cummins India Official — liYHH8aGizo @ '
                              "00:02:36]. Martin Energy Group's Puerto Rico build names the four major "
                              'components as battery, inverter, switchgear, and battery controller [Martin '
                              'Energy Group — 0L-_16jhpOY @ 00:01:32].'],
               'table': {'caption': 'Consensus architecture elements and the islanding behavior each '
                                    'practitioner reports from their own installed sites [GreenHome '
                                    'Institute — LUDtiMlNKhk @ 00:07:54]',
                         'headers': ['Architecture Element',
                                     'What It Does in Practice',
                                     'Reported Site or Scale',
                                     'Expert Source'],
                         'rows': [['Smart disconnect switch as microgrid interconnection device',
                                   'Senses grid drop and bumplessly cuts the house over to solar plus '
                                   'battery',
                                   'Residential retrofit with 24 solar panels on the roof using micro '
                                   'inverters',
                                   '[GreenHome Institute — LUDtiMlNKhk @ 00:07:54]'],
                                  ['Switchgear plus controllers acting as the microgrid brain',
                                   'Manages energy flow and switches between parallel mode and island mode '
                                   'using real-time data',
                                   'Mission-critical verticals named as data centers, grocery stores, '
                                   'distribution centers',
                                   '[PowerSecure, Inc. — ZX9OHQGlU7Y @ 00:01:11]'],
                                  ['Battery as the grid-forming element on loss of utility',
                                   "Batteries instantly form the micro grid and take on the facility's "
                                   'connected load',
                                   'Compared against generator-only sites that supply power within seconds',
                                   '[PowerSecure, Inc. — ZX9OHQGlU7Y @ 00:02:03]'],
                                  ['Point of common coupling, controller, black start and '
                                   're-synchronization',
                                   'Needs UPS to power the brains for black start, then negotiates re-sync '
                                   'with the local utility',
                                   'Taxonomy spans full substation microgrid down to a single customer '
                                   'microgrid',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 00:21:10]'],
                                  ['Four major BESS components: battery, inverter, switchgear, battery '
                                   'controller',
                                   'Battery modules store DC voltage with built-in fire suppression and '
                                   'cooling, inverter converts DC to three-phase',
                                   'Martin-installed and operated Puerto Rico microgrid of two batteries '
                                   'and multiple engines',
                                   '[Martin Energy Group — 0L-_16jhpOY @ 00:01:32]'],
                                  ['Energy management system as the heart of the integrated solution',
                                   'Brand-agnostic integration with continuous monitoring, fault '
                                   'isolation, fire detection and HVAC thermal management',
                                   'Cummins NESC 400 at the India Master Rebuild Center in Phaltan',
                                   '[Cummins India Official — liYHH8aGizo @ 00:02:36]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["The tribal build sequence is documented facility by facility. Bad River's "
                              'administration building, which doubles as the emergency response center, '
                              'runs 24 kW dc solar panel generation with battery storage of 10kw and 20 '
                              'kilowatt hours, pushing excess to the building or grid and grid-forming on '
                              'outage [U.S. Department of Energy — jdbEfUD9tR4 @ 01:37:22]. The wastewater '
                              'treatment plant steps up to 200kw dc solar panel generation, a 250 kw ac '
                              'inverter, and battery storage capacity of 200kw with 426 kilowatt hours, '
                              'with PV sited in a field across the street able to support 200 kW [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 01:38:00]. The Health and Wellness '
                              'Center is the largest at 300 kw dc solar panel generation ground mount with '
                              'a 250 kw inverter and battery storage capacity of 200 kw with 568 kilowatt '
                              'hours, and Wiggins says "this one i think spells resiliency" [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 01:39:32]. On the California side, '
                              'Alfredo Martinez-Morales reports the Chemehuevi microgrid as 90 kilowatts '
                              'of solar pv with a first-phase 25 kilowatt 125 kilowatt hour flow battery '
                              'plus a UCR-built data historian and advanced control system [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 00:42:14].',
                              "Sizing is where the speakers get specific and mechanical. Shakir's method "
                              'is a brute matrix: nominate a size, simulate, get annual cost, step to the '
                              'next size, and build installation cost against annual operational cost '
                              '[Thair Shakir — AHgEH8fLRf8 @ 00:27:17], running one year of load, '
                              'generation, price and battery data mirroring a real-time dispatch engine '
                              'fed every 30 minutes [Thair Shakir — AHgEH8fLRf8 @ 00:27:39]. On a '
                              'microgrid with 2.8 MW load, three diesel generators each 1 MW, 1 MW solar '
                              'and 300 kW wind [Thair Shakir — AHgEH8fLRf8 @ 00:46:37], cost reduction '
                              'improves with size until a crossing point at 1 MW or 1.2 MW, after which no '
                              'further reduction appears [Thair Shakir — AHgEH8fLRf8 @ 00:45:02]; the '
                              'technical test then forces frequency not to go below 48.75 Hz under the '
                              'South West Interconnected System rules [Thair Shakir — AHgEH8fLRf8 @ '
                              '00:48:55], reconciled as the 1 MW economic optimum plus an extra 200 kW '
                              'held charged purely for frequency response [Thair Shakir — AHgEH8fLRf8 @ '
                              '00:50:26]. Danilo Cerioli at Echelon argues the inverse discipline for '
                              'compute loads: size against the electrical event, not the IT load, so a 100 '
                              'MW AI IT load lands near 50 MW of BESS times 2 hours, or 100 MWh, purely '
                              'for load smoothing [ATA Insights Channel — yaIAx8iXCEs @ 00:56:51].',
                              'Unit economics come from demand charges, incentives, and interconnection '
                              'limits. Laura justifies behind-the-meter storage where demand charges "very '
                              'typically be above $25 per kW" as in California, while cheap reliable '
                              'Southeast power makes batteries hard to justify without grants [GreenHome '
                              'Institute — LUDtiMlNKhk @ 00:34:47], and she budgets roughly $500 a '
                              'kilowatt hour for the whole system including inverters, batteries and '
                              'transformer, with ITC 30% applying in commercial and industrial, modeled '
                              'over a 20-year time frame in Energy Toolbase and Xendee [GreenHome '
                              'Institute — LUDtiMlNKhk @ 01:13:44]. EticaAG stacks the ITC at 30% of '
                              'project costs plus a 10% bonus for domestic content standards [EticaAG — '
                              'dkSJyRnL-8Y @ 00:00:16], with FEOC cost thresholds starting at a minimum of '
                              '55% in 2026 and rising to 75% by 2030 against manufactured product costs '
                              '[EticaAG — dkSJyRnL-8Y @ 00:00:36]. Big Shine Energy shows the export '
                              'constraint that shapes the EMS spec: an 800 kilowatt array expected to '
                              'generate roughly 1.1 million kilowatt hours annually [Big Shine Energy — '
                              'A5ufkahfI0c @ 00:00:06], designed for a 1 megawatt battery energy storage '
                              'system, with the local utility limiting exports to 100 kilowatts so the '
                              'system "ensures we never exceed that limit" [Big Shine Energy — A5ufkahfI0c '
                              '@ 00:00:44].'],
               'table': {'caption': 'Installed specifications, sizing outputs and pricing rules as the '
                                    'practitioners stated them on their own projects [U.S. Department of '
                                    'Energy — jdbEfUD9tR4 @ 01:38:00]',
                         'headers': ['Project or Spec',
                                     'Stated Numbers',
                                     'Operating Rule Taught',
                                     'Expert Source'],
                         'rows': [['Bad River wastewater treatment plant microgrid',
                                   '200kw dc solar, 250 kw ac inverter, 200kw battery with 426 kilowatt '
                                   'hours',
                                   'Does not form greater than available utility and leans more on the '
                                   'generator for pumps',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:38:00]'],
                                  ['Bad River Health and Wellness Center ground mount',
                                   '300 kw dc solar, 250 kw inverter, 200 kw battery with 568 kilowatt '
                                   'hours',
                                   'Grid-forms on outage and charges from excess solar generation on site',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:39:32]'],
                                  ['Chemehuevi community center microgrid phase one',
                                   '90 kilowatts of solar pv plus a 25 kilowatt 125 kilowatt hour flow '
                                   'battery',
                                   'Target was lowering power demand by more than 10 percent of daily '
                                   'average during peak times',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 00:42:14]'],
                                  ['Islanded microgrid optimal battery sizing result',
                                   'Cost reduction crosses over at 1 MW or 1.2 MW with no further gain '
                                   'beyond',
                                   'Explained by the load duration curve where the battery compensates '
                                   'generation at cheaper price',
                                   '[Thair Shakir — AHgEH8fLRf8 @ 00:45:02]'],
                                  ['Commercial and industrial behind-the-meter system pricing',
                                   'Roughly $500 a kilowatt hour for the whole system plus ITC 30%',
                                   'Model a 20-year time frame in Energy Toolbase and Xendee before '
                                   'committing',
                                   '[GreenHome Institute — LUDtiMlNKhk @ 01:13:44]'],
                                  ['Lead BESS resiliency retrofit at the Vicars site',
                                   'About 34 kilowatts of rooftop solar complemented with 320 kilowatt '
                                   'hours',
                                   'Sized as three days of backup for a food pantry and medical supplies',
                                   '[Stryten Energy — HcOoTzxPhRA @ 00:00:32]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Tricks the Speakers Actually Run on Live Microgrids',
                           'body': 'These are the field hacks the practitioners describe doing themselves, '
                                   'not design theory: source cycling a generator against a battery, '
                                   'pre-charging ahead of a storm, toggling third-party solar at a '
                                   'state-of-charge ceiling, and consolidating DC inputs to kill inverter '
                                   'count [GreenHome Institute — LUDtiMlNKhk @ 00:19:33] [Shoals '
                                   'Technologies Group — HlyBzmFD4CI @ 00:00:21].',
                           'items': ['Trick the generator: at minimum state of charge the system signals '
                                     'the generator into believing the grid is down, so it carries house '
                                     'loads and recharges the battery, producing a bottomless battery and '
                                     'source cycling for the full outage duration [GreenHome Institute — '
                                     'LUDtiMlNKhk @ 00:19:33].',
                                     'Pre-charge before the storm: Outage Guard takes the battery to 100% '
                                     'standby ahead of a predicted storm and stops the daily self-cycling '
                                     'the day before, versus the normal routine of cycling daily and '
                                     'leaving about 20% reserve overnight [GreenHome Institute — '
                                     'LUDtiMlNKhk @ 00:17:20].',
                                     'Hold the back-feed ceiling: once the battery reaches 90% state of '
                                     'charge the third-party rooftop solar must shut off to keep a safety '
                                     'margin against back-feed, cited against UL 1741 compliance and trip '
                                     'thresholds [GreenHome Institute — LUDtiMlNKhk @ 00:48:12].',
                                     'Collapse the inverter count: consolidating DC inputs, reducing '
                                     'inverters and cutting points of failure in configurations up to '
                                     '4,000 amps and 24 circuits replaces the traditional layout where '
                                     'each battery enclosure connects to its own inverter [Shoals '
                                     'Technologies Group — HlyBzmFD4CI @ 00:00:38].']},
               'sop_steps': [{'step': 1,
                              'title': 'Pick the facilities by failure history, not by roof area',
                              'action': 'Rank candidate buildings against what actually broke in the last '
                                        'disaster and against building age before any array is specified.',
                              'detail': 'Bad River prioritized the clinic and the wastewater plant because '
                                        '"one of the biggest fails during the 2016 flood was the '
                                        'wastewater treatment plant and the backup of sewage almost in '
                                        'every single house," and warns that targeting buildings that are '
                                        '50 to 60 years old may not be your best suited infrastructure '
                                        '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:40:52] [U.S. '
                                        'Department of Energy — jdbEfUD9tR4 @ 01:41:08].'},
                             {'step': 2,
                              'title': 'Define the cost function and the event you are sizing against',
                              'action': 'Write the technical, economic and reliability criteria as a cost '
                                        'function, then test the control strategy across candidate sizes.',
                              'detail': 'Shakir insists the most important element is testing the control '
                                        'strategy against combined challenges and different sizes '
                                        'including real-time dispatch engine timing, with inputs supplied '
                                        'every 30 minutes [Thair Shakir — AHgEH8fLRf8 @ 00:20:20]; '
                                        'Cerioli\'s parallel rule is "we should all size the bass against '
                                        'the electrical event, not on the DC load," rejecting the 100 MW '
                                        'IT with a 100 MW two-hour system reflex [ATA Insights Channel — '
                                        'yaIAx8iXCEs @ 00:50:53].'},
                             {'step': 3,
                              'title': 'Stack the revenue and incentive reasons before you buy',
                              'action': 'Confirm demand-charge exposure, program participation and '
                                        'tax-credit eligibility in the same model run.',
                              'detail': 'Laura wants demand charges above $25 per kW as in California, or '
                                        'a New England demand-response program, and budgets roughly $500 a '
                                        'kilowatt hour with ITC 30% applying in commercial and industrial '
                                        '[GreenHome Institute — LUDtiMlNKhk @ 00:34:47] [GreenHome '
                                        'Institute — LUDtiMlNKhk @ 01:13:44]; EticaAG adds the 10% '
                                        'domestic content bonus on top of the 30% ITC with FEOC thresholds '
                                        'at a minimum of 55% in 2026 rising to 75% by 2030 [EticaAG — '
                                        'dkSJyRnL-8Y @ 00:00:36].'},
                             {'step': 4,
                              'title': 'Commission the island and settle who operates it afterward',
                              'action': 'Run the two-way failover test, document islanding and '
                                        'charge/discharge experiments, and name the operator before '
                                        'handover.',
                              'detail': "Generac's position is that batteries need no exercise regimen and "
                                        "only the installer's initial two-way failover test [GreenHome "
                                        'Institute — LUDtiMlNKhk @ 00:50:37], while Wiggins calls operator '
                                        'expertise the biggest question — "what happens once this is '
                                        'turned over" — and says to address it before systems are '
                                        'installed [U.S. Department of Energy — jdbEfUD9tR4 @ 01:46:05] '
                                        '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:46:20]. [Rising '
                                        'Renewables — P2cckjfUqq4 @ 00:09:15]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is whether storage displaces fuel-burning iron or merely '
                              'rides alongside it. Danilo Cerioli of Echelon rejects the sizing habit '
                              'outright, arguing that BESS will not replace backup gensets because the '
                              'footprint would exceed the data center itself, and that operators should '
                              'size the system against the electrical event rather than the IT load — he '
                              'refuses the reflex of a 100 MW IT hall getting a matched 100 MW battery on '
                              'a 2-hour system [ATA Insights Channel — yaIAx8iXCEs @ 00:45:33]. Michele '
                              'Gallo frames the same point from the UPS side: the battery is not a '
                              'replacement for UPSs but a complement, because the UPS delivers '
                              'zero-millisecond conversion that keeps servers alive while the battery buys '
                              'longer autonomy [ATA Insights Channel — yaIAx8iXCEs @ 00:12:32]. Against '
                              'that, PowerSecure teaches that islanding behavior itself diverges by '
                              'architecture: with BESS the batteries instantly form the microgrid and take '
                              "on the facility's connected load, whereas microgrids without BESS wait for "
                              'backup generators to start up and supply power within seconds [PowerSecure, '
                              'Inc. — ZX9OHQGlU7Y @ 00:02:03]. Thair Shakir lands in the middle and is '
                              'blunt about it — the battery is required because a microgrid cannot be '
                              'built without one, yet optional in type, and the optimum is a combination '
                              'of size plus operation rules that varies from case to case and location to '
                              'location [Thair Shakir — AHgEH8fLRf8 @ 00:53:02].',
                              'On the generator question itself, the playbooks openly conflict. JB at '
                              'Generac runs source cycling: at minimum state of charge the system signals '
                              'the generator and tricks it into believing the grid is down, so the '
                              'generator carries house loads and recharges the battery, producing what he '
                              'calls a bottomless battery [GreenHome Institute — LUDtiMlNKhk @ 00:19:33]. '
                              'He names a competitor whose integration forces the opposite behavior — you '
                              'have to stay on the generator the entire time during an outage, with no '
                              'back-and-forth source cycling [GreenHome Institute — LUDtiMlNKhk @ '
                              '01:21:11]. Stan Atcitty at Sandia sets a different objective function '
                              'entirely, stating the criteria is to minimize generator usage and maximize '
                              'energy storage and renewables in the optimization scheme, since the more '
                              'you run that generator the maintenance cost goes up and all of that comes '
                              'into play technically and economically [U.S. Department of Energy — '
                              'jdbEfUD9tR4 @ 01:51:19], [U.S. Department of Energy — jdbEfUD9tR4 @ '
                              '01:52:16]. The UCR panelist splits the difference pragmatically: if the '
                              'diesel backup generator is already at the project site it makes sense to '
                              'integrate it as part of the microgrid architecture, but doing without one '
                              'and leaning on efficiency plus critical-load management is going to be a '
                              'very expensive solution [U.S. Department of Energy — jdbEfUD9tR4 @ '
                              '01:48:15], [U.S. Department of Energy — jdbEfUD9tR4 @ 01:50:24].',
                              "Topology and ownership philosophy diverge just as hard. SOLshare's "
                              'Sebastian Groh builds outward from the household rather than down from a '
                              'plant — each soul box connects to three other boxes, and the beauty of the '
                              'technology is that it does not connect only neighboring households but can '
                              'connect neighboring microgrids [Al Jazeera English — v33ERl42VYM @ '
                              '00:02:12], [Al Jazeera English — v33ERl42VYM @ 00:08:31]. Shoals attacks '
                              'cost from the DC side, noting that in traditional BESS projects each '
                              'battery enclosure connects to its own inverter, which can be cluttered, '
                              'expensive, and hard to scale, and consolidating DC inputs reduces inverters '
                              'and cuts points of failure [Shoals Technologies Group — HlyBzmFD4CI @ '
                              '00:00:04], [Shoals Technologies Group — HlyBzmFD4CI @ 00:00:21]. Chemistry '
                              'is contested too: Stryten pitches Lead BESS as particularly good for its '
                              'recyclability and sustainability and cannot see how microgrids will not be '
                              'a big consumer of the lead product on size, power density, cost, safety and '
                              'recyclability [Stryten Energy — HcOoTzxPhRA @ 00:00:12], [Stryten Energy — '
                              'HcOoTzxPhRA @ 00:01:45]. Rising Renewables counters that LFP chemistry with '
                              'no nickel or cobalt is one of three cost drivers, and that sodium-ion '
                              'reaches cost parity with lithium by 2027 while lower energy density keeps '
                              'lithium in cars and phones [Rising Renewables — P2cckjfUqq4 @ 00:03:43], '
                              '[Rising Renewables — P2cckjfUqq4 @ 00:09:15].'],
               'table': {'caption': 'Competing architecture playbooks as argued on the record [ATA '
                                    'Insights Channel — yaIAx8iXCEs @ 00:45:33]',
                         'headers': ['Contested Decision', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Sizing basis for a data center battery',
                                   'Match the IT load, so 100 MW IT gets a 100 MW two-hour system',
                                   'Size against the electrical event, not the DC load set by the campus',
                                   '[ATA Insights Channel — yaIAx8iXCEs @ 00:50:53]'],
                                  ['Battery versus uninterruptible power supply',
                                   'Battery as the longer-autonomy complement to the existing UPS',
                                   'UPS keeps zero-millisecond conversion duty keeping servers alive',
                                   '[ATA Insights Channel — yaIAx8iXCEs @ 00:12:32]'],
                                  ['Generator behavior through a long outage',
                                   'Source cycling tricks the generator into thinking the grid is down',
                                   'Competitor forces you to stay on the generator the entire time',
                                   '[GreenHome Institute — LUDtiMlNKhk @ 01:21:11]'],
                                  ['Optimization objective for tribal systems',
                                   'Minimize generator usage and maximize storage and renewables',
                                   'Integrate the diesel genset already sitting at the project site',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:48:15]'],
                                  ['Islanding transition behavior at the point of outage',
                                   'With BESS the batteries instantly form the microgrid and take load',
                                   'Without BESS the backup generators start and supply within seconds',
                                   '[PowerSecure, Inc. — ZX9OHQGlU7Y @ 00:02:03]'],
                                  ['Inverter topology for enclosure-to-bus wiring',
                                   'Each battery enclosure connects to its own dedicated inverter',
                                   'Consolidate DC inputs, reduce inverters, cut points of failure',
                                   '[Shoals Technologies Group — HlyBzmFD4CI @ 00:00:21]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The ugliest reported failure was vendor collapse mid-project. On the '
                              'Chemehuevi 90 kilowatt build, the power-conversion vendor went out of '
                              'business, forcing replacement of the Matrix unit with SolarEdge inverters '
                              'and a swap of the flow battery for lithium-ion [U.S. Department of Energy — '
                              'jdbEfUD9tR4 @ 01:24:29], [U.S. Department of Energy — jdbEfUD9tR4 @ '
                              '01:25:29]. The same team flagged the thin bench behind exotic hardware: '
                              'only one electrical subcontractor in the California region had the '
                              'experience to work on the system, trained in Europe, with the university as '
                              'the second entity able to touch it [U.S. Department of Energy — jdbEfUD9tR4 '
                              '@ 01:57:21]. Alfredo Martinez-Morales adds that nobody likes to be the '
                              'first one to demonstrate something because there is quite a bit of risk '
                              'involved, and that interconnection alone can take several months to '
                              'complete [U.S. Department of Energy — jdbEfUD9tR4 @ 01:15:33], [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 01:17:51]. Daniel Wiggins Jr. of Bad '
                              'River names the handoff as the real cliff — these are highly technical '
                              'systems and what happens once this is turned over is the biggest question, '
                              'which has to be addressed before the systems are installed [U.S. Department '
                              'of Energy — jdbEfUD9tR4 @ 01:46:05], [U.S. Department of Energy — '
                              'jdbEfUD9tR4 @ 01:46:20]. [ATA Insights Channel — yaIAx8iXCEs @ 00:49:52]',
                              'Siting and sequencing traps come next. Wiggins warns that targeting '
                              'buildings that are 50 to 60 years old may not be your best suited '
                              'infrastructure, because many other buildings were not in great condition '
                              'and you really had to target buildings that worked and made sense [U.S. '
                              'Department of Energy — jdbEfUD9tR4 @ 01:41:08]. He also reports the '
                              'acceptance trap, where one elder said they did not know how to feel about '
                              'these panels and that the trees were nice — a simple statement that holds a '
                              'lot of weight [U.S. Department of Energy — jdbEfUD9tR4 @ 01:44:04]. Cerioli '
                              'reports the inverse of late planning: on a live project of roughly 90 MW '
                              'campus power capacity the BESS demanded 3,000 square meters, which is 3,000 '
                              'square meters less white space and a big headache, and integrating late '
                              'forces redesign and delays [ATA Insights Channel — yaIAx8iXCEs @ 00:49:52], '
                              '[ATA Insights Channel — yaIAx8iXCEs @ 00:49:30]. Atcitty catalogs the '
                              'structural cost traps — redundancy means the cost goes up times two, SCADA '
                              'data transfer rates can be very slow in the tens of seconds to minutes '
                              'while microgrids need faster, and as a microgrid asset owner you are '
                              'currently forbidden from selling power to another customer because of '
                              'utility monopoly [U.S. Department of Energy — jdbEfUD9tR4 @ 00:26:15], '
                              '[U.S. Department of Energy — jdbEfUD9tR4 @ 00:27:54].',
                              'The economics checks are brutal and specific. Laura at Generac gives '
                              'roughly $500 a kilowatt hour to work with for the whole system including '
                              'inverters, batteries and transformer, and justifies batteries where demand '
                              'charges very typically sit above $25 per kW as in California, while the '
                              "Southeast's cheap reliable power makes them hard to justify without grants "
                              '[GreenHome Institute — LUDtiMlNKhk @ 01:13:44], [GreenHome Institute — '
                              'LUDtiMlNKhk @ 00:34:47]. JB concedes the competitive hit directly — you '
                              'could potentially install an 18 kilowatt generator for cheaper than '
                              'installing their 18 kWh of storage [GreenHome Institute — LUDtiMlNKhk @ '
                              '01:16:44]. Shakir prices the diesel alternative at about 25 to 30 cents per '
                              'kilowatt hour for a 1 MW generator consuming about 150 litres an hour '
                              'before other operating costs, and warns long-duration operation is very '
                              'expensive if you want to run 24 hours or 48 hours under heavy load [Thair '
                              'Shakir — AHgEH8fLRf8 @ 00:31:15], [Thair Shakir — AHgEH8fLRf8 @ 01:02:33]. '
                              'Rising Renewables documents the revenue reversal: in one year the price '
                              'spread batteries can earn fell by 85%, and the batteries beat their own '
                              'business model [Rising Renewables — P2cckjfUqq4 @ 00:13:06], [Rising '
                              'Renewables — P2cckjfUqq4 @ 00:13:22].'],
               'table': {'caption': 'Reported failure modes and the economics checks practitioners ran '
                                    'afterward [U.S. Department of Energy — jdbEfUD9tR4 @ 01:24:29] '
                                    '[GreenHome Institute — LUDtiMlNKhk @ 00:17:20]',
                         'headers': ['Failure Mode',
                                     'What Actually Happened',
                                     'Check Applied Afterward',
                                     'Expert Source'],
                         'rows': [['Power conversion vendor insolvency mid-build',
                                   'The power conversion vendor went out of business on the project',
                                   'Matrix unit replaced with SolarEdge, flow battery swapped to '
                                   'lithium-ion',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:25:29]'],
                                  ['Service bench depth for imported battery systems',
                                   'Only one electrical subcontractor in the region could work the system',
                                   'University became the second entity trained to service it',
                                   '[U.S. Department of Energy — jdbEfUD9tR4 @ 01:57:21]'],
                                  ['White space loss from late BESS allocation',
                                   'Roughly 90 MW campus needed 3,000 square meters of battery',
                                   'Allocate campus footprint well in advance of delivery',
                                   '[ATA Insights Channel — yaIAx8iXCEs @ 00:49:52]'],
                                  ['Snow burial of rooftop generation during storms',
                                   "Nor'easters coincide with snow, and panels under a foot of snow do not "
                                   'recharge',
                                   'Pre-charge to 100% standby the day before the predicted storm',
                                   '[GreenHome Institute — LUDtiMlNKhk @ 00:20:21]'],
                                  ['Calendar aging from permanent full state of charge',
                                   'Leaving a battery at 100% state of charge for 10 years shortens life',
                                   'Cycle daily and leave about 20% reserve overnight',
                                   '[GreenHome Institute — LUDtiMlNKhk @ 00:50:05]'],
                                  ['Protection blindness when islanded with high renewables',
                                   'Fault level drops so protection devices might not sense fault current',
                                   'Test whether the battery raises the available fault level',
                                   '[Thair Shakir — AHgEH8fLRf8 @ 00:23:28]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before Signing the Battery Order',
                           'body': 'Every gate below is lifted from a loss, reversal, or bottleneck the '
                                   'speakers hit in the field, starting with the hardest one: integrating '
                                   'the battery late forces redesign and delays with huge losses attached '
                                   '[ATA Insights Channel — yaIAx8iXCEs @ 00:49:30].',
                           'items': ['Confirm who operates the asset after handover, because what happens '
                                     'once this is turned over is the biggest question and operator '
                                     'expertise must be addressed before systems are installed [U.S. '
                                     'Department of Energy — jdbEfUD9tR4 @ 01:46:20].',
                                     'Price the diesel baseline honestly: a 1 MW generator burning about '
                                     '150 litres an hour lands near 25 to 30 cents per kilowatt hour '
                                     'before other operating costs [Thair Shakir — AHgEH8fLRf8 @ '
                                     '00:31:15].',
                                     'Check that demand charges clear the bar, since they very typically '
                                     'need to be above $25 per kW to justify the battery as in California '
                                     '[GreenHome Institute — LUDtiMlNKhk @ 00:34:47].',
                                     'Lock sourcing documentation before the January 2026 regime change, '
                                     'because without careful sourcing and documentation millions in tax '
                                     'benefits can disappear [EticaAG — dkSJyRnL-8Y @ 00:00:56].']}}],
 'pull_quote': 'So, we should all size the bass against the electrical event, not on the DC load that is '
               'that is set the the the campus [ATA Insights Channel — yaIAx8iXCEs @ 00:50:53].',
 'diagram_id': 'diag-04',
 'action_checklist': ['Install the microgrid interconnection device alongside solar, because if you have '
                      'solar without some form of resiliency plan and the grid goes down you lose power '
                      'just like your neighbor [GreenHome Institute — LUDtiMlNKhk @ 00:08:11].',
                      'Build the sizing matrix by nominating a size, simulating one year of load, '
                      'generation, price and battery behaviour with information supplied every 30 minutes, '
                      'then stepping to the next size [Thair Shakir — AHgEH8fLRf8 @ 00:27:39].',
                      'Hold a separate reserve purely for frequency response, reconciling the economic '
                      'optimum of 1 MW with an extra 200 kW kept charged [Thair Shakir — AHgEH8fLRf8 @ '
                      '00:50:26].',
                      'Model the whole microgrid as a dynamic system covering generation, frequency '
                      'protection, EMS and IT load, treating PSCAD modeling as a must [ATA Insights '
                      'Channel — yaIAx8iXCEs @ 00:53:47].',
                      'Cap exports with an advanced energy management system that constantly monitors '
                      'power flow where the local utility limits exports to 100 kilowatts [Big Shine '
                      'Energy — A5ufkahfI0c @ 00:00:44].',
                      'Sequence tribal siting around the facilities that failed before, since one of the '
                      'biggest fails during the 2016 flood was the wastewater treatment plant and the '
                      'backup of sewage [U.S. Department of Energy — jdbEfUD9tR4 @ 01:40:52].'],
 'statutory_citations': [{'title': 'U.S. Department of Energy — 2021 Tribal Energy Webinar Series  '
                                   'Microgrids for Resilient Electricity Systems [01:33:19]',
                          'url': 'https://www.youtube.com/watch?v=jdbEfUD9tR4&t=5599s',
                          'relevance': 'Primary practitioner testimony on tribal microgrid deployment '
                                       'across three facilities and the resiliency, siting and handover '
                                       'constraints behind it.'},
                         {'title': 'ATA Insights Channel — Webinar - BESS for data centers: power, '
                                   'resilience & renewables [00:50:53]',
                          'url': 'https://www.youtube.com/watch?v=yaIAx8iXCEs&t=3053s',
                          'relevance': 'Primary practitioner testimony on sizing battery storage against '
                                       'the electrical event rather than the IT load at data center '
                                       'campuses.'},
                         {'title': 'GreenHome Institute — Microgrid / BESS Use Cases for Resilience '
                                   '[01:13:44]',
                          'url': 'https://www.youtube.com/watch?v=LUDtiMlNKhk&t=4424s',
                          'relevance': 'Primary practitioner testimony on battery system pricing per '
                                       'kilowatt hour and the demand-charge thresholds that justify '
                                       'storage.'},
                         {'title': 'Thair Shakir — Optimal Sizing of Battery Energy Storage System (BESS) '
                                   'in Microgrids [00:48:55]',
                          'url': 'https://www.youtube.com/watch?v=AHgEH8fLRf8&t=2935s',
                          'relevance': 'Primary practitioner testimony on frequency criteria, islanded '
                                       'fault level and the iterative battery sizing loop for '
                                       'microgrids.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'v33ERl42VYM',
                       'title': 'Power Swarm: A revolutionary approach to solar microgrids | earthrise',
                       'channel': 'Al Jazeera English',
                       'author': 'Al Jazeera English',
                       'text': 'So each box can be connected to three other boxes.',
                       'tip': 'So each box can be connected to three other boxes.',
                       'timestamp': 132,
                       'timestamp_seconds': 132,
                       'timestamp_label': '[00:02:12]',
                       'url': 'https://www.youtube.com/watch?v=v33ERl42VYM&t=132s',
                       'markdown': '[00:02:12](https://www.youtube.com/watch?v=v33ERl42VYM&t=132s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v33ERl42VYM',
                       'title': 'Power Swarm: A revolutionary approach to solar microgrids | earthrise',
                       'channel': 'Al Jazeera English',
                       'author': 'Al Jazeera English',
                       'text': "Our technology's beauty is that it doesn't connect only neighboring "
                               'household it can connect neighboring microgrid.',
                       'tip': "Our technology's beauty is that it doesn't connect only neighboring "
                              'household it can connect neighboring microgrid.',
                       'timestamp': 511,
                       'timestamp_seconds': 511,
                       'timestamp_label': '[00:08:31]',
                       'url': 'https://www.youtube.com/watch?v=v33ERl42VYM&t=511s',
                       'markdown': '[00:08:31](https://www.youtube.com/watch?v=v33ERl42VYM&t=511s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'A5ufkahfI0c',
                       'title': 'Solar + Battery + Microgrid (How It Actually Works)',
                       'channel': 'Big Shine Energy',
                       'author': 'Big Shine Energy',
                       'text': "Because the local utility limits exports 100 kilowatts, we're "
                               'incorporating an advanced energy management system.',
                       'tip': "Because the local utility limits exports 100 kilowatts, we're incorporating "
                              'an advanced energy management system.',
                       'timestamp': 44,
                       'timestamp_seconds': 44,
                       'timestamp_label': '[00:00:44]',
                       'url': 'https://www.youtube.com/watch?v=A5ufkahfI0c&t=44s',
                       'markdown': '[00:00:44](https://www.youtube.com/watch?v=A5ufkahfI0c&t=44s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'A5ufkahfI0c',
                       'title': 'Solar + Battery + Microgrid (How It Actually Works)',
                       'channel': 'Big Shine Energy',
                       'author': 'Big Shine Energy',
                       'text': "It's been designed for a 1 megawatt battery energy storage system.",
                       'tip': "It's been designed for a 1 megawatt battery energy storage system.",
                       'timestamp': 27,
                       'timestamp_seconds': 27,
                       'timestamp_label': '[00:00:27]',
                       'url': 'https://www.youtube.com/watch?v=A5ufkahfI0c&t=27s',
                       'markdown': '[00:00:27](https://www.youtube.com/watch?v=A5ufkahfI0c&t=27s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'J_5oTw22Puk',
                       'title': 'China bets on battery storage as the next clean energy frontier.',
                       'channel': 'Al Jazeera English',
                       'author': 'Al Jazeera English',
                       'text': 'Last year, it accounted for about 60% of global battery storage additions '
                               "and demand has grown as it's become cheaper.",
                       'tip': 'Last year, it accounted for about 60% of global battery storage additions '
                              "and demand has grown as it's become cheaper.",
                       'timestamp': 79,
                       'timestamp_seconds': 79,
                       'timestamp_label': '[00:01:19]',
                       'url': 'https://www.youtube.com/watch?v=J_5oTw22Puk&t=79s',
                       'markdown': '[00:01:19](https://www.youtube.com/watch?v=J_5oTw22Puk&t=79s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v4xb5Cr7XM8',
                       'title': 'Emerging Clean Energy Technologies',
                       'channel': 'Green Energy Consumers Alliance',
                       'author': 'Green Energy Consumers Alliance',
                       'text': 'This battery has a capacity of 1.6 kilowatts and it costs about $1,500.',
                       'tip': 'This battery has a capacity of 1.6 kilowatts and it costs about $1,500.',
                       'timestamp': 1210,
                       'timestamp_seconds': 1210,
                       'timestamp_label': '[00:20:10]',
                       'url': 'https://www.youtube.com/watch?v=v4xb5Cr7XM8&t=1210s',
                       'markdown': '[00:20:10](https://www.youtube.com/watch?v=v4xb5Cr7XM8&t=1210s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v4xb5Cr7XM8',
                       'title': 'Emerging Clean Energy Technologies',
                       'channel': 'Green Energy Consumers Alliance',
                       'author': 'Green Energy Consumers Alliance',
                       'text': 'So, a 3 kW battery would be able to, you know, power a fridge for 3 days.',
                       'tip': 'So, a 3 kW battery would be able to, you know, power a fridge for 3 days.',
                       'timestamp': 2827,
                       'timestamp_seconds': 2827,
                       'timestamp_label': '[00:47:07]',
                       'url': 'https://www.youtube.com/watch?v=v4xb5Cr7XM8&t=2827s',
                       'markdown': '[00:47:07](https://www.youtube.com/watch?v=v4xb5Cr7XM8&t=2827s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LUDtiMlNKhk',
                       'title': 'Microgrid / BESS Use Cases for Resilience',
                       'channel': 'GreenHome Institute',
                       'author': 'GreenHome Institute',
                       'text': 'I like to give people roughly $500 a kilowatt hour to work with on um kind '
                               'of the whole the whole system.',
                       'tip': 'I like to give people roughly $500 a kilowatt hour to work with on um kind '
                              'of the whole the whole system.',
                       'timestamp': 4424,
                       'timestamp_seconds': 4424,
                       'timestamp_label': '[01:13:44]',
                       'url': 'https://www.youtube.com/watch?v=LUDtiMlNKhk&t=4424s',
                       'markdown': '[01:13:44](https://www.youtube.com/watch?v=LUDtiMlNKhk&t=4424s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LUDtiMlNKhk',
                       'title': 'Microgrid / BESS Use Cases for Resilience',
                       'channel': 'GreenHome Institute',
                       'author': 'GreenHome Institute',
                       'text': 'One of the things that will shorten a battery life is to leave it at 100% '
                               'state of charge for 10 years.',
                       'tip': 'One of the things that will shorten a battery life is to leave it at 100% '
                              'state of charge for 10 years.',
                       'timestamp': 3005,
                       'timestamp_seconds': 3005,
                       'timestamp_label': '[00:50:05]',
                       'url': 'https://www.youtube.com/watch?v=LUDtiMlNKhk&t=3005s',
                       'markdown': '[00:50:05](https://www.youtube.com/watch?v=LUDtiMlNKhk&t=3005s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AHgEH8fLRf8',
                       'title': 'Optimal Sizing of Battery Energy Storage System (BESS) in Microgrids',
                       'channel': 'Thair Shakir',
                       'author': 'Thair Shakir',
                       'text': 'The aim is to ensure that the discharge cost is more than the charging '
                               'cost so you can make revenue.',
                       'tip': 'The aim is to ensure that the discharge cost is more than the charging cost '
                              'so you can make revenue.',
                       'timestamp': 2625,
                       'timestamp_seconds': 2625,
                       'timestamp_label': '[00:43:45]',
                       'url': 'https://www.youtube.com/watch?v=AHgEH8fLRf8&t=2625s',
                       'markdown': '[00:43:45](https://www.youtube.com/watch?v=AHgEH8fLRf8&t=2625s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'AHgEH8fLRf8',
                       'title': 'Optimal Sizing of Battery Energy Storage System (BESS) in Microgrids',
                       'channel': 'Thair Shakir',
                       'author': 'Thair Shakir',
                       'text': 'I looked at it that way that if you wanted to run for 24 hours or 48 hours '
                               "when you have three big lot of loads for 48 hours it's very very "
                               'expensive.',
                       'tip': 'I looked at it that way that if you wanted to run for 24 hours or 48 hours '
                              "when you have three big lot of loads for 48 hours it's very very expensive.",
                       'timestamp': 3753,
                       'timestamp_seconds': 3753,
                       'timestamp_label': '[01:02:33]',
                       'url': 'https://www.youtube.com/watch?v=AHgEH8fLRf8&t=3753s',
                       'markdown': '[01:02:33](https://www.youtube.com/watch?v=AHgEH8fLRf8&t=3753s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jdbEfUD9tR4',
                       'title': '2021 Tribal Energy Webinar Series  Microgrids for Resilient Electricity '
                                'Systems',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': 'Specifically the tribe installed over 500 kw of solar with over a thousand '
                               'kilowatt hours of battery storage at three tribal facilities.',
                       'tip': 'Specifically the tribe installed over 500 kw of solar with over a thousand '
                              'kilowatt hours of battery storage at three tribal facilities.',
                       'timestamp': 5599,
                       'timestamp_seconds': 5599,
                       'timestamp_label': '[01:33:19]',
                       'url': 'https://www.youtube.com/watch?v=jdbEfUD9tR4&t=5599s',
                       'markdown': '[01:33:19](https://www.youtube.com/watch?v=jdbEfUD9tR4&t=5599s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jdbEfUD9tR4',
                       'title': '2021 Tribal Energy Webinar Series  Microgrids for Resilient Electricity '
                                'Systems',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': 'Our criteria is to minimize uh generator usage and maximize energy storage '
                               'and renewables in our optimization scheme.',
                       'tip': 'Our criteria is to minimize uh generator usage and maximize energy storage '
                              'and renewables in our optimization scheme.',
                       'timestamp': 6679,
                       'timestamp_seconds': 6679,
                       'timestamp_label': '[01:51:19]',
                       'url': 'https://www.youtube.com/watch?v=jdbEfUD9tR4&t=6679s',
                       'markdown': '[01:51:19](https://www.youtube.com/watch?v=jdbEfUD9tR4&t=6679s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'liYHH8aGizo',
                       'title': "Cummins' Battery Energy Storage System, Cummins India",
                       'channel': 'Cummins India Official',
                       'author': 'Cummins India Official',
                       'text': 'Operating in a real industrial environment, the system integrated with the '
                               "facility's energy ecosystem stores solar energy generated during the day "
                               'and supplies that stored energy during evening operations.',
                       'tip': 'Operating in a real industrial environment, the system integrated with the '
                              "facility's energy ecosystem stores solar energy generated during the day "
                              'and supplies that stored energy during evening operations.',
                       'timestamp': 60,
                       'timestamp_seconds': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=liYHH8aGizo&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=liYHH8aGizo&t=60s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0L-_16jhpOY',
                       'title': 'Battery Energy Storage Systems (BESS) in Puerto Rico',
                       'channel': 'Martin Energy Group',
                       'author': 'Martin Energy Group',
                       'text': 'This microgrid is comprised of two batteries and multiple engines.',
                       'tip': 'This microgrid is comprised of two batteries and multiple engines.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=0L-_16jhpOY&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=0L-_16jhpOY&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jcVk2HZjOJM',
                       'title': 'Advantages of Battery Energy Storage Systems (BESS) for electrical grid '
                                'stability',
                       'channel': 'Initial Learn With Me',
                       'author': 'Initial Learn With Me',
                       'text': 'This reduces strain on conventional power plants and helps to avoid costly '
                               'Peak demand charges.',
                       'tip': 'This reduces strain on conventional power plants and helps to avoid costly '
                              'Peak demand charges.',
                       'timestamp': 232,
                       'timestamp_seconds': 232,
                       'timestamp_label': '[00:03:52]',
                       'url': 'https://www.youtube.com/watch?v=jcVk2HZjOJM&t=232s',
                       'markdown': '[00:03:52](https://www.youtube.com/watch?v=jcVk2HZjOJM&t=232s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HcOoTzxPhRA',
                       'title': 'Energy Resilience with a Stryten Energy Lead BESS',
                       'channel': 'Stryten Energy',
                       'author': 'Stryten Energy',
                       'text': 'So we complemented that with 320 kilowatt hours, which is three days of '
                               'backup for their food pantry and, you know, medical supplies and so on '
                               'that they had to support that community.',
                       'tip': 'So we complemented that with 320 kilowatt hours, which is three days of '
                              'backup for their food pantry and, you know, medical supplies and so on that '
                              'they had to support that community.',
                       'timestamp': 32,
                       'timestamp_seconds': 32,
                       'timestamp_label': '[00:00:32]',
                       'url': 'https://www.youtube.com/watch?v=HcOoTzxPhRA&t=32s',
                       'markdown': '[00:00:32](https://www.youtube.com/watch?v=HcOoTzxPhRA&t=32s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yaIAx8iXCEs',
                       'title': 'Webinar - BESS for data centers: power, resilience & renewables',
                       'channel': 'ATA Insights Channel',
                       'author': 'ATA Insights Channel',
                       'text': 'So, no one is looking for battery suppliers only, but all we are looking '
                               'for integrators.',
                       'tip': 'So, no one is looking for battery suppliers only, but all we are looking '
                              'for integrators.',
                       'timestamp': 3327,
                       'timestamp_seconds': 3327,
                       'timestamp_label': '[00:55:27]',
                       'url': 'https://www.youtube.com/watch?v=yaIAx8iXCEs&t=3327s',
                       'markdown': '[00:55:27](https://www.youtube.com/watch?v=yaIAx8iXCEs&t=3327s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ZX9OHQGlU7Y',
                       'title': 'How Microgrids Work: DERs, Storage & Seamless Islanding',
                       'channel': 'PowerSecure, Inc.',
                       'author': 'PowerSecure, Inc.',
                       'text': 'For those with BES, batteries instantly form the micro grid and take on '
                               "the facility's connected load.",
                       'tip': 'For those with BES, batteries instantly form the micro grid and take on the '
                              "facility's connected load.",
                       'timestamp': 123,
                       'timestamp_seconds': 123,
                       'timestamp_label': '[00:02:03]',
                       'url': 'https://www.youtube.com/watch?v=ZX9OHQGlU7Y&t=123s',
                       'markdown': '[00:02:03](https://www.youtube.com/watch?v=ZX9OHQGlU7Y&t=123s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HlyBzmFD4CI',
                       'title': 'Shoals Battery Energy Storage System (BESS) Recombiner',
                       'channel': 'Shoals Technologies Group',
                       'author': 'Shoals Technologies Group',
                       'text': 'With configurations up to 4,000 amps and 24 circuits, plus optional '
                               'controls and flexible cabinets, they adapt to your project needs.',
                       'tip': 'With configurations up to 4,000 amps and 24 circuits, plus optional '
                              'controls and flexible cabinets, they adapt to your project needs.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=HlyBzmFD4CI&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=HlyBzmFD4CI&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'P2cckjfUqq4',
                       'title': 'Sunshine After Dark: How Batteries Are Taking Over the Grid',
                       'channel': 'Rising Renewables',
                       'author': 'Rising Renewables',
                       'text': 'In 1 year, the price spread batteries can earn fell by 85%.',
                       'tip': 'In 1 year, the price spread batteries can earn fell by 85%.',
                       'timestamp': 786,
                       'timestamp_seconds': 786,
                       'timestamp_label': '[00:13:06]',
                       'url': 'https://www.youtube.com/watch?v=P2cckjfUqq4&t=786s',
                       'markdown': '[00:13:06](https://www.youtube.com/watch?v=P2cckjfUqq4&t=786s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dkSJyRnL-8Y',
                       'title': 'How to Keep Your Battery Storage Project Eligible with FEOC Compliance',
                       'channel': 'EticaAG',
                       'author': 'EticaAG',
                       'text': 'This begins at a minimum of 55% in 2026, but rises to 75% by 2030.',
                       'tip': 'This begins at a minimum of 55% in 2026, but rises to 75% by 2030.',
                       'timestamp': 36,
                       'timestamp_seconds': 36,
                       'timestamp_label': '[00:00:36]',
                       'url': 'https://www.youtube.com/watch?v=dkSJyRnL-8Y&t=36s',
                       'markdown': '[00:00:36](https://www.youtube.com/watch?v=dkSJyRnL-8Y&t=36s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q2.'}]}
