from __future__ import annotations

CHAPTER_9 = {'id': 'Q9',
 'chapter_id': 'Q9',
 'chapter_number': 9,
 'question_number': 9,
 'slug': 'casino-sportsbook-economics-hold-and-cost-stacks',
 'question_prompt': "Where does the money actually come from and go on a slot floor, in a casino's P&L, "
                    "and inside a sportsbook's risk operation?",
 'kicker': 'Q9 / THE BIG MONEY PLAYBOOKS',
 'title': 'Casino & Sportsbook Economics',
 'subtitle': 'Slot machine math and house edge, how casino resorts and tribal gaming actually make money, '
             'regional operators under pressure, Aristocrat Leisure and betting-data stocks, plus how '
             'sportsbooks price odds and manage risk',
 'layout_template': 'tool_resource_directory',
 'reading_time_minutes': 15,
 'executive_summary': 'Operators across casino floors, slot routes and trading desks converge on one '
                      'claim: the arithmetic edge is settled before anyone walks in, and everything after '
                      'that is cost structure. Nevada slots held 7.15% in 2025 under a configuration the '
                      "house cannot touch; an average machine won about $442 a day; a sportsbook's blended "
                      'hold runs 8% to 10%, modelled at 8.5%. Where the practitioners split is what to do '
                      'with that edge: buy machines outright or lease them on participation, chase mobile '
                      'sportsbook handle or treat it as an amenity that drives dinner and slot play, '
                      'balance a book or carry one-sided exposure deliberately. The failure modes they '
                      'report are identical — rent, interest, state tax and promotional spend take their '
                      'cut first, and a modest revenue drop can empty the equity. [Capital mechanics — '
                      'mkBPcE3rlyc @ 00:01:33] [Economics With Data — 2H5sPp6AQw4 @ 00:05:08] [Ownerly — '
                      '_gsvZdZIzLM @ 00:04:05]',
 'key_metrics': [{'label': 'Nevada statewide slot hold, 2025',
                  'metric': 'Nevada statewide slot hold, 2025',
                  'value': '7.15% hold, roughly 92.85% payback, 25% regulatory cap',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Capital mechanics reports the realized statewide hold on machines whose '
                             'configuration is preset and fixed, with the regulatory ceiling well above '
                             'what floors actually run',
                  'source': '[Capital mechanics — mkBPcE3rlyc @ 00:01:33]'},
                 {'label': 'Average slot win per day, Encore Boston Harbor',
                  'metric': 'Average slot win per day, Encore Boston Harbor',
                  'value': 'About $442 a day per machine',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Economics With Data derives per-unit daily win from the property's filings "
                             'while noting about 74 cents of every revenue dollar came from the casino',
                  'source': '[Economics With Data — 2H5sPp6AQw4 @ 00:05:08]'},
                 {'label': 'Aristocrat North American fee per day',
                  'metric': 'Aristocrat North American fee per day',
                  'value': 'US$53.23 per installed unit per day across 75,225 units',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'CasinoLove reads the Aristocrat Gaming segment at A$4.0 billion revenue and '
                             'A$2.2 billion profit with 41,488 outright sales units alongside the '
                             'installed base',
                  'source': '[CasinoLove — bfHjecFUJmw @ 00:07:58]'},
                 {'label': 'Modelled blended sportsbook hold',
                  'metric': 'Modelled blended sportsbook hold',
                  'value': '8.5% hold, or $8.50 per $100 of handle',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Ownerly sets a healthy blended hold band of 8% to 10% for a mid-sized book, '
                             'with parlays holding 20% or more and straight two-way pricing far thinner',
                  'source': '[Ownerly — _gsvZdZIzLM @ 00:04:05]'}],
 'sections': [{'number': 1,
               'title': 'The Practitioner Consensus',
               'paragraphs': ['The consensus starts with a distinction these operators refuse to blur: the '
                              'edge is a rule and the hold is a result. Grand Opening Math prices American '
                              "roulette's 38 pockets at 35-to-1 against true odds of 37-to-1 — a 5.26% "
                              'edge, $5.26 kept per $100 wagered — while putting baccarat banker near '
                              '1.06%, the craps pass line near 1.41% and slots anywhere from 2% to 15%; '
                              'the same speaker then shows a blackjack table carrying a half-percent edge '
                              'still holding 15% of the cash dropped in the box [Grand Opening Math — '
                              'j9fpxjptLeU @ 00:02:54]. Capital mechanics supplies the realized statewide '
                              'figure: Nevada slots held 7.15% in 2025, roughly 92.85% payback against a '
                              '25% regulatory ceiling, with the Strip averaging about 7.57% since 2004 and '
                              'penny slots about 9% [Capital mechanics — mkBPcE3rlyc @ 00:01:33]. '
                              'Economics With Data measured 2025 Boston slot play at roughly $5.5 billion '
                              'wagered against about $439 million kept, a 7.9% hold [Economics With Data — '
                              '2H5sPp6AQw4 @ 00:02:24]. Money Fork states the retail version: a machine '
                              'paying back 92 cents holds 8 cents, and at 600 spins an hour that is $48 an '
                              'hour, inside a 2024 market of about $72 billion where slots produced '
                              'roughly $36 billion and tables roughly $10 billion [Money Fork — '
                              'FF9Cz7gRT68 @ 00:01:10].',
                              'Second point of agreement: the floor carries the margin but the building '
                              'carries the revenue. Economics With Data found about 74 cents of every '
                              'revenue dollar coming from the casino at Encore Boston Harbor, with the '
                              'average slot winning about $442 a day and the average table about $4,300 — '
                              'roughly $1.2 million a day pushed through slots against about $740,000 from '
                              'tables, each machine earning about $18 an hour — and at Red Rock 80% of '
                              'casino money came from slots, carrying a 73-cent margin on the floor versus '
                              '17 cents on food and beverage [Economics With Data — 2H5sPp6AQw4 @ '
                              '00:06:24]. Mr. Finance puts slots at 60% to 80% of US gaming revenue and '
                              'explains the mechanical reason: blackjack clears about 80 hands an hour '
                              'with four or five players while a slot runs 600 to 720 spins an hour and '
                              'needs almost no staff [Mr. Finance — pPOKRGGTEDc @ 00:06:27]. '
                              'Crown_Capital, reading Nevada Gaming Control Board numbers, reports Strip '
                              'gaming at about $5.5 billion against rooms of about $7.1 billion and food '
                              'and drink of about $5.5 billion — gaming just 26% of revenue, the 27th '
                              'straight year under half [Crown_Capital — UCXg8I1ruCI @ 00:01:37]. The '
                              'floor is the margin engine; the rest of the property is the volume engine '
                              'that feeds it.',
                              'Third, every speaker puts the state and the landlord ahead of the owner. '
                              'Economics With Data splits the Boston year into 50 cents of running costs, '
                              '22 cents to the state and 28 cents left — about $237 million a year, $19.7 '
                              'million a month — then shows the 2022 sale-leaseback of $1.7 billion '
                              'converting that into rent that started at $100 million a year and reached '
                              '$141 million by 2025, leaving roughly $95 million, or $7.9 million a month '
                              '[Economics With Data — 2H5sPp6AQw4 @ 00:09:01]. Grand Opening Math reports '
                              'a 2025 industry above $78 billion in revenue paying $17.9 billion in gaming '
                              "taxes — about 23 cents on the dollar — with Nevada's top rate under 7% and "
                              'the worst states above 50%, so a 25% market takes $39.9 million from his '
                              'model property [Grand Opening Math — j9fpxjptLeU @ 00:09:23]. Capital '
                              'mechanics shows the identical priority inside an Illinois route: of $171.58 '
                              'in daily net terminal income, state and local government take 35%, about '
                              '$60, leaving the establishment and the terminal operator 32.5% each, $55.76 '
                              'apiece, which is why the advertised 50/50 is 50/50 of what remains after '
                              'government takes its share [Capital mechanics — mkBPcE3rlyc @ 00:06:47].'],
               'pull_quote': '"The 50/50 is real, but it\'s 50/50 of what remains after the government '
                             'takes its share." [Capital mechanics — mkBPcE3rlyc @ 00:07:06]',
               'table': {'caption': 'Baseline hold, revenue-mix and tax mechanics these practitioners '
                                    'report consistently across casino floors, slot routes and sportsbooks '
                                    '[Capital mechanics — mkBPcE3rlyc @ 00:01:33]',
                         'headers': ['Consensus Mechanic',
                                     'Figure Reported by the Practitioner',
                                     'Where the Operator Sees It Land',
                                     'Expert Source'],
                         'rows': [['Statewide slot hold is configured, not chosen by the floor',
                                   'Nevada slots held 7.15% in 2025, roughly 92.85% payback',
                                   'Settings preset and fixed well under the 25% regulatory ceiling',
                                   '[Capital mechanics — mkBPcE3rlyc @ 00:01:33]'],
                                  ['Edge is the rule while hold is the realized result',
                                   'A half-percent blackjack edge can still hold 15% of cash dropped',
                                   'Drop box outcome diverges wildly from the posted house advantage',
                                   '[Grand Opening Math — j9fpxjptLeU @ 00:02:54]'],
                                  ['Slot banks carry the floor margin, tables carry the ceremony',
                                   'Average slot won about $442 a day, average table about $4,300',
                                   'Roughly $1.2 million a day pushed through slots versus $740,000 on '
                                   'tables',
                                   '[Economics With Data — 2H5sPp6AQw4 @ 00:06:24]'],
                                  ["Gaming is a minority of a mature destination property's revenue",
                                   'Strip gaming about 26% of revenue, 27th straight year under half',
                                   'Rooms of about $7.1 billion and food and drink of about $5.5 billion',
                                   '[Crown_Capital — UCXg8I1ruCI @ 00:01:37]'],
                                  ['The state is paid off winnings rather than off profit',
                                   'Industry paid $17.9 billion of tax on over $78 billion of revenue',
                                   'About 23 cents of every revenue dollar before any owner distribution',
                                   '[Grand Opening Math — j9fpxjptLeU @ 00:09:23]'],
                                  ['Sportsbook margin is engineered into the posted price itself',
                                   'Pricing 1.91 and 1.91 sums to about 104.72% against a true 100%',
                                   'That extra 4.72 percentage points is the built-in bookmaker margin',
                                   "[D'Finance Guy — DyOPT0F2sEA @ 00:02:45]"]]}},
              {'number': 2,
               'title': 'Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The build stacks are specified down to line items. Grand Opening Math '
                              'prices a model property — 1,500 slots, 50 tables, a 300-room hotel, five '
                              'restaurants and a garage — at a $25 million license, $30 million of land '
                              'and $190 million of construction, with slot machines running $15,000 to '
                              '$25,000 each, averaging $20,000, for $30 million, plus $15 million for '
                              'tables, surveillance and the count room and $10 million of cage working '
                              'capital, totalling $300 million funded with $200 million borrowed at 8% '
                              'against $100 million of equity and $16 million of interest a year [Grand '
                              "Opening Math — j9fpxjptLeU @ 00:04:47]. Money Fork's operators run the "
                              'smaller version: a licensing investigation taking a year with the state '
                              'asking $10 million, a $200 million project where banks lend $140 million at '
                              '8% while the founders put in $5 million for a quarter of the company, $11 '
                              'million of annual interest, opening with 1,200 slots, 40 tables and a '
                              "200-room hotel [Money Fork — FF9Cz7gRT68 @ 00:03:55]. Ownerly's six-state "
                              'sportsbook launch stacks $9 million of licensing, bonds and legal onto a '
                              '$12 million platform, $2 million of odds, data and trading desk, $1 million '
                              'of know-your-customer, fraud and geolocation, $1 million of lab '
                              'certification and $2 million of support and floor space — $27 million '
                              'before a single bet is taken [Ownerly — _gsvZdZIzLM @ 00:06:33].',
                              'The participation lease is where machine economics actually clear. Capital '
                              'mechanics reports leased units at roughly 15% of casino slots, up from '
                              'about 3% in 2014 to just under 16%, with Light & Wonder taking either a '
                              'fixed daily fee or a percentage of net win — some makers around 20% of win, '
                              'others 50/50 minus a royalty, up to $75 a day per leased machine — against '
                              'a US and Canada lease base of about 34,500 units at roughly $48 a day and '
                              'an average sale price near $20,000, a payback a little over a year [Capital '
                              'mechanics — mkBPcE3rlyc @ 00:04:47]. CasinoLove reads the supplier side of '
                              'the same trade: Aristocrat Gaming at A$4.0 billion revenue and A$2.2 '
                              'billion profit, 75,225 installed units, a North American fee per day of '
                              'US$53.23 and 41,488 outright sales units [CasinoLove — bfHjecFUJmw @ '
                              '00:07:58]. Economics With Data prices the alternative directly — an average '
                              'Light & Wonder machine at about $18,800 with roughly 43 days of payback, or '
                              'a rental near $47 a day [Economics With Data — 2H5sPp6AQw4 @ 00:09:58]. '
                              'Grand Opening Math converts win per unit per day into annual yield: $225 a '
                              'slot and $2,000 a table, $123.2 million of slot win a year, and $82,125 of '
                              'win per $20,000 machine [Grand Opening Math — j9fpxjptLeU @ 00:07:15].',
                              'On the book side the mechanics are priced in cents and limits. Ownerly lays '
                              'out the vig: at -110 both ways a customer risks $110 to win $100, so the '
                              'book keeps $10 on $210 taken in, about 4.5%, while parlays hold 20% or more '
                              'and a healthy blended hold runs 8% to 10% — his model uses 8.5%, or $8.50 '
                              'per $100 of handle across a $1 billion book [Ownerly — _gsvZdZIzLM @ '
                              "00:04:05]. D'Finance Guy builds the same margin from scratch: a fair "
                              'two-way market is 2.00 and 2.00, so pricing 1.91 and 1.91 makes each side '
                              'imply about 52.36%, summing to roughly 104.72% against a true 100% and '
                              'leaving 4.72 percentage points of overround, which he then defends by '
                              'cutting the price on the heavily backed team and lifting the opponent '
                              "[D'Finance Guy — DyOPT0F2sEA @ 00:02:45]. Chris Bennett at Circa runs it "
                              'manually: baseball overnights go up around 5 p.m. Pacific, anyone sharp or '
                              'not can get $3,000 on the money line, $3,000 on the run line and $1,000 on '
                              'the total, pitcher-unknown games are hung between 6 p.m. and 10 p.m. with '
                              'no algorithm because it is mostly in his head, and full limits of $20,000 '
                              'follow the next day once lineups post [Circles Off — znbWX0JNEkE @ '
                              '00:11:34].'],
               'table': {'caption': 'Execution-level prices, splits and limits these practitioners quote '
                                    'when they actually buy, lease, route or price product [Capital '
                                    'mechanics — mkBPcE3rlyc @ 00:04:47]',
                         'headers': ['Execution Step',
                                     'Price or Rate Taught by the Speaker',
                                     'Operating Detail Behind the Number',
                                     'Expert Source'],
                         'rows': [['Fund the licensing and regulatory build-out first',
                                   'About $9 million of licensing, bonds and legal, none of it refundable',
                                   'Six-state sportsbook launch before platform, bankroll or marketing '
                                   'spend',
                                   '[Ownerly — _gsvZdZIzLM @ 00:05:19]'],
                                  ['Price participation leases against outright purchase',
                                   'Up to $75 a day per leased machine, some makers about 20% of win',
                                   'Lease base of roughly 34,500 units at about $48 a day on the floor',
                                   '[Capital mechanics — mkBPcE3rlyc @ 00:04:47]'],
                                  ['Benchmark the supplier daily fee you are paying',
                                   'North American fee per day of US$53.23 across 75,225 installed units',
                                   'Segment running A$4.0 billion revenue and A$2.2 billion of profit',
                                   '[CasinoLove — bfHjecFUJmw @ 00:07:58]'],
                                  ['Split route revenue with the host and the government',
                                   'State and local 35%, establishment and operator 32.5% each',
                                   'Daily net terminal income of $171.58 becomes $55.76 apiece per side',
                                   '[Capital mechanics — mkBPcE3rlyc @ 00:06:47]'],
                                  ['Publish opening limits and honor them to everyone',
                                   '$3,000 money line, $3,000 run line and $1,000 on the total',
                                   'Promised to anybody no matter how sharp, hours before lineups land',
                                   '[Circles Off — znbWX0JNEkE @ 00:10:40]'],
                                  ['Budget comps off theoretical win, not off observed losses',
                                   'Theoretical of $168 per visit, comps returned at 15% equals $25',
                                   '$30 a hand across 80 rounds over roughly four hours of table play',
                                   '[Mr. Finance — pPOKRGGTEDc @ 00:12:02]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Four Habits That Defend the Margin After the Edge Is Fixed',
                           'body': 'Lease pricing, location pruning, cash reserves and information-led '
                                   'line moves are where these operators say the margin is actually '
                                   'defended, starting with a lease base of about 34,500 units at roughly '
                                   '$48 a day against an average sale price near $20,000 [Capital '
                                   'mechanics — mkBPcE3rlyc @ 00:04:47]',
                           'items': ['Run the lease-versus-buy math per cabinet before signing: about '
                                     '34,500 leased units at roughly $48 a day against an average sale '
                                     'price near $20,000 implies a payback a little over a year [Capital '
                                     'mechanics — mkBPcE3rlyc @ 00:04:47]',
                                     'Prune dead locations instead of subsidising them — Illinois hold per '
                                     'location per day rose 9% to $992 while low-volume sites were cut, '
                                     'and a site averaging $77 a day per machine is not a customer anymore '
                                     '[Capital mechanics — mkBPcE3rlyc @ 00:14:52]',
                                     'Keep roughly a year of fixed costs, about $23 million for a '
                                     'mid-sized book, sitting in cash so a cold run of results never '
                                     'becomes a capital event [Ownerly — _gsvZdZIzLM @ 00:19:28]',
                                     'Move prices on information rather than on tickets: props were '
                                     'repriced on injury news about an hour and a half before kickoff '
                                     'without waiting for bets to arrive [Circles Off — znbWX0JNEkE @ '
                                     '00:39:41]']},
               'sop_steps': [{'step': 1,
                              'title': 'Fix the hold assumption before the building',
                              'action': 'Anchor the model to a realized statewide hold instead of a '
                                        'marketing payback figure.',
                              'detail': 'Nevada slots held 7.15% in 2025, roughly 92.85% payback, with '
                                        'configurations preset and fixed far below the 25% regulatory cap '
                                        '[Capital mechanics — mkBPcE3rlyc @ 00:01:33]'},
                             {'step': 2,
                              'title': 'Choose purchase or participation per cabinet',
                              'action': 'Compare the cash price and its payback window against the daily '
                                        'rental on the same box.',
                              'detail': 'An average Light & Wonder machine ran about $18,800 with roughly '
                                        '43 days of payback, against a rental of about $47 a day '
                                        '[Economics With Data — 2H5sPp6AQw4 @ 00:09:58]'},
                             {'step': 3,
                              'title': 'Convert win per unit per day into an annual line',
                              'action': 'Turn per-position daily win into yearly gaming win before '
                                        'layering any non-gaming revenue.',
                              'detail': 'At $225 a slot and $2,000 a table the model produced $123.2 '
                                        'million of annual slot win and $82,125 of win per $20,000 machine '
                                        '[Grand Opening Math — j9fpxjptLeU @ 00:07:15]'},
                             {'step': 4,
                              'title': 'Fund the survival reserve before the marketing blitz',
                              'action': 'Park a full year of fixed costs in cash so variance never forces '
                                        'a financing decision.',
                              'detail': 'The survival rule is holding about a year of fixed costs, roughly '
                                        '$23 million, in cash [Ownerly — _gsvZdZIzLM @ 00:19:28]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Capital mechanics frames the slot floor as a rent question rather than a '
                              "purchase question: Light & Wonder's United States and Canada lease base "
                              'runs about 34,500 units at roughly $48 a day, against an average sale price '
                              'near $20,000, which he works through as payback a little over a year, with '
                              'some makers taking about 20% of win or up to $75 a day per leased machine '
                              '[Capital mechanics — mkBPcE3rlyc @ 00:04:47]. CasinoLove reads the same '
                              "trade from the manufacturer's side of the ledger, where Aristocrat Gaming "
                              'posted A$4.0 billion revenue and A$2.2 billion profit on 75,225 installed '
                              'units at a North American fee per day of US$53.23, with 41,488 outright '
                              'sales units sitting alongside it [CasinoLove — bfHjecFUJmw @ 00:07:58]. '
                              "Economics With Data runs the buyer's arithmetic and lands somewhere else "
                              'entirely, quoting a Light & Wonder average machine price of about $18,800, '
                              'payback in roughly 43 days, and a rental alternative near $47 a day '
                              '[Economics With Data — 2H5sPp6AQw4 @ 00:09:58]. Grand Opening Math simply '
                              'budgets ownership straight into the build, pricing slot machines at $15,000 '
                              'to $25,000 each, averaging $20,000, and writing a $30 million line for the '
                              'floor plus $15 million for tables, surveillance and the count room [Grand '
                              'Opening Math — j9fpxjptLeU @ 00:04:47].',
                              'Where the money actually comes from splits the room. Crown_Capital reports '
                              'Nevada Gaming Control Board figures putting Strip gaming at about $5.5 '
                              'billion against roughly $7.1 billion in rooms and about $5.5 billion in '
                              'food and drink, with gaming at 26% of revenue for the 27th straight year '
                              'under half [Crown_Capital — UCXg8I1ruCI @ 00:01:37]. Money Fork puts the '
                              "Strip's gambling share at only about a quarter of revenue and traces the "
                              'pivot back to the 1946 Flamingo and Howard Hughes buying up hotels in the '
                              'sixties [Money Fork — FF9Cz7gRT68 @ 00:02:17]. Mr. Finance is far less '
                              'willing to write the floor off, placing Strip gaming at 40% to 45% of '
                              'revenue with rooms at 18% to 20% and food and beverage at another 18% to '
                              '20% [Mr. Finance — pPOKRGGTEDc @ 00:05:24]. Economics With Data then shows '
                              'the regional answer is the inverse of the Strip answer: at the Boston '
                              'property about 74 cents of every revenue dollar comes from the casino, '
                              'where the average slot won about $442 a day across roughly 2,800 slots and '
                              '172 tables, with 671 rooms running near 92% occupancy [Economics With Data '
                              '— 2H5sPp6AQw4 @ 00:05:08].',
                              'On the sportsbook side the fight is over whether a book wants balance at '
                              "all. D'Finance Guy teaches the textbook build: a fair two-way market prices "
                              '2.00 and 2.00, so the bookmaker shades to 1.91 and 1.91, each implying '
                              'about 52.36% and summing to roughly 104.72% against a true 100%, leaving '
                              '4.72 percentage points of overround, then shortens the heavily backed side '
                              "to pull money across [D'Finance Guy — DyOPT0F2sEA @ 00:02:27]. Chris "
                              'Bennett of Circa Sports says that story collapses on the desk, because '
                              'winning something on either side happens less than two percent of the time '
                              '[Circles Off — znbWX0JNEkE @ 00:27:14]. His alternative playbook is to take '
                              'the risk openly and advertise it: on overnight baseball numbers Circa '
                              'promises anybody, no matter how sharp, $3,000 on the money line, $3,000 on '
                              'the run line and $1,000 on the total [Circles Off — znbWX0JNEkE @ '
                              '00:10:40]. Ownerly describes the opposite engine running most operators, '
                              'where limiting or banning sharps sits beside market making and parlay '
                              'construction as the core source of retained margin, with plain parlays '
                              'holding around 5% [Ownerly — _gsvZdZIzLM @ 00:11:30].'],
               'table': {'caption': 'Side-by-side practitioner positions on floor ownership, revenue mix, '
                                    'and risk tolerance [Capital mechanics — mkBPcE3rlyc @ 00:04:47].',
                         'headers': ['Contested Question',
                                     'Practitioner Position',
                                     'Operating Consequence',
                                     'Expert Source'],
                         'rows': [['Should the floor be owned outright or leased from the maker?',
                                   'Leased units climbed from about 3% in 2014 to just under 16% of casino '
                                   'slots',
                                   'Operators rent the hit titles and hand back a slice of every win',
                                   '[Capital mechanics — mkBPcE3rlyc @ 00:03:50]'],
                                  ['How fast does a single cabinet pay for itself?',
                                   'Average machine price near $18,800 with payback in roughly 43 days',
                                   'Rental near $47 a day looks cheap measured against that purchase '
                                   'payback',
                                   '[Economics With Data — 2H5sPp6AQw4 @ 00:09:58]'],
                                  ['Is Strip revenue driven by gaming or by hospitality?',
                                   'Strip gaming near $5.5 billion is 26% of revenue, 27th straight year '
                                   'under half',
                                   'Rooms at about $7.1 billion now outrun the casino floor itself',
                                   '[Crown_Capital — UCXg8I1ruCI @ 00:01:37]'],
                                  ['Does the same mix hold at a regional property?',
                                   'About 74 cents of every revenue dollar comes from the casino instead',
                                   'The average slot on that floor won about $442 a day',
                                   '[Economics With Data — 2H5sPp6AQw4 @ 00:05:08]'],
                                  ['Do books really chase balanced two-way action?',
                                   'Winning something on either side happens less than two percent of the '
                                   'time',
                                   'Risk gets taken deliberately rather than hedged into a flat position',
                                   '[Circles Off — znbWX0JNEkE @ 00:27:14]'],
                                  ['How much should a sharp customer be allowed to bet?',
                                   'Openers promised at $3,000 money line, $3,000 run line, $1,000 total',
                                   'Anyone sharp can take that opener before lineups are even posted',
                                   '[Circles Off — znbWX0JNEkE @ 00:10:40]']]},
               'key_metrics': [{'label': 'Aristocrat North American fee per day',
                                'metric': 'Aristocrat North American fee per day',
                                'value': 'US$53.23',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Reported on 75,225 installed units inside the Aristocrat '
                                           'Gaming segment.',
                                'source': '[CasinoLove — bfHjecFUJmw @ 00:07:58]'},
                               {'label': 'Light & Wonder average machine price',
                                'metric': 'Light & Wonder average machine price',
                                'value': 'about $18,800',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Quoted alongside payback of roughly 43 days and rental near '
                                           '$47 a day.',
                                'source': '[Economics With Data — 2H5sPp6AQw4 @ 00:09:58]'},
                               {'label': 'Circa opening money line limit',
                                'metric': 'Circa opening money line limit',
                                'value': '$3,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Promised to anyone, no matter how sharp, on overnight baseball '
                                           'numbers.',
                                'source': '[Circles Off — znbWX0JNEkE @ 00:10:40]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Grand Opening Math walks a property from a good year into a wipeout without '
                              'ever touching the house edge: a rival opens 25 miles away, slot win slides '
                              'from $225 to $190 a day and tables from $2,000 to $1,700, gaming win falls '
                              '15% to $135.1 million, and EBITDA collapses to $10.5 million at a 7.7% '
                              'margin, covering 66 cents of every dollar of interest while burning $13.5 '
                              'million, a $25.5 million swing [Grand Opening Math — j9fpxjptLeU @ '
                              '00:16:14]. Crown_Capital reports the same geometry at Strip scale, where '
                              'total revenue slipped about 3.7% and reported profit fell 81% as thousands '
                              'of jobs were cut [Crown_Capital — UCXg8I1ruCI @ 00:05:57]. Capital '
                              'mechanics watched it hit a slot route when a smoking restriction cut play: '
                              'revenue dropped 18% from $243.6 million to $200.6 million while costs '
                              'climbed from 89% to 91% of revenue [Capital mechanics — mkBPcE3rlyc @ '
                              '00:12:53]. Money Fork shows the trap can open in year one, with $150 a '
                              'machine per day producing $100 million of revenue against costs that eat 95 '
                              'of it and a $6 million loss [Money Fork — FF9Cz7gRT68 @ 00:04:27].',
                              "Ownerly's sportsbook failure chain starts with people, not luck: the head "
                              'trader leaves, limits are left loose, sharps hit stale prices and blended '
                              'hold slips from 8.5% to 5% [Ownerly — _gsvZdZIzLM @ 00:14:56]. A rival then '
                              'matches deposits up to $1,000 and handle falls to $900 million, so the year '
                              'prints $45 million gross revenue, $30 million net, $6 million tax, $3 '
                              'million payments, $22 million marketing and $24 million fixed costs — $55 '
                              'million of cost against $30 million, a $25 million loss, revenue down 57% '
                              'and a $33 million profit swing [Ownerly — _gsvZdZIzLM @ 00:16:32]. Bennett '
                              'describes the night-level version at the screen, taking -120 for $3,000, '
                              'then -130 for $5,000, then the dog at +128 for $10,000, and ending with a '
                              'net price worse than the close on both sides [Circles Off — znbWX0JNEkE @ '
                              "00:31:07]. D'Finance Guy adds the acquisition arithmetic that quietly kills "
                              'the model: spending $100 to acquire a customer who generates only $20 of '
                              'revenue is a poor investment, and welcome bonuses and free bets are '
                              "marketing expenses, not gifts [D'Finance Guy — DyOPT0F2sEA @ 00:06:24]. "
                              '[Money Fork — FF9Cz7gRT68 @ 00:06:59]',
                              'Mr. Finance treats Revel as the canonical build failure: it refused a '
                              'buffet, put the casino on the third floor, went non-smoking, carried $1.2 '
                              'billion borrowed at high rates, went bankrupt within a year and then again '
                              '14 months later, which he reads as a luxury experience built in a market '
                              'that runs on value [Mr. Finance — pPOKRGGTEDc @ 00:18:40]. Money Fork '
                              'prices the salvage, with the property sold about two years after opening '
                              'for roughly $82 million, around 3 cents on the dollar, and sets the '
                              'security rule beside it after Caesars reportedly paid about $15 million: no '
                              'password reset over the phone, ever [Money Fork — FF9Cz7gRT68 @ 00:06:59]. '
                              'Economics With Data adds the shutdown that no edge covers, noting a 117-day '
                              'closure in 2020 when sales fell by two-thirds and the operator took about a '
                              '$2 billion loss [Economics With Data — 2H5sPp6AQw4 @ 00:10:34]. CNBC '
                              'Television points at labor as the live bottleneck, with 20 Strip properties '
                              'still outstanding, an informational picket today, and workers ready to walk '
                              'off the job this time next week if deals are not done [CNBC Television — '
                              'kXXSxcPPccQ @ 00:02:48].'],
               'table': {'caption': 'Firsthand failure modes, triggers, and the damage practitioners '
                                    'actually measured [Ownerly — _gsvZdZIzLM @ 00:16:32].',
                         'headers': ['Failure Mode',
                                     'Trigger Reported',
                                     'Measured Damage',
                                     'Expert Source'],
                         'rows': [['Operating leverage turns a small revenue dip into a wipeout',
                                   'Rival opens 25 miles away and slot win falls from $225 to $190',
                                   'Gaming win drops 15% to $135.1 million and tables fall to $1,700',
                                   '[Grand Opening Math — j9fpxjptLeU @ 00:15:17]'],
                                  ['Fixed payments survive a revenue drop that profit cannot',
                                   'Total Strip revenue slipped only about 3.7% while costs stayed in '
                                   'place',
                                   'Reported profit fell 81% and thousands of jobs were cut',
                                   '[Crown_Capital — UCXg8I1ruCI @ 00:05:57]'],
                                  ['Route margin collapses when costs already consume revenue',
                                   'Smoking restriction cut play and route revenue dropped 18% on the year',
                                   'Revenue fell from $243.6 million to $200.6 million as costs went 89% '
                                   'to 91%',
                                   '[Capital mechanics — mkBPcE3rlyc @ 00:12:53]'],
                                  ['Hold slippage plus a promotional war drains a sportsbook',
                                   'Head trader leaves, limits stay loose and hold slips from 8.5% to 5%',
                                   'Handle falls to $900 million after a rival matches deposits up to '
                                   '$1,000',
                                   '[Ownerly — _gsvZdZIzLM @ 00:15:15]'],
                                  ['One help-desk phone call takes the whole company offline',
                                   'Credentials handed over in a ten-minute call reached more than 100 '
                                   'servers',
                                   'Twenty-nine properties down ten days, cost near $145 million, $30 '
                                   'million ransom refused',
                                   '[Mr. Finance — pPOKRGGTEDc @ 00:16:27]'],
                                  ['Tax comes off the winnings rather than off the profit',
                                   'Massachusetts collects 25% of casino winnings whatever the operating '
                                   'result',
                                   'That same Boston property paid roughly $184 million in gaming tax',
                                   '[Economics With Data — 2H5sPp6AQw4 @ 00:07:26]']]},
               'key_metrics': [{'label': 'Sportsbook bad-year loss',
                                'metric': 'Sportsbook bad-year loss',
                                'value': '$25 million',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Printed against $55 million of cost on $30 million of net '
                                           'revenue.',
                                'source': '[Ownerly — _gsvZdZIzLM @ 00:16:32]'},
                               {'label': 'Strip profit decline',
                                'metric': 'Strip profit decline',
                                'value': '81%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Produced by a revenue slip of only about 3.7% across the '
                                           'Strip.',
                                'source': '[Crown_Capital — UCXg8I1ruCI @ 00:05:57]'},
                               {'label': 'MGM breach total cost',
                                'metric': 'MGM breach total cost',
                                'value': 'about $145 million',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Twenty-nine properties disrupted for ten days after a $30 '
                                           'million ransom was refused.',
                                'source': '[Mr. Finance — pPOKRGGTEDc @ 00:16:27]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Checks Practitioners Paid For The Hard Way',
                           'body': 'Clear these four gates before adding a state, a floor, or a sportsbook '
                                   'skin, because every one of them was learned from a loss on the desk '
                                   '[Ownerly — _gsvZdZIzLM @ 00:19:28]. [Ownerly — _gsvZdZIzLM @ 00:05:19]',
                           'items': ['Hold roughly a year of fixed costs, about $23 million, in cash '
                                     'before chasing more handle [Ownerly — _gsvZdZIzLM @ 00:19:28].',
                                     'Never allow a password reset over the phone, ever, no matter who is '
                                     'calling the help desk [Money Fork — FF9Cz7gRT68 @ 00:07:16].',
                                     'Prune the route: a location averaging 77 dollars a day per machine '
                                     'is not a customer anymore [Capital mechanics — mkBPcE3rlyc @ '
                                     '00:14:52].',
                                     'Engineer for peak traffic, because a few minutes of downtime during '
                                     "a major event costs customers and missed transactions [D'Finance Guy "
                                     '— DyOPT0F2sEA @ 00:05:00].']}}],
 'pull_quote': "The edge only beats the players. It doesn't beat the bank loan. [Money Fork — FF9Cz7gRT68 "
               '@ 00:04:27]',
 'diagram_id': 'diag-05',
 'action_checklist': ['Price the floor both ways before signing: about $20,000 to buy a cabinet versus '
                      'roughly $48 a day to lease it [Capital mechanics — mkBPcE3rlyc @ 00:04:47].',
                      'Model the bad year before the good one: a rival 25 miles out drops slot win from '
                      '$225 to $190 a day [Grand Opening Math — j9fpxjptLeU @ 00:15:17].',
                      'Keep about $23 million, a full year of fixed costs, in cash before expanding into '
                      'another state [Ownerly — _gsvZdZIzLM @ 00:19:28].',
                      'Budget tax as a charge on winnings rather than profit, since Massachusetts still '
                      'takes its 25% in a losing year [Economics With Data — 2H5sPp6AQw4 @ 00:07:26].',
                      'Display standard limits transparently instead of hiding them from customers, the '
                      'single fix Bennett ranks first [Circles Off — znbWX0JNEkE @ 01:05:09].',
                      'Treat sports betting as another amenity that drives dinner, slots, the bowling '
                      'alley and the movie theaters [Indian Gaming Association — cMorslZihMQ @ 00:12:25].'],
 'statutory_citations': [{'title': 'Grand Opening Math — The Economics of Owning a Casino [00:15:17]',
                          'url': 'https://www.youtube.com/watch?v=j9fpxjptLeU&t=917s',
                          'relevance': 'Primary practitioner testimony on how a competitor 25 miles away '
                                       'collapses regional casino unit economics.'},
                         {'title': 'Ownerly — The Brutal Reality of Owning a Sports Betting Company '
                                   '[00:16:32]',
                          'url': 'https://www.youtube.com/watch?v=_gsvZdZIzLM&t=992s',
                          'relevance': 'Primary practitioner testimony on the bad-year sportsbook '
                                       'waterfall and the $25 million loss.'},
                         {'title': 'Capital mechanics — The Economics of Owning Casino Slot Machines '
                                   '[00:12:53]',
                          'url': 'https://www.youtube.com/watch?v=mkBPcE3rlyc&t=773s',
                          'relevance': 'Primary practitioner testimony on route revenue decline against '
                                       'costs already at 89% of revenue.'},
                         {'title': 'Circles Off — How Do Sportsbooks Manage Risk? Inside Circa Sports Las '
                                   'Vegas - Ep 61 [00:25:38]',
                          'url': 'https://www.youtube.com/watch?v=znbWX0JNEkE&t=1538s',
                          'relevance': 'Primary practitioner testimony on why balanced two-way action is '
                                       'not the actual book objective.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'mkBPcE3rlyc',
                       'title': 'The Economics of Owning Casino Slot Machines            '
                                '#BusinessEconomics #CorporateFinance #howto',
                       'channel': 'Capital mechanics',
                       'author': 'Capital mechanics',
                       'text': "The 50/50 is real, but it's 50/50 of what remains after the government "
                               'takes its share.',
                       'tip': "The 50/50 is real, but it's 50/50 of what remains after the government "
                              'takes its share.',
                       'timestamp': 426,
                       'timestamp_seconds': 426,
                       'timestamp_label': '[00:07:06]',
                       'url': 'https://www.youtube.com/watch?v=mkBPcE3rlyc&t=426s',
                       'markdown': '[00:07:06](https://www.youtube.com/watch?v=mkBPcE3rlyc&t=426s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mkBPcE3rlyc',
                       'title': 'The Economics of Owning Casino Slot Machines            '
                                '#BusinessEconomics #CorporateFinance #howto',
                       'channel': 'Capital mechanics',
                       'author': 'Capital mechanics',
                       'text': 'The math never loses.',
                       'tip': 'The math never loses.',
                       'timestamp': 1037,
                       'timestamp_seconds': 1037,
                       'timestamp_label': '[00:17:17]',
                       'url': 'https://www.youtube.com/watch?v=mkBPcE3rlyc&t=1037s',
                       'markdown': '[00:17:17](https://www.youtube.com/watch?v=mkBPcE3rlyc&t=1037s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bfHjecFUJmw',
                       'title': 'Aristocrat Leisure (ALL) Stock Review: Business Model, Core Segments and '
                                'FY25 Financial Analysis',
                       'channel': 'CasinoLove',
                       'author': 'CasinoLove',
                       'text': "If you want to understand the company's foundation, Aristocrat Gaming is "
                               'still the center of gravity.',
                       'tip': "If you want to understand the company's foundation, Aristocrat Gaming is "
                              'still the center of gravity.',
                       'timestamp': 463,
                       'timestamp_seconds': 463,
                       'timestamp_label': '[00:07:43]',
                       'url': 'https://www.youtube.com/watch?v=bfHjecFUJmw&t=463s',
                       'markdown': '[00:07:43](https://www.youtube.com/watch?v=bfHjecFUJmw&t=463s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CnNxmkiYvLc',
                       'title': 'How a $3000000000 Casino Actually Makes Money',
                       'channel': 'Ownernomy',
                       'author': 'Ownernomy',
                       'text': 'This is how a casino actually makes money.',
                       'tip': 'This is how a casino actually makes money.',
                       'timestamp': 6,
                       'timestamp_seconds': 6,
                       'timestamp_label': '[00:00:06]',
                       'url': 'https://www.youtube.com/watch?v=CnNxmkiYvLc&t=6s',
                       'markdown': '[00:00:06](https://www.youtube.com/watch?v=CnNxmkiYvLc&t=6s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RdsxqtYu9MQ',
                       'title': '7 Oregon Casinos in Serious Trouble Right Now (2026)',
                       'channel': 'Inside Vegas',
                       'author': 'Inside Vegas',
                       'text': 'These Oregon casinos are in serious trouble right now.',
                       'tip': 'These Oregon casinos are in serious trouble right now.',
                       'timestamp': 30,
                       'timestamp_seconds': 30,
                       'timestamp_label': '[00:00:30]',
                       'url': 'https://www.youtube.com/watch?v=RdsxqtYu9MQ&t=30s',
                       'markdown': '[00:00:30](https://www.youtube.com/watch?v=RdsxqtYu9MQ&t=30s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '11DvqshJ25I',
                       'title': "How Much Profit do Tribal Casinos Make in Arizona? It's Not an Easy "
                                'Question to Answer',
                       'channel': 'azcentral.com and The Arizona Republic',
                       'author': 'azcentral.com and The Arizona Republic',
                       'text': 'How much profit tribal casinos make in Arizona is not an easy question to '
                               'answer.',
                       'tip': 'How much profit tribal casinos make in Arizona is not an easy question to '
                              'answer.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=11DvqshJ25I&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=11DvqshJ25I&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'P5RUc-5i1-0',
                       'title': "The ENTIRE Economics of Las Vegas Casinos in 24 Minutes (It's Not "
                                'Gambling)',
                       'channel': 'Canvas Capital',
                       'author': 'Canvas Capital',
                       'text': 'The entire economics of Las Vegas casinos is not really about gambling.',
                       'tip': 'The entire economics of Las Vegas casinos is not really about gambling.',
                       'timestamp': 25,
                       'timestamp_seconds': 25,
                       'timestamp_label': '[00:00:25]',
                       'url': 'https://www.youtube.com/watch?v=P5RUc-5i1-0&t=25s',
                       'markdown': '[00:00:25](https://www.youtube.com/watch?v=P5RUc-5i1-0&t=25s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'j9fpxjptLeU',
                       'title': 'The Economics of Owning a Casino',
                       'channel': 'Grand Opening Math',
                       'author': 'Grand Opening Math',
                       'text': 'The edge never fails. The cash flow can.',
                       'tip': 'The edge never fails. The cash flow can.',
                       'timestamp': 1022,
                       'timestamp_seconds': 1022,
                       'timestamp_label': '[00:17:02]',
                       'url': 'https://www.youtube.com/watch?v=j9fpxjptLeU&t=1022s',
                       'markdown': '[00:17:02](https://www.youtube.com/watch?v=j9fpxjptLeU&t=1022s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FF9Cz7gRT68',
                       'title': 'The Economics of Owning a Casino',
                       'channel': 'Money Fork',
                       'author': 'Money Fork',
                       'text': "They aren't in the gambling business, they're in the math business.",
                       'tip': "They aren't in the gambling business, they're in the math business.",
                       'timestamp': 501,
                       'timestamp_seconds': 501,
                       'timestamp_label': '[00:08:21]',
                       'url': 'https://www.youtube.com/watch?v=FF9Cz7gRT68&t=501s',
                       'markdown': '[00:08:21](https://www.youtube.com/watch?v=FF9Cz7gRT68&t=501s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cMorslZihMQ',
                       'title': "A Look At Arizona's New Sports Betting Deal, Part II",
                       'channel': 'Indian Gaming Association',
                       'author': 'Indian Gaming Association',
                       'text': 'We were advised that it may not be the money-making opportunity that you '
                               "would think it would be, but it's another amenity to our facility.",
                       'tip': 'We were advised that it may not be the money-making opportunity that you '
                              "would think it would be, but it's another amenity to our facility.",
                       'timestamp': 745,
                       'timestamp_seconds': 745,
                       'timestamp_label': '[00:12:25]',
                       'url': 'https://www.youtube.com/watch?v=cMorslZihMQ&t=745s',
                       'markdown': '[00:12:25](https://www.youtube.com/watch?v=cMorslZihMQ&t=745s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2H5sPp6AQw4',
                       'title': 'Where $100 in a Slot Machine Really Goes',
                       'channel': 'Economics With Data',
                       'author': 'Economics With Data',
                       'text': 'The state and the landlord get paid first.',
                       'tip': 'The state and the landlord get paid first.',
                       'timestamp': 1150,
                       'timestamp_seconds': 1150,
                       'timestamp_label': '[00:19:10]',
                       'url': 'https://www.youtube.com/watch?v=2H5sPp6AQw4&t=1150s',
                       'markdown': '[00:19:10](https://www.youtube.com/watch?v=2H5sPp6AQw4&t=1150s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2H5sPp6AQw4',
                       'title': 'Where $100 in a Slot Machine Really Goes',
                       'channel': 'Economics With Data',
                       'author': 'Economics With Data',
                       'text': "And in Poland the license lasts 6 years and it can't be renewed.",
                       'tip': "And in Poland the license lasts 6 years and it can't be renewed.",
                       'timestamp': 1034,
                       'timestamp_seconds': 1034,
                       'timestamp_label': '[00:17:14]',
                       'url': 'https://www.youtube.com/watch?v=2H5sPp6AQw4&t=1034s',
                       'markdown': '[00:17:14](https://www.youtube.com/watch?v=2H5sPp6AQw4&t=1034s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'pPOKRGGTEDc',
                       'title': 'The Economics of Owning a Casino',
                       'channel': 'Mr. Finance',
                       'author': 'Mr. Finance',
                       'text': 'The costs are fixed, the revenue is not.',
                       'tip': 'The costs are fixed, the revenue is not.',
                       'timestamp': 895,
                       'timestamp_seconds': 895,
                       'timestamp_label': '[00:14:55]',
                       'url': 'https://www.youtube.com/watch?v=pPOKRGGTEDc&t=895s',
                       'markdown': '[00:14:55](https://www.youtube.com/watch?v=pPOKRGGTEDc&t=895s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UCXg8I1ruCI',
                       'title': 'The Economics of Owning a Las Vegas Casino',
                       'channel': 'Crown_Capital',
                       'author': 'Crown_Capital',
                       'text': "They're the lenders and the landlords, and they get paid first.",
                       'tip': "They're the lenders and the landlords, and they get paid first.",
                       'timestamp': 304,
                       'timestamp_seconds': 304,
                       'timestamp_label': '[00:05:04]',
                       'url': 'https://www.youtube.com/watch?v=UCXg8I1ruCI&t=304s',
                       'markdown': '[00:05:04](https://www.youtube.com/watch?v=UCXg8I1ruCI&t=304s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kXXSxcPPccQ',
                       'title': 'Under-the-radar sports betting stocks: Genius Sports and Sportradar',
                       'channel': 'CNBC Television',
                       'author': 'CNBC Television',
                       'text': 'They need the content to fuel the sports books so they have to then buy it '
                               'from Sportradar.',
                       'tip': 'They need the content to fuel the sports books so they have to then buy it '
                              'from Sportradar.',
                       'timestamp': 126,
                       'timestamp_seconds': 126,
                       'timestamp_label': '[00:02:06]',
                       'url': 'https://www.youtube.com/watch?v=kXXSxcPPccQ&t=126s',
                       'markdown': '[00:02:06](https://www.youtube.com/watch?v=kXXSxcPPccQ&t=126s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_gsvZdZIzLM',
                       'title': 'The Brutal Reality of Owning a Sports Betting Company',
                       'channel': 'Ownerly',
                       'author': 'Ownerly',
                       'text': 'It earns it by surviving enough nights for the math to show up.',
                       'tip': 'It earns it by surviving enough nights for the math to show up.',
                       'timestamp': 1209,
                       'timestamp_seconds': 1209,
                       'timestamp_label': '[00:20:09]',
                       'url': 'https://www.youtube.com/watch?v=_gsvZdZIzLM&t=1209s',
                       'markdown': '[00:20:09](https://www.youtube.com/watch?v=_gsvZdZIzLM&t=1209s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_gsvZdZIzLM',
                       'title': 'The Brutal Reality of Owning a Sports Betting Company',
                       'channel': 'Ownerly',
                       'author': 'Ownerly',
                       'text': 'The house does not always win.',
                       'tip': 'The house does not always win.',
                       'timestamp': 59,
                       'timestamp_seconds': 59,
                       'timestamp_label': '[00:00:59]',
                       'url': 'https://www.youtube.com/watch?v=_gsvZdZIzLM&t=59s',
                       'markdown': '[00:00:59](https://www.youtube.com/watch?v=_gsvZdZIzLM&t=59s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'znbWX0JNEkE',
                       'title': 'How Do Sportsbooks Manage Risk? | Inside Circa Sports Las Vegas - Ep 61',
                       'channel': 'Circles Off',
                       'author': 'Circles Off',
                       'text': "People might assume any sportsbook that's doing this has some kind of "
                               "model or algorithm that they're using to price these things; it's really "
                               'mostly in my head.',
                       'tip': "People might assume any sportsbook that's doing this has some kind of model "
                              "or algorithm that they're using to price these things; it's really mostly "
                              'in my head.',
                       'timestamp': 713,
                       'timestamp_seconds': 713,
                       'timestamp_label': '[00:11:53]',
                       'url': 'https://www.youtube.com/watch?v=znbWX0JNEkE&t=713s',
                       'markdown': '[00:11:53](https://www.youtube.com/watch?v=znbWX0JNEkE&t=713s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DyOPT0F2sEA',
                       'title': 'The Business Behind Running a Sports Betting Company',
                       'channel': "D'Finance Guy",
                       'author': "D'Finance Guy",
                       'text': 'Sports betting is fundamentally a volume business.',
                       'tip': 'Sports betting is fundamentally a volume business.',
                       'timestamp': 497,
                       'timestamp_seconds': 497,
                       'timestamp_label': '[00:08:17]',
                       'url': 'https://www.youtube.com/watch?v=DyOPT0F2sEA&t=497s',
                       'markdown': '[00:08:17](https://www.youtube.com/watch?v=DyOPT0F2sEA&t=497s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'}]}
