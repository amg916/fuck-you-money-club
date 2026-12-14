from __future__ import annotations

CHAPTER_3 = {'id': 'Q3',
 'chapter_id': 'Q3',
 'chapter_number': 3,
 'question_number': 3,
 'slug': 'auto-switching-services-managed-membership-model',
 'question_prompt': 'What does an auto-switching subscription service like Energy Ogre actually do for a '
                    'residential customer, and how does the membership model work?',
 'kicker': 'Q3 / THE BIG MONEY PLAYBOOKS',
 'title': 'Auto-Switching Services and the Managed Membership Model',
 'subtitle': "Energy Ogre's enrollment and monitoring workflow, blend and extend, savings calculators, "
             "membership do's and don'ts, and media coverage of the model",
 'layout_template': 'financial_analysis',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners running managed electricity membership in deregulated Texas converge '
                      'on one model: charge a flat monthly fee, take administrative agency over the '
                      'household account, and re-shop supply continuously instead of hunting one long-term '
                      "contract. Energy Ogre's team prices the service at $10 a month in the news segments "
                      'and $12 a month in its own newer spot, searching thousands of plans from hundreds '
                      "of providers against the member's own usage history, and acts mid-contract via "
                      'blend-and-extend or early-termination-fee math when the numbers work. Reported '
                      'outcomes run from savings up to 40% to a Memorial household dropping from an $800 '
                      'April bill to $130 in May. Move-in channels diverge: Gatby embeds plan selection in '
                      'the leasing flow and notifies the property, while a REP-direct walkthrough stresses '
                      'EFL math, TDU pass-through delivery charges, and bill-credit cliffs [FOX 4 '
                      'Dallas-Fort Worth — FytEWic_2ZM @ 00:02:58] [Energy Ogre — e8WlB4ueyqg @ 00:00:19] '
                      '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:48].',
 'key_metrics': [{'label': 'Managed membership fee (news-cycle pricing)',
                  'metric': 'Managed membership fee (news-cycle pricing)',
                  'value': '$10 a month, or $120 up-front for one year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Amy Davis walks the enrollment flow: after the free bill check, the member '
                             'pays Energy Ogre for one year at $10 a month or $120 up front, and the '
                             'electric bill plus the $10 monthly fee is set on auto pay.',
                  'source': '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:02:06]'},
                 {'label': 'Current Energy Ogre stated membership price',
                  'metric': 'Current Energy Ogre stated membership price',
                  'value': '$12 a month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Max, the Energy Ogre consumer advocate, states the service price while '
                             'describing searching thousands of plans from hundreds of providers to find '
                             'the one that saves the member most.',
                  'source': '[Energy Ogre — e8WlB4ueyqg @ 00:00:19]'},
                 {'label': 'Reported annual household savings range',
                  'metric': 'Reported annual household savings range',
                  'value': '$800 to $2,000 a year, with savings ranging from 40 to 60%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "FOX 4's Steven Noello reports the savings band accruing to Energy Ogre "
                             "electric customers across Texas, immediately after Kevin Rucker's roughly 4 "
                             'cents a kilowatt hour promotional rate is described.',
                  'source': '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:02:39]'},
                 {'label': 'Live plan count facing a single Texas household',
                  'metric': 'Live plan count facing a single Texas household',
                  'value': '292 plans available right now',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "FOX 4's consumer segment opens by asking how many plans are available to one "
                             'viewer at that moment, framing why a managed agent is needed rather than '
                             'self-shopping.',
                  'source': '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:00:24] [FOX 4 Dallas-Fort Worth — '
                            'FytEWic_2ZM @ 00:02:07]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The operators who run managed electricity memberships in Texas agree on the '
                              'inversion that defines the model: stop chasing the longest contract at the '
                              "lowest advertised rate and instead keep the household in motion. FOX 4's "
                              'consumer desk framed the thesis bluntly, reporting that instead of trying '
                              'to find the lowest rate for the longest time, these operators say customers '
                              'should constantly be making changes and take advantage of every great deal '
                              'that comes along, and that nobody has the time to do that leg work '
                              'themselves [FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:00:02]. Energy Ogre '
                              'CEO Jessen Bradshaw grounds the same point in buyer behavior: if you stay '
                              'with the same provider it is usually not a competitive process, you are '
                              'just renewing or staying, and you may not have even entered into a new '
                              'contract, so you might be on a default rate or something even worse than '
                              "that [Energy Ogre — nO-ympGg8d0 @ 00:00:31]. Energy Ogre's own advocate Max "
                              'states the service mechanic in the same frame, describing a continuous '
                              "comparison of the member's plan against all new offers on the market "
                              'throughout the year to make sure the member is still in a good deal [Energy '
                              'Ogre — e8WlB4ueyqg @ 00:00:35].',
                              'The second consensus point is that the agent must hold administrative power '
                              "over the account, not merely send advice. Energy Attic's operator describes "
                              'the arrangement plainly: you pay them a fee of $10 a month, they analyze '
                              'your bills and constantly shop for you the best rate based off the usage '
                              'history of your home, and you give them the power of attorney over your '
                              'account so they do the rest of the leg work [Energy Attic — jkrwodoFQ_c @ '
                              '00:00:31]. FOX 4 reported the same structure operationally, noting that you '
                              'appoint them as your energy agent and they make changes on your behalf, and '
                              'that as your administrative agent they can even update your autopay or your '
                              'direct draft, which is why you supply personal information like your social '
                              'security number or banking information, which the company says is encrypted '
                              '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:02:07] [FOX 4 Dallas-Fort Worth '
                              "— FytEWic_2ZM @ 00:03:13]. Energy Ogre's membership briefing reinforces the "
                              'agency boundary from the member side: do not cancel your existing '
                              'electricity contract when you sign up, and do not renew your electricity '
                              'contract on your own, because the company handles the entire process for '
                              'the next contract [Energy Ogre — at_V7CE7Lj4 @ 00:00:00].',
                              'The third shared prerequisite is a usage-driven match rather than a '
                              'headline-rate match, because the posted comparison numbers are not apples '
                              "to apples. KPRC's consumer reporter documented the trap directly on the "
                              "state's Power to Choose site, noting that most people get confused, duped "
                              'or both because one plan may say nine cents a kilowatt but not reveal the '
                              'ten-dollar monthly charge up front, while Bradshaw describes using an '
                              'algorithm to highlight the different plans that make the most sense for '
                              'customers based upon their usage [KPRC 2 Click2Houston — JGG7pRxPCr8 @ '
                              '00:01:20] [KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:34]. FOX 4 captured '
                              'why usage is the hinge: rate plans are often tiered, so cost per kilowatt '
                              'hour in a single plan can vary based on your use, and CEO Justin Bradshaw '
                              'says there are very few intermediate rate programs that make a lot of sense '
                              'for 12 months or 24 months or 36 months [FOX 4 Dallas-Fort Worth — '
                              'FytEWic_2ZM @ 00:01:15]. Bradshaw repeats the discipline for self-shoppers: '
                              'understand how much you use, because the rate plans you find online are '
                              'optimized around high usage, medium usage, and low usage [Energy Ogre — '
                              'nO-ympGg8d0 @ 00:03:33].'],
               'table': {'caption': 'Consensus pillars of the managed membership model as stated on the '
                                    "record by Energy Ogre's operators, its reseller channel, and the "
                                    'consumer desks that audited it [FOX 4 Dallas-Fort Worth — FytEWic_2ZM '
                                    '@ 00:01:51]',
                         'headers': ['Consensus Pillar',
                                     'What The Speaker Actually Says',
                                     'Stated Figure Or Term',
                                     'Expert Source'],
                         'rows': [['Flat monthly fee replaces commission-style brokerage',
                                   'Member pays the manager directly while the manager constantly compares '
                                   'consumption against the best offers',
                                   '10 bucks a month, with access to nearly every rate plan updated every '
                                   'hour',
                                   '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:01:51]'],
                                  ["Same model, higher stated price in the company's own spot",
                                   'Max says innovative technology identifies the best plans available to '
                                   "power the member's home",
                                   '$12 a month, searching thousands of plans from hundreds of providers',
                                   '[Energy Ogre — e8WlB4ueyqg @ 00:00:19]'],
                                  ['Agency over the account, not advice only',
                                   'The member grants power of attorney so the manager analyzes bills and '
                                   'shops the supply contract continuously',
                                   '$10 a month fee, shopping based off the usage history of the home',
                                   '[Energy Attic — jkrwodoFQ_c @ 00:00:31]'],
                                  ['Free pre-enrollment savings check before any fee',
                                   'Member grabs the last bill, enters zip code, due date, amount owed, '
                                   'kWh used, heating type and balanced billing status',
                                   'Takes less than a minute, with members able to save up to 40%',
                                   '[Energy Ogre — bLwme7Ep2s8 @ 00:00:00]'],
                                  ['Daily market monitoring plus automatic renewal handling',
                                   'The manager handles provider selection, correct plan enrollment, '
                                   'preferences, and automatic renewals so the member never comes out of '
                                   'contract',
                                   'Saving Texans up to 40% off bills at $10 a month',
                                   '[Energy Ogre — CGrLF-9GmUs @ 00:00:14]'],
                                  ['Usage match beats headline rate on the state comparison site',
                                   'Posted prices are not apples to apples, so an algorithm highlights '
                                   "plans that fit the customer's actual consumption",
                                   'Nine cents a kilowatt quoted without revealing the 10-dollar monthly '
                                   'charge',
                                   '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:20]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Execution starts with a free effective-rate diagnostic that doubles as the '
                              'sales qualifier. Bradshaw describes two tools on the website, simple and '
                              'free, where the member enters information off the most recent bill '
                              'including how much electricity usage was on the last bill, after which the '
                              'manager shows what the member is actually paying on an effective rate basis '
                              'and what the marketplace really looks like, telling the member outright if '
                              'they are way under market [Energy Ogre — nO-ympGg8d0 @ 00:01:27]. The '
                              'calculator walkthrough names the exact input set: zip code, the due date, '
                              'how much you owe, the amount of electricity used in kilowatt hours, the '
                              'type of heating your home has, and whether you are in balanced billing, '
                              'which takes less than a minute, with projected savings shown on the far '
                              'right of a chart of shorter-term and longer-term plans and members able to '
                              'save up to 40% depending on current market conditions [Energy Ogre — '
                              'bLwme7Ep2s8 @ 00:00:00] [Energy Ogre — bLwme7Ep2s8 @ 00:00:29]. KPRC '
                              'documented the conversion step: grab a recent bill, head to the site, and '
                              'within minutes you learn whether it can save you money, then pay for one '
                              'year at $10 a month or $120 up-front [KPRC 2 Click2Houston — JGG7pRxPCr8 @ '
                              '00:02:06].',
                              'The engine underneath is a demand-curve versus supply-curve optimization '
                              'that permits mid-contract action. FOX 4 quotes the operators describing how '
                              'they run your personal demand curve against every supply curve in the '
                              'system and find the one that mathematically results in the lowest cost to '
                              'serve electricity in your home, with access to nearly every rate plan on '
                              'the market updated every hour [FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ '
                              '00:01:51]. That math sometimes means breaking the current supply agreement: '
                              'the agent often puts you in a shorter term plan or even opts for you to pay '
                              'an early termination fee just to get on board with a much better rate than '
                              'the contract you are currently in, which is what landed Kevin Rucker at '
                              'about 4 cents a kilowatt hour, a promotional rate offered only briefly and '
                              'caught because the market was being checked constantly [FOX 4 Dallas-Fort '
                              'Worth — FytEWic_2ZM @ 00:02:07]. Bradshaw frames the same decision as pure '
                              'arithmetic, saying you can always exit a term contract for an exit fee, '
                              'that sometimes the savings is so great it is a no-brainer to break a '
                              'contract, and that people who think they are stuck are really not stuck '
                              '[Energy Ogre — nO-ympGg8d0 @ 00:02:24].',
                              'The newest mechanic in the managed book is blend and extend, executed '
                              'without triggering the exit fee at all. Energy Ogre tells members it acted '
                              'because electricity prices in Texas have come down significantly to the '
                              'most attractive levels in years, and that the decision is not made on the '
                              'market alone but on the rate you are paying today, how much time is left on '
                              'your contract, your early termination fee, and your actual electricity '
                              'usage [Energy Ogre — kEway82Bz9w @ 00:00:17]. The mechanic itself blends '
                              "the member's current rate with today's lower market pricing and extends the "
                              'contract so the member captures better rates now rather than waiting for '
                              'the current contract to expire, and because the extension is with the '
                              'current provider the member avoids an early termination fee while the '
                              'existing contract rolls into the new one [Energy Ogre — kEway82Bz9w @ '
                              '00:00:35]. Beyond plan math, the manager negotiates custom price plans '
                              "based on the member's unique usage profile when possible, producing "
                              'exclusive below-market pricing available only to members at $10 a month '
                              "[Energy Ogre — CGrLF-9GmUs @ 00:00:31]. Bradshaw's rate-structure bias is "
                              'explicit: plans with the fewest gimmicks and fixed energy rates sit on the '
                              'lower end of the cost spectrum, while bells and whistles carry more margin '
                              'for providers [Energy Ogre — nO-ympGg8d0 @ 00:04:32].'],
               'table': {'caption': 'Street-level mechanics, pricing levers, and move-in channel tooling '
                                    'exactly as described by the operators and the reviewed REP-direct '
                                    'walkthrough [Energy Ogre — kEway82Bz9w @ 00:00:35]',
                         'headers': ['Mechanic Or Tool',
                                     'Exact Execution Described',
                                     'Stated Numbers, Units And Term',
                                     'Expert Source'],
                         'rows': [['Blend and extend inside an existing supply contract',
                                   "Blend the member's current rate with today's lower market pricing and "
                                   'extend with the same provider so no exit fee hits',
                                   'Avoids an early termination fee; existing contract rolls into the new '
                                   'one',
                                   '[Energy Ogre — kEway82Bz9w @ 00:00:35]'],
                                  ['Deliberate early termination fee buyout',
                                   'Agent opts to pay the exit fee to jump onto a briefly offered '
                                   'promotional supply rate caught by constant market checks',
                                   'About 4 cents a kilowatt hour promotional rate for the member',
                                   '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:02:23]'],
                                  ['Demand-curve versus supply-curve optimization',
                                   "Run the household's personal demand curve against every supply curve "
                                   'held in the system to find lowest cost to serve',
                                   'Nearly every rate plan on the market with updates every hour, for 10 '
                                   'bucks a month',
                                   '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:01:51]'],
                                  ["Negotiated custom price plan on the member's usage profile",
                                   'Manager negotiates bespoke pricing and handles provider selection, '
                                   'preferences and automatic renewals',
                                   'Exclusive below market pricing for members at $10 a month',
                                   '[Energy Ogre — CGrLF-9GmUs @ 00:00:31]'],
                                  ['EFL effective-price check across usage tiers',
                                   'Read the Electricity Facts Label, which legally forces disclosure of '
                                   'effective price including TDU delivery charges',
                                   'Three usage levels: 500, 1,000 and 2,000 kWh',
                                   '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:03:13]'],
                                  ['Move-in channel embedded in the leasing workflow',
                                   'Resident clicks the partner email with address and unit prefilled, '
                                   'browses plans with estimated cost breakdowns, and proof of enrollment '
                                   'is auto-sent to leasing',
                                   'Shows which plan was most popular in her apartment complex',
                                   '[Gatby Energy Choice — LFpzcCUvbVY @ 00:00:50]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Operators Tell Members To Do And Never Do',
                           'body': 'The managed model only produces the reported numbers if the member '
                                   'stops touching the supply contract and lets the agent transact, '
                                   'because self-renewal collides with agent-side enrollment and the '
                                   'member can end up holding two contracts [Energy Ogre — at_V7CE7Lj4 @ '
                                   '00:00:36]. The same operators insist the household still owns payment '
                                   'surveillance, since the manager is not notified by the retail '
                                   'electricity provider when a payment fails [Energy Ogre — at_V7CE7Lj4 @ '
                                   '00:00:53].',
                           'items': ['Do not renew your electricity contract on your own; members who '
                                     'renew on their own can end up with two contracts and are sometimes '
                                     'subject to paying an early termination fee to break the renewal '
                                     'contract [Energy Ogre — at_V7CE7Lj4 @ 00:00:36].',
                                     'Watch provider payment correspondence yourself, because Energy Ogre '
                                     'is not notified by the electricity provider if your payment is not '
                                     'received or properly processed, so you must contact them to resolve '
                                     'it [Energy Ogre — at_V7CE7Lj4 @ 00:01:10].',
                                     'Changing your provider login inside the member portal does not '
                                     "change it at the provider; update it on the provider's site first, "
                                     'then supply the new details to the manager [Energy Ogre — '
                                     'at_V7CE7Lj4 @ 00:01:28].',
                                     'Use the referral lever the reseller channel exposes: sign up through '
                                     'the partner link with the promo code and after a year with them you '
                                     'get your 13th month free, skipping that $10 fee [Energy Attic — '
                                     'jkrwodoFQ_c @ 00:01:03].']},
               'sop_steps': [{'step': 1,
                              'title': 'Run the free effective-rate diagnostic before paying anything',
                              'action': 'Pull the most recent bill and populate the savings calculator, '
                                        'then read the far-right projected savings column.',
                              'detail': 'Inputs are zip code, due date, how much you owe, the kilowatt '
                                        'hours used, heating type, and whether you are in balanced '
                                        'billing, and it takes less than a minute, with members able to '
                                        'save up to 40% depending on current market conditions [Energy '
                                        'Ogre — bLwme7Ep2s8 @ 00:00:00] [Energy Ogre — bLwme7Ep2s8 @ '
                                        '00:00:29].'},
                             {'step': 2,
                              'title': 'Enroll and hand over administrative agency',
                              'action': 'Pay the membership, appoint the manager as energy agent, and let '
                                        'them transact on the supply contract.',
                              'detail': 'Pay the company for one year at $10 a month or $120 up-front, '
                                        'after which the electric bill and the 10-dollar monthly fee are '
                                        'set on auto pay; as administrative agent they make all changes on '
                                        'your behalf and can update autopay or direct draft, which is why '
                                        'social security and banking information is supplied [KPRC 2 '
                                        'Click2Houston — JGG7pRxPCr8 @ 00:02:06] [FOX 4 Dallas-Fort Worth '
                                        '— FytEWic_2ZM @ 00:03:13].'},
                             {'step': 3,
                              'title': 'Let the engine re-shop continuously and approve transitions',
                              'action': 'Read every email from the manager and respond fast so the account '
                                        'can be serviced.',
                              'detail': 'Throughout the year the manager compares your plan with all new '
                                        'offers and, if a plan can save more, notifies you and with your '
                                        'approval seamlessly transitions you; members are told to read all '
                                        'emails because the sooner you respond the sooner the account is '
                                        'serviced [Energy Ogre — e8WlB4ueyqg @ 00:00:35] [Energy Ogre — '
                                        'at_V7CE7Lj4 @ 00:00:17].'},
                             {'step': 4,
                              'title': 'Take mid-contract action when the exit math or blend math clears',
                              'action': 'Either buy out the early termination fee for a better supply rate '
                                        'or blend and extend with the incumbent provider.',
                              'detail': "The exit decision weighs today's rate, time left on the contract, "
                                        "the early termination fee and actual usage; blending with today's "
                                        'lower market pricing and extending with the current provider '
                                        'avoids an early termination fee, while a straight break can be a '
                                        'no-brainer when savings are large enough [Energy Ogre — '
                                        'kEway82Bz9w @ 00:00:17] [Energy Ogre — kEway82Bz9w @ 00:00:56] '
                                        '[Energy Ogre — nO-ympGg8d0 @ 00:02:24].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in managed-switching is who holds the steering wheel. '
                              "Energy Ogre's model takes the account over entirely: Max tells members "
                              '"don\'t cancel your existing electricity contract when you sign up with '
                              'energy yogurt sit back relax and let us do the work for you" and warns '
                              '"don\'t renew your electricity contract on your own energy ogre will handle '
                              'the entire process for your next contract" [Energy Ogre — at_V7CE7Lj4 @ '
                              "00:00:36]. Fox 4's consumer desk framed the same arrangement as an "
                              'appointment of authority: "you appoint them as your energy agent and they '
                              'make changes on your behalf often times putting you in a shorter term plan '
                              'or even opting for you to pay an early termination fee just to get on board '
                              'with a much better rate" [FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ '
                              "00:02:07]. Gatby's partner properties run the opposite playbook: the "
                              'resident still picks. Audrey in Pearland said "all that was really left for '
                              'me to do was pick an electricity plan" and that Gatby "gave me a an '
                              'estimated cost breakdown of how much each plan would be" plus "which one '
                              'was the most popular plan in my apartment complex" [Gatby Energy Choice — '
                              'LFpzcCUvbVY @ 00:00:50]. Esther, property manager at Saxon Pond Flats, '
                              'described the same self-serve surface: "Providers are there ready for them, '
                              'different plans, and they can easily just select whichever one of their '
                              'choice they want" [Gatby Energy Choice — zJOodoeTv7c @ 00:00:47].',
                              "The second disagreement is over contract term. Energy Ogre's CEO argues "
                              'against locking long: Justin Bradshaw told Fox 4 "there are very few '
                              'intermediate rate programs that make a lot of sense for 12 months or 24 '
                              'months or 36 months," and the reporter concluded "the longest term contract '
                              'at the best price is what we we would look for" was exactly the wrong '
                              'instinct [FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:01:34]. That '
                              'churn-first posture is what landed Kevin Rucker at "about 4 cents a '
                              'kilowatt hour a promotional rate that was offered only briefly" [FOX 4 '
                              'Dallas-Fort Worth — FytEWic_2ZM @ 00:02:23]. The Discount Power walkthrough '
                              'argues the reverse for a direct-enrollment buyer: that REP "prioritize '
                              'reliable, no-frills, fixed-rate plans that actually often sit 15 to 25% '
                              'below their major competitors" and "It\'s strictly about locking in a '
                              'solid, budget-friendly rate for 12 to 24 months" [Life Admin Simplified — '
                              "Xw8DvbvXY3Y @ 00:02:26]. Energy Ogre's own blend-and-extend memo splits the "
                              'difference, extending rather than breaking: "Because you\'re extending with '
                              'your current provider, you avoid an early termination fee" [Energy Ogre — '
                              'kEway82Bz9w @ 00:00:56], against Bradshaw\'s separate line that "you can '
                              "always exit a term contract or any kind of a contract for an exit fee. It's "
                              'just it\'s just an economic decision" [Energy Ogre — nO-ympGg8d0 @ '
                              '00:02:24].',
                              'Pricing the service itself is the third fracture. Energy Attic quoted the '
                              'fee as "you pay them a fee of $10 a month" with a referral kicker where '
                              '"after a year being with them you get your 13th month for free" [Energy '
                              "Attic — jkrwodoFQ_c @ 00:00:31]; KPRC's Amy Davis reported the same "
                              'structure as "you pay the company for one year, $10 a month or $120 '
                              'up-front" [KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:02:06]; and NewsWatch '
                              'framed it as "at $10 a month energy ocher is the first of its kind" [Energy '
                              'Ogre — CGrLF-9GmUs @ 00:00:47]. Max\'s later pitch states "For just $12 a '
                              'month, we simplify your life by searching through thousands of plans from '
                              'hundreds of providers" [Energy Ogre — e8WlB4ueyqg @ 00:00:19]. Gatby '
                              'charges the resident nothing visible and monetizes the property '
                              'relationship instead: Ashley and Nyree said "As Gaby is integrated with our '
                              'PMS system, every new lease gets an automatic Gaby email sent to them," and '
                              'Gatby shows up at "resident events as we do host them multiple times '
                              'through the month. Different raffles that they throw, concert tickets they '
                              'may hand out" [Gatby Energy Choice — XGhHC2DyF8Y @ 00:01:11].'],
               'table': {'caption': 'Side-by-side: managed-agent switching versus guided self-select '
                                    'enrollment, as the practitioners run them [FOX 4 Dallas-Fort Worth — '
                                    'FytEWic_2ZM @ 00:02:07]',
                         'headers': ['Decision Point',
                                     'Managed-Agent Playbook',
                                     'Alternative Playbook',
                                     'Expert Source'],
                         'rows': [['Who selects the supply plan',
                                   'Member hands over authority and is told to sit back and let the '
                                   'service work',
                                   'Resident browses plans and picks the one they are comfortable with',
                                   '[Energy Ogre — at_V7CE7Lj4 @ 00:00:00]'],
                                  ['Preferred contract term on supply',
                                   'Few intermediate rate programs make sense for 12 months or 24 months '
                                   'or 36 months',
                                   'Strictly about locking a budget-friendly fixed rate for 12 to 24 '
                                   'months',
                                   '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:02:26]'],
                                  ['Handling an in-force contract when market drops',
                                   'Blend current rate with lower market pricing and extend, avoiding the '
                                   'early termination fee',
                                   'Pay the exit fee outright because it is purely an economic decision on '
                                   'the math',
                                   '[Energy Ogre — kEway82Bz9w @ 00:00:56]'],
                                  ['Membership price charged to the household',
                                   'Ten bucks a month, billed as $10 a month or $120 up-front for one year',
                                   'Twelve dollars monthly for searching thousands of plans from hundreds '
                                   'of providers',
                                   '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:02:06]'],
                                  ['Proof of enrollment back to the leasing office',
                                   'Member portal and email carry the contract details to the household '
                                   'only',
                                   'Platform automatically sends proof of electricity enrollment to the '
                                   'leasing team',
                                   '[Gatby Energy Choice — LFpzcCUvbVY @ 00:01:06]'],
                                  ['How the household is acquired',
                                   'Word of mouth engine because there is no big advertising budget',
                                   'PMS integration fires an automatic email to every new lease signed',
                                   '[Gatby Energy Choice — XGhHC2DyF8Y @ 00:01:11]']]},
               'key_metrics': [{'label': 'Promotional supply rate caught by constant market monitoring',
                                'metric': 'Promotional supply rate caught by constant market monitoring',
                                'value': 'about 4 cents a kilowatt hour',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Kevin Rucker's plan came from a promotional rate offered only "
                                           'briefly that the service locked in while checking the market',
                                'source': '[FOX 4 Dallas-Fort Worth — FytEWic_2ZM @ 00:02:23]'},
                               {'label': 'Fixed-rate positioning claimed for the direct-enrollment REP',
                                'metric': 'Fixed-rate positioning claimed for the direct-enrollment REP',
                                'value': '15 to 25% below major competitors',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Discount Power's no-frills fixed-rate plans, locked for 12 to "
                                           '24 months, with TDU delivery charges passed straight through '
                                           'separately',
                                'source': '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:02:26]'},
                               {'label': 'Annual membership price paid up front',
                                'metric': 'Annual membership price paid up front',
                                'value': '$10 a month or $120 up-front',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Amy Davis reported the one-year payment choice, with the '
                                           'electric bill and the monthly fee set on auto pay',
                                'source': '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:02:06]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive self-inflicted wound in the managed model is the member '
                              'who renews anyway. Max is blunt: "members who Renew on their own can end up '
                              'with two contracts and are sometimes subject to paying an early termination '
                              'fee to break the renewal contract" [Energy Ogre — at_V7CE7Lj4 @ 00:00:53]. '
                              'The second is a silent payment break, because the agent sits outside the '
                              'billing loop: "remember energy ogre is not notified by the electricity '
                              'provider if your payment is not received or properly processed" [Energy '
                              'Ogre — at_V7CE7Lj4 @ 00:01:10]. Third is credential drift, where members '
                              'assume a portal edit propagates: "don\'t assume that when you update your '
                              'electricity provider account username or password in your energy ogre '
                              'member portal that those changes are also made in your provider account" '
                              '[Energy Ogre — at_V7CE7Lj4 @ 00:01:28]. Fox 4 flagged the data exposure '
                              'that comes with handing over the account: "you will have to supply them '
                              'with certain personal information like your social security number or your '
                              'banking information we are told it is all encrypted" [FOX 4 Dallas-Fort '
                              'Worth — FytEWic_2ZM @ 00:03:32]. None of that is theoretical; it is the '
                              'list the service itself publishes to stop repeat tickets.',
                              'On the shopping side, the trap is comparing advertised supply rates that '
                              "are not comparable. Amy Davis reported that on the state's power-to-choose "
                              'site "most people get confused, duped or both. It\'s because many of the '
                              'prices listed here to allow you to compare rates are not apples to apples. '
                              'One may say nine cents a kilowatt but not reveal the 10-dollar monthly '
                              'charge up front" [KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:20]. The '
                              'Discount Power walkthrough names the specific arithmetic that burns people: '
                              'a bill credit plan "might advertise an incredibly low rate, like 9.8 cents, '
                              'at exactly 1,000 kWh, because a $125 credit kicks in right at that number. '
                              'But watch what happens if you only use 900 kWh, you miss the credit '
                              'entirely and suddenly you\'re paying 14 and 1/2 cents" [Life Admin '
                              "Simplified — Xw8DvbvXY3Y @ 00:03:28]. Bradshaw's version of the same "
                              'warning targets gimmick plans: "the plans with the fewer amount of gimmicks '
                              'in them, the ones that are fixed energy rates, those are going to be the '
                              'overall, you know, on the lower end of the cost spectrum" [Energy Ogre — '
                              'nO-ympGg8d0 @ 00:04:32]. Jesse Bradshaw added the behavioral failure: "a '
                              'lot of people just forget when their contracts come up... particularly if '
                              'they\'re set up on auto pay, so it\'s out of sight, out of mind" [KPRC 2 '
                              'Click2Houston — JGG7pRxPCr8 @ 00:01:07].',
                              'Move-in enrollment has its own distinct bottlenecks that have nothing to do '
                              'with rate math. Esther reported residents arriving at the office mid-move '
                              'with no confirmation: "I\'ve gotten so many people that are like, yeah, '
                              "they said I'm not going to get my confirmation email for the next 24 to 48 "
                              'hours. I\'m like, but you\'re moving in like in a couple of minutes" [Gatby '
                              'Energy Choice — zJOodoeTv7c @ 00:01:15]. The Discount Power walkthrough '
                              'names the two enrollment blockers: a wrong ESI ID, "this permanent 17 to 22 '
                              'digit number," which "prevents those super frustrating enrollment delays, '
                              'especially in apartment complexes where, you know, unit A and unit one '
                              'might easily get mixed up in the database" [Life Admin Simplified — '
                              'Xw8DvbvXY3Y @ 00:05:02], and the switch hold, which "happens when the '
                              'previous tenant skips town without paying their bill and the utility '
                              'company literally locks the meter" [Life Admin Simplified — Xw8DvbvXY3Y @ '
                              '00:06:40]. The economics check on getting the plan wrong is concrete: early '
                              'termination fees "can range from $150 all the way to $295" [Life Admin '
                              'Simplified — Xw8DvbvXY3Y @ 00:07:35].'],
               'table': {'caption': 'Firsthand failure modes reported by the operators and the fix each '
                                    'one prescribed',
                         'headers': ['Failure Mode',
                                     'What Actually Went Wrong',
                                     'Prescribed Fix',
                                     'Expert Source'],
                         'rows': [['Member renews supply contract independently',
                                   'Member ends up with two contracts and sometimes pays an early '
                                   'termination fee to break the renewal',
                                   'Let the service handle the entire next-contract process when the '
                                   'current one nears its end',
                                   '[Energy Ogre — at_V7CE7Lj4 @ 00:00:53]'],
                                  ['Failed payment to the retail electricity provider',
                                   'The agent is not notified by the provider if a payment is not received '
                                   'or properly processed',
                                   'Watch provider correspondence and contact the service directly so it '
                                   'can help resolve it',
                                   '[Energy Ogre — at_V7CE7Lj4 @ 00:01:10]'],
                                  ['Bill credit threshold missed by a small usage gap',
                                   'Advertised 9.8 cents at 1,000 kWh collapses to 14 and 1/2 cents at 900 '
                                   'kWh when the $125 credit is missed',
                                   'Pick the standard fixed plan unless you mathematically hit the '
                                   'threshold every month',
                                   '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:03:43]'],
                                  ['Advertised supply rate hides a fixed monthly charge',
                                   'A plan may say nine cents a kilowatt but not reveal the 10-dollar '
                                   'monthly charge up front',
                                   'Treat listed comparison prices as not apples to apples and verify the '
                                   'effective price',
                                   '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:34]'],
                                  ['Switch hold locks the meter at a new lease',
                                   'Previous tenant skips town unpaid and the utility company literally '
                                   'locks the meter',
                                   'Download the new occupant confirmation form and email it with the '
                                   'signed lease',
                                   '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:06:54]'],
                                  ['Move-in with no electricity confirmation in hand',
                                   'Residents told their confirmation email is 24 to 48 hours out while '
                                   'moving in within minutes',
                                   'Route enrollment through the platform so the leasing office gets the '
                                   'notification by email',
                                   '[Gatby Energy Choice — zJOodoeTv7c @ 00:01:00]']]},
               'key_metrics': [{'label': 'Early termination fee range on the direct-enrollment REP',
                                'metric': 'Early termination fee range on the direct-enrollment REP',
                                'value': '$150 all the way to $295',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Cited alongside the 90-day satisfaction window that lets a '
                                           'buyer swap to a standard fixed plan internally without paying '
                                           'them',
                                'source': '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:07:35]'},
                               {'label': 'Bill credit cliff between adjacent usage months',
                                'metric': 'Bill credit cliff between adjacent usage months',
                                'value': '9.8 cents at 1,000 kWh versus 14 and 1/2 cents at 900 kWh',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The $125 credit kicks in right at 1,000 kWh, so bill credit '
                                           'plans punish a household that misses the sweet spot',
                                'source': '[Life Admin Simplified — Xw8DvbvXY3Y @ 00:03:43]'},
                               {'label': 'Confirmation lag residents report at the leasing desk',
                                'metric': 'Confirmation lag residents report at the leasing desk',
                                'value': '24 to 48 hours',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Esther's residents arrive to move in within minutes while "
                                           'their enrollment confirmation email is still pending',
                                'source': '[Gatby Energy Choice — zJOodoeTv7c @ 00:01:15]'},
                               {'label': 'Bill swing after a managed switch in a Memorial-area home',
                                'metric': 'Bill swing after a managed switch in a Memorial-area home',
                                'value': 'April bill $800, May bill $130',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The homeowner signed up after the April bill and reported the '
                                           'May bill at $130 on the new plan',
                                'source': '[KPRC 2 Click2Houston — JGG7pRxPCr8 @ 00:01:48]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Traps the Operators Hit Before You Do',
                           'body': 'Before you hand an agent power over the account or push a resident '
                                   'into a self-select funnel, clear these four. Each one is a pitfall the '
                                   'practitioners reported out loud, not a hypothetical: the '
                                   'double-contract, the silent payment failure, the credential split, and '
                                   'the bill-credit cliff [Energy Ogre — at_V7CE7Lj4 @ 00:00:36] [Life '
                                   'Admin Simplified — Xw8DvbvXY3Y @ 00:03:28].',
                           'items': ['Do not renew on your own under a managed membership; members who '
                                     'renew themselves can end up with two contracts and sometimes pay an '
                                     'early termination fee to break the renewal contract [Energy Ogre — '
                                     'at_V7CE7Lj4 @ 00:00:53].',
                                     'Assume the agent is blind to billing: the service is not notified by '
                                     'the electricity provider if your payment is not received or properly '
                                     "processed, so you must forward the provider's notice yourself "
                                     '[Energy Ogre — at_V7CE7Lj4 @ 00:01:10].',
                                     'Changing a login in the member portal does not change it at the '
                                     "provider; you have to change it on the provider's site and then "
                                     'supply the new details back to the member account [Energy Ogre — '
                                     'at_V7CE7Lj4 @ 00:01:28].',
                                     'Verify the ESI ID, that permanent 17 to 22 digit number, from an old '
                                     'bill before enrolling, because unit A and unit one get mixed up in '
                                     'the database and stall the enrollment [Life Admin Simplified — '
                                     'Xw8DvbvXY3Y @ 00:05:02].']}}],
 'pull_quote': "People think that they're stuck, but they're really not stuck. You can always exit a term "
               "contract or any kind of a contract for an exit fee. It's just it's just an economic "
               'decision. You have to look at the math [Energy Ogre — nO-ympGg8d0 @ 00:02:24].',
 'diagram_id': 'diag-03',
 'action_checklist': ['Grab your most recent electricity bill and run the free calculator with zip code, '
                      'due date, amount owed, kilowatt hours used, heating type, and whether you are on '
                      'balanced billing; it takes less than a minute [Energy Ogre — bLwme7Ep2s8 @ '
                      '00:00:00].',
                      'Pull the Electricity Facts Label and read the effective price at 500, 1,000, and '
                      '2,000 kWh, since it legally forces the provider to show the price including TDU '
                      'delivery charges at those levels [Life Admin Simplified — Xw8DvbvXY3Y @ 00:03:13].',
                      'Check whether you are in a fixed contract or on a variable rate by looking at the '
                      'bill and talking to your provider, because usually a fixed price contract decision '
                      'lowers your costs [Energy Ogre — nO-ympGg8d0 @ 00:03:33].',
                      'Before breaking a contract, price the exit: run the rate you pay today, the time '
                      'left on the contract, the early termination fee, and your actual usage together '
                      '[Energy Ogre — kEway82Bz9w @ 00:00:17].',
                      'If the market has dropped to the most attractive levels in years and you are '
                      'mid-term, ask for a blend and extend with the current provider so you avoid an '
                      'early termination fee [Energy Ogre — kEway82Bz9w @ 00:00:56].',
                      'Heavily monitor your first two bills after enrollment and track your actual usage, '
                      'so you can use a 90-day satisfaction window to swap to a standard fixed plan '
                      'internally [Life Admin Simplified — Xw8DvbvXY3Y @ 00:07:22].'],
 'statutory_citations': [{'title': 'Energy Ogre - What Does Energy Ogre Do? We Find the Right Texas '
                                   'Electricity Plan for You! [00:00:19]',
                          'url': 'https://www.youtube.com/watch?v=e8WlB4ueyqg&t=19s',
                          'relevance': 'Primary practitioner testimony on the managed membership model: a '
                                       '$12 a month fee to search thousands of plans from hundreds of '
                                       'providers and transition the member with their approval.'},
                         {'title': 'FOX 4 Dallas-Fort Worth - On Your Side: Energy Ogre [00:01:51]',
                          'url': 'https://www.youtube.com/watch?v=FytEWic_2ZM&t=111s',
                          'relevance': 'Primary practitioner testimony on the auto-switching agent '
                                       'mechanics: access to nearly every rate plan with hourly updates '
                                       'for 10 bucks a month, including paying an early termination fee to '
                                       'capture a better rate.'},
                         {'title': 'Energy Ogre - We Just Processed a "Blend & Extend" on Your Account '
                                   '[00:00:35]',
                          'url': 'https://www.youtube.com/watch?v=kEway82Bz9w&t=35s',
                          'relevance': 'Primary practitioner testimony on the blend and extend mechanic, '
                                       "blending the current rate with today's lower market pricing and "
                                       'extending with the current provider to avoid an early termination '
                                       'fee.'},
                         {'title': 'Gatby Energy Choice - The Easiest Part of Her Move? Setting Up '
                                   'Electricity | Pearland, TX [00:00:50]',
                          'url': 'https://www.youtube.com/watch?v=LFpzcCUvbVY&t=50s',
                          'relevance': 'Primary practitioner testimony on the property-channel enrollment '
                                       'model: pre-filled resident information, estimated cost breakdowns '
                                       'per plan, and automatic proof of electricity enrollment sent to '
                                       'the leasing team.'}],
 'source_citations': [{'video_id': 'jkrwodoFQ_c',
                       'timestamp_seconds': 31,
                       'text': 'With energy ogre they become your energy agent, you pay them a fee of $10 '
                               'a month, what they do is they analyze your bills and they constantly shop '
                               'for you the best rate based off the usage of the history of your home.',
                       'timestamp': 31,
                       'timestamp_label': '[00:00:31]',
                       'url': 'https://www.youtube.com/watch?v=jkrwodoFQ_c&t=31s',
                       'markdown': '[00:00:31](https://www.youtube.com/watch?v=jkrwodoFQ_c&t=31s)',
                       'channel': 'Energy Attic',
                       'author': 'Energy Attic',
                       'title': 'How to Save Money With Energy Ogre',
                       'tip': 'With energy ogre they become your energy agent, you pay them a fee of $10 a '
                              'month, what they do is they analyze your bills and they constantly shop for '
                              'you the best rate based off the usage of the history of your home.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'jkrwodoFQ_c',
                       'timestamp_seconds': 63,
                       'text': "If you sign up with them put in the promo code energy attic, what that's "
                               'going to do for you is after a year being with them you get your 13th '
                               "month for free so you don't have to pay that $10 fee on the 13th month.",
                       'timestamp': 63,
                       'timestamp_label': '[00:01:03]',
                       'url': 'https://www.youtube.com/watch?v=jkrwodoFQ_c&t=63s',
                       'markdown': '[00:01:03](https://www.youtube.com/watch?v=jkrwodoFQ_c&t=63s)',
                       'channel': 'Energy Attic',
                       'author': 'Energy Attic',
                       'title': 'How to Save Money With Energy Ogre',
                       'tip': "If you sign up with them put in the promo code energy attic, what that's "
                              'going to do for you is after a year being with them you get your 13th month '
                              "for free so you don't have to pay that $10 fee on the 13th month.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'e8WlB4ueyqg',
                       'timestamp_seconds': 19,
                       'text': 'At Energy Ogre, we use innovative technology to identify the best '
                               'electricity plans available to power your home, for just $12 a month we '
                               'simplify your life by searching through thousands of plans from hundreds '
                               'of providers to find the one that saves you the most on your electricity.',
                       'timestamp': 19,
                       'timestamp_label': '[00:00:19]',
                       'url': 'https://www.youtube.com/watch?v=e8WlB4ueyqg&t=19s',
                       'markdown': '[00:00:19](https://www.youtube.com/watch?v=e8WlB4ueyqg&t=19s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'What Does Energy Ogre Do? We Find the Right Texas Electricity Plan for '
                                'You!',
                       'tip': 'At Energy Ogre, we use innovative technology to identify the best '
                              'electricity plans available to power your home, for just $12 a month we '
                              'simplify your life by searching through thousands of plans from hundreds of '
                              'providers to find the one that saves you the most on your electricity.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'e8WlB4ueyqg',
                       'timestamp_seconds': 50,
                       'text': "When your contract with your electricity provider is up, we'll either "
                               'secure you a discounted renewal rate with your current provider or enroll '
                               'you in a new plan with a different provider, whichever is the most cost '
                               'effective.',
                       'timestamp': 50,
                       'timestamp_label': '[00:00:50]',
                       'url': 'https://www.youtube.com/watch?v=e8WlB4ueyqg&t=50s',
                       'markdown': '[00:00:50](https://www.youtube.com/watch?v=e8WlB4ueyqg&t=50s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'What Does Energy Ogre Do? We Find the Right Texas Electricity Plan for '
                                'You!',
                       'tip': "When your contract with your electricity provider is up, we'll either "
                              'secure you a discounted renewal rate with your current provider or enroll '
                              'you in a new plan with a different provider, whichever is the most cost '
                              'effective.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'kEway82Bz9w',
                       'timestamp_seconds': 17,
                       'text': "We don't make that decision based on the market alone, we look at your "
                               "specific situation, we consider things like the rate you're paying today, "
                               'how much time is left on your contract, your early termination fee, your '
                               'actual electricity usage.',
                       'timestamp': 17,
                       'timestamp_label': '[00:00:17]',
                       'url': 'https://www.youtube.com/watch?v=kEway82Bz9w&t=17s',
                       'markdown': '[00:00:17](https://www.youtube.com/watch?v=kEway82Bz9w&t=17s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'We Just Processed a "Blend & Extend" on Your Account: Here\'s What You '
                                'Should Know!',
                       'tip': "We don't make that decision based on the market alone, we look at your "
                              "specific situation, we consider things like the rate you're paying today, "
                              'how much time is left on your contract, your early termination fee, your '
                              'actual electricity usage.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'kEway82Bz9w',
                       'timestamp_seconds': 56,
                       'text': "Because you're extending with your current provider, you avoid an early "
                               'termination fee, your existing contract simply rolls into the new one, '
                               "while giving you the benefit of today's more attractive rates.",
                       'timestamp': 56,
                       'timestamp_label': '[00:00:56]',
                       'url': 'https://www.youtube.com/watch?v=kEway82Bz9w&t=56s',
                       'markdown': '[00:00:56](https://www.youtube.com/watch?v=kEway82Bz9w&t=56s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'We Just Processed a "Blend & Extend" on Your Account: Here\'s What You '
                                'Should Know!',
                       'tip': "Because you're extending with your current provider, you avoid an early "
                              'termination fee, your existing contract simply rolls into the new one, '
                              "while giving you the benefit of today's more attractive rates.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'at_V7CE7Lj4',
                       'timestamp_seconds': 36,
                       'text': "Don't renew your electricity contract on your own, energy ogre will handle "
                               'the entire process for your next contract once your current one is close '
                               'to ending, members who renew on their own can end up with two contracts '
                               'and are sometimes subject to paying an early termination fee to break the '
                               'renewal contract.',
                       'timestamp': 36,
                       'timestamp_label': '[00:00:36]',
                       'url': 'https://www.youtube.com/watch?v=at_V7CE7Lj4&t=36s',
                       'markdown': '[00:00:36](https://www.youtube.com/watch?v=at_V7CE7Lj4&t=36s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'Get The Most Out of Your Energy Ogre Membership',
                       'tip': "Don't renew your electricity contract on your own, energy ogre will handle "
                              'the entire process for your next contract once your current one is close to '
                              'ending, members who renew on their own can end up with two contracts and '
                              'are sometimes subject to paying an early termination fee to break the '
                              'renewal contract.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'at_V7CE7Lj4',
                       'timestamp_seconds': 70,
                       'text': 'Remember energy ogre is not notified by the electricity provider if your '
                               'payment is not received or properly processed, if your provider notifies '
                               "you that a payment didn't go through please contact energy ogre so that we "
                               'can help resolve the issue.',
                       'timestamp': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=at_V7CE7Lj4&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=at_V7CE7Lj4&t=70s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'Get The Most Out of Your Energy Ogre Membership',
                       'tip': 'Remember energy ogre is not notified by the electricity provider if your '
                              'payment is not received or properly processed, if your provider notifies '
                              "you that a payment didn't go through please contact energy ogre so that we "
                              'can help resolve the issue.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'FytEWic_2ZM',
                       'timestamp_seconds': 111,
                       'text': 'Energy ogre has access to nearly every rate plan on the market with '
                               'updates every hour and for 10 bucks a month constantly compares your '
                               'consumption with the best offers for your electric needs.',
                       'timestamp': 111,
                       'timestamp_label': '[00:01:51]',
                       'url': 'https://www.youtube.com/watch?v=FytEWic_2ZM&t=111s',
                       'markdown': '[00:01:51](https://www.youtube.com/watch?v=FytEWic_2ZM&t=111s)',
                       'channel': 'FOX 4 Dallas-Fort Worth',
                       'author': 'FOX 4 Dallas-Fort Worth',
                       'title': 'On Your Side: Energy Ogre',
                       'tip': 'Energy ogre has access to nearly every rate plan on the market with updates '
                              'every hour and for 10 bucks a month constantly compares your consumption '
                              'with the best offers for your electric needs.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'FytEWic_2ZM',
                       'timestamp_seconds': 159,
                       'text': "That's what landed Kevin in his current plan, about 4 cents a kilowatt "
                               'hour, a promotional rate that was offered only briefly but he was able to '
                               'get locked in because energy ogre was constantly checking the market and '
                               'caught the offer in time.',
                       'timestamp': 159,
                       'timestamp_label': '[00:02:39]',
                       'url': 'https://www.youtube.com/watch?v=FytEWic_2ZM&t=159s',
                       'markdown': '[00:02:39](https://www.youtube.com/watch?v=FytEWic_2ZM&t=159s)',
                       'channel': 'FOX 4 Dallas-Fort Worth',
                       'author': 'FOX 4 Dallas-Fort Worth',
                       'title': 'On Your Side: Energy Ogre',
                       'tip': "That's what landed Kevin in his current plan, about 4 cents a kilowatt "
                              'hour, a promotional rate that was offered only briefly but he was able to '
                              'get locked in because energy ogre was constantly checking the market and '
                              'caught the offer in time.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'FytEWic_2ZM',
                       'timestamp_seconds': 178,
                       'text': "How much money are we talking about? It's going to be somewhere between "
                               '$800 to $2,000 a year.',
                       'timestamp': 178,
                       'timestamp_label': '[00:02:58]',
                       'url': 'https://www.youtube.com/watch?v=FytEWic_2ZM&t=178s',
                       'markdown': '[00:02:58](https://www.youtube.com/watch?v=FytEWic_2ZM&t=178s)',
                       'channel': 'FOX 4 Dallas-Fort Worth',
                       'author': 'FOX 4 Dallas-Fort Worth',
                       'title': 'On Your Side: Energy Ogre',
                       'tip': "How much money are we talking about? It's going to be somewhere between "
                              '$800 to $2,000 a year.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'CGrLF-9GmUs',
                       'timestamp_seconds': 47,
                       'text': 'That means that you get access to exclusive below market pricing that is '
                               'only available to energy ogre members, at $10 a month energy ogre is the '
                               'first of its kind and a game-changer in electricity space.',
                       'timestamp': 47,
                       'timestamp_label': '[00:00:47]',
                       'url': 'https://www.youtube.com/watch?v=CGrLF-9GmUs&t=47s',
                       'markdown': '[00:00:47](https://www.youtube.com/watch?v=CGrLF-9GmUs&t=47s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'Energy Ogre on NewsWatch: Finding the Best Electricity Rates',
                       'tip': 'That means that you get access to exclusive below market pricing that is '
                              'only available to energy ogre members, at $10 a month energy ogre is the '
                              'first of its kind and a game-changer in electricity space.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'JGG7pRxPCr8',
                       'timestamp_seconds': 126,
                       'text': 'If it can, you pay the company for one year, $10 a month or $120 up-front, '
                               "once you sign up they keep looking at energy plans to make sure you're "
                               'always getting the lowest rate possible.',
                       'timestamp': 126,
                       'timestamp_label': '[00:02:06]',
                       'url': 'https://www.youtube.com/watch?v=JGG7pRxPCr8&t=126s',
                       'markdown': '[00:02:06](https://www.youtube.com/watch?v=JGG7pRxPCr8&t=126s)',
                       'channel': 'KPRC 2 Click2Houston',
                       'author': 'KPRC 2 Click2Houston',
                       'title': 'Energy Ogre: Houston company helps you find best electric plan',
                       'tip': 'If it can, you pay the company for one year, $10 a month or $120 up-front, '
                              "once you sign up they keep looking at energy plans to make sure you're "
                              'always getting the lowest rate possible.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'JGG7pRxPCr8',
                       'timestamp_seconds': 94,
                       'text': 'One may say nine cents a kilowatt but not reveal the 10-dollar monthly '
                               'charge up front.',
                       'timestamp': 94,
                       'timestamp_label': '[00:01:34]',
                       'url': 'https://www.youtube.com/watch?v=JGG7pRxPCr8&t=94s',
                       'markdown': '[00:01:34](https://www.youtube.com/watch?v=JGG7pRxPCr8&t=94s)',
                       'channel': 'KPRC 2 Click2Houston',
                       'author': 'KPRC 2 Click2Houston',
                       'title': 'Energy Ogre: Houston company helps you find best electric plan',
                       'tip': 'One may say nine cents a kilowatt but not reveal the 10-dollar monthly '
                              'charge up front.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'nO-ympGg8d0',
                       'timestamp_seconds': 144,
                       'text': 'I think a lot of people are not aware that you can always exit a term '
                               "contract or any kind of a contract for an exit fee, it's just an economic "
                               'decision, you have to look at the math.',
                       'timestamp': 144,
                       'timestamp_label': '[00:02:24]',
                       'url': 'https://www.youtube.com/watch?v=nO-ympGg8d0&t=144s',
                       'markdown': '[00:02:24](https://www.youtube.com/watch?v=nO-ympGg8d0&t=144s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'Energy Ogre Featured on KPRC 2\'s "Houston Life"',
                       'tip': 'I think a lot of people are not aware that you can always exit a term '
                              "contract or any kind of a contract for an exit fee, it's just an economic "
                              'decision, you have to look at the math.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'nO-ympGg8d0',
                       'timestamp_seconds': 272,
                       'text': 'Generally speaking, the plans with the fewer amount of gimmicks in them, '
                               'the ones that are fixed energy rates, those are going to be on the lower '
                               'end of the cost spectrum.',
                       'timestamp': 272,
                       'timestamp_label': '[00:04:32]',
                       'url': 'https://www.youtube.com/watch?v=nO-ympGg8d0&t=272s',
                       'markdown': '[00:04:32](https://www.youtube.com/watch?v=nO-ympGg8d0&t=272s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': 'Energy Ogre Featured on KPRC 2\'s "Houston Life"',
                       'tip': 'Generally speaking, the plans with the fewer amount of gimmicks in them, '
                              'the ones that are fixed energy rates, those are going to be on the lower '
                              'end of the cost spectrum.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'bLwme7Ep2s8',
                       'timestamp_seconds': 44,
                       'text': 'Depending on current market conditions, our members can save up to 40% '
                               'with an Energy Ogre selected plan.',
                       'timestamp': 44,
                       'timestamp_label': '[00:00:44]',
                       'url': 'https://www.youtube.com/watch?v=bLwme7Ep2s8&t=44s',
                       'markdown': '[00:00:44](https://www.youtube.com/watch?v=bLwme7Ep2s8&t=44s)',
                       'channel': 'Energy Ogre',
                       'author': 'Energy Ogre',
                       'title': "Energy Ogre's Free Electricity Savings Calculator",
                       'tip': 'Depending on current market conditions, our members can save up to 40% with '
                              'an Energy Ogre selected plan.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'zJOodoeTv7c',
                       'timestamp_seconds': 60,
                       'text': 'Once they register their electricity, guess who gets the notification? We '
                               "do, we get that notification via email, so we don't have to reach out to "
                               'them for confirmation email.',
                       'timestamp': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=zJOodoeTv7c&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=zJOodoeTv7c&t=60s)',
                       'channel': 'Gatby Energy Choice',
                       'author': 'Gatby Energy Choice',
                       'title': 'No More Waiting on Electricity Confirmations at Move-In | Saxon Pond '
                                'Flats | Spring, TX',
                       'tip': 'Once they register their electricity, guess who gets the notification? We '
                              "do, we get that notification via email, so we don't have to reach out to "
                              'them for confirmation email.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Xw8DvbvXY3Y',
                       'timestamp_seconds': 103,
                       'text': 'Your retail electric provider, or REP, is a company like Discount Power, '
                               'they set your per kilowatt-hour rate, but the transmission and '
                               'distribution utility, the TDU, like CenterPoint in Houston or Oncor in '
                               'Dallas, they are the ones who actually maintain the physical poles and '
                               'wires.',
                       'timestamp': 103,
                       'timestamp_label': '[00:01:43]',
                       'url': 'https://www.youtube.com/watch?v=Xw8DvbvXY3Y&t=103s',
                       'markdown': '[00:01:43](https://www.youtube.com/watch?v=Xw8DvbvXY3Y&t=103s)',
                       'channel': 'Life Admin Simplified',
                       'author': 'Life Admin Simplified',
                       'title': 'How to start electric service with Discount Power Texas online',
                       'tip': 'Your retail electric provider, or REP, is a company like Discount Power, '
                              'they set your per kilowatt-hour rate, but the transmission and distribution '
                              'utility, the TDU, like CenterPoint in Houston or Oncor in Dallas, they are '
                              'the ones who actually maintain the physical poles and wires.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Xw8DvbvXY3Y',
                       'timestamp_seconds': 223,
                       'text': 'A bill credit plan might advertise an incredibly low rate, like 9.8 cents, '
                               'at exactly 1,000 kWh, because a $125 credit kicks in right at that number, '
                               'but if you only use 900 kWh you miss the credit entirely and suddenly '
                               "you're paying 14 and 1/2 cents.",
                       'timestamp': 223,
                       'timestamp_label': '[00:03:43]',
                       'url': 'https://www.youtube.com/watch?v=Xw8DvbvXY3Y&t=223s',
                       'markdown': '[00:03:43](https://www.youtube.com/watch?v=Xw8DvbvXY3Y&t=223s)',
                       'channel': 'Life Admin Simplified',
                       'author': 'Life Admin Simplified',
                       'title': 'How to start electric service with Discount Power Texas online',
                       'tip': 'A bill credit plan might advertise an incredibly low rate, like 9.8 cents, '
                              'at exactly 1,000 kWh, because a $125 credit kicks in right at that number, '
                              'but if you only use 900 kWh you miss the credit entirely and suddenly '
                              "you're paying 14 and 1/2 cents.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'LFpzcCUvbVY',
                       'timestamp_seconds': 66,
                       'text': 'Goby made it really easy to browse the different plans, it gave me an '
                               'estimated cost breakdown of how much each plan would be, it even showed me '
                               'which one was the most popular plan in my apartment complex.',
                       'timestamp': 66,
                       'timestamp_label': '[00:01:06]',
                       'url': 'https://www.youtube.com/watch?v=LFpzcCUvbVY&t=66s',
                       'markdown': '[00:01:06](https://www.youtube.com/watch?v=LFpzcCUvbVY&t=66s)',
                       'channel': 'Gatby Energy Choice',
                       'author': 'Gatby Energy Choice',
                       'title': 'The Easiest Part of Her Move? Setting Up Electricity | Pearland, TX | '
                                'Gatby Review',
                       'tip': 'Goby made it really easy to browse the different plans, it gave me an '
                              'estimated cost breakdown of how much each plan would be, it even showed me '
                              'which one was the most popular plan in my apartment complex.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'yB9-hbGGBdk',
                       'timestamp_seconds': 1545,
                       'text': "Instead, you're like, what's the hardest part? How do I go test it?",
                       'timestamp': 1545,
                       'timestamp_label': '[00:25:45]',
                       'url': 'https://www.youtube.com/watch?v=yB9-hbGGBdk&t=1545s',
                       'markdown': '[00:25:45](https://www.youtube.com/watch?v=yB9-hbGGBdk&t=1545s)',
                       'channel': 'Field Trips with Schrep',
                       'author': 'Field Trips with Schrep',
                       'title': 'How Arbor Tests the Hardest Parts First',
                       'tip': "Instead, you're like, what's the hardest part? How do I go test it?",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'XGhHC2DyF8Y',
                       'timestamp_seconds': 71,
                       'text': 'As Gaby is integrated with our PMS system, every new lease gets an '
                               "automatic Gaby email sent to them, that way they're able to set up their "
                               'electricity right away.',
                       'timestamp': 71,
                       'timestamp_label': '[00:01:11]',
                       'url': 'https://www.youtube.com/watch?v=XGhHC2DyF8Y&t=71s',
                       'markdown': '[00:01:11](https://www.youtube.com/watch?v=XGhHC2DyF8Y&t=71s)',
                       'channel': 'Gatby Energy Choice',
                       'author': 'Gatby Energy Choice',
                       'title': 'First-Time Renter? How Emeline Heights Makes Setting Up Electricity Easy '
                                '| Houston Heights',
                       'tip': 'As Gaby is integrated with our PMS system, every new lease gets an '
                              "automatic Gaby email sent to them, that way they're able to set up their "
                              'electricity right away.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'MoPuRcGGWHY',
                       'timestamp_seconds': 3,
                       'text': 'So Arbor Energy is taking waste plant material and converting it into '
                               'carbon negative power.',
                       'timestamp': 3,
                       'timestamp_label': '[00:00:03]',
                       'url': 'https://www.youtube.com/watch?v=MoPuRcGGWHY&t=3s',
                       'markdown': '[00:00:03](https://www.youtube.com/watch?v=MoPuRcGGWHY&t=3s)',
                       'channel': 'Gigascale Capital',
                       'author': 'Gigascale Capital',
                       'title': 'How Arbor Works',
                       'tip': 'So Arbor Energy is taking waste plant material and converting it into '
                              'carbon negative power.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'qHVmlUYNbYg',
                       'timestamp_seconds': 0,
                       'text': 'A gas turbine operates at 20 to 40 atmospheres of pressure, we are at, '
                               'call it 10 times that pressure, and that allows us to shrink all of our '
                               "turbo machinery down because of the high gas densities we're working with.",
                       'timestamp': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=qHVmlUYNbYg&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=qHVmlUYNbYg&t=0s)',
                       'channel': 'Arbor Energy',
                       'author': 'Arbor Energy',
                       'title': "Why Arbor's sCO₂ turbine runs at 10x gas turbine pressure",
                       'tip': 'A gas turbine operates at 20 to 40 atmospheres of pressure, we are at, call '
                              'it 10 times that pressure, and that allows us to shrink all of our turbo '
                              "machinery down because of the high gas densities we're working with.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
