from __future__ import annotations

CHAPTER_1 = {'id': 'Q1',
 'chapter_id': 'Q1',
 'chapter_number': 1,
 'question_number': 1,
 'slug': 'tribal-microgrids-and-energy-sovereignty',
 'question_prompt': 'What does it actually take for a tribal nation to own and operate its own microgrid, '
                    'and what does that ownership buy in resilience and economic self-determination?',
 'kicker': 'Q1 / THE BIG MONEY PLAYBOOKS',
 'title': 'Tribal Microgrids and Energy Sovereignty',
 'subtitle': 'Grid-connected versus islanded operation, solar-plus-storage resilience hubs, tribal utility '
             'ownership and outage track records, remote and off-grid community systems, organizing the '
             'transition, and federal clean-energy investment for tribal nations',
 'layout_template': 'opportunity_overview',
 'reading_time_minutes': 15,
 'executive_summary': 'Tribal energy operators converge on one point: microgrids are bought for service '
                      'quality, resilience and cost, with decarbonization as a secondary benefit. '
                      "Colville's chairman reports elders paying $500, $600 a month in winter electric "
                      "bills while the largest power producing facility sits on the reservation; Colusa's "
                      'Ken Ammon reports going from more than 50 outages a year to more than 14 years '
                      'without a single interruption, and cites DOE data putting tribal outages at 6.5 '
                      'times the national average. Mechanics are specific: solar plus storage at named '
                      'critical facilities, grid-forming inverters, transfer switches, third-party '
                      'tax-equity ownership flipping to the tribe. Practitioners split on grants versus '
                      'revenue, lithium versus lead acid, and nuclear at small scale [OATI — -K8WHNTrg6g @ '
                      '00:06:04] [OATI — ybZ1_ByD4y8 @ 00:00:56] [OATI — ybZ1_ByD4y8 @ 00:02:36]',
 'key_metrics': [{'label': 'Colusa Indian Energy outage record under island mode',
                  'metric': 'Colusa Indian Energy outage record under island mode',
                  'value': 'more than 14 years without a single power interruption',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Ken Ammon states the operating record at Colusa after arriving in December '
                             '2004 to finish a power plant',
                  'source': '[OATI — ybZ1_ByD4y8 @ 00:00:56]'},
                 {'label': 'Winter electric bills for Colville elders',
                  'metric': 'Winter electric bills for Colville elders',
                  'value': '$500, $600 a month in the winter',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Chairman Jared Michael Ericson describes elder electric bills driving the '
                             'microgrid push on the Colville Reservation',
                  'source': '[OATI — -K8WHNTrg6g @ 00:06:04]'},
                 {'label': 'Bad River solar and storage build at three critical facilities',
                  'metric': 'Bad River solar and storage build at three critical facilities',
                  'value': '500 kilowatts of solar with over a thousand kilowatt hours of battery storage',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Dan Wiggins describes the installed package serving the Chief Blackbird '
                             'admin building, wastewater plant and health and wellness center',
                  'source': '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:26:25]'},
                 {'label': 'Blue Lake Rancheria annual microgrid energy share',
                  'metric': 'Blue Lake Rancheria annual microgrid energy share',
                  'value': '40 to 50 percent of our energy use',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Blue Lake Rancheria spokesperson reports the business-as-usual annual '
                             'contribution, shifting with weather and sunshine',
                  'source': '[Blue Lake Rancheria — 6AsRfFOAnhs @ 00:01:27]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The operators who have actually energized tribal microgrids do not sell '
                              'them as climate projects. Chairman Jared Michael Ericson of the '
                              'Confederated Tribes of the Colville Reservation is blunt that '
                              '"decarbonization is an added benefit of all of this, but it\'s it\'s really '
                              'service quality, resilience during weather events, and then costs" [OATI — '
                              '-K8WHNTrg6g @ 00:06:39]. The cost pain is concrete: he reports "We had some '
                              'of our elders $500, $600 a month in the winter for electrical bill" [OATI — '
                              '-K8WHNTrg6g @ 00:06:04], and notes the contradiction that "We have the '
                              'largest power producing facility on our reservation. Yet we still have some '
                              'of the higher costs for our membership" [OATI — -K8WHNTrg6g @ 00:08:14]. '
                              'Ken Ammon at Colusa Indian Energy quantifies the reliability baseline from '
                              'the other side, citing Department of Energy data that tribal communities '
                              'reported electricity outages at 6.5 times the national average [OATI — '
                              'ybZ1_ByD4y8 @ 00:02:36], against a record at Colusa of "more than 14 years '
                              'without a single power interruption" [OATI — ybZ1_ByD4y8 @ 00:00:56]. Bill '
                              'Bailey of Cheq Bay Renewables names the same three drivers at Bad River: '
                              'expensive electricity, a 500-year flood, and sovereignty or energy '
                              'independence [Clean Energy Group / Clean Energy States Alliance — '
                              '2hjEYU50W6U @ 00:20:05]. Nobody in this group leads with emissions.',
                              'The second consensus item is what a microgrid actually is and what it must '
                              'be able to do. Blue Lake Rancheria\'s spokesperson defines it as "a mini '
                              'electrical grid" that can run connected to a larger regional grid "or what '
                              'they call in islanded mode where you disconnect from the larger grid and '
                              'generate your own electricity with your own resources such as a solar '
                              'array" [Blue Lake Rancheria — 6AsRfFOAnhs @ 00:00:20]. NREL\'s Bob Wood '
                              'frames the same structure as "a group of loads and sources and a discreet '
                              'electrical area" with two primary modes of operation, where a remote '
                              'facility is "always operating in Island mode" [U.S. Department of Energy — '
                              'lsiQLo3g9ww @ 00:08:10]. The Clean Energy Group walkthrough adds the '
                              'hardware that makes islanding real: during an outage the microgrid '
                              'automatically disconnects from the electrical grid through a transfer '
                              'switch, and that islanding lets the solar and battery system power the '
                              'facility independent from the grid [Clean Energy Group / Clean Energy '
                              'States Alliance — 7A7oVLoGG3U @ 00:00:21]. And they are explicit about the '
                              'trap for anyone buying panels alone: "Solar alone cannot provide backup '
                              'power when the power is out" [Clean Energy Group / Clean Energy States '
                              "Alliance — 7A7oVLoGG3U @ 00:01:33]. Hitachi Energy's narrator adds the "
                              'geographic case, defining a microgrid as "a small, self-contained network '
                              'that serves a local area" for communities not easily connected to national '
                              'grids [Hitachi Energy — wevWfRjzwFw @ 00:00:23].',
                              'The third agreement is on prerequisites: capacity, planning documents, and '
                              'realistic expectations about difficulty. Ericson warns that "micro grids '
                              'are not like an easy starting point for anyone" because of added design, '
                              'development and engineering expense, with use cases varying wildly by '
                              'ownership structure [OATI — -K8WHNTrg6g @ 00:03:56], and credits '
                              "outsourcing to OATI with jump-starting Colville's capacity [OATI — "
                              "-K8WHNTrg6g @ 00:14:04]. Blue Lake Rancheria's operator agrees on the "
                              'technical lift: dispatching excess solar into batteries "is a complex '
                              'process it\'s not trivial," and "writing the control software and getting '
                              'the right hardware in place to make that all happen smoothly and seamlessly '
                              'is a real job" [Blue Lake Rancheria — 6AsRfFOAnhs @ 00:01:04] [Blue Lake '
                              'Rancheria — 6AsRfFOAnhs @ 00:01:27]. Anthony Jacoby of Seneca Energy '
                              'insists the governance scaffolding comes first, warning that "without a '
                              "strong foundation the turbine's gonna fall over it's gonna be dangerous not "
                              'worth much," and crediting delivered projects to putting the foundation in '
                              'place first [U.S. Department of Energy — 9ApTy841-1U @ 00:44:39]. Dan '
                              'Wiggins used the 2012 and 2017 strategic energy plans plus the 2018 '
                              "emergency preparedness plan as the paper trail behind Bad River's build "
                              '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                              '00:42:08].'],
               'table': {'caption': 'Baseline problems and consensus prerequisites as stated by tribal '
                                    'energy operators [OATI — ybZ1_ByD4y8 @ 00:02:36]',
                         'headers': ['Operator / Community',
                                     'Baseline Problem Stated',
                                     'Consensus Prerequisite or Fix',
                                     'Expert Source'],
                         'rows': [['Colville Reservation, north central Washington',
                                   'Elder winter electric bills of $500, $600 a month in the winter',
                                   'Treat cost and service quality as the driver, decarbonization as an '
                                   'added benefit',
                                   '[OATI — -K8WHNTrg6g @ 00:06:04]'],
                                  ['Colusa Indian Energy, Northern California',
                                   'Tribal outages at 6.5 times the national average per Department of '
                                   'Energy data',
                                   'Own the generation and run full-time island mode with trained tribal '
                                   'staff',
                                   '[OATI — ybZ1_ByD4y8 @ 00:02:36]'],
                                  ['Bad River Band, Odena, Wisconsin',
                                   '2016 flood knocked out the health and wellness center and the '
                                   'emergency operations center',
                                   'Place solar plus storage at the three facilities that must never go '
                                   'dark',
                                   '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                                   '00:25:29]'],
                                  ['Blue Lake Rancheria, coastal Humboldt County',
                                   'Control software and hardware integration described as a real job, not '
                                   'trivial',
                                   'Budget engineering effort for seamless islanding before buying arrays',
                                   '[Blue Lake Rancheria — 6AsRfFOAnhs @ 00:01:27]'],
                                  ['Hopi villages, Arizona',
                                   'Nearly 35% of Hopi households do not have access to electricity, plus '
                                   'frequent extended outages',
                                   'Stack awards so solar capability connects to a new power grid and '
                                   'storage system',
                                   '[U.S. Environmental Protection Agency — gl1bZGOW-iY @ 00:00:14]'],
                                  ['Marble Bar, Western Australian outback',
                                   'Diesel fuel shipped in at great cost on a 450 kilometer round trip',
                                   'Manage and store natural resources near the point of consumption',
                                   '[Hitachi Energy — wevWfRjzwFw @ 00:00:54]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["Bad River's build is the cleanest documented execution sequence. Dan "
                              'Wiggins reports installing "500k kilowatts of solar with over a thousand '
                              'kilowatt hours of battery storage at three crucial facilities" [Clean '
                              'Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:26:25], with '
                              'resilience measured in "days if not weeks" [Clean Energy Group / Clean '
                              'Energy States Alliance — 2hjEYU50W6U @ 00:26:57]. The configurations differ '
                              'deliberately by facility: the Chief Blackbird admin building runs 24 kW DC '
                              'with a 10 kW battery feeding an emergency panel only, grid-forming [Clean '
                              'Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:36:06]; the '
                              'wastewater plant runs 200 kW DC, a 250 kW inverter and a 200 kW battery, '
                              'non-grid-forming [Clean Energy Group / Clean Energy States Alliance — '
                              '2hjEYU50W6U @ 00:38:14]. On economics Wiggins states the three systems '
                              '"have been estimated up to about fifty eight thousand dollars a year" in '
                              'reduced electrical bills [Clean Energy Group / Clean Energy States Alliance '
                              '— 2hjEYU50W6U @ 00:31:53], while ranking priorities as "when the lights go '
                              "on i want the buildings to stay on we're thinking resiliency first we'll "
                              'think about the financials later on" [Clean Energy Group / Clean Energy '
                              "States Alliance — 2hjEYU50W6U @ 00:32:32]. DOE's Imre Gyuk offers the "
                              'comparison case at Sterling, Massachusetts, where "this project will pay '
                              'back in six years" [Clean Energy Group / Clean Energy States Alliance — '
                              '2hjEYU50W6U @ 00:10:29].',
                              "Colusa's asset stack shows the same logic executed over two decades of "
                              'additions. Ken Ammon describes a 2004 cogeneration plant designed to run in '
                              'island mode away from PG&E [OATI — ybZ1_ByD4y8 @ 00:06:15], then: "In 2012, '
                              'we commissioned the backup power project which added a 4 MW battery UPS '
                              'system" alongside 4 MW of diesel backup, after which "we\'ve had zero power '
                              'outages" [OATI — ybZ1_ByD4y8 @ 00:06:36]. In 2014 came 500 kW of solar '
                              'parking canopies and 100 kW of rooftop solar PV, with grant-funded '
                              'expansion to 1.1 MW of solar PV [OATI — ybZ1_ByD4y8 @ 00:06:55]. The '
                              'commercial model is a for-profit wholly owned by the tribe, with a handoff '
                              'design: a one to two-year runway after commissioning, then hand the keys '
                              'and trained staff to the tribe, because "We don\'t want to be a leech on '
                              'the backs of tribes for decades or into perpetuity like every other energy '
                              'corporation on Earth" [OATI — ybZ1_ByD4y8 @ 00:08:13]. Pipeline numbers are '
                              'stated plainly: a signed MOU for a 1.25 gigawatt data center power project '
                              'at Colusa [OATI — ybZ1_ByD4y8 @ 00:10:49], plus "an additional 6 gigawatts '
                              'of data center power projects in our pipeline across many tribal sites '
                              'throughout the country" [OATI — ybZ1_ByD4y8 @ 00:11:10].',
                              'Sizing discipline and engineering rules come from the people who model and '
                              'build the equipment. Bob Wood warns that "round trip efficiency is '
                              'typically around 90 percent this means that if you put one megawatt hour '
                              'into a battery you\'re only going to get point nine out of it" [U.S. '
                              'Department of Energy — lsiQLo3g9ww @ 00:34:46], and that cycling full depth '
                              '"ten times a day the battery is probably not going to last more than a '
                              'couple years" [U.S. Department of Energy — lsiQLo3g9ww @ 00:35:05]. He also '
                              'argues redundancy beats monoliths: "it can be sometimes more resilient to '
                              'have say five one megawatt generators than one five megawatt generator" '
                              '[U.S. Department of Energy — lsiQLo3g9ww @ 00:19:23]. On the load side, the '
                              'leephillipsdesign walkthrough prescribes obtaining "a full year of electric '
                              'bill data" with "15-minute increments would be ideal" before sizing '
                              'anything [leephillipsdesign — 5uSOp9tvVrA @ 00:04:13], and names the '
                              'inverter and distribution unit "the brain of the operation" '
                              '[leephillipsdesign — 5uSOp9tvVrA @ 00:01:28]. Amy Simkins of muGrid '
                              'quantifies the payoff of load discipline at Bad River, reporting "almost 70 '
                              'percent confidence of running almost indefinitely" in the stochastic '
                              'resilience model [Clean Energy Group / Clean Energy States Alliance — '
                              '2hjEYU50W6U @ 01:03:42].'],
               'table': {'caption': 'Equipment specifications, pricing and operating rules as stated by '
                                    'builders and modelers [Clean Energy Group / Clean Energy States '
                                    'Alliance — 2hjEYU50W6U @ 00:26:25]',
                         'headers': ['Mechanic or Spec',
                                     'Stated Numbers',
                                     'Operating Rule or Note',
                                     'Expert Source'],
                         'rows': [['Bad River health and wellness center microgrid',
                                   '300 kW DC solar, 250 kW AC inverter, 200 kW battery, grid-forming',
                                   'Largest of the three systems and the designated community refuge',
                                   '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                                   '00:39:16]'],
                                  ['Colusa backup power project commissioned in 2012',
                                   '4 MW battery UPS system plus 4 MW diesel backup',
                                   'Ammon reports zero power outages since that commissioning',
                                   '[OATI — ybZ1_ByD4y8 @ 00:06:36]'],
                                  ['Sterling Massachusetts storage payback cited by Imre Gyuk',
                                   'Capital cost about 2.7 million, one million dollars saved in avoided '
                                   'cost by about two years',
                                   'Payback driven by arbitrage on monthly and annual peaks',
                                   '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                                   '00:11:35]'],
                                  ['Battery round trip efficiency and cycling limits',
                                   'About 90 percent round trip; one megawatt hour in yields point nine '
                                   'out',
                                   'Deep daily cycling shortens life to a couple of years per Bob Wood',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 00:34:46]'],
                                  ['Desert lead acid bank depth-of-discharge rule',
                                   'Never below sixty percent, typically seventy percent before generator '
                                   'start',
                                   'Rule kept the bank alive in 115 degree ambient conditions',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 01:44:23]'],
                                  ['Blue Lake Rancheria Tesla power pack fleet',
                                   'One megawatt community-scale unit and a 169 kilowatt facility-scale '
                                   'unit',
                                   'No net metering; all power consumed on site rather than exported',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 01:50:26]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator Shortcuts That Shaved Cost, Time and Downtime',
                           'body': 'The practitioners who have already commissioned tribal microgrids '
                                   'share a handful of unglamorous moves that decide whether the system '
                                   'survives year three: cut load before buying more battery, pick '
                                   'grid-forming hardware only where you need it, and route tax benefits '
                                   'through a third party until the tribe can absorb them [Clean Energy '
                                   'Group / Clean Energy States Alliance — 2hjEYU50W6U @ 01:03:42] [Clean '
                                   'Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 01:14:16]',
                           'items': ['Trim load instead of oversizing storage: Amy Simkins reports a 10% '
                                     'load cut is a tremendous improvement and a 20% cut approaches '
                                     'indefinite year-round operation at Bad River [Clean Energy Group / '
                                     'Clean Energy States Alliance — 2hjEYU50W6U @ 01:03:42] [Clean Energy '
                                     'Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:36:06]',
                                     'Flip ownership on a clock: Bad River used third-party ownership for '
                                     'tax monetization with the tribe eventually 100 percent owner in '
                                     'about six to seven years [Clean Energy Group / Clean Energy States '
                                     'Alliance — 2hjEYU50W6U @ 01:14:16]',
                                     'Pull a full year of interval data before specifying anything, '
                                     'because 15-minute increments would be ideal for finding where and '
                                     'when peak use actually occurs [leephillipsdesign — 5uSOp9tvVrA @ '
                                     '00:04:13]',
                                     'Skip 24/7 staffing: Jana reports daily check-ins instead, since '
                                     'monitoring capacity will drive how complex your microgrid can be '
                                     '[U.S. Department of Energy — lsiQLo3g9ww @ 01:48:08]']},
               'sop_steps': [{'step': 1,
                              'title': 'Fix the drivers and the critical load list before hardware',
                              'action': 'Name the three reasons the project exists and the exact buildings '
                                        'that must stay energized.',
                              'detail': "Bill Bailey states Bad River's three drivers as expensive "
                                        'electricity, a 500-year flood, and sovereignty or energy '
                                        'independence [Clean Energy Group / Clean Energy States Alliance — '
                                        '2hjEYU50W6U @ 00:20:05], and Dan Wiggins points to the 2016 flood '
                                        'that knocked out the health and wellness center and the emergency '
                                        'operations center as the reason those facilities topped the list '
                                        '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U '
                                        '@ 00:25:29]'},
                             {'step': 2,
                              'title': 'Build the plan and the approval chain that releases money',
                              'action': 'Stand up a steering committee, a dated strategic energy plan, and '
                                        'a scored decision matrix.',
                              'detail': 'Anthony Jacoby describes an energy steering committee formed in '
                                        '2014 producing a five-year strategic energy plan revisited '
                                        'annually, with projects scored 1 to 10 on weighted criteria '
                                        'before moving to the commission, budget and finance, council and '
                                        'president signature [U.S. Department of Energy — 9ApTy841-1U @ '
                                        '00:35:16] [U.S. Department of Energy — 9ApTy841-1U @ 00:41:14]'},
                             {'step': 3,
                              'title': 'Size generation, storage and transitions to the measured load',
                              'action': 'Model the economics over the asset life, then choose grid-forming '
                                        'and transition behavior per facility.',
                              'detail': 'Bob Wood describes a techno-economic model testing storage, PV '
                                        'and wind for the lowest cost over the course of 20 years, and '
                                        'distinguishes a closed transition with no loss of power from an '
                                        'open transition that produces a short duration outage anywhere '
                                        'from a few seconds to a couple minutes [U.S. Department of Energy '
                                        '— lsiQLo3g9ww @ 00:14:32] [U.S. Department of Energy — '
                                        'lsiQLo3g9ww @ 00:25:36]'},
                             {'step': 4,
                              'title': 'Execute construction, interconnection and commissioning on a '
                                       'tracked calendar',
                              'action': 'Hold vendor and engineering teams to dated milestones and keep '
                                        'monitoring in the meeting agenda.',
                              'detail': 'Wiggins walks the actual calendar at Bad River: grant submitted '
                                        'April 29 and awarded in September, site visit January 24 and 25, '
                                        'project awarded in May, construction executed October 8 2020, '
                                        'interconnection applications in January 2021, and virtual '
                                        'commissioning May 14, with muGrid and Entec tracking '
                                        'independently in quarterly meetings [Clean Energy Group / Clean '
                                        'Energy States Alliance — 2hjEYU50W6U @ 00:27:36] [Clean Energy '
                                        'Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:34:27]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is over who should own the asset and when the tribe '
                              'takes the keys. Ken Ammon runs Colusa Indian Energy as a for-profit wholly '
                              'owned by the Colusa tribe and builds in a deliberate exit: a one to '
                              'two-year runway after commissioning, then hand the keys to the tribe with '
                              'trained staff already in place, because "We don\'t want to be a leech on '
                              'the backs of tribes for decades or into perpetuity like every other energy '
                              'corporation on Earth" [OATI — ybZ1_ByD4y8 @ 00:08:13]. Bad River took the '
                              'opposite route on purpose, using third-party ownership to monetize tax '
                              'credits, with Dan Wiggins stating "the end goal of this obviously is to '
                              'turn this around the tribe will eventually be 100 owners of this in about '
                              'six to seven years" [Clean Energy Group / Clean Energy States Alliance — '
                              '2hjEYU50W6U @ 01:14:16]. Sarah Drescher at Forest County Potawatomi puts '
                              'the cost of that flip bluntly: with tax-investor structures the tribe '
                              'receives less benefit in years one through five, which is why she favors '
                              'tribe-to-tribe land and capital partnerships in lieu of a lease [U.S. '
                              'Department of Energy — 9ApTy841-1U @ 02:00:17]. Ammon also rejects the '
                              'sequence most utilities use, where a utility designs the project and only '
                              'then approaches the tribe for land, a crossing, or an approval, since "by '
                              'then, the largest decisions... have already been made" [OATI — ybZ1_ByD4y8 '
                              '@ 00:12:09].',
                              'Practitioners also disagree on whether a microgrid is a sensible first '
                              'move. Chairman Jared Michael Ericson of the Confederated Tribes of the '
                              'Colville Reservation says flatly that "micro grids are not like an easy '
                              'starting point for anyone," pointing to the added design, development, and '
                              'engineering expense and to use cases that vary wildly by ownership '
                              'structure [OATI — -K8WHNTrg6g @ 00:03:56]. Anthony Jacoby at Seneca Nation '
                              'argues the opposite ordering entirely: build governance first, because '
                              '"without a strong foundation the turbine\'s gonna fall over it\'s gonna be '
                              'dangerous not worth much," and credits the foundation-first sequence for '
                              'the roughly four megawatts of renewables Seneca eventually installed [U.S. '
                              "Department of Energy — 9ApTy841-1U @ 00:44:39]. Seneca's chartered entity "
                              'grew to seven individuals, three in natural gas and three in energy and '
                              'telecom, with Jacoby as "the seventh" where "everybody has to wear multiple '
                              'hats" [U.S. Department of Energy — 9ApTy841-1U @ 00:37:49]. Drescher '
                              'refuses to generalize from her own record, saying "my blueprint won\'t work '
                              'for everybody" and "our initial efforts are only a starting point they are '
                              'not a directive" [U.S. Department of Energy — 9ApTy841-1U @ 01:10:14]. '
                              'Ammon compresses the same caution into a rule of thumb: "If you know one '
                              'tribe, you know one tribe" [OATI — ybZ1_ByD4y8 @ 00:18:42]. [Clean Energy '
                              'Group / Clean Energy States Alliance — 2hjEYU50W6U @ 01:14:16]',
                              'On generation technology the disagreements are explicit and sometimes '
                              'hostile. Jana Ganion of Blue Lake Rancheria dismisses small-scale nuclear '
                              'outright, citing the Humboldt Bay plant about 20 miles away that cost $33 '
                              'million to build in the 60s and $1.02 billion to deal with to date, '
                              'concluding "we just absolutely don\'t think that nuclear on a smaller scale '
                              'makes sense it creates significant burdens for communities" [U.S. '
                              "Department of Energy — lsiQLo3g9ww @ 01:53:15]. Colville's chairman keeps "
                              'nuclear fission in the pipeline alongside pumped storage, solar, and hydro, '
                              'distinguishing fission from fusion and noting Washington Department of '
                              "Health oversight [OATI — -K8WHNTrg6g @ 00:14:32]. Dave Messier's team "
                              'reviewed other technologies and landed on a qualified verdict: "solar PV is '
                              "not the perfect solution but it's the best available solution after we "
                              'reviewed other technologies," targeting a 20 to 25% reduction in annual '
                              'fuel use [U.S. Department of Energy — lsiQLo3g9ww @ 01:58:11]. Tombo '
                              "Banda's lever is cheaper hardware rather than different hardware, sourcing "
                              'second-life EV and electric-bus batteries that "can be up to 40 percent '
                              'cheaper than new ones" [TED — ngk7VVyveu8 @ 00:08:02]. Ramez Naam argues '
                              'the bottleneck is neither technology nor cost but build-out: "the even '
                              'larger problem is this: We need to build out the grid" [TED — EAU5D8hqIUI @ '
                              '00:07:28].'],
               'table': {'caption': 'Competing tribal and remote microgrid playbooks as taught by the '
                                    'speakers [OATI — ybZ1_ByD4y8 @ 00:08:13] [Clean Energy Group / Clean '
                                    'Energy States Alliance — 2hjEYU50W6U @ 01:14:16]',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Ownership handoff timing after commissioning',
                                   'One to two-year runway, then hand keys to the tribe with trained staff',
                                   'Third-party owner first, tribe becomes 100 owners in about six to '
                                   'seven years',
                                   '[OATI — ybZ1_ByD4y8 @ 00:08:13]'],
                                  ['Whether a microgrid is a good first project',
                                   'Microgrids are not an easy starting point, added design and '
                                   'engineering expense',
                                   'Build governance foundation first, then projects follow without '
                                   'falling over',
                                   '[OATI — -K8WHNTrg6g @ 00:03:56]'],
                                  ['Small-scale nuclear as a resilience resource',
                                   'Rejected outright, creates significant burdens for communities',
                                   'Kept in pipeline as fission alongside pumped storage, solar and hydro',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 01:53:15]'],
                                  ['Resilience valuation versus financial return ordering',
                                   'Resiliency first, think about the financials later on',
                                   'Lower your highest cost rates as much as possible for economic benefit',
                                   '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                                   '00:32:32]'],
                                  ['Battery sourcing strategy for cost reduction',
                                   'Second-life EV batteries up to 40 percent cheaper than new ones',
                                   'Keep lead acid, lithium would mean changing the charge controllers and '
                                   'all that',
                                   '[TED — ngk7VVyveu8 @ 00:08:02]'],
                                  ['Backup generation preference during outages',
                                   'Solar and battery storage microgrids are more reliable than gas or '
                                   'diesel generators',
                                   'Legacy diesel retained as last resort behind solar PV and battery '
                                   'storage',
                                   '[Clean Energy Group / Clean Energy States Alliance — 7A7oVLoGG3U @ '
                                   '00:01:49]']]},
               'key_metrics': [{'label': 'Target developer return to compete with other infrastructure',
                                'metric': 'Target developer return to compete with other infrastructure',
                                'value': '12 percent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Tombo Banda contrasts the current five to six percent '
                                           'mini-grid return against commercial and industrial solar or '
                                           'toll roads.',
                                'source': '[TED — ngk7VVyveu8 @ 00:04:56]'},
                               {'label': 'Tribal ownership transfer horizon at Bad River',
                                'metric': 'Tribal ownership transfer horizon at Bad River',
                                'value': 'about six to seven years',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Dan Wiggins describes the third-party ownership flip that lets '
                                           'the tribe end up as full owner.',
                                'source': '[Clean Energy Group / Clean Energy States Alliance — '
                                          '2hjEYU50W6U @ 01:14:16]'},
                               {'label': 'Second-life EV battery discount versus new cells',
                                'metric': 'Second-life EV battery discount versus new cells',
                                'value': 'up to 40 percent cheaper',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Banda's cost-side lever uses retired EV and electric-bus packs "
                                           'from the US, Europe and Asia.',
                                'source': '[TED — ngk7VVyveu8 @ 00:08:02]'},
                               {'label': 'Blue Lake Rancheria microgrid share of annual energy use',
                                'metric': 'Blue Lake Rancheria microgrid share of annual energy use',
                                'value': '40 to 50 percent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Business-as-usual contribution that shifts with weather '
                                           'conditions and amount of sunshine.',
                                'source': '[Blue Lake Rancheria — 6AsRfFOAnhs @ 00:01:27]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The equipment failures practitioners report are mundane and expensive. At '
                              'the desert site described in the DOE session, the original two charge '
                              'controllers were compatible with the system but "never really charged the '
                              'batteries," so the solar panels fed the controllers while "the batteries '
                              'didn\'t power the inverters," a gap caught in the first couple of months '
                              'against the three-stage bulk, absorbent, float benchmark [U.S. Department '
                              'of Energy — lsiQLo3g9ww @ 01:39:45]. The intermediate fix failed too: micro '
                              'inverters on each panel, branded circa 2009, and "that didn\'t work either" '
                              'until they switched to Outback with three charge controllers and got the '
                              'batteries topped off every day, yielding "ten years straight no issues" '
                              "[U.S. Department of Energy — lsiQLo3g9ww @ 01:40:19]. Bob Wood's cycling "
                              'warning explains why operators guard depth of discharge so aggressively: '
                              '"if you charge it to a hundred percent and this serves it\'s a zero percent '
                              'and you do that ten times a day the battery is probably not going to last '
                              'more than a couple years," while 40 to 60 percent once a day "could last '
                              'thirty years" [U.S. Department of Energy — lsiQLo3g9ww @ 00:35:05]. He also '
                              'prices the physics loss directly, noting round trip efficiency is typically '
                              'around 90 percent so one megawatt hour in returns only point nine out [U.S. '
                              'Department of Energy — lsiQLo3g9ww @ 00:34:46].',
                              'The second trap is regulatory and commercial friction that caps the asset '
                              'after it is built. Blue Lake Rancheria can only export up to 100 kilowatts '
                              'and Ganion notes "there\'s no actual technological reason for that," while '
                              'on CPUC Section 216 she concedes "I actually don\'t have an answer for it '
                              'we obviously own and operate a micro grid" [U.S. Department of Energy — '
                              "lsiQLo3g9ww @ 01:56:06]. Drescher reports Wisconsin's system does not "
                              'encourage overproduction and that surplus sold back to the utility fetched '
                              'about "a penny a kilowatt hour," which reframes the whole design target '
                              'toward cutting the highest cost rates instead of maximizing generation '
                              '[U.S. Department of Energy — 9ApTy841-1U @ 01:16:34]. Bob Wood catalogs the '
                              'recurring constraints as minimum power import requirements, net metering or '
                              'export bans, and generator run-time limits, adding that "most of them can '
                              'be worked around" but that they vary by state and utility [U.S. Department '
                              'of Energy — lsiQLo3g9ww @ 01:53:59]. The leephillipsdesign walkthrough '
                              'names an engineering version of the same trap: most inverters need AC '
                              'signals from the grid to operate and are designed to prevent islanding '
                              '"primarily for grid workers safety" [leephillipsdesign — 5uSOp9tvVrA @ '
                              '00:02:31].',
                              'Funding, human capacity, and community consent are the third failure '
                              "cluster. Bad River's 2021 DOE grant was not awarded, and the team concluded "
                              'grants are "not going to be 100 of the answer," after an earlier elder '
                              'objection to tree-cutting forced community acceptance work [Clean Energy '
                              "Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:50:19]. Colville's "
                              'chairman describes the same squeeze from the demand side, noting "it\'s '
                              'just hard to find funding for grid resiliency" while elders faced $500, '
                              '$600 a month winter electric bills on an Avista line with frequent outages '
                              '[OATI — -K8WHNTrg6g @ 00:05:16]. Hopi Vice Chairman Andrews describes the '
                              'opposite problem, an administrative firehose where "you\'re drinking '
                              'through a fire hose at some point in time when all the stuff comes into our '
                              'offices," which is how his office ended up "knowing this from the $25 '
                              'million and not knowing the $20 million that was on top of that" [U.S. '
                              'Environmental Protection Agency — gl1bZGOW-iY @ 00:17:21]. Ganion adds the '
                              'capital-markets mismatch: impact investors want $100 million-plus projects '
                              'while tribal projects sit "between zero and 20 30 40 50 million" [U.S. '
                              "Department of Energy — 9ApTy841-1U @ 01:58:45]. Ammon's personal cost check "
                              'is the bluntest: "I probably lost a decade off my life trying to keep this '
                              'thing up and running" [OATI — ybZ1_ByD4y8 @ 00:09:30].'],
               'table': {'caption': 'Firsthand failure modes and the economics checks speakers applied '
                                    'afterward [U.S. Department of Energy — lsiQLo3g9ww @ 01:40:19]',
                         'headers': ['Failure Mode',
                                     'What Actually Happened',
                                     'Economics Check Applied',
                                     'Expert Source'],
                         'rows': [['Charge controllers never charged the battery bank',
                                   'Panels fed controllers but batteries did not power the inverters, '
                                   'caught in first couple of months',
                                   'Swapped to Outback with three smaller controllers, then ten years '
                                   'straight no issues',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 01:39:45]'],
                                  ['Deep daily cycling destroying battery life',
                                   'Charging to a hundred percent and serving to zero ten times a day',
                                   'Hold 40 to 60 percent once a day and the battery could last thirty '
                                   'years',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 00:35:05]'],
                                  ['Surplus generation worth almost nothing',
                                   'Wisconsin rules do not encourage overproduction and block net metering '
                                   'for most installations',
                                   'Overproduction sold to the utility at about a penny a kilowatt hour',
                                   '[U.S. Department of Energy — 9ApTy841-1U @ 01:16:34]'],
                                  ['Grant stack failing to close the gap',
                                   'The 2021 DOE grant was not awarded after an elder objection over '
                                   'tree-cutting',
                                   'Team concluded grants are not going to be 100 of the answer',
                                   '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                                   '00:50:19]'],
                                  ['Oversized array with no outlet for surplus',
                                   'Reduced consumption left extra generation just lost to heat with no '
                                   'grid or larger storage',
                                   'Kept the depth-of-discharge floor at sixty percent, typically seventy '
                                   'before generator start',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 01:46:49]'],
                                  ['Unplanned transition leaves a visible outage',
                                   'Open transition causes a short duration outage from a few seconds to a '
                                   'couple minutes',
                                   'Avoidance methods are expensive and complex to implement and not '
                                   'typically done',
                                   '[U.S. Department of Energy — lsiQLo3g9ww @ 00:25:56]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Pre-Build Gate Derived From Practitioner Losses',
                           'body': 'Before signing hardware, run the four checks the speakers learned by '
                                   'losing money and sleep on live tribal systems, starting from the '
                                   'admission that "micro grids are not like an easy starting point for '
                                   'anyone" [OATI — -K8WHNTrg6g @ 00:03:56].',
                           'items': ['Confirm the controllers actually reach all three charging stages of '
                                     'bulk, absorbent, float before accepting commissioning, because the '
                                     'original two controllers never really charged the batteries [U.S. '
                                     'Department of Energy — lsiQLo3g9ww @ 01:39:45].',
                                     'Write the depth-of-discharge rule into operations up front: do not '
                                     'let the batteries get below sixty percent, typically seventy percent '
                                     'before kicking a generator on [U.S. Department of Energy — '
                                     'lsiQLo3g9ww @ 01:44:23].',
                                     'Price the export and interconnection ceiling first, since one '
                                     'operator can only export up to 100 kilowatts with no actual '
                                     'technological reason for that limit [U.S. Department of Energy — '
                                     'lsiQLo3g9ww @ 01:56:06].',
                                     'Budget staffing for daily checks rather than a control room, since '
                                     'the idea is to check in on a daily basis without a person sitting '
                                     'there watching screens all the time [U.S. Department of Energy — '
                                     'lsiQLo3g9ww @ 01:48:08].']},
               'key_metrics': [{'label': 'Round trip efficiency loss on stored energy',
                                'metric': 'Round trip efficiency loss on stored energy',
                                'value': 'typically around 90 percent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Bob Wood of NREL notes one megawatt hour in returns only point '
                                           'nine out of the battery.',
                                'source': '[U.S. Department of Energy — lsiQLo3g9ww @ 00:34:46]'},
                               {'label': 'Elder winter electric bills on the Colville Reservation',
                                'metric': 'Elder winter electric bills on the Colville Reservation',
                                'value': '$500, $600 a month',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Chairman Ericson cites the winter bills that drove the '
                                           'resilience and cost case, alongside how hard resiliency '
                                           'funding is to find.',
                                'source': '[OATI — -K8WHNTrg6g @ 00:06:04]'},
                               {'label': 'Bad River estimated annual electric bill savings',
                                'metric': 'Bad River estimated annual electric bill savings',
                                'value': 'up to about fifty eight thousand dollars a year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Dan Wiggins' estimate across the three solar plus storage "
                                           'systems at Bad River critical facilities.',
                                'source': '[Clean Energy Group / Clean Energy States Alliance — '
                                          '2hjEYU50W6U @ 00:31:53]'},
                               {'label': 'Hopi households without access to electricity',
                                'metric': 'Hopi households without access to electricity',
                                'value': 'Nearly 35%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Administrator Michael Regan adds that households that are '
                                           'connected often experience frequent and extended outages.',
                                'source': '[U.S. Environmental Protection Agency — gl1bZGOW-iY @ '
                                          '00:00:14]'}]}],
 'pull_quote': "We don't want to be a leech on the backs of tribes for decades or into perpetuity like "
               'every other energy corporation on Earth. [OATI — ybZ1_ByD4y8 @ 00:08:13]',
 'diagram_id': 'diag-01',
 'action_checklist': ['Pull a full year of electric bill data showing consumption throughout each day, '
                      'with 15-minute increments as the ideal granularity, before sizing anything '
                      '[leephillipsdesign — 5uSOp9tvVrA @ 00:04:13].',
                      'Stand up the governance foundation first, because without a strong foundation the '
                      'turbine is going to fall over and not be worth much [U.S. Department of Energy — '
                      '9ApTy841-1U @ 00:44:39].',
                      'Write a five-year strategic energy plan and revisit it annually, run candidate '
                      'projects through a weighted decision matrix scored 1 to 10 [U.S. Department of '
                      'Energy — 9ApTy841-1U @ 00:35:16]. [U.S. Department of Energy — 9ApTy841-1U @ '
                      '00:41:14]',
                      'Target the critical facilities first, as Bad River did by installing 500 kilowatts '
                      'of solar with over a thousand kilowatt hours of battery storage at three crucial '
                      'facilities [Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ '
                      '00:26:25].',
                      'Set the depth-of-discharge floor in writing so batteries never drop below sixty '
                      'percent, typically seventy percent before the generator starts [U.S. Department of '
                      'Energy — lsiQLo3g9ww @ 01:44:23].',
                      'Plan an ownership handoff with a one to two-year runway after commissioning and '
                      'trained tribal staff ready to take the keys [OATI — ybZ1_ByD4y8 @ 00:08:13].'],
 'statutory_citations': [{'title': 'OATI — Fourteen Years Without an Outage: Ken Ahmann on Tribal Energy '
                                   'Ownership [00:08:13]',
                          'url': 'https://www.youtube.com/watch?v=ybZ1_ByD4y8&t=493s',
                          'relevance': 'Primary practitioner testimony on tribal ownership handoff runways '
                                       'and rejecting perpetual outside energy-corporation control.'},
                         {'title': 'Clean Energy Group / Clean Energy States Alliance — Bad River Band '
                                   'Microgrid: Solar+Storage for Tribal Energy Sovereignty and Resilience '
                                   '(7.22.21) [01:14:16]',
                          'url': 'https://www.youtube.com/watch?v=2hjEYU50W6U&t=4456s',
                          'relevance': 'Primary practitioner testimony on third-party ownership for tax '
                                       'monetization and the path to full tribal ownership.'},
                         {'title': 'OATI — Tribes are using microgrids to improve resilience and expand '
                                   'economic opportunity [00:06:04]',
                          'url': 'https://www.youtube.com/watch?v=-K8WHNTrg6g&t=364s',
                          'relevance': 'Primary practitioner testimony on elder winter electric bills, '
                                       'resiliency funding scarcity, and tribal utility ambitions.'},
                         {'title': 'U.S. Department of Energy — Tribal Microgrids, Energy Storage, and '
                                   'Resilience [00:35:05]',
                          'url': 'https://www.youtube.com/watch?v=lsiQLo3g9ww&t=2105s',
                          'relevance': 'Primary practitioner testimony on storage cycling limits, round '
                                       'trip efficiency, and microgrid control layers.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '-K8WHNTrg6g',
                       'title': 'Tribes are using microgrids to improve resilience and expand economic '
                                'opportunity',
                       'channel': 'OATI',
                       'author': 'OATI',
                       'text': 'But um what I think is really fascinating about this project is that micro '
                               'grids are not like an easy starting point for anyone.',
                       'tip': 'But um what I think is really fascinating about this project is that micro '
                              'grids are not like an easy starting point for anyone.',
                       'timestamp': 236,
                       'timestamp_seconds': 236,
                       'timestamp_label': '[00:03:56]',
                       'url': 'https://www.youtube.com/watch?v=-K8WHNTrg6g&t=236s',
                       'markdown': '[00:03:56](https://www.youtube.com/watch?v=-K8WHNTrg6g&t=236s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-K8WHNTrg6g',
                       'title': 'Tribes are using microgrids to improve resilience and expand economic '
                                'opportunity',
                       'channel': 'OATI',
                       'author': 'OATI',
                       'text': 'We had some of our elders $500, $600 a month in the winter for electrical '
                               'bill.',
                       'tip': 'We had some of our elders $500, $600 a month in the winter for electrical '
                              'bill.',
                       'timestamp': 364,
                       'timestamp_seconds': 364,
                       'timestamp_label': '[00:06:04]',
                       'url': 'https://www.youtube.com/watch?v=-K8WHNTrg6g&t=364s',
                       'markdown': '[00:06:04](https://www.youtube.com/watch?v=-K8WHNTrg6g&t=364s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'wevWfRjzwFw',
                       'title': 'Microgrids provide reliable electricity to remote communities',
                       'channel': 'Hitachi Energy',
                       'author': 'Hitachi Energy',
                       'text': 'On Robben Island, the former apartheid prison and now World Heritage Site, '
                               'diesel use has been cut by 75%, while Kodiak Island now gets 99% of its '
                               'power from renewable sources.',
                       'tip': 'On Robben Island, the former apartheid prison and now World Heritage Site, '
                              'diesel use has been cut by 75%, while Kodiak Island now gets 99% of its '
                              'power from renewable sources.',
                       'timestamp': 69,
                       'timestamp_seconds': 69,
                       'timestamp_label': '[00:01:09]',
                       'url': 'https://www.youtube.com/watch?v=wevWfRjzwFw&t=69s',
                       'markdown': '[00:01:09](https://www.youtube.com/watch?v=wevWfRjzwFw&t=69s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'wevWfRjzwFw',
                       'title': 'Microgrids provide reliable electricity to remote communities',
                       'channel': 'Hitachi Energy',
                       'author': 'Hitachi Energy',
                       'text': "For us it's a 450 kilometer round trip.",
                       'tip': "For us it's a 450 kilometer round trip.",
                       'timestamp': 54,
                       'timestamp_seconds': 54,
                       'timestamp_label': '[00:00:54]',
                       'url': 'https://www.youtube.com/watch?v=wevWfRjzwFw&t=54s',
                       'markdown': '[00:00:54](https://www.youtube.com/watch?v=wevWfRjzwFw&t=54s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6AsRfFOAnhs',
                       'title': "The Blue Lake Rancheria Tribe's Microgrid",
                       'channel': 'Blue Lake Rancheria',
                       'author': 'Blue Lake Rancheria',
                       'text': "In business as usual we're reducing our pollution typically on an annual "
                               'basis the microgrid will provide 40 to 50 percent of our energy use but '
                               'that will shift depending on weather conditions and the amount of sunshine '
                               'we get.',
                       'tip': "In business as usual we're reducing our pollution typically on an annual "
                              'basis the microgrid will provide 40 to 50 percent of our energy use but '
                              'that will shift depending on weather conditions and the amount of sunshine '
                              'we get.',
                       'timestamp': 87,
                       'timestamp_seconds': 87,
                       'timestamp_label': '[00:01:27]',
                       'url': 'https://www.youtube.com/watch?v=6AsRfFOAnhs&t=87s',
                       'markdown': '[00:01:27](https://www.youtube.com/watch?v=6AsRfFOAnhs&t=87s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2hjEYU50W6U',
                       'title': 'Bad River Band Microgrid: Solar+Storage for Tribal Energy Sovereignty and '
                                'Resilience (7.22.21)',
                       'channel': 'Clean Energy Group / Clean Energy States Alliance',
                       'author': 'Clean Energy Group / Clean Energy States Alliance',
                       'text': "We're installing 500 kilowatts of solar with over a thousand kilowatt "
                               'hours of battery storage at three crucial facilities.',
                       'tip': "We're installing 500 kilowatts of solar with over a thousand kilowatt hours "
                              'of battery storage at three crucial facilities.',
                       'timestamp': 1585,
                       'timestamp_seconds': 1585,
                       'timestamp_label': '[00:26:25]',
                       'url': 'https://www.youtube.com/watch?v=2hjEYU50W6U&t=1585s',
                       'markdown': '[00:26:25](https://www.youtube.com/watch?v=2hjEYU50W6U&t=1585s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2hjEYU50W6U',
                       'title': 'Bad River Band Microgrid: Solar+Storage for Tribal Energy Sovereignty and '
                                'Resilience (7.22.21)',
                       'channel': 'Clean Energy Group / Clean Energy States Alliance',
                       'author': 'Clean Energy Group / Clean Energy States Alliance',
                       'text': "When the lights go on I want the buildings to stay on we're thinking "
                               "resiliency first we'll think about the financials later on.",
                       'tip': "When the lights go on I want the buildings to stay on we're thinking "
                              "resiliency first we'll think about the financials later on.",
                       'timestamp': 1952,
                       'timestamp_seconds': 1952,
                       'timestamp_label': '[00:32:32]',
                       'url': 'https://www.youtube.com/watch?v=2hjEYU50W6U&t=1952s',
                       'markdown': '[00:32:32](https://www.youtube.com/watch?v=2hjEYU50W6U&t=1952s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2hjEYU50W6U',
                       'title': 'Bad River Band Microgrid: Solar+Storage for Tribal Energy Sovereignty and '
                                'Resilience (7.22.21)',
                       'channel': 'Clean Energy Group / Clean Energy States Alliance',
                       'author': 'Clean Energy Group / Clean Energy States Alliance',
                       'text': 'The end goal of this obviously is to turn this around the tribe will '
                               'eventually be 100 owners of this in about six to seven years.',
                       'tip': 'The end goal of this obviously is to turn this around the tribe will '
                              'eventually be 100 owners of this in about six to seven years.',
                       'timestamp': 4456,
                       'timestamp_seconds': 4456,
                       'timestamp_label': '[01:14:16]',
                       'url': 'https://www.youtube.com/watch?v=2hjEYU50W6U&t=4456s',
                       'markdown': '[01:14:16](https://www.youtube.com/watch?v=2hjEYU50W6U&t=4456s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ngk7VVyveu8',
                       'title': 'Meet Mini-Grids — the Clean Energy Solution Bringing Power to Millions | '
                                'Tombo Banda | TED',
                       'channel': 'TED',
                       'author': 'TED',
                       'text': 'We think this number needs to be more like 12 percent to compete with '
                               'other infrastructure investments, such as commercial and industrial solar '
                               'or toll roads.',
                       'tip': 'We think this number needs to be more like 12 percent to compete with other '
                              'infrastructure investments, such as commercial and industrial solar or toll '
                              'roads.',
                       'timestamp': 296,
                       'timestamp_seconds': 296,
                       'timestamp_label': '[00:04:56]',
                       'url': 'https://www.youtube.com/watch?v=ngk7VVyveu8&t=296s',
                       'markdown': '[00:04:56](https://www.youtube.com/watch?v=ngk7VVyveu8&t=296s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ngk7VVyveu8',
                       'title': 'Meet Mini-Grids — the Clean Energy Solution Bringing Power to Millions | '
                                'Tombo Banda | TED',
                       'channel': 'TED',
                       'author': 'TED',
                       'text': 'These batteries can be up to 40 percent cheaper than new ones and will '
                               'become more accessible as the EV sector scales globally.',
                       'tip': 'These batteries can be up to 40 percent cheaper than new ones and will '
                              'become more accessible as the EV sector scales globally.',
                       'timestamp': 482,
                       'timestamp_seconds': 482,
                       'timestamp_label': '[00:08:02]',
                       'url': 'https://www.youtube.com/watch?v=ngk7VVyveu8&t=482s',
                       'markdown': '[00:08:02](https://www.youtube.com/watch?v=ngk7VVyveu8&t=482s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ybZ1_ByD4y8',
                       'title': 'Fourteen Years Without an Outage: Ken Ahmann on Tribal Energy Ownership',
                       'channel': 'OATI',
                       'author': 'OATI',
                       'text': "We don't want to be a leech on the backs of tribes for decades or into "
                               'perpetuity like every other energy corporation on Earth.',
                       'tip': "We don't want to be a leech on the backs of tribes for decades or into "
                              'perpetuity like every other energy corporation on Earth.',
                       'timestamp': 493,
                       'timestamp_seconds': 493,
                       'timestamp_label': '[00:08:13]',
                       'url': 'https://www.youtube.com/watch?v=ybZ1_ByD4y8&t=493s',
                       'markdown': '[00:08:13](https://www.youtube.com/watch?v=ybZ1_ByD4y8&t=493s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ybZ1_ByD4y8',
                       'title': 'Fourteen Years Without an Outage: Ken Ahmann on Tribal Energy Ownership',
                       'channel': 'OATI',
                       'author': 'OATI',
                       'text': 'I probably lost a decade off my life trying to keep this thing up and '
                               'running.',
                       'tip': 'I probably lost a decade off my life trying to keep this thing up and '
                              'running.',
                       'timestamp': 570,
                       'timestamp_seconds': 570,
                       'timestamp_label': '[00:09:30]',
                       'url': 'https://www.youtube.com/watch?v=ybZ1_ByD4y8&t=570s',
                       'markdown': '[00:09:30](https://www.youtube.com/watch?v=ybZ1_ByD4y8&t=570s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lsiQLo3g9ww',
                       'title': 'Tribal Microgrids, Energy Storage, and Resilience',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': "If you charge it to a hundred percent and this serves it's a zero percent "
                               'and you do that ten times a day the battery is probably not going to last '
                               'more than a couple years.',
                       'tip': "If you charge it to a hundred percent and this serves it's a zero percent "
                              'and you do that ten times a day the battery is probably not going to last '
                              'more than a couple years.',
                       'timestamp': 2105,
                       'timestamp_seconds': 2105,
                       'timestamp_label': '[00:35:05]',
                       'url': 'https://www.youtube.com/watch?v=lsiQLo3g9ww&t=2105s',
                       'markdown': '[00:35:05](https://www.youtube.com/watch?v=lsiQLo3g9ww&t=2105s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lsiQLo3g9ww',
                       'title': 'Tribal Microgrids, Energy Storage, and Resilience',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': 'Previous slides we do not let the batteries get below sixty percent '
                               'usually typically seventy percent before we kick a generator on.',
                       'tip': 'Previous slides we do not let the batteries get below sixty percent usually '
                              'typically seventy percent before we kick a generator on.',
                       'timestamp': 6263,
                       'timestamp_seconds': 6263,
                       'timestamp_label': '[01:44:23]',
                       'url': 'https://www.youtube.com/watch?v=lsiQLo3g9ww&t=6263s',
                       'markdown': '[01:44:23](https://www.youtube.com/watch?v=lsiQLo3g9ww&t=6263s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gl1bZGOW-iY',
                       'title': 'Investing in Tribal Nations & Territories to Cut Climate Pollution & '
                                'Accelerate Clean Energy',
                       'channel': 'U.S. Environmental Protection Agency',
                       'author': 'U.S. Environmental Protection Agency',
                       'text': 'Nearly 35% of Hopi households do not have access to electricity, and those '
                               "that do often experience infrequent, I'm sorry, frequent and extended "
                               'outages.',
                       'tip': 'Nearly 35% of Hopi households do not have access to electricity, and those '
                              "that do often experience infrequent, I'm sorry, frequent and extended "
                              'outages.',
                       'timestamp': 14,
                       'timestamp_seconds': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=gl1bZGOW-iY&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=gl1bZGOW-iY&t=14s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gl1bZGOW-iY',
                       'title': 'Investing in Tribal Nations & Territories to Cut Climate Pollution & '
                                'Accelerate Clean Energy',
                       'channel': 'U.S. Environmental Protection Agency',
                       'author': 'U.S. Environmental Protection Agency',
                       'text': 'And knowing this from the $25 million and not knowing the $20 million that '
                               'was on top of that.',
                       'tip': 'And knowing this from the $25 million and not knowing the $20 million that '
                              'was on top of that.',
                       'timestamp': 1041,
                       'timestamp_seconds': 1041,
                       'timestamp_label': '[00:17:21]',
                       'url': 'https://www.youtube.com/watch?v=gl1bZGOW-iY&t=1041s',
                       'markdown': '[00:17:21](https://www.youtube.com/watch?v=gl1bZGOW-iY&t=1041s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5uSOp9tvVrA',
                       'title': 'Distributed Energy Resources – Microgrids',
                       'channel': 'leephillipsdesign',
                       'author': 'leephillipsdesign',
                       'text': 'Obtain a full year of electric bill data which includes level of electric '
                               'energy consumed throughout each day 15-minute increments would be ideal.',
                       'tip': 'Obtain a full year of electric bill data which includes level of electric '
                              'energy consumed throughout each day 15-minute increments would be ideal.',
                       'timestamp': 253,
                       'timestamp_seconds': 253,
                       'timestamp_label': '[00:04:13]',
                       'url': 'https://www.youtube.com/watch?v=5uSOp9tvVrA&t=253s',
                       'markdown': '[00:04:13](https://www.youtube.com/watch?v=5uSOp9tvVrA&t=253s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9ApTy841-1U',
                       'title': 'Tribal Energy Webinar: Organizing for the Transition to a Cleaner and '
                                'More Sustainable Energy Future',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': "Without a strong foundation the turbine's gonna fall over it's gonna be "
                               'dangerous not worth much.',
                       'tip': "Without a strong foundation the turbine's gonna fall over it's gonna be "
                              'dangerous not worth much.',
                       'timestamp': 2679,
                       'timestamp_seconds': 2679,
                       'timestamp_label': '[00:44:39]',
                       'url': 'https://www.youtube.com/watch?v=9ApTy841-1U&t=2679s',
                       'markdown': '[00:44:39](https://www.youtube.com/watch?v=9ApTy841-1U&t=2679s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9ApTy841-1U',
                       'title': 'Tribal Energy Webinar: Organizing for the Transition to a Cleaner and '
                                'More Sustainable Energy Future',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': "My blueprint won't work for everybody.",
                       'tip': "My blueprint won't work for everybody.",
                       'timestamp': 4214,
                       'timestamp_seconds': 4214,
                       'timestamp_label': '[01:10:14]',
                       'url': 'https://www.youtube.com/watch?v=9ApTy841-1U&t=4214s',
                       'markdown': '[01:10:14](https://www.youtube.com/watch?v=9ApTy841-1U&t=4214s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ocHfzyOhC1I',
                       'title': 'Community Microgrid Initiative – Clean Coalition',
                       'channel': 'Clean Coalition',
                       'author': 'Clean Coalition',
                       'text': 'Our solution is to build a handful of full-scale community micro grids '
                               'across the country to show how they unleash the power of affordable and '
                               'clean local energy.',
                       'tip': 'Our solution is to build a handful of full-scale community micro grids '
                              'across the country to show how they unleash the power of affordable and '
                              'clean local energy.',
                       'timestamp': 63,
                       'timestamp_seconds': 63,
                       'timestamp_label': '[00:01:03]',
                       'url': 'https://www.youtube.com/watch?v=ocHfzyOhC1I&t=63s',
                       'markdown': '[00:01:03](https://www.youtube.com/watch?v=ocHfzyOhC1I&t=63s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'EAU5D8hqIUI',
                       'title': 'A Faster Way to Get to a Clean Energy Future | Ramez Naam | TED',
                       'channel': 'TED',
                       'author': 'TED',
                       'text': 'But the even larger problem is this: We need to build out the grid.',
                       'tip': 'But the even larger problem is this: We need to build out the grid.',
                       'timestamp': 448,
                       'timestamp_seconds': 448,
                       'timestamp_label': '[00:07:28]',
                       'url': 'https://www.youtube.com/watch?v=EAU5D8hqIUI&t=448s',
                       'markdown': '[00:07:28](https://www.youtube.com/watch?v=EAU5D8hqIUI&t=448s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0nVduS3mObw',
                       'title': 'In Pursuit of Tribal Energy Sovereignty',
                       'channel': 'California Energy Commission',
                       'author': 'California Energy Commission',
                       'text': 'What the micro grid enables us to do is really what the where the magic '
                               'is.',
                       'tip': 'What the micro grid enables us to do is really what the where the magic is.',
                       'timestamp': 215,
                       'timestamp_seconds': 215,
                       'timestamp_label': '[00:03:35]',
                       'url': 'https://www.youtube.com/watch?v=0nVduS3mObw&t=215s',
                       'markdown': '[00:03:35](https://www.youtube.com/watch?v=0nVduS3mObw&t=215s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tPQIYmh54jg',
                       'title': 'Building Blocks of our Future Electricity Grid: Microgrids',
                       'channel': 'U.S. Department of Energy',
                       'author': 'U.S. Department of Energy',
                       'text': 'While microgrids are an attractive solution, issues involving ownership '
                               'and regulations, value, and security still need to be resolved.',
                       'tip': 'While microgrids are an attractive solution, issues involving ownership and '
                              'regulations, value, and security still need to be resolved.',
                       'timestamp': 131,
                       'timestamp_seconds': 131,
                       'timestamp_label': '[00:02:11]',
                       'url': 'https://www.youtube.com/watch?v=tPQIYmh54jg&t=131s',
                       'markdown': '[00:02:11](https://www.youtube.com/watch?v=tPQIYmh54jg&t=131s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7A7oVLoGG3U',
                       'title': 'Solar+Storage Microgrids for Community Resilience',
                       'channel': 'Clean Energy Group / Clean Energy States Alliance',
                       'author': 'Clean Energy Group / Clean Energy States Alliance',
                       'text': 'Compared with gas or diesel generators, solar and battery storage '
                               'microgrids are more reliable.',
                       'tip': 'Compared with gas or diesel generators, solar and battery storage '
                              'microgrids are more reliable.',
                       'timestamp': 109,
                       'timestamp_seconds': 109,
                       'timestamp_label': '[00:01:49]',
                       'url': 'https://www.youtube.com/watch?v=7A7oVLoGG3U&t=109s',
                       'markdown': '[00:01:49](https://www.youtube.com/watch?v=7A7oVLoGG3U&t=109s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VL1EsvOIDUY',
                       'title': 'Beyond the Grid: Reinventing Power for a Resilient Future | Cole Ashman | '
                                'TEDxMilpitas',
                       'channel': 'TEDx Talks',
                       'author': 'TEDx Talks',
                       'text': "Powerwall doesn't work for those homes.",
                       'tip': "Powerwall doesn't work for those homes.",
                       'timestamp': 662,
                       'timestamp_seconds': 662,
                       'timestamp_label': '[00:11:02]',
                       'url': 'https://www.youtube.com/watch?v=VL1EsvOIDUY&t=662s',
                       'markdown': '[00:11:02](https://www.youtube.com/watch?v=VL1EsvOIDUY&t=662s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q1.'}]}
