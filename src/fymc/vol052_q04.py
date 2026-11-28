from __future__ import annotations

CHAPTER_4 = {'id': 'Q4',
 'chapter_id': 'Q4',
 'chapter_number': 4,
 'question_number': 4,
 'slug': 'siting-fights-zoning-rules-and-the-wires-that-decide',
 'question_prompt': 'How do local land-use rules, moratoriums, and electrical infrastructure constraints '
                    'decide where a data center can actually be built?',
 'kicker': 'Q4 / THE BIG MONEY PLAYBOOKS',
 'title': 'Siting Fights, Zoning Rules, and the Wires That Decide',
 'subtitle': 'Data center moratoriums, bans and overlay zoning, county and city council votes, noise '
             'complaints and public hearings, zoning loopholes and what to do after a pause passes, '
             'unrestricted and off-grid land designations, tribal law and planning, and substations, '
             'transformers, high-voltage lines and property-value concerns',
 'layout_template': 'comparison_matrix',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one finding: data centers are winning sites because '
                      'by-right industrial zoning treats them as de facto approved, so the fight is a '
                      'land-use fight before it is an energy fight. Organizers report moratoria ranging '
                      'from 30 days to 36 months, with the working best practice being one year plus '
                      'mandatory deliverables, and they warn a pause is not a ban and is not retroactive. '
                      'Street mechanics run through megawatt-based definitions, conditional use permits '
                      'that shift burden to the developer, setbacks measured in feet from homes and '
                      'transit, and noise caps. Speakers disagree sharply on bans versus standards, on '
                      'whether square footage or megawatts is the right trigger, and on who should lead. '
                      '[AI Now Institute — by8MtKCdEd4 @ 00:07:21] [Digital Infrastructures Explained — '
                      'z4BiRggJIXg @ 00:02:13] [Denver7 — 9Gptw3B5Od4 @ 00:02:39]',
 'key_metrics': [{'label': 'Moratorium Duration Range Reported Across Jurisdictions',
                  'metric': 'Moratorium Duration Range Reported Across Jurisdictions',
                  'value': '30 days to 36 months',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Rodriguez defines a moratorium as a temporary pause on data center approvals '
                             'or permits and gives the observed duration spread across places that passed '
                             'them.',
                  'source': '[AI Now Institute — by8MtKCdEd4 @ 00:07:21]'},
                 {'label': 'Aurora Council Vote That Killed The Temporary Moratorium',
                  'metric': 'Aurora Council Vote That Killed The Temporary Moratorium',
                  'value': '6 to 5, mayor cast the tie-breaking vote',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Denver7 reports the council shot down the ordinance that would have put a '
                             'temporary moratorium on data center construction.',
                  'source': '[Denver7 — 9Gptw3B5Od4 @ 00:00:17]'},
                 {'label': 'Broomfield Megawatt Trigger For Halting Development',
                  'metric': 'Broomfield Megawatt Trigger For Halting Development',
                  'value': '10 megawatts of power or more',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Broomfield city leaders voted unanimously to halt development for any data '
                             'center at or above that load threshold.',
                  'source': '[Denver7 — 9Gptw3B5Od4 @ 00:02:39]'},
                 {'label': 'Sellersburg Noise Boundary Distance From Residential Property',
                  'metric': 'Sellersburg Noise Boundary Distance From Residential Property',
                  'value': '1,000 ft boundary distance',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Reporter Caitlin Campbell reads the new town zoning package's noise level "
                             'limits and the distance homes must sit from a potential data center.',
                  'source': '[WHAS11 — k6pCU5MJQ8s @ 00:01:41]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The first point every organizer and attorney in this fight lands on is that '
                              'the loophole is procedural, not technological. The Hum states it bluntly: '
                              'data centers are "kind of grandfathered in as almost de facto approved in a '
                              'lot of industrial zones across the country, which is giving organizations '
                              'an ability to just slip right in" [The Hum — 0lMTulnVRLA @ 00:00:15]. '
                              "Sellersburg's town staff found the same gap from the inside — prior to the "
                              'Monday night passage of new rules "there was no framework for data '
                              'centers," meaning one could simply be put on land already zoned industrial '
                              '[WHAS11 — k6pCU5MJQ8s @ 00:00:16]. Town Manager Charlie Smith called it a '
                              'gray area in the language [WHAS11 — k6pCU5MJQ8s @ 00:00:34]. Washington '
                              "County's Quorum Court reached an identical conclusion, with officials "
                              'conceding current zoning regulations "don\'t quite cover a potential data '
                              'center" [KNWA-FOX24 — NMKI2nfA-vI @ 00:01:54]. Digital Infrastructures '
                              'Explained frames the structural reason: in Fairfax County data centers sit '
                              'by-right in the two heavy industrial districts if every standard is met '
                              '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:03:53]. The consensus '
                              'prerequisite, therefore, is rewriting the approval pathway itself rather '
                              'than arguing a single application.',
                              'The second agreed-on mechanic is the moratorium — and the agreed-on warning '
                              'is about what it does not do. Rodriguez defines it plainly: "a moratorum is '
                              'just a temporary pause on data center approvals or permits," with observed '
                              'durations running 30 days to 36 months and passage recorded in Maine, NYC, '
                              'Denver, Texas and Arizona [AI Now Institute — by8MtKCdEd4 @ 00:07:21]. He '
                              'immediately qualifies that "moratoriums are not a fullout ban" [AI Now '
                              'Institute — by8MtKCdEd4 @ 00:08:22] and that they are not retroactive '
                              'against already-approved permits [AI Now Institute — by8MtKCdEd4 @ '
                              '00:09:10]. Digital Infrastructures Explained echoes the framing — "a '
                              'moratorum is a pause but not necessarily a delete button" — and adds that '
                              '"each pause comes with homework, study the impacts, then write permanent '
                              'rules" [Digital Infrastructures Explained — z4BiRggJIXg @ 00:03:34]. The '
                              'Hum concedes the same ceiling from the organizing side: "there are some '
                              'limits about what you can do for a data center that already has approval in '
                              'the town. That\'s just real" [The Hum — 0lMTulnVRLA @ 00:00:29]. In Aurora '
                              'that limit was literal — any moratorium passed then would not stop '
                              'construction of Project Trident [CBS Colorado — VaUDaA07DiM @ 00:01:44].',
                              'Third, practitioners agree the pause only pays if deliverables are attached '
                              'and the text is read rather than the news coverage. Ali Finn tells '
                              'organizers to "read the actual text not just news coverage um since it can '
                              'be talked about in a bit of an imprecise way" [AI Now Institute — '
                              'by8MtKCdEd4 @ 00:12:42], then names the best practice as one year plus '
                              'required deliverables — zoning ordinances, new permitting processes, local '
                              'priorities and assessments [AI Now Institute — by8MtKCdEd4 @ 00:13:18]. '
                              'Jenna Ratcliff and the Free Press side report moratoria of at least six '
                              'months, with many now running a year [AI Now Institute — Q6VtfP8W5XA @ '
                              '00:14:07], and insist on "independent review by experts with '
                              'decision-making authority, not companies grading their own homework" [AI '
                              'Now Institute — Q6VtfP8W5XA @ 00:15:38]. Washington County built exactly '
                              'that homework list into its 365 day pause: rules, county utilities for '
                              'adequate water and electricity, noise protection, and a fresh look at '
                              'planning and zoning ordinances [KNWA-FOX24 — NMKI2nfA-vI @ 00:01:21]. '
                              'Amanda Garcia adds the sequencing rule — get special and conditional use '
                              'permits into zoning before a project appears [AI Now Institute — '
                              'by8MtKCdEd4 @ 00:53:51].'],
               'table': {'caption': 'Baseline siting prerequisites practitioners agree on before any '
                                    'specific application lands [AI Now Institute — by8MtKCdEd4 @ '
                                    '00:13:18]',
                         'headers': ['Prerequisite',
                                     'What Practitioners Say It Fixes',
                                     'Stated Limit Or Caveat',
                                     'Expert Source'],
                         'rows': [['Kill the by-right industrial pathway',
                                   'Data centers slip right in as de facto approved in industrial zones '
                                   'nationwide',
                                   'Little can be done about a facility that already holds approval in the '
                                   'town',
                                   '[The Hum — 0lMTulnVRLA @ 00:00:15]'],
                                  ['Create a dedicated zoning district',
                                   'Land must be rezoned as either a solar energy district or a data '
                                   'center district',
                                   'Only 2 properties within town limits could qualify, and they have '
                                   'other plans',
                                   '[WHAS11 — k6pCU5MJQ8s @ 00:01:23]'],
                                  ['Pass a time-bound pause with homework',
                                   'Pause all applications while planning and zoning regulations get '
                                   'reviewed',
                                   'Under state law the county cannot ban data centers outright',
                                   '[KNWA-FOX24 — NMKI2nfA-vI @ 00:01:54]'],
                                  ['Read the ordinance text, not the headlines',
                                   'Shows whether the pause is time-bound or condition-bound and who must '
                                   'act',
                                   'Many moratoria lack required public notice, so build your own process',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:13:53]'],
                                  ['Name every permit type the pause covers',
                                   'Zoning board, land use, building permits, water or electric utility '
                                   'hookups, rezonings',
                                   'Unnamed permit types keep moving right through the pause',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:14:59]'],
                                  ['Install conditional use permits in advance',
                                   'Shifts the burden of proof onto the developer at hearing',
                                   'Get them into zoning before a project appears or you lose the leverage',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:53:51]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The execution details start with the trigger metric, and the practitioners '
                              "who have drafted ordinances push megawatts. Finn's interventions ladder "
                              'runs from an outright ban where not preempted to a tight definition '
                              'restricting anything over 20 MW, 50 MW or 100 MW [AI Now Institute — '
                              "by8MtKCdEd4 @ 00:18:08], and she points to Nashville's ordinance "
                              'prohibiting over 100 MW while tiering 5–100 MW through separate permitting '
                              '[AI Now Institute — by8MtKCdEd4 @ 00:18:58]. Her caution is explicit: "we '
                              "don't recommend only restricting data centers or prohibiting them by square "
                              'footage since the technology can change over time" and more powerful '
                              'hardware can fit in less physical space [AI Now Institute — by8MtKCdEd4 @ '
                              '00:18:24]. The Free Press session likewise recommends restricting by '
                              'megawatts while noting Groton CT went with a square-footage ban [AI Now '
                              "Institute — Q6VtfP8W5XA @ 00:12:22]. Broomfield's leaders voted unanimously "
                              'to halt development for any data center using 10 megawatts of power or more '
                              '[Denver7 — 9Gptw3B5Od4 @ 00:02:39]. Dane County instead defines hyperscale '
                              'as at least 5,000 servers and 10,000 sq ft [Digital Infrastructures '
                              'Explained — z4BiRggJIXg @ 00:05:48].',
                              'Distance and noise standards are where the ordinance text gets physical. '
                              "Sellersburg's package sets noise level limits with a 1,000 ft boundary "
                              'distance from residential properties [WHAS11 — k6pCU5MJQ8s @ 00:01:41], and '
                              'Amos notes applications face some really tight restrictions and must go '
                              "through two different boards [WHAS11 — k6pCU5MJQ8s @ 00:01:05]. Fairfax's "
                              '2024 rules put the building 200 ft from a residential lot line with '
                              'equipment and generators at 300 ft or a building interposed, shorter only '
                              'by special exception [Digital Infrastructures Explained — z4BiRggJIXg @ '
                              "00:08:52]. The trap flagged on the record: Virginia's 500 ft is an "
                              'assessment radius for facilities expected to need 100 MW or more, not a '
                              'setback [Digital Infrastructures Explained — z4BiRggJIXg @ 00:09:12]. '
                              "Atlanta's September 2024 ordinances prohibited data centers within 2,640 ft "
                              '— half a mile — of high-capacity transit and inside the Beltline Overlay, '
                              'while Fairfax requires one mile from a metro station [Digital '
                              "Infrastructures Explained — z4BiRggJIXg @ 00:10:10]. Finn's own list covers "
                              'setbacks from transit hubs, schools and housing plus noise ordinances [AI '
                              'Now Institute — by8MtKCdEd4 @ 00:19:48].',
                              'The generator and wires math is what residents actually litigate. In '
                              'Richmond County the Amazon complex will house 588 diesel-powered '
                              'generators, with each building carrying 28 diesel generators that use jet '
                              'engine turbines, plus more than 50 additional generators running 24/7 while '
                              "the power source comes up [WSOCTV9 — mM4uwxjo5Ag @ 00:00:14]. Amazon's "
                              'counter-claim at the same hearing is that backup generators run on average '
                              '10 hours per year [WSOCTV9 — mM4uwxjo5Ag @ 00:01:49]. Organizers in '
                              "Pennsylvania ran the same comparison, pitting Springdale's 140 diesel "
                              "generators against the University of Pittsburgh's 86 [AI Now Institute — "
                              'Q6VtfP8W5XA @ 00:35:47]. On the transmission side, Virginia requires the '
                              'largest projects to identify serving substations and transmission voltage '
                              '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:07:29], which is why '
                              'substation literacy matters: a single transformer can take about 60 million '
                              'watts off the lines for local delivery [Reusefull — aTxnjEHyyfI @ '
                              '00:01:01], moved in on 115,000 volt lines built for great distances '
                              '[Reusefull — aTxnjEHyyfI @ 00:00:00].'],
               'table': {'caption': 'Adopted thresholds, distances and equipment counts as stated by '
                                    'practitioners [Digital Infrastructures Explained — z4BiRggJIXg @ '
                                    '00:08:52]',
                         'headers': ['Mechanic',
                                     'Exact Figure Stated',
                                     'How It Is Applied On The Ground',
                                     'Expert Source'],
                         'rows': [['Megawatt tier in a city ordinance',
                                   'Prohibits over 100 MW and tiers 5-100 MW separately',
                                   'Nashville runs the mid tier through its own separate permitting track',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:18:58]'],
                                  ['Unanimous megawatt halt',
                                   'Any data center using 10 megawatts of power or more',
                                   'Broomfield leaders stopped development at that load line entirely',
                                   '[Denver7 — 9Gptw3B5Od4 @ 00:02:39]'],
                                  ['Hyperscale definition by servers and area',
                                   'At least 5,000 servers and 10,000 sq ft',
                                   'Dane County uses it so a small center and a campus are treated '
                                   'differently',
                                   '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:05:48]'],
                                  ['Transit-oriented prohibition radius',
                                   '2,640 ft, which is half a mile, from high-capacity transit',
                                   'Atlanta paired it with a Beltline Overlay prohibition in September '
                                   '2024',
                                   '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:10:10]'],
                                  ['Residential noise boundary in a small town',
                                   '1,000 ft boundary distance from residential properties',
                                   'Sellersburg lists noise level limits alongside the distance '
                                   'requirement',
                                   '[WHAS11 — k6pCU5MJQ8s @ 00:01:41]'],
                                  ['Diesel generator fleet at one campus',
                                   '588 diesel-powered generators once the complex runs',
                                   'Richmond County residents raised it before the air quality hearing',
                                   '[WSOCTV9 — mM4uwxjo5Ag @ 00:00:14]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Drafters And Organizers Actually Do Differently',
                           'body': 'The operators who won something did not argue impacts first; they '
                                   'rewrote the approval presumption and attached deliverables to the '
                                   'clock, then used the permit list as the real battlefield [The Hum — '
                                   '0lMTulnVRLA @ 00:00:45] [AI Now Institute — by8MtKCdEd4 @ 00:13:18].',
                           'items': ['Flip the presumption: set permitting up so a data center is presumed '
                                     'rejected unless it abides by the accountability metrics put in '
                                     'through the permitting process [The Hum — 0lMTulnVRLA @ 00:00:45].',
                                     'Enumerate the hookups: pauses can reach water or electric utility '
                                     'hookups, rezonings and comprehensive plan amendments, and Ypsilanti, '
                                     'Michigan got the shout-out for doing it [AI Now Institute — '
                                     'by8MtKCdEd4 @ 00:14:43].',
                                     'Define the use expansively rather than narrowly, because a tight '
                                     'label lets the next filing walk around it [AI Now Institute — '
                                     'Q6VtfP8W5XA @ 00:17:27].',
                                     'Price the penalty realistically; practitioners warn that $1,000/day '
                                     "fines are useless against the world's wealthiest companies [AI Now "
                                     'Institute — by8MtKCdEd4 @ 00:20:06].']},
               'sop_steps': [{'step': 1,
                              'title': 'Pull the ordinance text and classify the pause',
                              'action': 'Read the adopted language and determine whether it is time-bound '
                                        'or condition-bound, who is responsible, and whether extension is '
                                        'possible.',
                              'detail': 'Finn tells organizers to read the actual text, not news coverage, '
                                        'since the subject gets talked about imprecisely, and to confirm '
                                        'who must deliver and whether an extension exists [AI Now '
                                        'Institute — by8MtKCdEd4 @ 00:12:42] [AI Now Institute — '
                                        'by8MtKCdEd4 @ 00:13:37].'},
                             {'step': 2,
                              'title': 'Set the trigger in megawatts, not square feet',
                              'action': 'Write the definition around load so hardware density improvements '
                                        'cannot shrink a project under the threshold.',
                              'detail': 'The stated ladder restricts anything over 20 MW, 50 MW or 100 MW, '
                                        'with the explicit caution against restricting by square footage '
                                        'because the technology can change and more powerful hardware fits '
                                        'in less space [AI Now Institute — by8MtKCdEd4 @ 00:18:08] [AI Now '
                                        'Institute — by8MtKCdEd4 @ 00:18:24].'},
                             {'step': 3,
                              'title': 'Install distance and noise standards with the correct denominators',
                              'action': 'Adopt building and equipment setbacks plus noise caps, and verify '
                                        'any cited radius is actually a setback.',
                              'detail': 'Fairfax placed the building 200 ft from a residential lot line '
                                        "and equipment or generators at 300 ft, while Virginia's 500 ft is "
                                        'only an assessment radius for projects expected to need 100 MW or '
                                        'more [Digital Infrastructures Explained — z4BiRggJIXg @ 00:08:52] '
                                        '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:09:12].'},
                             {'step': 4,
                              'title': 'Attach the utility and wires homework to the clock',
                              'action': 'Make the review period produce criteria on energy needs, water '
                                        'needs and all utilities, and force identification of serving '
                                        'infrastructure.',
                              'detail': "Washington County's 365 day pause was built to research energy "
                                        'needs, water needs and all utilities before a large development '
                                        'lands, and Virginia already requires the largest projects to '
                                        'identify serving substations and transmission voltage [KNWA-FOX24 '
                                        '— NMKI2nfA-vI @ 00:01:37] [Digital Infrastructures Explained — '
                                        'z4BiRggJIXg @ 00:07:29].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is whether to spend organizing capital on a pause at '
                              'all. Elena Ortiz and the No Desert Data Center crew in Tucson never pursued '
                              'a moratorium and instead killed municipal annexation of the land for a '
                              "300-acre data center southeast of Tucson, which blocked Project Blue's "
                              'access to city water entirely [AI Now Institute — by8MtKCdEd4 @ 00:26:52]. '
                              'Kaylee Henry in New Jersey ran the opposite play, leveraging home rule into '
                              'a model ordinance replicated town by town until, as she reports, "we now '
                              'have 34 municipalities banning data centers in New Jersey" [AI Now '
                              "Institute — by8MtKCdEd4 @ 00:46:00]. Ali Finn's framing reconciles neither "
                              'side but refuses to treat the pause as the prize: "moratoriums are not a '
                              'fullout ban," and they are not retroactive against permits already approved '
                              '[AI Now Institute — by8MtKCdEd4 @ 00:08:22]. The Hum states the limit '
                              'bluntly — "There are some limits about what you can do for a data center '
                              'that already has approval in the town" — and pivots to rebuilding by-right '
                              'approval so future applications are presumed rejected unless they meet '
                              'accountability metrics written into permitting [The Hum — 0lMTulnVRLA @ '
                              '00:00:29]. Aurora is the live test of the pause-first theory: council voted '
                              'down moratoriums in recent months before residents came back with a '
                              'geographically limited proposal running through September 2027 [CBS '
                              'Colorado — bBH3qsAA3Ks @ 00:00:00].',
                              'Threshold design is the second fault line. Ali Finn warns against drawing '
                              'the line at square footage "since the technology can change over time and '
                              'they may be able to fit more powerful uh hardware, chips, servers, etc. in '
                              'less physical space as the technology develops" [AI Now Institute — '
                              'by8MtKCdEd4 @ 00:18:24], and the Q6VtfP8W5XA panel notes Groton CT went the '
                              'square-footage route while the recommendation is to restrict by megawatts '
                              'instead [AI Now Institute — Q6VtfP8W5XA @ 00:12:22]. Practice is all over '
                              "the map. Madison's pause covers new data centers over 10,000 square feet as "
                              'a primary use [Digital Infrastructures Explained — z4BiRggJIXg @ 00:02:13], '
                              'Dane County defines hyperscale as at least 5,000 servers and 10,000 square '
                              'feet [Digital Infrastructures Explained — z4BiRggJIXg @ 00:05:48], '
                              "Nashville's ordinance prohibits anything over 100 MW while tiering 5 to 100 "
                              'MW into separate permitting [AI Now Institute — by8MtKCdEd4 @ 00:18:58], '
                              "and Broomfield's leaders voted unanimously to halt development for any data "
                              'center using 10 megawatts of power or more [Denver7 — 9Gptw3B5Od4 @ '
                              '00:02:39]. Sellersburg skipped thresholds and built districts, requiring '
                              'land be rezoned as either a solar energy district or a data center district '
                              '[WHAS11 — k6pCU5MJQ8s @ 00:00:16].',
                              'Sequencing and legal risk appetite split the lawyers from the organizers. '
                              'Amanda Garcia of SELC, two years into the Memphis xAI fight, wants special '
                              'and conditional use permits written into zoning before any project appears, '
                              'and warns that a sloppy Open Meetings Act or zoning process is itself the '
                              'vulnerability — "Unfortunately, turnabout is fair play" [AI Now Institute — '
                              'by8MtKCdEd4 @ 00:56:01]. Nashville adopted the moratorium and the ordinance '
                              'simultaneously with the pause extending past the ordinance, while '
                              'Birmingham paused and then moved fast [AI Now Institute — by8MtKCdEd4 @ '
                              "01:00:37]. In Aurora, Councilmember Curtis Gardner's "
                              'standards-without-moratorium resolution passed after 2 hours of heated '
                              "discussion while Amy Wiles' emergency six-month ban died [Denver7 — "
                              '9Gptw3B5Od4 @ 00:00:48]. Liz Simi of the Missouri Workers Center rejects '
                              'lawyer-dependent strategy outright: "The problem with that is you end up if '
                              'Michael\'s not there, what do we do, right?" [AI Now Institute — '
                              "Q6VtfP8W5XA @ 00:44:05]. Ortiz's own regret list is to challenge preemption "
                              'assumptions rather than accept them and to reframe risk away from fear of '
                              'being sued [AI Now Institute — by8MtKCdEd4 @ 00:40:30].'],
               'table': {'caption': 'Competing siting playbooks as run and reported by named practitioners '
                                    '[AI Now Institute — by8MtKCdEd4 @ 00:26:52]',
                         'headers': ['Playbook',
                                     'Mechanism Used',
                                     'Reported Outcome',
                                     'Stated Limit or Objection',
                                     'Expert Source'],
                         'rows': [['Annexation denial instead of moratorium',
                                   'Council and mayor refused annexation of land for a 300-acre data '
                                   'center southeast of Tucson',
                                   'Blocked Project Blue access to municipal water; team never pursued a '
                                   'moratorium',
                                   'Regret was not challenging preemption assumptions earlier in the fight',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:26:52]'],
                                  ['Home-rule model ordinance spread town by town',
                                   'New Jersey model ordinance escalated county by county from Burlington '
                                   'to Camden to Union',
                                   'Reported 34 municipalities banning data centers in New Jersey',
                                   'Requires sustained turnout, roughly 150 people at every council '
                                   'meeting',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:46:00]'],
                                  ['Rewrite by-right approval instead of chasing bans',
                                   'Set permitting so a data center is presumed rejected unless '
                                   'accountability metrics are met',
                                   'Maximizes local control over which resources a facility may use',
                                   'Little can be done about a facility that already holds town approval',
                                   '[The Hum — 0lMTulnVRLA @ 00:00:45]'],
                                  ['Standards resolution without any construction pause',
                                   'Gardner resolution passed after 2 hours of heated discussion; council '
                                   'given 35 days',
                                   'Work plan covers banning evaporative cooling and reviewing city zoning '
                                   'rules',
                                   'City has no say on energy impact, which sits with the PUC and Xcel '
                                   'Energy',
                                   '[Denver7 — 9Gptw3B5Od4 @ 00:01:39]'],
                                  ['New zoning districts rather than megawatt caps',
                                   'Land must be rezoned as either a solar energy district or a data '
                                   'center district',
                                   'Only 2 properties within town limits could qualify, and they have '
                                   'other plans',
                                   'The new zoning does not change the status of the existing moratorium',
                                   '[WHAS11 — k6pCU5MJQ8s @ 00:01:23]'],
                                  ['One-year pause to write utility and noise rules',
                                   'Quorum Court moratorium effective next day pausing all applications '
                                   'during review',
                                   'Review covers adequate water and electricity plus noise protection for '
                                   'residents',
                                   'Under state law the county cannot ban data centers outright, only '
                                   'regulate',
                                   '[KNWA-FOX24 — NMKI2nfA-vI @ 00:01:54]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive failure is winning the vote after the shovels move. In '
                              'Aurora, residents learned a data center was being built right next door '
                              'only in early August, and the reporting is explicit that "ANY MORATORIUM '
                              'PASSED NOW WOULDN\'T STOP CONSTRUCTION OF PROJECT TRIDENT" [CBS Colorado — '
                              "VaUDaA07DiM @ 00:01:44]. Tara Miller's response to the mayor's Facebook "
                              'announcement of a special meeting captures the credibility trap: "I\'M NOT '
                              'HOLDING MY BREATH UNTIL I GET IT IN WRITING. WE\'VE BEEN LIED TO BEFORE" '
                              "[CBS Colorado — VaUDaA07DiM @ 00:01:58]. Ali Finn's diagnostic is to read "
                              'the ordinance text, not news coverage, because pauses are talked about '
                              'imprecisely and frequently fail to name the permit types that keep moving — '
                              'zoning board, land use, building permits, water or electric utility '
                              'hookups, rezonings, comprehensive plan amendments [AI Now Institute — '
                              'by8MtKCdEd4 @ 00:12:42]. Mitigation theater is its own failure mode: the '
                              'Trimbles, who lived it in Loudoun County, Virginia, said "THEY TRIED TO PUT '
                              "TREES IN BETWEEN THE BLOCK OFF SOME OF THE NOISE, BUT IT REALLY DIDN'T "
                              'WORK" [CBS Colorado — bBH3qsAA3Ks @ 00:00:29].',
                              'Enforcement and jurisdiction are where paper wins die. Ali Finn warns '
                              "against useless $1,000 per day fines levied on the world's wealthiest "
                              'companies [AI Now Institute — by8MtKCdEd4 @ 00:20:06], a point the '
                              'Q6VtfP8W5XA panel repeats alongside the demand for "independent review by '
                              'experts with decision-making authority, not companies grading their own '
                              'homework" [AI Now Institute — Q6VtfP8W5XA @ 00:15:38]. Authority caps bite '
                              'hard: Madison may regulate use district, building and lot size, setbacks, '
                              'noise, lighting, stormwater and sewer, but not water use, energy use, '
                              'energy sources, or electricity rates [Digital Infrastructures Explained — '
                              "z4BiRggJIXg @ 00:13:09], and Aurora's council was told flatly the city has "
                              'no say on energy impact [Denver7 — 9Gptw3B5Od4 @ 00:01:39]. Noise numbers '
                              "get misread in both directions. Virginia's 2024 JLARC work found a large "
                              'majority of sites generate no complaints, yet at least 15 of them, about 10 '
                              'percent, produced problem noise [Digital Infrastructures Explained — '
                              'z4BiRggJIXg @ 00:06:29]. In Richmond County the fight is generators, not '
                              'fans: 588 diesel-powered generators at the Amazon complex, 28 per building '
                              "using jet engine turbines, against Amazon's claim that backup generators "
                              'run on average 10 hours per year [WSOCTV9 — mM4uwxjo5Ag @ 00:00:14].',
                              'Setback and wires arithmetic is routinely confused, and the error is '
                              "costly. Virginia's 500 feet is an assessment radius for facilities expected "
                              'to need 100 MW or more, not a setback, while in Fairfax 200 feet is where '
                              'the building may stand with equipment and generators pushed to 300 feet '
                              '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:09:12]. One-third of '
                              'Virginia data centers sit near residential land and 29 percent are within '
                              '200 feet of residentially zoned parcels [Digital Infrastructures Explained '
                              '— z4BiRggJIXg @ 00:08:29]. Sellersburg wrote a 1,000 foot boundary distance '
                              'from residential properties into its noise limits [WHAS11 — k6pCU5MJQ8s @ '
                              '00:01:41]. On the transmission side, the valuation hit is measurable: a '
                              '2018 Journal of Real Estate Research study found vacant lots adjacent to '
                              'lines sold 45 percent less, implying roughly a 9 percent total home value '
                              'drop, with a general discount range of 2 percent to 10 percent and some '
                              'drops up to 30 percent, strongest within the first 200 feet [Relocating to '
                              'Raleigh | Raleigh Real Estate — KiIvVZuT7-g @ 00:04:33]. The buy-side rule '
                              'is "You buy the discount, but you also have to sell the discount" '
                              '[Relocating to Raleigh | Raleigh Real Estate — KiIvVZuT7-g @ 00:05:18]. On '
                              'trust land the paper trail is the bottleneck — lease approval is '
                              '"notoriously complicated," with NEPA review and a title status report, and '
                              'it is harder to get a mortgage [PlanningWebcastSeries — 4vcm9lu4u-U @ '
                              '00:51:55].'],
               'table': {'caption': 'Firsthand traps, misread numbers, and jurisdiction gaps reported by '
                                    'practitioners [Digital Infrastructures Explained — z4BiRggJIXg @ '
                                    '00:09:12]',
                         'headers': ['Failure Mode',
                                     'What Actually Happened',
                                     'Economics or Authority Check',
                                     'Expert Source'],
                         'rows': [['Pause arrives after the permit is issued',
                                   'Moratoriums are not retroactive against permits already approved',
                                   'Any moratorium passed now would not stop construction of Project '
                                   'Trident',
                                   '[CBS Colorado — VaUDaA07DiM @ 00:01:44]'],
                                  ['Unnamed permit types keep the project moving',
                                   'Pauses that skip water or electric utility hookups leave channels open',
                                   'Read the actual ordinance text rather than news coverage of the pause',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:12:42]'],
                                  ['Penalty schedule too small to deter',
                                   'Daily fines set at $1,000 per day against the wealthiest companies',
                                   'Pair enforcement with independent expert review holding decision '
                                   'authority',
                                   '[AI Now Institute — by8MtKCdEd4 @ 00:20:06]'],
                                  ['Setback radius confused with impact radius',
                                   "Virginia's 500 feet is an assessment trigger for 100 MW or more "
                                   'projects',
                                   'In Fairfax 200 feet is where the building may stand, equipment at 300 '
                                   'feet',
                                   '[Digital Infrastructures Explained — z4BiRggJIXg @ 00:09:31]'],
                                  ['Screening sold as noise mitigation',
                                   'Trees planted between homes and the facility failed to block the noise',
                                   'Loudoun County residents testified it was noisy despite the vegetative '
                                   'buffer',
                                   '[CBS Colorado — bBH3qsAA3Ks @ 00:00:29]'],
                                  ['Transmission corridor priced as a neutral feature',
                                   'Adjacent vacant lots sold 45 percent less in a 2018 research study',
                                   'A 9 percent reduction could easily mean a loss of $35,000 to $45,000',
                                   '[Relocating to Raleigh | Raleigh Real Estate — KiIvVZuT7-g @ '
                                   '00:04:52]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Do Not Pass This Gate Until Every Line Below Is Answered In Writing',
                           'body': 'Every item here is a loss or near-loss a named practitioner reported '
                                   "out loud. Ali Finn's rule governs the whole gate: read the actual "
                                   'ordinance text, not news coverage, because the pause gets described '
                                   'imprecisely and the unnamed permit channels keep running [AI Now '
                                   'Institute — by8MtKCdEd4 @ 00:12:42].',
                           'items': ['Confirm whether the facility already holds approval, because little '
                                     'can be done about a data center that already has approval in the '
                                     'town [The Hum — 0lMTulnVRLA @ 00:00:29].',
                                     'Check which regulator actually controls load and rates before '
                                     'promising energy conditions, since the city has no say on energy '
                                     'impact [Denver7 — 9Gptw3B5Od4 @ 00:01:39].',
                                     'Document the process cleanly on open meetings and zoning steps, '
                                     'because turnabout is fair play when developers hunt for the '
                                     'vulnerability [AI Now Institute — by8MtKCdEd4 @ 00:56:01].',
                                     'Price the wires before you price the land, because you buy the '
                                     'discount but you also have to sell the discount [Relocating to '
                                     'Raleigh | Raleigh Real Estate — KiIvVZuT7-g @ 00:05:18].']}}],
 'pull_quote': "Right now the way it's been set up is that data centers are kind of grandfathered in as "
               'almost de facto approved in a lot of industrial zones across the country, which is giving '
               'organizations an ability to just slip right in. [The Hum — 0lMTulnVRLA @ 00:00:15]',
 'diagram_id': 'diag-07',
 'action_checklist': ['Pull and read the ordinance text yourself rather than news coverage, then list '
                      'which permit types the pause actually names [AI Now Institute — by8MtKCdEd4 @ '
                      '00:12:42].',
                      'Define the facility by megawatts instead of square footage, since hardware can fit '
                      'more power into less physical space as the technology develops [AI Now Institute — '
                      'by8MtKCdEd4 @ 00:18:24].',
                      'Rewrite by-right approval so a data center is presumed rejected unless it abides by '
                      'the accountability metrics put in through a permitting process [The Hum — '
                      '0lMTulnVRLA @ 00:00:45].',
                      'Route the application through more than one body, using tight restrictions that '
                      'force it through two different boards [WHAS11 — k6pCU5MJQ8s @ 00:01:05].',
                      'Before buying near a corridor, order the survey and check county GIS for adjacent '
                      'landowners, then quantify the discount by comparable price-per-square-foot analysis '
                      '[Relocating to Raleigh | Raleigh Real Estate — KiIvVZuT7-g @ 00:07:35].',
                      'Ask the seller exactly what unrestricted means, because land advertised as '
                      'unrestricted does not necessarily mean there are no rules [LandLimited - The Owner '
                      'Finance Experts — _vWE5Qk1rl4 @ 00:00:19].'],
 'statutory_citations': [{'title': 'AI Now Institute — You Passed a Data Center Moratorium; Now What?! '
                                   '[00:12:42]',
                          'url': 'https://www.youtube.com/watch?v=by8MtKCdEd4&t=762s',
                          'relevance': 'Primary practitioner testimony on reading moratorium ordinance '
                                       'text, deliverables, and which permit types a pause actually '
                                       'covers.'},
                         {'title': 'Digital Infrastructures Explained — Why Some Communities Are Pausing '
                                   'or Restricting New Data Centers [00:09:12]',
                          'url': 'https://www.youtube.com/watch?v=z4BiRggJIXg&t=552s',
                          'relevance': 'Primary practitioner testimony on setback versus assessment '
                                       'radius, residential proximity percentages, and limits of local '
                                       'zoning authority.'},
                         {'title': 'AI Now Institute — Bans, Moratoriums, Zoning: How to Stop or Limit '
                                   'Data Center Development [00:15:38]',
                          'url': 'https://www.youtube.com/watch?v=Q6VtfP8W5XA&t=938s',
                          'relevance': 'Primary practitioner testimony on independent expert review, '
                                       'megawatt-based restriction, and preemption analysis.'},
                         {'title': 'The Hum — The Dumb Zoning Loophole Data Centers Are Using [00:00:45]',
                          'url': 'https://www.youtube.com/watch?v=0lMTulnVRLA&t=45s',
                          'relevance': 'Primary practitioner testimony on by-right industrial-zone '
                                       'approval and presumed-rejection permitting structure.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'k6pCU5MJQ8s',
                       'title': 'Southern Indiana town passes new zoning land requirements for data center',
                       'channel': 'WHAS11',
                       'author': 'WHAS11',
                       'text': 'Now with the new changes, land has to be rezoned as either a solar energy '
                               'district or a data center district.',
                       'tip': 'Now with the new changes, land has to be rezoned as either a solar energy '
                              'district or a data center district.',
                       'timestamp': 16,
                       'timestamp_seconds': 16,
                       'timestamp_label': '[00:00:16]',
                       'url': 'https://www.youtube.com/watch?v=k6pCU5MJQ8s&t=16s',
                       'markdown': '[00:00:16](https://www.youtube.com/watch?v=k6pCU5MJQ8s&t=16s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'k6pCU5MJQ8s',
                       'title': 'Southern Indiana town passes new zoning land requirements for data center',
                       'channel': 'WHAS11',
                       'author': 'WHAS11',
                       'text': 'Noise level limits are listed with a 1000 ft boundary distance from '
                               'residential properties.',
                       'tip': 'Noise level limits are listed with a 1000 ft boundary distance from '
                              'residential properties.',
                       'timestamp': 101,
                       'timestamp_seconds': 101,
                       'timestamp_label': '[00:01:41]',
                       'url': 'https://www.youtube.com/watch?v=k6pCU5MJQ8s&t=101s',
                       'markdown': '[00:01:41](https://www.youtube.com/watch?v=k6pCU5MJQ8s&t=101s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4vcm9lu4u-U',
                       'title': 'Native American Tribes, Law, and Planning',
                       'channel': 'PlanningWebcastSeries',
                       'author': 'PlanningWebcastSeries',
                       'text': 'They were not given sovereignty they already had it.',
                       'tip': 'They were not given sovereignty they already had it.',
                       'timestamp': 940,
                       'timestamp_seconds': 940,
                       'timestamp_label': '[00:15:40]',
                       'url': 'https://www.youtube.com/watch?v=4vcm9lu4u-U&t=940s',
                       'markdown': '[00:15:40](https://www.youtube.com/watch?v=4vcm9lu4u-U&t=940s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4vcm9lu4u-U',
                       'title': 'Native American Tribes, Law, and Planning',
                       'channel': 'PlanningWebcastSeries',
                       'author': 'PlanningWebcastSeries',
                       'text': 'So they refer to that as paper water the the legal right to use the water '
                               'versus wet water the actual water flowing through the tap.',
                       'tip': 'So they refer to that as paper water the the legal right to use the water '
                              'versus wet water the actual water flowing through the tap.',
                       'timestamp': 4757,
                       'timestamp_seconds': 4757,
                       'timestamp_label': '[01:19:17]',
                       'url': 'https://www.youtube.com/watch?v=4vcm9lu4u-U&t=4757s',
                       'markdown': '[01:19:17](https://www.youtube.com/watch?v=4vcm9lu4u-U&t=4757s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_vWE5Qk1rl4',
                       'title': 'What Does Unrestricted Land Mean? Off-Grid Zoning, RV Rules & Buying '
                                'Guide',
                       'channel': 'LandLimited - The Owner Finance Experts',
                       'author': 'LandLimited - The Owner Finance Experts',
                       'text': "When you see land advertised as unrestricted, that doesn't necessarily "
                               'mean there are no rules.',
                       'tip': "When you see land advertised as unrestricted, that doesn't necessarily mean "
                              'there are no rules.',
                       'timestamp': 19,
                       'timestamp_seconds': 19,
                       'timestamp_label': '[00:00:19]',
                       'url': 'https://www.youtube.com/watch?v=_vWE5Qk1rl4&t=19s',
                       'markdown': '[00:00:19](https://www.youtube.com/watch?v=_vWE5Qk1rl4&t=19s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_vWE5Qk1rl4',
                       'title': 'What Does Unrestricted Land Mean? Off-Grid Zoning, RV Rules & Buying '
                                'Guide',
                       'channel': 'LandLimited - The Owner Finance Experts',
                       'author': 'LandLimited - The Owner Finance Experts',
                       'text': 'Local zoning rules may affect building types, minimum lot sizes, setbacks, '
                               'and permitted uses.',
                       'tip': 'Local zoning rules may affect building types, minimum lot sizes, setbacks, '
                              'and permitted uses.',
                       'timestamp': 71,
                       'timestamp_seconds': 71,
                       'timestamp_label': '[00:01:11]',
                       'url': 'https://www.youtube.com/watch?v=_vWE5Qk1rl4&t=71s',
                       'markdown': '[00:01:11](https://www.youtube.com/watch?v=_vWE5Qk1rl4&t=71s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'NMKI2nfA-vI',
                       'title': 'Washington County approves one-year moratorium on data centers',
                       'channel': 'KNWA-FOX24',
                       'author': 'KNWA-FOX24',
                       'text': 'We cannot ban data centers, but what we can do is make sure that we put '
                               'rules in place to protect the residents of our county to protect their '
                               'utility bills and their water bills and protect their homes from noise.',
                       'tip': 'We cannot ban data centers, but what we can do is make sure that we put '
                              'rules in place to protect the residents of our county to protect their '
                              'utility bills and their water bills and protect their homes from noise.',
                       'timestamp': 114,
                       'timestamp_seconds': 114,
                       'timestamp_label': '[00:01:54]',
                       'url': 'https://www.youtube.com/watch?v=NMKI2nfA-vI&t=114s',
                       'markdown': '[00:01:54](https://www.youtube.com/watch?v=NMKI2nfA-vI&t=114s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'NMKI2nfA-vI',
                       'title': 'Washington County approves one-year moratorium on data centers',
                       'channel': 'KNWA-FOX24',
                       'author': 'KNWA-FOX24',
                       'text': 'As it currently stands, Washington County has 0 applications for data '
                               'centers.',
                       'tip': 'As it currently stands, Washington County has 0 applications for data '
                              'centers.',
                       'timestamp': 129,
                       'timestamp_seconds': 129,
                       'timestamp_label': '[00:02:09]',
                       'url': 'https://www.youtube.com/watch?v=NMKI2nfA-vI&t=129s',
                       'markdown': '[00:02:09](https://www.youtube.com/watch?v=NMKI2nfA-vI&t=129s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VaUDaA07DiM',
                       'title': 'Aurora residents push for moratorium after company plans to build data '
                                'center nearby',
                       'channel': 'CBS Colorado',
                       'author': 'CBS Colorado',
                       'text': "But any moratorium passed now wouldn't stop construction of Project "
                               'Trident.',
                       'tip': "But any moratorium passed now wouldn't stop construction of Project "
                              'Trident.',
                       'timestamp': 104,
                       'timestamp_seconds': 104,
                       'timestamp_label': '[00:01:44]',
                       'url': 'https://www.youtube.com/watch?v=VaUDaA07DiM&t=104s',
                       'markdown': '[00:01:44](https://www.youtube.com/watch?v=VaUDaA07DiM&t=104s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VaUDaA07DiM',
                       'title': 'Aurora residents push for moratorium after company plans to build data '
                                'center nearby',
                       'channel': 'CBS Colorado',
                       'author': 'CBS Colorado',
                       'text': "I'm not holding my breath until I get it in writing. We've been lied to "
                               'before.',
                       'tip': "I'm not holding my breath until I get it in writing. We've been lied to "
                              'before.',
                       'timestamp': 118,
                       'timestamp_seconds': 118,
                       'timestamp_label': '[00:01:58]',
                       'url': 'https://www.youtube.com/watch?v=VaUDaA07DiM&t=118s',
                       'markdown': '[00:01:58](https://www.youtube.com/watch?v=VaUDaA07DiM&t=118s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'by8MtKCdEd4',
                       'title': 'You Passed a Data Center Moratorium; Now What?!',
                       'channel': 'AI Now Institute',
                       'author': 'AI Now Institute',
                       'text': 'I encourage folks to read the actual text not just news coverage um since '
                               'it can be talked about in a bit of an imprecise way.',
                       'tip': 'I encourage folks to read the actual text not just news coverage um since '
                              'it can be talked about in a bit of an imprecise way.',
                       'timestamp': 762,
                       'timestamp_seconds': 762,
                       'timestamp_label': '[00:12:42]',
                       'url': 'https://www.youtube.com/watch?v=by8MtKCdEd4&t=762s',
                       'markdown': '[00:12:42](https://www.youtube.com/watch?v=by8MtKCdEd4&t=762s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'by8MtKCdEd4',
                       'title': 'You Passed a Data Center Moratorium; Now What?!',
                       'channel': 'AI Now Institute',
                       'author': 'AI Now Institute',
                       'text': 'So recently we now have 34 municipalities banning data centers in New '
                               'Jersey.',
                       'tip': 'So recently we now have 34 municipalities banning data centers in New '
                              'Jersey.',
                       'timestamp': 2760,
                       'timestamp_seconds': 2760,
                       'timestamp_label': '[00:46:00]',
                       'url': 'https://www.youtube.com/watch?v=by8MtKCdEd4&t=2760s',
                       'markdown': '[00:46:00](https://www.youtube.com/watch?v=by8MtKCdEd4&t=2760s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'z4BiRggJIXg',
                       'title': 'Why Some Communities Are Pausing or Restricting New Data Centers',
                       'channel': 'Digital Infrastructures Explained',
                       'author': 'Digital Infrastructures Explained',
                       'text': 'So, in Fairfax, 200 ft is where the building may stand.',
                       'tip': 'So, in Fairfax, 200 ft is where the building may stand.',
                       'timestamp': 571,
                       'timestamp_seconds': 571,
                       'timestamp_label': '[00:09:31]',
                       'url': 'https://www.youtube.com/watch?v=z4BiRggJIXg&t=571s',
                       'markdown': '[00:09:31](https://www.youtube.com/watch?v=z4BiRggJIXg&t=571s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'z4BiRggJIXg',
                       'title': 'Why Some Communities Are Pausing or Restricting New Data Centers',
                       'channel': 'Digital Infrastructures Explained',
                       'author': 'Digital Infrastructures Explained',
                       'text': 'Zoning regulates the building and the land, not the computing inside.',
                       'tip': 'Zoning regulates the building and the land, not the computing inside.',
                       'timestamp': 1096,
                       'timestamp_seconds': 1096,
                       'timestamp_label': '[00:18:16]',
                       'url': 'https://www.youtube.com/watch?v=z4BiRggJIXg&t=1096s',
                       'markdown': '[00:18:16](https://www.youtube.com/watch?v=z4BiRggJIXg&t=1096s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Q6VtfP8W5XA',
                       'title': 'Bans, Moratoriums, Zoning: How to Stop or Limit Data Center Development',
                       'channel': 'AI Now Institute',
                       'author': 'AI Now Institute',
                       'text': 'We encourage independent review by experts with decision-making authority, '
                               'not companies grading their own homework.',
                       'tip': 'We encourage independent review by experts with decision-making authority, '
                              'not companies grading their own homework.',
                       'timestamp': 938,
                       'timestamp_seconds': 938,
                       'timestamp_label': '[00:15:38]',
                       'url': 'https://www.youtube.com/watch?v=Q6VtfP8W5XA&t=938s',
                       'markdown': '[00:15:38](https://www.youtube.com/watch?v=Q6VtfP8W5XA&t=938s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Q6VtfP8W5XA',
                       'title': 'Bans, Moratoriums, Zoning: How to Stop or Limit Data Center Development',
                       'channel': 'AI Now Institute',
                       'author': 'AI Now Institute',
                       'text': "The problem with that is you end up if Michael's not there, what do we do, "
                               'right?',
                       'tip': "The problem with that is you end up if Michael's not there, what do we do, "
                              'right?',
                       'timestamp': 2645,
                       'timestamp_seconds': 2645,
                       'timestamp_label': '[00:44:05]',
                       'url': 'https://www.youtube.com/watch?v=Q6VtfP8W5XA&t=2645s',
                       'markdown': '[00:44:05](https://www.youtube.com/watch?v=Q6VtfP8W5XA&t=2645s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bBH3qsAA3Ks',
                       'title': 'Aurora neighbors hope new data center moratorium passes city council',
                       'channel': 'CBS Colorado',
                       'author': 'CBS Colorado',
                       'text': 'They tried to put trees in between the block off some of the noise, but it '
                               "really didn't work.",
                       'tip': 'They tried to put trees in between the block off some of the noise, but it '
                              "really didn't work.",
                       'timestamp': 29,
                       'timestamp_seconds': 29,
                       'timestamp_label': '[00:00:29]',
                       'url': 'https://www.youtube.com/watch?v=bBH3qsAA3Ks&t=29s',
                       'markdown': '[00:00:29](https://www.youtube.com/watch?v=bBH3qsAA3Ks&t=29s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mM4uwxjo5Ag',
                       'title': 'Public hearing scheduled over Richmond County data center noise concerns '
                                '| WSOC-TV',
                       'channel': 'WSOCTV9',
                       'author': 'WSOCTV9',
                       'text': 'Once this Amazon data center complex gets up and running here in Richmond '
                               'County, it will house 588 diesel-powered generators.',
                       'tip': 'Once this Amazon data center complex gets up and running here in Richmond '
                              'County, it will house 588 diesel-powered generators.',
                       'timestamp': 14,
                       'timestamp_seconds': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=mM4uwxjo5Ag&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=mM4uwxjo5Ag&t=14s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9Gptw3B5Od4',
                       'title': 'Aurora shoots down data center moratorium proposal',
                       'channel': 'Denver7',
                       'author': 'Denver7',
                       'text': 'Last month Broomfield city leaders unanimously voted to halt development '
                               'for any data center using 10 megawatts of power or more.',
                       'tip': 'Last month Broomfield city leaders unanimously voted to halt development '
                              'for any data center using 10 megawatts of power or more.',
                       'timestamp': 159,
                       'timestamp_seconds': 159,
                       'timestamp_label': '[00:02:39]',
                       'url': 'https://www.youtube.com/watch?v=9Gptw3B5Od4&t=159s',
                       'markdown': '[00:02:39](https://www.youtube.com/watch?v=9Gptw3B5Od4&t=159s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0lMTulnVRLA',
                       'title': 'The Dumb Zoning Loophole Data Centers Are Using',
                       'channel': 'The Hum',
                       'author': 'The Hum',
                       'text': 'You can set it up so that a data center is presumed rejected unless it '
                               'abides by the accountability metrics that are put in through a permitting '
                               'process.',
                       'tip': 'You can set it up so that a data center is presumed rejected unless it '
                              'abides by the accountability metrics that are put in through a permitting '
                              'process.',
                       'timestamp': 45,
                       'timestamp_seconds': 45,
                       'timestamp_label': '[00:00:45]',
                       'url': 'https://www.youtube.com/watch?v=0lMTulnVRLA&t=45s',
                       'markdown': '[00:00:45](https://www.youtube.com/watch?v=0lMTulnVRLA&t=45s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KiIvVZuT7-g',
                       'title': 'Living Near High Voltage Power Lines - Should You Be Worried?',
                       'channel': 'Relocating to Raleigh | Raleigh Real Estate',
                       'author': 'Relocating to Raleigh | Raleigh Real Estate',
                       'text': 'A 9% reduction could easily mean a loss of $35,000 to $45,000.',
                       'tip': 'A 9% reduction could easily mean a loss of $35,000 to $45,000.',
                       'timestamp': 292,
                       'timestamp_seconds': 292,
                       'timestamp_label': '[00:04:52]',
                       'url': 'https://www.youtube.com/watch?v=KiIvVZuT7-g&t=292s',
                       'markdown': '[00:04:52](https://www.youtube.com/watch?v=KiIvVZuT7-g&t=292s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aTxnjEHyyfI',
                       'title': 'Why are there substations? Why are there high voltage transmission lines? '
                                'What do transformers do?',
                       'channel': 'Reusefull',
                       'author': 'Reusefull',
                       'text': 'This particular Transformer is able to take about 60 million Watts worth '
                               'of power off of the lines and deliver it locally.',
                       'tip': 'This particular Transformer is able to take about 60 million Watts worth of '
                              'power off of the lines and deliver it locally.',
                       'timestamp': 61,
                       'timestamp_seconds': 61,
                       'timestamp_label': '[00:01:01]',
                       'url': 'https://www.youtube.com/watch?v=aTxnjEHyyfI&t=61s',
                       'markdown': '[00:01:01](https://www.youtube.com/watch?v=aTxnjEHyyfI&t=61s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'pDpIoeWDjuM',
                       'title': 'Substations: Basic Principles | Circuit Breakers | Disconnectors | Relays '
                                '| CTs & VTs | Arresters',
                       'channel': 'Visual Electric',
                       'author': 'Visual Electric',
                       'text': 'Now the most expensive and largest asset inside the substation is the '
                               'transformer.',
                       'tip': 'Now the most expensive and largest asset inside the substation is the '
                              'transformer.',
                       'timestamp': 206,
                       'timestamp_seconds': 206,
                       'timestamp_label': '[00:03:26]',
                       'url': 'https://www.youtube.com/watch?v=pDpIoeWDjuM&t=206s',
                       'markdown': '[00:03:26](https://www.youtube.com/watch?v=pDpIoeWDjuM&t=206s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4UYNs__rhWI',
                       'title': 'Electricity 101: Substations & Transmission Lines (Episode 3)',
                       'channel': 'OPPD - Omaha Public Power District',
                       'author': 'OPPD - Omaha Public Power District',
                       'text': 'Once electricity is generated in the power plant, we use transformers in '
                               'substations to boost the voltage of electricity for the transmission lines '
                               'that leave the substation.',
                       'tip': 'Once electricity is generated in the power plant, we use transformers in '
                              'substations to boost the voltage of electricity for the transmission lines '
                              'that leave the substation.',
                       'timestamp': 16,
                       'timestamp_seconds': 16,
                       'timestamp_label': '[00:00:16]',
                       'url': 'https://www.youtube.com/watch?v=4UYNs__rhWI&t=16s',
                       'markdown': '[00:00:16](https://www.youtube.com/watch?v=4UYNs__rhWI&t=16s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'}]}
