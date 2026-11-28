from __future__ import annotations

CHAPTER_11 = {'id': 'Q11',
 'chapter_id': 'Q11',
 'chapter_number': 11,
 'question_number': 11,
 'slug': 'taking-the-bet-platforms-pam-kiosks-and-the-books-operators-compete-with',
 'question_prompt': 'What technology stack and counter service does it take to accept a bet, and how do '
                    'players and illegal books work around the limits?',
 'kicker': 'Q11 / THE BIG MONEY PLAYBOOKS',
 'title': 'Taking the Bet: Platforms, PAM, Kiosks, and the Books Operators Compete With',
 'subtitle': 'Player account management replacement scope and the in-house versus vendor decision, '
             'white-label and turnkey sportsbook and casino builds, pay-per-head software for independent '
             'bookmakers, first kiosk license approvals and the slow rollout for bars and restaurants, '
             'kiosk walkthroughs and ticket writing at a sportsbook, trade show demos of betting apps and '
             'self-service terminals, kiosk strategy for staying under the radar once limited, '
             'handicapping angles like road favorites against the spread and parlay card construction, and '
             'how a large illegal bookmaking operation ran its agents',
 'layout_template': 'chapter_opener',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners running platforms, player account systems, and retail terminals '
                      'converge on one point: whoever owns the account layer owns the book. Altenar calls '
                      'PAM the central nervous system and warns that white label and turnkey deals charge '
                      'a percentage of GGR forever, while in-house costs plummet to just maintenance and '
                      'the math works by year two or three. Gambit Stream insists a PAM swap only replaces '
                      'the agreed account layer and that a matching balance total alone proves nothing. On '
                      'the retail side, Hollywood Casino runs 30 kiosks funded by cash, vouchers, and '
                      'winning tickets, DB Solutions ships two-foot-by-two-foot terminals across 24 '
                      'jurisdictions, and Unabated teaches kiosks as the side door for limited accounts. '
                      'Meanwhile Matthew Boyer describes the credit book these platforms compete with, '
                      'paying 20 to 25,000 a month in per-head fees. [Altenar — aRnBRatXEqs @ 00:05:10] '
                      '[Unabated — SHV86fz9wfo @ 00:09:12] [Insider — 1lnm93UeYx0 @ 00:06:52]',
 'key_metrics': [{'label': 'Pay-per-head fees paid monthly to Costa Rica',
                  'metric': 'Pay-per-head fees paid monthly to Costa Rica',
                  'value': '20 to 25,000 a month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Boyer states what he paid in paper head fees to Costa Rica to run the '
                             'website or multiple websites in his heyday',
                  'source': '[Insider — 1lnm93UeYx0 @ 00:06:52]'},
                 {'label': 'Kiosks deployed on one casino property',
                  'metric': 'Kiosks deployed on one casino property',
                  'value': '30 kiosks',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Hollywood Casino at Charles Town Races describes its Barstool Sportsbook '
                             'kiosk footprint as very popular on property',
                  'source': '[Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ 00:00:00]'},
                 {'label': 'Cash threshold that compels a currency transaction report',
                  'metric': 'Cash threshold that compels a currency transaction report',
                  'value': '$10,000 in a single gaming day',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Unabated states casinos are required to file a currency transaction report '
                             'above this figure, cross-referenced with SSN and occupation',
                  'source': '[Unabated — SHV86fz9wfo @ 00:09:12]'},
                 {'label': 'Ohio kiosk licenses issued versus active',
                  'metric': 'Ohio kiosk licenses issued versus active',
                  'value': 'about 1,100 licensed, about 780 active',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'LOCAL 12 reports the licensed business count up front and the active count '
                             'at the close of the same segment',
                  'source': '[LOCAL 12 — F9RkUdEvbRM @ 00:02:43] [LOCAL 12 — F9RkUdEvbRM @ 00:00:47]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The first thing platform operators agree on is that the account layer, not '
                              'the odds feed, is the asset. Altenar frames player account management as '
                              'the central nervous system of a sportsbook and a must-have for survival, '
                              'then poses the question that organizes every build decision: if you do not '
                              'control your PAM, do you actually control your sportsbook [Altenar — '
                              'aRnBRatXEqs @ 00:00:00] [Altenar — aRnBRatXEqs @ 00:00:13]. Altenar notes '
                              'PAM was once dismissed as plumbing and reframes it as the sportsbook '
                              'operating system and mission control, covering logins, bets, bonuses, '
                              'records, wallets, payment workflows, risk, responsible gambling, and '
                              'compliance reporting [Altenar — aRnBRatXEqs @ 00:00:42] [Altenar — '
                              'aRnBRatXEqs @ 00:01:27]. Gambit Stream reaches the same conclusion from the '
                              'replacement side, describing PAM as the system of record holding identity '
                              'and verification state, wallet, and account controls [Gambit Stream | '
                              'iGaming & Sportsbook Software — rgoDP__edY8 @ 00:00:17]. Trivelta packages '
                              'that assumption into its product: every client gets a native mobile app, a '
                              'web app, and PAM, with a single-system 360-degree player view and no '
                              'third-party reliance [Trivelta: Turnkey Sportsbook & Casino Provider — '
                              'RNrMJu3qrrU @ 00:00:01] [Trivelta: Turnkey Sportsbook & Casino Provider — '
                              'RNrMJu3qrrU @ 00:02:31].',
                              'The second consensus point is that renting the stack buys speed and '
                              'surrenders ownership. Altenar lays out a four-model ladder of control '
                              'running white label, turnkey, modular, then in-house PAM, and says white '
                              'label and turnkey get you to market fast with zero real ownership or '
                              'control over your own data [Altenar — aRnBRatXEqs @ 00:02:39] [Altenar — '
                              'aRnBRatXEqs @ 00:03:09]. Casino Market argues the opposite side of that '
                              'trade with a timeline: independent development of the platform may take '
                              'more than one year and licensing plus software is expensive, while a '
                              'turnkey build launches in a few weeks and still saves significantly even '
                              'after supplier fees [Casino Market: Turnkey Casino Software Solutions — '
                              'WvoHoDvCN5A @ 00:01:58]. PayPerHead 247 pushes bookies the same direction, '
                              'saying white label mirrors the big online books and builds a betting site '
                              'in a matter of minutes, with startup cost much lower than what you would '
                              'expect [PayPerHead 247 — RMyxFtUzYCM @ 00:00:17] [PayPerHead 247 — '
                              'RMyxFtUzYCM @ 00:00:52]. Boyer confirms the rental model dominates the '
                              'illegal side too, reporting that 90% of operations use Costa Rica hubs '
                              'staffed by hundreds of clerks 24 hours [Insider — 1lnm93UeYx0 @ 00:05:51] '
                              '[Insider — 1lnm93UeYx0 @ 00:06:08].',
                              'Third, retail terminals are treated as volume capture rather than a '
                              'destination. Unabated says books offer kiosks to take volume without hiring '
                              'more ticket writers, and calls them a side door where bets are mostly '
                              'anonymous [Unabated — SHV86fz9wfo @ 00:00:16] [Unabated — SHV86fz9wfo @ '
                              '00:00:53]. Scientific Games builds to that exact buyer, demoing a '
                              'self-service betting terminal for customers who like to be anonymous, with '
                              'a UI mirroring the online product and a slip printed and kept until '
                              'settlement [Legal Sports Report — Q4-rifOwCpo @ 00:03:55]. DB Solutions '
                              'sells the same proposition to venues as a complimentary retail solution '
                              'with no startup costs, no expensive remodeling, no additional employees, '
                              'and a kiosk that works just like an ATM [Paul Mason — WJFt6yuvDAE @ '
                              '00:01:05] [Paul Mason — WJFt6yuvDAE @ 00:01:26]. Bar operators in Ohio '
                              'describe the pull in margin terms rather than handle terms, with one '
                              'promoting a 10% food and liquor lift with nothing extra to pay [WCPO 9 — '
                              'ZhP2xtg9lhw @ 00:00:55].'],
               'table': {'caption': 'Baseline prerequisites each practitioner names before a book takes '
                                    'its first bet [Altenar — aRnBRatXEqs @ 00:01:27]',
                         'headers': ['Layer',
                                     'What the speaker says it must own or prove',
                                     'Stated prerequisite',
                                     'Expert Source'],
                         'rows': [['PAM as operating system',
                                   'Logins, bets, bonuses, records, wallets, payment workflows, risk and '
                                   'compliance reporting',
                                   'Treated as mission control rather than plumbing before launch',
                                   '[Altenar — aRnBRatXEqs @ 00:01:27]'],
                                  ['PAM as system of record',
                                   'Identity and verification state, the wallet, and account controls all '
                                   'sit in one named place',
                                   'Name the target system of record and request the current identity map',
                                   '[Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                                   '00:01:12]'],
                                  ['Client-facing surface',
                                   'Native mobile app, web app and PAM shipped to every client, fully '
                                   'modular feature selection',
                                   'Single-system 360-degree player view with no third-party reliance',
                                   '[Trivelta: Turnkey Sportsbook & Casino Provider — RNrMJu3qrrU @ '
                                   '00:00:01]'],
                                  ['Licensing and build path',
                                   'Site build, branding, software selection by working direction, payment '
                                   'gateway integration',
                                   'Turnkey launch in a few weeks versus independent development over one '
                                   'year',
                                   '[Casino Market: Turnkey Casino Software Solutions — WvoHoDvCN5A @ '
                                   '00:01:58]'],
                                  ['Retail terminal footprint',
                                   'Terminals funded by cash, vouchers and winning tickets with live '
                                   'in-game markets on screen',
                                   '30 kiosks deployed on property under the Barstool Sportsbook brand',
                                   '[Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ 00:00:30]'],
                                  ['Venue host obligations',
                                   'Approved hosts must partner with a sportsbook and submit materials '
                                   'before taking any bets',
                                   'Commission approved nearly a third of 652 pending applications',
                                   '[WCPO 9 — ZhP2xtg9lhw @ 00:00:55]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Gambit Stream runs a PAM replacement as a scope matrix with three buckets, '
                              'replace, retain, or agree separately, and insists the swap changes only the '
                              'agreed account layer rather than automatically every game connection '
                              '[Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ 00:00:00]. '
                              'Its engagement is PAM-only and retains existing game integrations [Gambit '
                              'Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ 00:00:17]. The '
                              'matrix is six rows: accounts and wallet replaced; KYC workflow, bonus state '
                              'and back office each needing an agreed boundary; integrations retained; '
                              'migration and reporting specified separately [Gambit Stream | iGaming & '
                              'Sportsbook Software — rgoDP__edY8 @ 00:00:36] [Gambit Stream | iGaming & '
                              'Sportsbook Software — rgoDP__edY8 @ 00:00:52]. The hard test is '
                              'evidentiary: ask for the records behind each balance, because a matching '
                              'total alone proves nothing, and for pending verification decide which '
                              'system retains it and which supplier delivers the next result [Gambit '
                              'Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ 00:01:28]. Retention '
                              'claims demand interface evidence naming the player identifier and wallet '
                              'contract, and reporting is checked by sampling an export against required '
                              'fields [Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                              '00:02:21] [Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                              '00:02:39].',
                              'The cost mechanics are where Altenar gets specific. White label and turnkey '
                              'providers charge an ongoing percentage of GGR, which Altenar summarizes '
                              'bluntly: the more successful you become the more you pay forever [Altenar — '
                              'aRnBRatXEqs @ 00:05:10]. In-house carries a higher upfront number but '
                              'ongoing costs plummet to just maintenance, and the math works by year two '
                              'or three [Altenar — aRnBRatXEqs @ 00:05:25] [Altenar — aRnBRatXEqs @ '
                              '00:05:41]. The decay pattern Altenar watches for under a rented stack is '
                              'delayed feature requests, blocked bonus campaigns, an inability to tweak '
                              'KYC for a new market, and fees that balloon with success [Altenar — '
                              'aRnBRatXEqs @ 00:02:10] [Altenar — aRnBRatXEqs @ 00:02:26]. Altenar also '
                              'narrows the build claim, saying building does not mean hiring 100 engineers '
                              'and pointing operators to a technology partner instead [Altenar — '
                              'aRnBRatXEqs @ 00:05:57]. On the feature side Trivelta monetizes the account '
                              'layer directly, claiming a duplicate bet button that copies bets in one tap '
                              'increases retention and daily sessions and doubles turnover, alongside a '
                              'bet builder spanning 200 plus leagues and 300 plus player props per game '
                              '[Trivelta: Turnkey Sportsbook & Casino Provider — RNrMJu3qrrU @ 00:00:59] '
                              '[Trivelta: Turnkey Sportsbook & Casino Provider — RNrMJu3qrrU @ 00:01:20].',
                              'Hardware and venue economics carry their own numbers. DB Solutions ships a '
                              'slim terminal two foot by two foot, just under six feet high, with 19-inch '
                              'LED displays, secured by a global risk management program spanning 200 plus '
                              'locations [Paul Mason — WJFt6yuvDAE @ 00:02:09] [Paul Mason — WJFt6yuvDAE @ '
                              '00:01:47]. It operates in 24 jurisdictions, open 24/7, never calls in sick, '
                              'with over 15,000 wagering events every month including live in-game [Paul '
                              'Mason — WJFt6yuvDAE @ 00:02:32]. On the floor, Hollywood Casino walks a '
                              'player through inserting $5 or $10 as bankroll, scrolling sports, clicking '
                              'two teams for a parlay, and printing the ticket, then shows a Diamondbacks '
                              'comeback price of 12 to 1, explaining that for every 100 bucks you put down '
                              'you get back 1200 [Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ '
                              '00:00:48] [Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ '
                              '00:02:17]. Scientific Games keeps the digital flow deliberately thin, '
                              'tapping a selection, adding stake, and confirming in just a couple of '
                              'second process, with a teller demo placing $10 on the Eagles before '
                              'announcing the collection [Legal Sports Report — Q4-rifOwCpo @ 00:00:35] '
                              '[Legal Sports Report — Q4-rifOwCpo @ 00:05:09].'],
               'table': {'caption': 'Platform, terminal and venue numbers as each practitioner states them '
                                    '[Paul Mason — WJFt6yuvDAE @ 00:02:32] [Legal Sports Report — '
                                    'Q4-rifOwCpo @ 00:03:55]',
                         'headers': ['Mechanic',
                                     'Stated number or structure',
                                     'How the speaker uses it',
                                     'Expert Source'],
                         'rows': [['Ongoing platform cost structure',
                                   'White label and turnkey charge a percentage of GGR on an ongoing basis',
                                   'Framed as paying more forever as the book succeeds',
                                   '[Altenar — aRnBRatXEqs @ 00:05:10]'],
                                  ['In-house crossover point',
                                   'Higher upfront spend, ongoing costs plummet to just maintenance',
                                   'Speaker says the math works by year two or three',
                                   '[Altenar — aRnBRatXEqs @ 00:05:41]'],
                                  ['Account layer scope control',
                                   'Six-row matrix of replace, retain, or agree separately',
                                   'Keeps game integrations retained during a PAM-only swap',
                                   '[Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                                   '00:00:36]'],
                                  ['Engagement feature claim',
                                   'Duplicate bet button copies bets in one tap and doubles turnover',
                                   'Sold as a retention and daily-session lever inside the platform',
                                   '[Trivelta: Turnkey Sportsbook & Casino Provider — RNrMJu3qrrU @ '
                                   '00:00:59]'],
                                  ['Terminal hardware footprint',
                                   'Two foot by two foot, just under six feet high, 19-inch LED displays',
                                   'Pitched as fitting a venue without expensive remodeling',
                                   '[Paul Mason — WJFt6yuvDAE @ 00:02:09]'],
                                  ['Kiosk funding instruments',
                                   'Accepts cash, vouchers, and winning tickets, with $5 or $10 inserted '
                                   'as bankroll',
                                   'Lets a player fund and print a parlay ticket without a teller',
                                   '[Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ 00:00:48]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the operators actually check before they sign or stake',
                           'body': 'Across platform swaps and retail floors, the speakers reduce the work '
                                   'to evidence rather than labels: do not replace an unanswered scope '
                                   'question with a green completion label [Gambit Stream | iGaming & '
                                   'Sportsbook Software — rgoDP__edY8 @ 00:03:13], and price the stack '
                                   'over years, not launch week [Altenar — aRnBRatXEqs @ 00:05:41].',
                           'items': ['Demand the records behind each balance, since a matching total alone '
                                     'proves nothing, and name the target system of record in writing '
                                     '[Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                                     '00:01:28]',
                                     'Score vendors on the ladder of control, white label to turnkey to '
                                     'modular to in-house, because the first two deliver fast market entry '
                                     'with zero real ownership or control over your own data [Altenar — '
                                     'aRnBRatXEqs @ 00:03:09]',
                                     'On a limited account, treat the kiosk as the side door: Unabated '
                                     'describes betting $200 on an NBA total at a kiosk while the online '
                                     'account is limited to $20 [Unabated — SHV86fz9wfo @ 00:02:09]',
                                     'Interrogate the launch timeline before building alone, since '
                                     'independent development of the platform may take more than one year '
                                     'versus a few weeks turnkey [Casino Market: Turnkey Casino Software '
                                     'Solutions — WvoHoDvCN5A @ 00:01:58]']},
               'sop_steps': [{'step': 1,
                              'title': 'Draw the scope matrix before anyone touches the wallet',
                              'action': 'Sort every component into replace, retain, or agree separately '
                                        'and publish the boundary.',
                              'detail': 'Gambit Stream builds a six-row matrix placing accounts and wallet '
                                        'as replaced, KYC workflow, bonus state and back office as needing '
                                        'an agreed boundary, integrations as retained, and migration plus '
                                        'reporting as separately specified [Gambit Stream | iGaming & '
                                        'Sportsbook Software — rgoDP__edY8 @ 00:00:36]'},
                             {'step': 2,
                              'title': 'Prove the account layer with interface evidence',
                              'action': 'Name roles per back-office view and action, then confirm the '
                                        'player identifier and wallet contract.',
                              'detail': 'Gambit Stream requires interface evidence for anything claimed as '
                                        'retained and checks that agreed state stays visible to its '
                                        'consumer, with unknowns marked unresolved rather than labeled '
                                        'complete [Gambit Stream | iGaming & Sportsbook Software — '
                                        'rgoDP__edY8 @ 00:02:21]'},
                             {'step': 3,
                              'title': 'Model the cost curve across years, not launch week',
                              'action': 'Compare ongoing GGR percentage against higher upfront spend with '
                                        'maintenance-only run rate.',
                              'detail': 'Altenar states white label and turnkey charge a percentage of GGR '
                                        'forever while in-house ongoing costs plummet to just maintenance, '
                                        'with the math working by year two or three [Altenar — aRnBRatXEqs '
                                        '@ 00:05:25]'},
                             {'step': 4,
                              'title': 'Stage the retail layer around funding and settlement',
                              'action': 'Set terminal funding instruments, print flow, and collection path '
                                        'before the first ticket.',
                              'detail': 'Hollywood Casino shows kiosks accepting cash, vouchers and '
                                        'winning tickets, with $5 or $10 inserted as bankroll, a parlay '
                                        'placed, the ticket printed, and a return trip to collect if it '
                                        'wins [Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ '
                                        '00:00:48] [Legal Sports Report — Q4-rifOwCpo @ 00:05:09]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Altenar frames the build-versus-rent fight as a ladder of control — white '
                              'label, then turnkey, then modular, then in-house PAM — and argues the first '
                              'two rungs buy speed at the price of "zero real ownership or control over '
                              'your own data" [Altenar — aRnBRatXEqs @ 00:03:09]. Their cost case is '
                              'blunt: white label and turnkey providers charge a percentage of GGR on an '
                              'ongoing basis, so "the more successful you become the more you pay '
                              'forever," while in-house carries a higher upfront bill and then ongoing '
                              'costs that "plummet to just maintenance," with the arithmetic flipping by '
                              'year two or three [Altenar — aRnBRatXEqs @ 00:05:10]. PayPerHead 247 takes '
                              'the other side of the trade for private bookies, who they say account for '
                              'more than 60% of total revenue, and recommends investing in white label '
                              'precisely because the site is built from the ground up, mirrors the big '
                              'online books, and stands up in a matter of minutes [PayPerHead 247 — '
                              'RMyxFtUzYCM @ 00:00:17]. Casino Market argues the same direction on a '
                              'harder clock: independent development of the platform "may take more than '
                              'one year," against a few weeks to launch turnkey, with real savings even '
                              'after supplier fees are paid [Casino Market: Turnkey Casino Software '
                              'Solutions — WvoHoDvCN5A @ 00:01:58]. [Crown_Capital — UCXg8I1ruCI @ '
                              '00:03:14]',
                              "Gambit Stream's PAM brief is deliberately narrow. The system of record "
                              'covers identity and verification state, wallet, and account controls, and a '
                              'PAM-only engagement retains the existing game integrations instead of '
                              'ripping them out [Gambit Stream | iGaming & Sportsbook Software — '
                              'rgoDP__edY8 @ 00:00:17]. The scope matrix they run has six rows: accounts '
                              'and wallet replaced; KYC workflow, bonus state, and back office each '
                              'needing an agreed boundary; integrations retained; migration and reporting '
                              'specified separately [Gambit Stream | iGaming & Sportsbook Software — '
                              'rgoDP__edY8 @ 00:00:36]. Altenar pushes the opposite emphasis, calling PAM '
                              'the central nervous system and mission control for logins, bets, bonuses, '
                              'records, wallets, payment workflows, risk, responsible gambling, and '
                              'compliance reporting — the layer once written off as plumbing [Altenar — '
                              'aRnBRatXEqs @ 00:01:27]. Trivelta skips the boundary argument entirely and '
                              'sells the account layer as a growth surface rather than a contract surface: '
                              'every client gets the native mobile app, web app, and PAM, and the '
                              'duplicate bet button that copies bets in one tap is pitched as a feature '
                              'that "increases retention, daily sessions, and doubles turnover" [Trivelta: '
                              'Turnkey Sportsbook & Casino Provider — RNrMJu3qrrU @ 00:00:59]. Three '
                              'vendors, three working definitions of what a player account system is '
                              'actually for — control, record, or revenue.',
                              'On who kiosks are for, the room splits three ways. Unabated teaches the '
                              'kiosk as a "side door" for bettors already cut down online, where mostly '
                              'anonymous tickets let you put $200 on an NBA total while the account itself '
                              'is limited to $20, and notes books hand out kiosks to absorb volume without '
                              'hiring more ticket writers [Unabated — SHV86fz9wfo @ 00:02:09]. Hollywood '
                              'Casino at Charles Town Races treats identical hardware as mainstream retail '
                              'entertainment, running 30 very popular kiosks on property under the '
                              'Barstool Sportsbook brand and coaching patrons to explore sports and bet '
                              'types before they ever fund a slip [Hollywood Casino at Charles Town Races '
                              '— YJ5QOs4i93A @ 00:00:00]. The bar-and-grill camp argues neither case: the '
                              'operator pitch is a 10% lift in food and liquor with nothing extra to pay, '
                              'which they translate as "10% more money," with approved hosts required to '
                              'partner with a sportsbook and file their materials before taking a bet '
                              "[WCPO 9 — ZhP2xtg9lhw @ 00:00:55]. Varsity Sports Bar & Grill's Richman, "
                              'who took the place over 4 years ago and spent $1,000 on the license, was '
                              'still waiting on machines meant to split lottery on one side and sports '
                              'betting on the other [LOCAL 12 — F9RkUdEvbRM @ 00:00:47].'],
               'key_metrics': [{'label': 'Ongoing white label and turnkey cost basis',
                                'metric': 'Ongoing white label and turnkey cost basis',
                                'value': 'A percentage of GGR charged on an ongoing basis',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Altenar contrasts this with in-house PAM, where ongoing spend '
                                           'plummets to just maintenance and the math works by year two or '
                                           'three.',
                                'source': '[Altenar — aRnBRatXEqs @ 00:05:10]'},
                               {'label': 'Turnkey launch window versus independent build',
                                'metric': 'Turnkey launch window versus independent build',
                                'value': 'A few weeks to launch versus more than one year to build',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Casino Market's core economic argument for a turnkey "
                                           'sportsbook package over in-house development and separate '
                                           'licensing.',
                                'source': '[Casino Market: Turnkey Casino Software Solutions — WvoHoDvCN5A '
                                          '@ 00:01:58]'},
                               {'label': 'Private bookie share of total betting revenue',
                                'metric': 'Private bookie share of total betting revenue',
                                'value': 'More than 60% of total revenue',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "PayPerHead 247's justification for building private operators "
                                           'a white label site rather than selling software alone.',
                                'source': '[PayPerHead 247 — RMyxFtUzYCM @ 00:00:17]'}],
               'table': {'caption': 'Contested calls on platform, PAM, kiosk channel, and line value, as '
                                    'argued by the operators themselves [Altenar — aRnBRatXEqs @ 00:02:39]',
                         'headers': ['Contested Call',
                                     'Playbook A As Taught',
                                     'Playbook B As Taught',
                                     'Expert Source'],
                         'rows': [['Own or rent the account layer outright',
                                   'In-house PAM: higher upfront spend, then ongoing costs plummet to just '
                                   'maintenance',
                                   'White label or turnkey: a percentage of GGR paid ongoing as you scale',
                                   'Altenar on the ladder of control [Altenar — aRnBRatXEqs @ 00:05:10]'],
                                  ['Speed to market versus platform build time',
                                   'Independent development of the platform may take more than one year',
                                   'Turnkey package with licensing handled launches in a few weeks instead',
                                   'Casino Market on turnkey economics [Casino Market: Turnkey Casino '
                                   'Software Solutions — WvoHoDvCN5A @ 00:01:58]'],
                                  ['How much of the stack a PAM swap touches',
                                   'Replace only the agreed account layer and retain existing game '
                                   'integrations',
                                   'One single system with a full player view and no third-party reliance',
                                   'Gambit Stream [Gambit Stream | iGaming & Sportsbook Software — '
                                   'rgoDP__edY8 @ 00:00:17] against Trivelta [Trivelta: Turnkey Sportsbook '
                                   '& Casino Provider — RNrMJu3qrrU @ 00:02:31]'],
                                  ['Where a limited bettor gets volume down',
                                   'Kiosk side door: a $200 ticket while the online account is limited to '
                                   '$20',
                                   'Mobile bet slip built simple on purpose because the US is a new market',
                                   'Unabated kiosk strategy [Unabated — SHV86fz9wfo @ 00:02:09] versus the '
                                   'Scientific Games app demo [Legal Sports Report — Q4-rifOwCpo @ '
                                   '00:01:30]'],
                                  ['What a bar actually earns from a kiosk',
                                   'Revenue story: a 10% food and liquor lift with nothing extra to pay',
                                   'Retention story: hold the customer longer so they spend a few more '
                                   'dollars',
                                   'Host operators interviewed on both framings [WCPO 9 — ZhP2xtg9lhw @ '
                                   '00:00:55] and [WCPO 9 — ZhP2xtg9lhw @ 00:01:32]'],
                                  ['Why road favorites keep cashing tickets',
                                   'Weather thesis: the usual weeks of disgusting weather never arrived, '
                                   'especially in the AFC North',
                                   'Talent thesis: home field only mattered when the teams were somewhat '
                                   'even',
                                   'SportsGrid analysts split on the cause [SportsGrid: Sports Betting '
                                   'Data, Analysis & Picks — p03P0va8c_c @ 00:00:34] and [SportsGrid: '
                                   'Sports Betting Data, Analysis & Picks — p03P0va8c_c @ 00:01:04]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Matthew Boyer ran 48 agents and roughly 1,250 clients, moving $5 to $7 '
                              'million every Monday [Insider — 1lnm93UeYx0 @ 00:00:00]. Collections, not '
                              'handicapping, is where he says illegal books die: "no matter what, running '
                              'an illegal operation, 10 to 20 30% of the people are going to end up not '
                              'paying you eventually," which is why he preaches beating a whale twice — '
                              'win the bet, then actually collect it, something he never managed against '
                              'one client sitting on a 2 million dollar balance [Insider — 1lnm93UeYx0 @ '
                              '00:18:35]. The margin he was defending is thin. A football or basketball '
                              'bettor is risking $110 to make $100, so a 5-5 week still hands the book '
                              'about 10% of five bets, roughly $50 on a $100 average wager, and he insists '
                              'physical violence is "absolutely the last thing you should ever resort to," '
                              'because it buys federal exposure, torches the client list, and still leaves '
                              'the money uncollected [Insider — 1lnm93UeYx0 @ 00:13:55]. CaptainCrush37 '
                              "states the same math from the book's chair: both sides bet 110 to win 100, "
                              'so 220 goes in, 210 comes out, and the house keeps 10 regardless of the '
                              'winner [CaptainCrush37 — I_YqD8_9Tbk @ 00:00:53].',
                              "Unabated's kiosk playbook is mostly a list of tripwires. Put $1,000 in and "
                              "a host may ask for your player's card; cross $3,000 and up and you face a "
                              'soft check for card or ID; a slot cash-out of $2,000 draws no questions '
                              'while $3,001 requires the card; and "if you transact more than ten thousand '
                              'dollars in a single gaming day, casinos are required to file a currency '
                              'transaction report" with Social Security number and occupation '
                              'cross-referenced to the IRS and FinCEN [Unabated — SHV86fz9wfo @ 00:09:12]. '
                              'The failure mode is self-inflicted: splitting $11,000 into five $2,000 bets '
                              'plus a $1,000 is a federal crime, and "casinos will know immediately that '
                              'you\'re trying to avoid the $10,000 cutoff" [Unabated — SHV86fz9wfo @ '
                              '00:09:47]. Volume leaves the same fingerprint at the machine — with a $100 '
                              'kiosk limit, feeding $100 five times gets you spotted, so mix bet types, '
                              'lap the floor, and return to a different kiosk [Unabated — SHV86fz9wfo @ '
                              '00:02:44]. Federal investigators describe the other end of the pipe: never '
                              'accept cash to place a bet for someone else, because the favor-doer '
                              'unknowingly joins a money-laundering conspiracy, and more than $126 million '
                              'of that activity was traced in just the last year [Atlanta News First — '
                              '2VnxvPSUQL4 @ 00:01:06].',
                              'In Ohio the bottleneck was delivery, not demand. Hosts who advertised for '
                              'months watched a downtown competitor launch day one through a different '
                              'vendor while their own machines never showed, and the workaround — betting '
                              'from an app inside the bar — drags too, since wins over $599 force a trip '
                              'to a regional lottery office for tax withholding exactly when the Bengals '
                              'playoff run is selling drinks [LOCAL 12 — F9RkUdEvbRM @ 00:02:28]. The '
                              'scoreboard: of 1,100 licenses issued, only about 780 were active [LOCAL 12 '
                              '— F9RkUdEvbRM @ 00:02:43]. Gambit Stream names the same disease on the '
                              'platform side, where a matching balance total alone proves nothing and the '
                              'rule is blunt: "do not replace an unanswered scope question with a green '
                              'completion label" — mark the unknowns unresolved on the handover card '
                              'instead [Gambit Stream | iGaming & Sportsbook Software — rgoDP__edY8 @ '
                              '00:03:13]. On the floor, Unabated adds the payout traps practitioners '
                              'actually eat: books can lock tickets, so get yours back, re-bet rules can '
                              'void payment outright, and dead-heat or push mispays need checking before '
                              'you walk away from the window [Unabated — SHV86fz9wfo @ 00:14:06].'],
               'key_metrics': [{'label': 'Illegal book eventual non-payment rate',
                                'metric': 'Illegal book eventual non-payment rate',
                                'value': '10 to 20 30% of players eventually do not pay',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Boyer's standing estimate for whales and high rollers on a "
                                           'credit-settled illegal operation, which is why he preaches '
                                           'collecting as the second win.',
                                'source': '[Insider — 1lnm93UeYx0 @ 00:18:35]'},
                               {'label': 'Currency transaction report hard trigger',
                                'metric': 'Currency transaction report hard trigger',
                                'value': 'More than $10,000 transacted in a single gaming day',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Unabated's hard check: Social Security number and occupation "
                                           'collected and cross-referenced to the IRS and FinCEN.',
                                'source': '[Unabated — SHV86fz9wfo @ 00:09:12]'},
                               {'label': 'Active Ohio kiosk host locations',
                                'metric': 'Active Ohio kiosk host locations',
                                'value': 'About 780 active out of 1,100 licenses issued',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The delivery gap between licensed bars, restaurants and '
                                           'grocery stores and machines actually taking bets.',
                                'source': '[LOCAL 12 — F9RkUdEvbRM @ 00:02:43]'},
                               {'label': "Operator's own single-year casino loss",
                                'metric': "Operator's own single-year casino loss",
                                'value': '$16 million lost at Resorts World in one year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Boyer calls his personal action his biggest downfall, a bigger '
                                           'drain than any unpaid client.',
                                'source': '[Insider — 1lnm93UeYx0 @ 00:45:27]'}],
               'table': {'caption': 'Firsthand failure modes and the economics check each practitioner '
                                    'applies afterward [Unabated — SHV86fz9wfo @ 00:09:47]',
                         'headers': ['Failure Mode',
                                     'What Actually Happened',
                                     'Economics Check Applied',
                                     'Expert Source'],
                         'rows': [['Whale wins and then refuses to settle',
                                   '10 to 20 30% of players on a credit book eventually stop paying',
                                   'You have to beat them twice: win the bet, then collect the money',
                                   'Matthew Boyer on collections [Insider — 1lnm93UeYx0 @ 00:18:35]'],
                                  ['Per-head fee load crushing the operator',
                                   'Paying 20 to 25,000 a month in paper head fees to Costa Rica',
                                   'Fees scale with head count, not with your weekly win or hold',
                                   'Matthew Boyer on cost base [Insider — 1lnm93UeYx0 @ 00:06:52]'],
                                  ['Structuring action to duck a report',
                                   'Breaking $11,000 into five $2,000 bets plus a $1,000 at the window',
                                   'Casinos spot the pattern immediately and the act is a federal crime',
                                   'Unabated on threshold discipline [Unabated — SHV86fz9wfo @ 00:09:47]'],
                                  ['Winning ticket locked or voided at payout',
                                   'Books can lock tickets and re-bet rules can void payment entirely',
                                   'A $500 winner still funds bets past a $100 cash-in limit without cash',
                                   'Unabated on cash-out hygiene [Unabated — SHV86fz9wfo @ 00:14:06] and '
                                   '[Unabated — SHV86fz9wfo @ 00:12:38]'],
                                  ['Licensed host never receives the hardware',
                                   'About 780 active locations out of 1,100 licenses issued in Ohio',
                                   'Months of advertising with no machine on the wall produces zero handle',
                                   'LOCAL 12 on the stalled rollout [LOCAL 12 — F9RkUdEvbRM @ 00:02:43]'],
                                  ['Rented account layer throttles the roadmap',
                                   'Feature requests delayed, bonus campaigns blocked, KYC untouchable for '
                                   'a new market',
                                   'Fees balloon as you succeed while the provider keeps the control',
                                   'Altenar on renting your PAM [Altenar — aRnBRatXEqs @ 00:02:26]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Four Before You Take The First Ticket',
                           'body': 'The thresholds, the scope sheet, and the hardware contract — not the '
                                   'picks — are what the practitioners say decide whether an operation '
                                   "survives its first season, from Unabated's currency transaction report "
                                   'line [Unabated — SHV86fz9wfo @ 00:09:12] to the morning 29 FBI agents '
                                   "arrived at Boyer's door on October 5, 2023 at 9:33 a.m. [Insider — "
                                   '1lnm93UeYx0 @ 00:39:37].',
                           'items': ['Know which threshold you trip before loading cash: $1,000 in may '
                                     "prompt a player's-card ask, $3,000 and up a soft check for card or "
                                     'ID, and more than $10,000 in a single gaming day a currency '
                                     'transaction report with Social Security number and occupation '
                                     '[Unabated — SHV86fz9wfo @ 00:09:12].',
                                     'Never hand fake information to a window or kiosk attendant — '
                                     'Unabated calls that perjury, and the only clean move is declining '
                                     'the transaction instead [Unabated — SHV86fz9wfo @ 00:09:27].',
                                     'Name the target system of record and request the records behind each '
                                     'balance before migration day, and mark unknowns unresolved rather '
                                     'than closing them with a green completion label [Gambit Stream | '
                                     'iGaming & Sportsbook Software — rgoDP__edY8 @ 00:03:13].',
                                     'If a kiosk supplier offers no startup costs, no remodeling, and no '
                                     'additional employees while providing all risk management, pin down '
                                     'the comprehensive reporting you get per location and per unit [Paul '
                                     'Mason — WJFt6yuvDAE @ 00:01:05].']}}],
 'pull_quote': 'The more successful you become the more you pay forever. [Altenar — aRnBRatXEqs @ '
               '00:05:10]',
 'diagram_id': 'diag-06',
 'action_checklist': ['Sort every capability into replace, retain, or agree separately before signing a '
                      'PAM swap, and name the target system of record behind each balance [Gambit Stream | '
                      'iGaming & Sportsbook Software — rgoDP__edY8 @ 00:00:36].',
                      'Model the rent-versus-own curve out to year two or three, the point Altenar says '
                      'in-house upfront cost is beaten by ongoing fees that plummet to just maintenance '
                      '[Altenar — aRnBRatXEqs @ 00:05:41].',
                      'If speed is the binding constraint, take the turnkey route that launches in a few '
                      'weeks rather than a platform build that may take more than one year [Casino Market: '
                      'Turnkey Casino Software Solutions — WvoHoDvCN5A @ 00:01:58].',
                      'Map your own thresholds before loading a kiosk: a $1,000 insert may prompt a '
                      "player's-card ask and more than $10,000 in a gaming day forces a currency "
                      'transaction report [Unabated — SHV86fz9wfo @ 00:09:12].',
                      'Pitch host locations on the margin math, not a jackpot: a 10% lift in food and '
                      'liquor with nothing extra to pay is 10% more money [WCPO 9 — ZhP2xtg9lhw @ '
                      '00:00:55].',
                      'Price retail and app markets off stated situational rates, such as favorites with '
                      'extra rest covering 65% of the time [Hold The Phone — WKNUCK55Wpw @ 00:05:51].'],
 'statutory_citations': [{'title': 'Altenar — Why In-House PAM is a Secret Weapon for Sportsbooks '
                                   '[00:05:10]',
                          'url': 'https://www.youtube.com/watch?v=aRnBRatXEqs&t=310s',
                          'relevance': 'Primary practitioner testimony on the ongoing percentage-of-GGR '
                                       'cost of white label and turnkey versus owning the PAM.'},
                         {'title': 'Gambit Stream | iGaming & Sportsbook Software — Player Account '
                                   'Management: What a PAM Replacement Changes [00:03:13]',
                          'url': 'https://www.youtube.com/watch?v=rgoDP__edY8&t=193s',
                          'relevance': 'Primary practitioner testimony on scope boundaries, '
                                       'system-of-record naming, and refusing green labels on unresolved '
                                       'questions.'},
                         {'title': 'Unabated — Be Boring, Win More: Sportsbook Kiosk Strategy [00:09:12]',
                          'url': 'https://www.youtube.com/watch?v=SHV86fz9wfo&t=552s',
                          'relevance': 'Primary practitioner testimony on kiosk cash thresholds, soft '
                                       'checks, and the currency transaction report trigger.'},
                         {'title': 'Insider — How Illegal Sports Betting Actually Works | How Crime Works '
                                   '| Insider [00:18:35]',
                          'url': 'https://www.youtube.com/watch?v=1lnm93UeYx0&t=1115s',
                          'relevance': 'Primary practitioner testimony on credit-book collection failure '
                                       'rates and the economics of settling a seven-day period.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '1lnm93UeYx0',
                       'title': 'How Illegal Sports Betting Actually Works | How Crime Works | Insider',
                       'channel': 'Insider',
                       'author': 'Insider',
                       'text': 'So having whales and high rollers, no matter what, running an illegal '
                               'operation, 10 to 20 30% of the people are going to end up not paying you '
                               'eventually.',
                       'tip': 'So having whales and high rollers, no matter what, running an illegal '
                              'operation, 10 to 20 30% of the people are going to end up not paying you '
                              'eventually.',
                       'timestamp': 1115,
                       'timestamp_seconds': 1115,
                       'timestamp_label': '[00:18:35]',
                       'url': 'https://www.youtube.com/watch?v=1lnm93UeYx0&t=1115s',
                       'markdown': '[00:18:35](https://www.youtube.com/watch?v=1lnm93UeYx0&t=1115s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1lnm93UeYx0',
                       'title': 'How Illegal Sports Betting Actually Works | How Crime Works | Insider',
                       'channel': 'Insider',
                       'author': 'Insider',
                       'text': 'In my heyday, I was paying anywhere from 20 to 25,000 a month in paper '
                               'head fees to Costa Rica to run the website or multiple websites.',
                       'tip': 'In my heyday, I was paying anywhere from 20 to 25,000 a month in paper head '
                              'fees to Costa Rica to run the website or multiple websites.',
                       'timestamp': 412,
                       'timestamp_seconds': 412,
                       'timestamp_label': '[00:06:52]',
                       'url': 'https://www.youtube.com/watch?v=1lnm93UeYx0&t=412s',
                       'markdown': '[00:06:52](https://www.youtube.com/watch?v=1lnm93UeYx0&t=412s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1lnm93UeYx0',
                       'title': 'How Illegal Sports Betting Actually Works | How Crime Works | Insider',
                       'channel': 'Insider',
                       'author': 'Insider',
                       'text': "When a person's betting a football or basketball game, they're risking "
                               '$110 to make $100, right.',
                       'tip': "When a person's betting a football or basketball game, they're risking $110 "
                              'to make $100, right.',
                       'timestamp': 835,
                       'timestamp_seconds': 835,
                       'timestamp_label': '[00:13:55]',
                       'url': 'https://www.youtube.com/watch?v=1lnm93UeYx0&t=835s',
                       'markdown': '[00:13:55](https://www.youtube.com/watch?v=1lnm93UeYx0&t=835s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'p03P0va8c_c',
                       'title': 'Is Home-Field Advantage DEAD in the NFL?',
                       'channel': 'SportsGrid: Sports Betting Data, Analysis & Picks',
                       'author': 'SportsGrid: Sports Betting Data, Analysis & Picks',
                       'text': 'I think it comes down to the fact that home field advantage used to matter '
                               'when the teams were somewhat even.',
                       'tip': 'I think it comes down to the fact that home field advantage used to matter '
                              'when the teams were somewhat even.',
                       'timestamp': 64,
                       'timestamp_seconds': 64,
                       'timestamp_label': '[00:01:04]',
                       'url': 'https://www.youtube.com/watch?v=p03P0va8c_c&t=64s',
                       'markdown': '[00:01:04](https://www.youtube.com/watch?v=p03P0va8c_c&t=64s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'p03P0va8c_c',
                       'title': 'Is Home-Field Advantage DEAD in the NFL?',
                       'channel': 'SportsGrid: Sports Betting Data, Analysis & Picks',
                       'author': 'SportsGrid: Sports Betting Data, Analysis & Picks',
                       'text': 'Road favorites are 36 21 and 2 ATS this year.',
                       'tip': 'Road favorites are 36 21 and 2 ATS this year.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=p03P0va8c_c&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=p03P0va8c_c&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WKNUCK55Wpw',
                       'title': 'Best Bets NFL Week 12: Game Picks, 6 Leg Parlay, $500 TD Scorer',
                       'channel': 'Hold The Phone',
                       'author': 'Hold The Phone',
                       'text': 'So if the favorite has extra rest, they cover 65% of the time.',
                       'tip': 'So if the favorite has extra rest, they cover 65% of the time.',
                       'timestamp': 351,
                       'timestamp_seconds': 351,
                       'timestamp_label': '[00:05:51]',
                       'url': 'https://www.youtube.com/watch?v=WKNUCK55Wpw&t=351s',
                       'markdown': '[00:05:51](https://www.youtube.com/watch?v=WKNUCK55Wpw&t=351s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WKNUCK55Wpw',
                       'title': 'Best Bets NFL Week 12: Game Picks, 6 Leg Parlay, $500 TD Scorer',
                       'channel': 'Hold The Phone',
                       'author': 'Hold The Phone',
                       'text': 'You fade the Browns on the road and you tail the Browns at home.',
                       'tip': 'You fade the Browns on the road and you tail the Browns at home.',
                       'timestamp': 894,
                       'timestamp_seconds': 894,
                       'timestamp_label': '[00:14:54]',
                       'url': 'https://www.youtube.com/watch?v=WKNUCK55Wpw&t=894s',
                       'markdown': '[00:14:54](https://www.youtube.com/watch?v=WKNUCK55Wpw&t=894s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2VnxvPSUQL4',
                       'title': 'Hidden risks of illegal sports betting',
                       'channel': 'Atlanta News First',
                       'author': 'Atlanta News First',
                       'text': 'Your office warns people to never accept cash to place a bet for someone '
                               'else.',
                       'tip': 'Your office warns people to never accept cash to place a bet for someone '
                              'else.',
                       'timestamp': 66,
                       'timestamp_seconds': 66,
                       'timestamp_label': '[00:01:06]',
                       'url': 'https://www.youtube.com/watch?v=2VnxvPSUQL4&t=66s',
                       'markdown': '[00:01:06](https://www.youtube.com/watch?v=2VnxvPSUQL4&t=66s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'I_YqD8_9Tbk',
                       'title': 'Is Sports Betting Rigged? The Honest Answer | Cash or Dust',
                       'channel': 'CaptainCrush37',
                       'author': 'CaptainCrush37',
                       'text': 'You bet 110 to win 100.',
                       'tip': 'You bet 110 to win 100.',
                       'timestamp': 53,
                       'timestamp_seconds': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=I_YqD8_9Tbk&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=I_YqD8_9Tbk&t=53s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rgoDP__edY8',
                       'title': 'Player Account Management: What a PAM Replacement Changes',
                       'channel': 'Gambit Stream | iGaming & Sportsbook Software',
                       'author': 'Gambit Stream | iGaming & Sportsbook Software',
                       'text': 'Do not replace an unanswered scope question with a green completion label.',
                       'tip': 'Do not replace an unanswered scope question with a green completion label.',
                       'timestamp': 193,
                       'timestamp_seconds': 193,
                       'timestamp_label': '[00:03:13]',
                       'url': 'https://www.youtube.com/watch?v=rgoDP__edY8&t=193s',
                       'markdown': '[00:03:13](https://www.youtube.com/watch?v=rgoDP__edY8&t=193s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rgoDP__edY8',
                       'title': 'Player Account Management: What a PAM Replacement Changes',
                       'channel': 'Gambit Stream | iGaming & Sportsbook Software',
                       'author': 'Gambit Stream | iGaming & Sportsbook Software',
                       'text': 'A matching total alone proves nothing.',
                       'tip': 'A matching total alone proves nothing.',
                       'timestamp': 88,
                       'timestamp_seconds': 88,
                       'timestamp_label': '[00:01:28]',
                       'url': 'https://www.youtube.com/watch?v=rgoDP__edY8&t=88s',
                       'markdown': '[00:01:28](https://www.youtube.com/watch?v=rgoDP__edY8&t=88s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RNrMJu3qrrU',
                       'title': "Trivelta's White Label Platform: The Future of Social Sports Betting & "
                                'Casino',
                       'channel': 'Trivelta: Turnkey Sportsbook & Casino Provider',
                       'author': 'Trivelta: Turnkey Sportsbook & Casino Provider',
                       'text': 'This feature increases retention, daily sessions, and doubles turnover.',
                       'tip': 'This feature increases retention, daily sessions, and doubles turnover.',
                       'timestamp': 59,
                       'timestamp_seconds': 59,
                       'timestamp_label': '[00:00:59]',
                       'url': 'https://www.youtube.com/watch?v=RNrMJu3qrrU&t=59s',
                       'markdown': '[00:00:59](https://www.youtube.com/watch?v=RNrMJu3qrrU&t=59s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aRnBRatXEqs',
                       'title': 'Why In-House PAM is a Secret Weapon for Sportsbooks',
                       'channel': 'Altenar',
                       'author': 'Altenar',
                       'text': 'The more successful you become the more you pay forever.',
                       'tip': 'The more successful you become the more you pay forever.',
                       'timestamp': 310,
                       'timestamp_seconds': 310,
                       'timestamp_label': '[00:05:10]',
                       'url': 'https://www.youtube.com/watch?v=aRnBRatXEqs&t=310s',
                       'markdown': '[00:05:10](https://www.youtube.com/watch?v=aRnBRatXEqs&t=310s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RMyxFtUzYCM',
                       'title': 'How PayPerHead247 Can Help You Set Up A White Label SportsBook',
                       'channel': 'PayPerHead 247',
                       'author': 'PayPerHead 247',
                       'text': 'White label mirrors the big online sportsbooks and builds your betting '
                               'site in a matter of minutes.',
                       'tip': 'White label mirrors the big online sportsbooks and builds your betting site '
                              'in a matter of minutes.',
                       'timestamp': 17,
                       'timestamp_seconds': 17,
                       'timestamp_label': '[00:00:17]',
                       'url': 'https://www.youtube.com/watch?v=RMyxFtUzYCM&t=17s',
                       'markdown': '[00:00:17](https://www.youtube.com/watch?v=RMyxFtUzYCM&t=17s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SHV86fz9wfo',
                       'title': 'Be Boring, Win More: Sportsbook Kiosk Strategy',
                       'channel': 'Unabated',
                       'author': 'Unabated',
                       'text': 'If you transact more than ten thousand dollars in a single gaming day, '
                               'casinos are required to file a currency transaction report.',
                       'tip': 'If you transact more than ten thousand dollars in a single gaming day, '
                              'casinos are required to file a currency transaction report.',
                       'timestamp': 552,
                       'timestamp_seconds': 552,
                       'timestamp_label': '[00:09:12]',
                       'url': 'https://www.youtube.com/watch?v=SHV86fz9wfo&t=552s',
                       'markdown': '[00:09:12](https://www.youtube.com/watch?v=SHV86fz9wfo&t=552s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SHV86fz9wfo',
                       'title': 'Be Boring, Win More: Sportsbook Kiosk Strategy',
                       'channel': 'Unabated',
                       'author': 'Unabated',
                       'text': "Casinos will know immediately that you're trying to avoid the $10,000 "
                               'cutoff.',
                       'tip': "Casinos will know immediately that you're trying to avoid the $10,000 "
                              'cutoff.',
                       'timestamp': 587,
                       'timestamp_seconds': 587,
                       'timestamp_label': '[00:09:47]',
                       'url': 'https://www.youtube.com/watch?v=SHV86fz9wfo&t=587s',
                       'markdown': '[00:09:47](https://www.youtube.com/watch?v=SHV86fz9wfo&t=587s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'F9RkUdEvbRM',
                       'title': 'Area bar and restaurant owners frustrated over slow rollout of sports '
                                'betting kiosks',
                       'channel': 'LOCAL 12',
                       'author': 'LOCAL 12',
                       'text': 'Of the 1,100 licenses issued, about 780 are active.',
                       'tip': 'Of the 1,100 licenses issued, about 780 are active.',
                       'timestamp': 163,
                       'timestamp_seconds': 163,
                       'timestamp_label': '[00:02:43]',
                       'url': 'https://www.youtube.com/watch?v=F9RkUdEvbRM&t=163s',
                       'markdown': '[00:02:43](https://www.youtube.com/watch?v=F9RkUdEvbRM&t=163s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ZhP2xtg9lhw',
                       'title': 'First sports betting kiosks approved',
                       'channel': 'WCPO 9',
                       'author': 'WCPO 9',
                       'text': "That's 10% more money.",
                       'tip': "That's 10% more money.",
                       'timestamp': 55,
                       'timestamp_seconds': 55,
                       'timestamp_label': '[00:00:55]',
                       'url': 'https://www.youtube.com/watch?v=ZhP2xtg9lhw&t=55s',
                       'markdown': '[00:00:55](https://www.youtube.com/watch?v=ZhP2xtg9lhw&t=55s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YJ5QOs4i93A',
                       'title': 'How To Use The Betting Kiosk',
                       'channel': 'Hollywood Casino at Charles Town Races',
                       'author': 'Hollywood Casino at Charles Town Races',
                       'text': 'For every 100 bucks you put down, you get back 1200.',
                       'tip': 'For every 100 bucks you put down, you get back 1200.',
                       'timestamp': 137,
                       'timestamp_seconds': 137,
                       'timestamp_label': '[00:02:17]',
                       'url': 'https://www.youtube.com/watch?v=YJ5QOs4i93A&t=137s',
                       'markdown': '[00:02:17](https://www.youtube.com/watch?v=YJ5QOs4i93A&t=137s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WvoHoDvCN5A',
                       'title': 'Turnkey Sportsbook Business | Betting Platform from Casino Market',
                       'channel': 'Casino Market: Turnkey Casino Software Solutions',
                       'author': 'Casino Market: Turnkey Casino Software Solutions',
                       'text': 'Independent development of the platform may take more than one year.',
                       'tip': 'Independent development of the platform may take more than one year.',
                       'timestamp': 118,
                       'timestamp_seconds': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=WvoHoDvCN5A&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=WvoHoDvCN5A&t=118s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Q4-rifOwCpo',
                       'title': 'Scientific Games Demos Betting App & Sportsbook Kiosk at G2E 2018',
                       'channel': 'Legal Sports Report',
                       'author': 'Legal Sports Report',
                       'text': 'We have the self-service betting terminal for customers who like to be '
                               'anonymous.',
                       'tip': 'We have the self-service betting terminal for customers who like to be '
                              'anonymous.',
                       'timestamp': 235,
                       'timestamp_seconds': 235,
                       'timestamp_label': '[00:03:55]',
                       'url': 'https://www.youtube.com/watch?v=Q4-rifOwCpo&t=235s',
                       'markdown': '[00:03:55](https://www.youtube.com/watch?v=Q4-rifOwCpo&t=235s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WJFt6yuvDAE',
                       'title': 'DB Solutions Sports Betting Kiosks: Sports Betting Terminals - Self '
                                'Service Sportsbook',
                       'channel': 'Paul Mason',
                       'author': 'Paul Mason',
                       'text': 'There are no startup costs, no expensive remodeling, and no additional '
                               'employees.',
                       'tip': 'There are no startup costs, no expensive remodeling, and no additional '
                              'employees.',
                       'timestamp': 65,
                       'timestamp_seconds': 65,
                       'timestamp_label': '[00:01:05]',
                       'url': 'https://www.youtube.com/watch?v=WJFt6yuvDAE&t=65s',
                       'markdown': '[00:01:05](https://www.youtube.com/watch?v=WJFt6yuvDAE&t=65s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'}]}
