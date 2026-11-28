from __future__ import annotations

CHAPTER_5 = {'id': 'Q5',
 'chapter_id': 'Q5',
 'chapter_number': 5,
 'question_number': 5,
 'slug': 'section-106-rewrite-sovereign-data-tribal-economic-power',
 'question_prompt': 'How do tribes keep legal and digital control when outside AI, energy, and permitting '
                    'interests arrive — in federal law, in council chambers, and over their own data?',
 'kicker': 'Q5 / THE BIG MONEY PLAYBOOKS',
 'title': 'Section 106 Rewrite, Sovereign Data, and Tribal Economic Power',
 'subtitle': 'Permitting legislation moving from the Senate to the House Rules Committee, Section 17 '
             'corporations and non-gaming tribal revenue, the Tribal Supreme Court Project and federal '
             'Indian law, data sovereignty and private cloud builds from Wikwemikong to enterprise '
             'sovereign architecture, AI data centers on Indigenous lands, and expiring clean energy tax '
             'credits',
 'layout_template': 'case_study',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one thing: the consultation law that gates projects on '
                      'tribal land is being rewritten while hyperscale compute hunts for acreage, water, '
                      "and fast permits. Tribal Energy Resource LLC tracks the Senate's 73-25 procedural "
                      'vote and the later 62-33 passage, noting two provisions tribes fought hardest were '
                      "dropped but much of the rest remains. Congress in Context reports Thune's "
                      "4-and-1/2-year EIS complaint and Markey's 17 proposed centers across 17,000 acres. "
                      'Organizers counter with hard wins: 69-plus canceled projects and $165 billion of '
                      'withdrawn investment. Open Sovereignty Lab and Swinomish practitioners disagree on '
                      'cloud posture, while Chappabitty refuses to call Section 17 superior to an LLC. '
                      '[Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:00] [G20 Interfaith — vKL16CLe02E '
                      '@ 00:38:11] [Congress in Context — QynJvN7dgOk @ 00:08:27]',
 'key_metrics': [{'label': 'Senate procedural vote on the Section 106 rewrite',
                  'metric': 'Senate procedural vote on the Section 106 rewrite',
                  'value': '73 to 25',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Tribal Energy Resource LLC reports the Monday evening Senate vote to take up '
                             'the permitting bill rewriting section 106 of the National Historic '
                             'Preservation Act',
                  'source': '[Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:00]'},
                 {'label': 'Hyperscale investment withdrawn after organizing',
                  'metric': 'Hyperscale investment withdrawn after organizing',
                  'value': 'over $165 billion',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Crystal Two Bulls of Honor the Earth states investments withdrawn from '
                             'hyperscale data centers alongside 69-plus canceled projects',
                  'source': '[G20 Interfaith — vKL16CLe02E @ 00:38:11]'},
                 {'label': 'Proposed data centers on or next to tribal lands',
                  'metric': 'Proposed data centers on or next to tribal lands',
                  'value': 'over a 100',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jennifer Fairbanks of Native Organizers Alliance opens the webinar with the '
                             'count of proposed facilities sited on or adjacent to tribal lands',
                  'source': '[Native Organizers Alliance — 69LpmkDhLIE @ 00:00:54]'},
                 {'label': 'Sovereign stack achievable without US hyperscalers',
                  'metric': 'Sovereign stack achievable without US hyperscalers',
                  'value': 'about 60%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Michael Winerson of the European Data Centre Association describes his own '
                             "build test using OVH, Odoo and New Zealand's Xero before mail and "
                             'calendaring forced him to Exchange',
                  'source': '[Data Centre Magazine — hs8nr5YhJwc @ 00:04:07]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['The consensus starts with timing, not ideology. Tribal Energy Resource LLC '
                              'reported that on Monday evening the Senate voted 73 to 25 to take up the '
                              'permitting bill that would rewrite section 106 of the National Historic '
                              'Preservation Act, the law requiring federal agencies to consult tribal '
                              'nations before approving projects affecting historic, cultural, and sacred '
                              'places [Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:00]. The same shop '
                              'stressed the vote was procedural, that it does not pass the bill but clears '
                              'the first 60 vote hurdle, and that the rewrite is still inside [Tribal '
                              'Energy Resource LLC — lSZ08TKLDr8 @ 00:00:20]. A weekend substitute dropped '
                              'two provisions tribes opposed most strongly, a federal definition of a '
                              'sacred place and a federal takeover of tribal preservation offices, yet the '
                              "operator's blunt read was that much of the rest remains, and that if a "
                              'tribal office misses a deadline the agency could consult the Preservation '
                              'Council instead [Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:38]. Days '
                              'later the Senate passed BAJA on November 19th, 62-33, sending it to a House '
                              'Rules Committee meeting Monday, November 30th at 400 p.m. Eastern in room '
                              'H313 of the capital [Tribal Energy Resource LLC — whAIeKfThLI @ 00:00:00].',
                              'Second point of agreement: the rewrite is being driven by compute, and the '
                              "speakers name it. Congress in Context relayed Thune's argument that an EIS "
                              'takes 4 and 1/2 years and that 4 and 1/2 years is an eternity in the '
                              'financial world [Congress in Context — REhNSscziyo @ 00:07:43], then '
                              'flagged that under BAJA these fast passes would allow large-scale projects '
                              'like massive AI data centers and new pipelines to avoid site-specific '
                              'environmental analysis almost entirely, with Section 106 tribal '
                              'consultation altered so agencies get unilateral authority [Congress in '
                              "Context — REhNSscziyo @ 00:09:05]. The same channel logged Markey's "
                              'opposition: 17 proposed centers across 17,000 acres, a bypass of NEPA and '
                              'the Clean Water Act, 189,000 MW of new gas plants proposed in one year to '
                              'power them, and consumer savings of only $4 to $6 a month by 2040 [Congress '
                              'in Context — QynJvN7dgOk @ 00:08:27]. Jennifer Fairbanks put the tribal '
                              'exposure number on the table at the top of the Native Organizers Alliance '
                              'webinar: over a 100 data centers proposed on or next to tribal lands '
                              '[Native Organizers Alliance — 69LpmkDhLIE @ 00:00:54].',
                              'Third, every practitioner treats sovereignty as an architecture and '
                              'governance decision rather than a slogan. Mark Anderson of Equinix argued '
                              'sovereignty is less about just a compliance issue but increasingly an IT '
                              'architecture decision, reduced to three diagnostic questions — where data '
                              'lives, who can access and operate it, and where traffic goes — summarized '
                              'as control plus proof [Equinix — 6ayZrdZYZxM @ 00:03:38] [Equinix — '
                              '6ayZrdZYZxM @ 00:04:02]. Matt Tibbe of OVH Cloud framed the same thing as '
                              'four key questions: where data resides, who controls it, who can handle it, '
                              'and what it is used for, including training AI [Data Centre Magazine — '
                              'hs8nr5YhJwc @ 00:13:59]. Dennis Chappabitty supplied the governance half, '
                              'refusing to say a Section 17 corporation beats an LLC or a tribally '
                              'chartered corporation and insisting there is no magic to selecting the form '
                              'of business, because the Harvard project in some 30 years of study has '
                              'shown you really cannot have an environment conducive to economic progress '
                              'without a stable government [Dennis Chappabitty — -Xyx_pIplTQ @ 00:02:11] '
                              '[Dennis Chappabitty — -Xyx_pIplTQ @ 00:04:12].'],
               'table': {'caption': 'Baseline prerequisites the practitioners agree on before any siting, '
                                    'consultation, or hosting decision [Open Sovereignty Lab — iXmwsfkahl8 '
                                    '@ 00:27:38]',
                         'headers': ['Prerequisite',
                                     'What the speaker actually prescribes',
                                     'Stated stake or number',
                                     'Expert Source'],
                         'rows': [['Know the procedural clock before the floor acts',
                                   'Read Title 3 now rather than after the vote, because rules committee '
                                   'only sets debate terms',
                                   'Senate passed BAJA November 19th, 62-33; Rules Committee meets Monday, '
                                   'November 30th',
                                   '[Tribal Energy Resource LLC — whAIeKfThLI @ 00:00:00]'],
                                  ['Treat procedural wins as unfinished business',
                                   'Track that a cloture-style vote does not pass a bill while the rewrite '
                                   'stays inside the text',
                                   'Vote of 73 to 25 cleared the first 60 vote hurdle only',
                                   '[Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:20]'],
                                  ['Early engagement beats litigation posture',
                                   'Developers and agencies engage tribal nations early as the surest '
                                   'schedule protection available',
                                   'Framed as the surest way to keep a project on schedule',
                                   '[Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:01:36]'],
                                  ['Inventory the digital estate before buying controls',
                                   'Classify six categories spanning enrollment, health, culture and '
                                   'language, finance, geospatial, and court data',
                                   'Four steps, roughly four pages of worksheets per data set',
                                   '[Open Sovereignty Lab — iXmwsfkahl8 @ 00:29:09]'],
                                  ['Right-size compute to actual tribal workload',
                                   'Reject hyperscale framing because the workload profile does not match '
                                   'the pitch',
                                   'Typical tribe needs something more along the lines of a server room',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:22:09]'],
                                  ['Stable governance precedes capital formation',
                                   'Build capacity, purpose, and due diligence before choosing Section 17, '
                                   'LLC, or chartered corporation',
                                   'Harvard project in some 30 years of study found no progress without '
                                   'stable government',
                                   '[Dennis Chappabitty — -Xyx_pIplTQ @ 00:04:12]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["The street mechanics begin with the developer's approach sequence, and Zam "
                              'Dashields named it precisely: pitch solar, get leadership to sign an NDA, '
                              'then pivot to a hyperscale data center, which makes elected leaders '
                              'answerable to the contract and not the community [Native Organizers '
                              'Alliance — 69LpmkDhLIE @ 00:33:05]. His counter-moves are mechanical — ask '
                              'whether an agreement includes an NDA and who it binds, and push for a task '
                              'force before a vote [Native Organizers Alliance — 69LpmkDhLIE @ 00:38:37]. '
                              'He also supplied the jobs reality check from Rapid City, South Dakota, '
                              'where 1500 jobs were promised and only three continued post construction, '
                              'while the South Dakota legislature rejected a one-year moratorium that '
                              'March [Native Organizers Alliance — 69LpmkDhLIE @ 00:33:45]. Shaye Anna '
                              'Morgan quantified one live proposal, Project Emerald in Kiowa, Oklahoma, at '
                              '1.4 gigawatts, which she translated on the record as over a million homes '
                              "of power [G20 Interfaith — vKL16CLe02E @ 00:16:16]. Ashley Noka Lidka's "
                              'prescription is a tribal technological assessment, plus unlikely alliances '
                              'with ranchers, farmers, and oil producers [G20 Interfaith — vKL16CLe02E @ '
                              '00:31:33] [G20 Interfaith — vKL16CLe02E @ 00:22:40].',
                              'On the hosting side, Rusty Pickens runs a four-step classification engine '
                              'and prices it in effort, not dollars. Each data set gets rated high, '
                              'medium, or low on sovereignty significance and exposure risk, plotted on a '
                              'matrix whose four quadrants put high/high at Tier One sovereign, followed '
                              'by Tier Two sensitive, Tier Three confidential, and Tier Four public [Open '
                              'Sovereignty Lab — iXmwsfkahl8 @ 00:35:26] [Open Sovereignty Lab — '
                              'iXmwsfkahl8 @ 00:39:42]. His explicit cost warning is that you cannot make '
                              'everything tier one because it is going to be expensive and way overkill '
                              '[Open Sovereignty Lab — iXmwsfkahl8 @ 00:41:32]. Step two is five '
                              'assessment questions covering encryption at rest and in transit, who holds '
                              'the keys, role-based access and least privilege, whether any contract lets '
                              'the vendor train AI on your data, and exit speed and format; his worked '
                              'Tier One enrollment example produced four gaps and only one good audit '
                              'result from those five questions [Open Sovereignty Lab — iXmwsfkahl8 @ '
                              '00:50:27]. He sequences remediation now, soon, and later on an 80/20 rule '
                              'where 20% of effort yields 80% of impact, with encryption cited as a '
                              '10-minute do-first [Open Sovereignty Lab — iXmwsfkahl8 @ 01:11:41] [Open '
                              'Sovereignty Lab — iXmwsfkahl8 @ 01:15:15].',
                              'The physical builds on the other end of the spectrum are small, local, and '
                              'deliberately disconnected. Wikwemikong first amalgamated everything into a '
                              'cloud and modernized, then realized it needed a safe storage place, and '
                              'decided to go with a micro data center — a fireproof standalone mini data '
                              'center sitting in the woods, driven by climate change and forest fires '
                              'encroaching on their territory [WION — r1SdD6pmwI0 @ 00:01:15] [WION — '
                              'r1SdD6pmwI0 @ 00:00:45]. Automated drone nests mounted on rooftops launch '
                              'on their own and stream real-time video to a local command room, monitoring '
                              'the community almost 24 hours a day, and membership that initially felt '
                              'watched now asks whether they could get more [WION — r1SdD6pmwI0 @ '
                              '00:02:08]. Because the hardware is DJI, they cut the cord: the surveillance '
                              'network is air-gapped with zero connection to the open internet, keeping '
                              'every byte on local hard drives inside the building, which also blocks AI '
                              'scraping of the language archive [WION — r1SdD6pmwI0 @ 00:02:41]. Swinomish '
                              'ran the same logic at government scale, completely opting out of '
                              'cloud-based products — zero — and building its own server rooms with '
                              'on-site backup and generators [Native Organizers Alliance — 69LpmkDhLIE @ '
                              '00:31:23].'],
               'table': {'caption': 'Execution mechanics, structures, and unit numbers as the speakers '
                                    'stated them [Open Sovereignty Lab — iXmwsfkahl8 @ 00:43:39]',
                         'headers': ['Mechanic or structure',
                                     'Execution detail taught',
                                     'Number or term spoken',
                                     'Expert Source'],
                         'rows': [['Developer NDA pivot and the counter-ask',
                                   'Pitch arrives as solar, NDA gets signed, then the project becomes '
                                   'hyperscale compute',
                                   'NDA makes elected leaders answerable to the contract and not the '
                                   'community',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:05]'],
                                  ['Jobs-promise verification before any vote',
                                   'Compare construction-phase headcount promises against permanent '
                                   'operating headcount',
                                   '1500 jobs promised, only three continued post construction in Rapid '
                                   'City',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:45]'],
                                  ['Load translation into household equivalents',
                                   'Convert the announced interconnect request into community-legible '
                                   'power demand',
                                   'Project Emerald at 1.4 gigawatts described as over a million homes of '
                                   'power',
                                   '[G20 Interfaith — vKL16CLe02E @ 00:16:16]'],
                                  ['Tier One gap audit on a single data set',
                                   'Run five assessment questions against enrollment data and count '
                                   'surfaced gaps',
                                   'Five questions produced four gaps and only one good audit result',
                                   '[Open Sovereignty Lab — iXmwsfkahl8 @ 00:50:27]'],
                                  ['Air-gapped micro data center with drone nests',
                                   'Local hard drives inside the building, zero connection to the open '
                                   'internet, rooftop launch pads',
                                   'Drones monitoring the community almost 24 hours a day',
                                   '[WION — r1SdD6pmwI0 @ 00:02:08]'],
                                  ['Sovereign stack substitution test by an operator',
                                   'Swap commercial SaaS for jurisdictional alternatives and record where '
                                   'substitution fails',
                                   'About 60% achievable with OVH, Odoo and Xero before mail forced '
                                   'Exchange',
                                   '[Data Centre Magazine — hs8nr5YhJwc @ 00:04:07]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the operators do first, in their own words',
                           'body': 'These are the moves the speakers said they actually execute, not '
                                   'aspirations: encryption toggles inside ten minutes, written vendor '
                                   'answers, and a refusal to over-build tiers [Open Sovereignty Lab — '
                                   'iXmwsfkahl8 @ 01:15:15] [Open Sovereignty Lab — iXmwsfkahl8 @ '
                                   '01:08:35].',
                           'items': ['Flip encryption and key management first because it is the '
                                     'low-effort, high-impact item described as a 10-minute change, then '
                                     'clean up admin rights and speed offboarding so a casino worker '
                                     'leaving Friday cannot log in Saturday [Open Sovereignty Lab — '
                                     'iXmwsfkahl8 @ 01:15:15].',
                                     'Demand written answers to the five vendor interrogation questions on '
                                     'key location, compelled use without notice, AI-training clause '
                                     'removal, termination return format, and sub-processors; a refusal to '
                                     'answer in writing tells you everything you need to know about their '
                                     'values [Open Sovereignty Lab — iXmwsfkahl8 @ 01:08:35].',
                                     'Put due dates on every soon item at the next renewal cycle, because '
                                     "if we don't have due dates on it, it's just a wish list [Open "
                                     'Sovereignty Lab — iXmwsfkahl8 @ 01:12:55].',
                                     'Keep a disaster-recovery and backup strategy you can ramp quickly, '
                                     'since India-China tensions once forced an overnight technology '
                                     'change for an operator with heavy committed investment in American '
                                     'tech [Data Centre Magazine — hs8nr5YhJwc @ 00:09:29].']},
               'sop_steps': [{'step': 1,
                              'title': 'Classify the digital estate into tiers',
                              'action': 'Inventory every data set across the six categories, then rate '
                                        'sovereignty significance and exposure risk high, medium, or low.',
                              'detail': 'Plot each set on the matrix where high/high lands at Tier One '
                                        'sovereign, and apply the Seven Generations Test while refusing to '
                                        'make everything tier one because it is going to be expensive and '
                                        'way overkill [Open Sovereignty Lab — iXmwsfkahl8 @ 00:41:32].'},
                             {'step': 2,
                              'title': 'Audit the as-is state with five questions',
                              'action': 'Test encryption at rest and in transit, key custody, role-based '
                                        'access and least privilege, AI-training contract language, and '
                                        'exit speed and format.',
                              'detail': 'Working five questions against one Tier One enrollment data set '
                                        'surfaced four gaps and only one good audit result, which becomes '
                                        'the remediation backlog [Open Sovereignty Lab — iXmwsfkahl8 @ '
                                        '00:50:27].'},
                             {'step': 3,
                              'title': 'Set the target architecture and jurisdiction',
                              'action': 'Decide where infrastructure physically sits, who operates it, and '
                                        'how traffic is routed before signing any hosting agreement.',
                              'detail': 'Place infrastructure in the right jurisdiction with private '
                                        "interconnection and cloud-adjacent data, because it's not enough "
                                        'to say that we intend to keep traffic local [Equinix — '
                                        '6ayZrdZYZxM @ 00:04:25].'},
                             {'step': 4,
                              'title': 'Interrogate the siting pitch before the council vote',
                              'action': 'Ask whether the agreement includes an NDA and exactly who it '
                                        'binds, then stand up a task force rather than voting on a '
                                        "developer's calendar.",
                              'detail': 'The pattern runs solar pitch, then NDA, then hyperscale pivot, '
                                        'which makes elected leaders answerable to the contract and not '
                                        'the community [Native Organizers Alliance — 69LpmkDhLIE @ '
                                        '00:33:05]. [Open Sovereignty Lab — iXmwsfkahl8 @ 01:08:35]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in the whole field is whether a tribe should host '
                              'compute at all or simply build its own small stack. Zam Dashields, who '
                              "spent 18 months running Microsoft's global indigenous program office after "
                              'joining in 2023 and served as planning director at Samish Indian Nation and '
                              'planning and community development director at Swinomish, puts the '
                              'technical case bluntly: "the typical tribe does not need data center '
                              'quantity of compute power they need something that is more along the lines '
                              'of a server room" [Native Organizers Alliance — 69LpmkDhLIE @ 00:22:09]. '
                              'Ashley Noka Lidka of the Absentee Shawnee Department of Sovereignty and '
                              'Self-Determination goes further and calls hyperscale data centers "anathema '
                              'to data sovereignty" [G20 Interfaith — vKL16CLe02E @ 00:29:16], '
                              'recommending instead a tribal technological assessment before anything is '
                              'signed [G20 Interfaith — vKL16CLe02E @ 00:31:33]. Against that, Rusty '
                              'Pickens of Open Sovereignty Lab, a Chickasaw-owned small business [Open '
                              'Sovereignty Lab — iXmwsfkahl8 @ 01:24:06], does not argue for or against '
                              'hosting at all; he argues for classification first, insisting "We can\'t '
                              'make everything tier one" [Open Sovereignty Lab — iXmwsfkahl8 @ 00:41:32] '
                              'because over-tiering everything "is going to be expensive and it\'s going '
                              'to be way overkill" [Open Sovereignty Lab — iXmwsfkahl8 @ 00:41:32]. '
                              'Crystal Two Bulls of Honor the Earth, organizing "a little over a year" on '
                              'this, rejects the framing that any of it is settled: "I just want to push '
                              'back and say this is absolutely not inevitable" [G20 Interfaith — '
                              'vKL16CLe02E @ 00:32:50]. [Native Organizers Alliance — 69LpmkDhLIE @ '
                              '00:03:15]',
                              "Even inside a single practitioner's resume the playbooks diverge by tribe. "
                              'Dashields describes Samish as tech-forward and risk-tolerant, fully '
                              'cloud-based, but with custom Microsoft agreements negotiated to preserve '
                              'sovereignty and a weekly full digital records copy exchanged with the '
                              'Washington State archive in Eastern Washington [Native Organizers Alliance '
                              '— 69LpmkDhLIE @ 00:30:21]. Swinomish, where he also worked, went the '
                              'opposite direction and "completely opted out of cloud-based products. '
                              'Zero," building its own server rooms with on-site backup and generators '
                              '[Native Organizers Alliance — 69LpmkDhLIE @ 00:31:23]. Wikwemikong in '
                              'northern Ontario landed on a third pattern: they first amalgamated '
                              'everything into a cloud and modernized, then concluded they needed a safe '
                              'storage place, and "that\'s why we decided to go with a micro data center" '
                              '[WION — r1SdD6pmwI0 @ 00:01:15], fireproof and standing in the woods '
                              'because "They do not trust tech companies with their data" [WION — '
                              "r1SdD6pmwI0 @ 00:00:45]. Pickens' architecture family one is the same "
                              'instinct expressed as a control: a tribally owned server on tribally owned '
                              'land inside tribal boundaries, so the question of whose law applies has one '
                              'answer [Open Sovereignty Lab — iXmwsfkahl8 @ 00:53:29]. Mark Anderson of '
                              'Equinix frames the identical decision for enterprises as placing '
                              'infrastructure in the right jurisdiction, with private interconnection to '
                              'complementary services [Equinix — 6ayZrdZYZxM @ 00:04:25].',
                              'Cost is the other live fight. Matt Tibbe of OVH Cloud argues sovereignty '
                              'should carry no premium, pointing to OVH being sovereign by design since '
                              '2003 at no extra cost [Data Centre Magazine — hs8nr5YhJwc @ 00:28:02], '
                              'while Yash answers directly, "I would disagree a little bit... it does come '
                              'at a cost" [Data Centre Magazine — hs8nr5YhJwc @ 00:28:19]. Martin Hoskin '
                              'of Red Hat supplies the market evidence that all US hyperscalers except '
                              'Oracle "charge more for their sovereign brand services and for their '
                              'standard commercial services" [Data Centre Magazine — hs8nr5YhJwc @ '
                              '00:29:39], and insists the real differentiator is "legal jurisdiction over '
                              'the data" [Data Centre Magazine — hs8nr5YhJwc @ 00:35:06]. Michael Winerson '
                              'of the European Data Centre Association squares it with a market analogy '
                              'and warns his "biggest fear" is over-definition by regulators [Data Centre '
                              'Magazine — hs8nr5YhJwc @ 00:32:00]. On the entity side Dennis Chappabitty '
                              'declines to crown a winner, refusing to say a section 17 corporation beats '
                              'an LLC or a tribally chartered corporation and holding that "there\'s no '
                              'magic to selecting the form of business" [Dennis Chappabitty — -Xyx_pIplTQ '
                              '@ 00:02:11]; what matters is the Harvard Project finding across "some 30 '
                              'years of study" that there is no environment conducive to economic progress '
                              'without stable government [Dennis Chappabitty — -Xyx_pIplTQ @ 00:04:12].'],
               'table': {'caption': 'Side-by-side playbooks as the speakers themselves described them '
                                    '[Native Organizers Alliance — 69LpmkDhLIE @ 00:31:23] [Data Centre '
                                    'Magazine — hs8nr5YhJwc @ 00:28:19]',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Scale of compute a tribe actually needs',
                                   'Something more along the lines of a server room, not data center '
                                   'quantity',
                                   'Hyperscale hosting treated as anathema to data sovereignty itself',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:22:09]'],
                                  ['Cloud posture across two tribes one planner served',
                                   'Samish stayed cloud-based with custom agreements preserving '
                                   'sovereignty',
                                   'Swinomish completely opted out of cloud-based products, zero, own '
                                   'server rooms',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:31:23]'],
                                  ['Price of sovereign service tiers',
                                   'Tibbe: OVH sovereign by design since 2003, at no extra cost',
                                   'Yash disagrees a little bit, saying it does come at a cost',
                                   '[Data Centre Magazine — hs8nr5YhJwc @ 00:28:19]'],
                                  ['What actually proves sovereignty in architecture',
                                   'Hoskin: legal jurisdiction over the data is the real differentiator',
                                   'Anderson: sovereignty is control plus proof across data, operations, '
                                   'network',
                                   '[Equinix — 6ayZrdZYZxM @ 00:04:02]'],
                                  ['Business entity form for tribal enterprise',
                                   'Section 17 corporations set up by Congress during the New Deal',
                                   'No magic in form; stable government decides whether progress happens',
                                   '[Dennis Chappabitty — -Xyx_pIplTQ @ 00:02:11]'],
                                  ['How to treat an exposed digital estate first',
                                   'Classify and tier, because you cannot make everything tier one',
                                   'Air-gap the master files so crawlers never touch the archive',
                                   '[WION — r1SdD6pmwI0 @ 00:04:07]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The trap practitioners name most often is the signature that arrives before '
                              'the facts. Dashields describes a repeating developer pattern: pitch solar, '
                              'get leadership to sign an NDA, then pivot to a hyperscale data center, with '
                              'the NDA leaving elected leaders "answerable to the contract and not the '
                              'community" [Native Organizers Alliance — 69LpmkDhLIE @ 00:33:05]. The jobs '
                              'math he cites from Rapid City, South Dakota is the economics check: "1500 '
                              'jobs promised only three continued post construction," and the South Dakota '
                              'legislature rejected a one-year moratorium that March [Native Organizers '
                              'Alliance — 69LpmkDhLIE @ 00:33:45]. Seminole Nation of Oklahoma banned data '
                              'centers outright after its chief was asked to sign an NDA [Native '
                              'Organizers Alliance — 69LpmkDhLIE @ 00:36:51]. Shaye Anna Morgan of Stop '
                              'Data Colonialism adds the parallel trap in the sustainability language '
                              'around Project Emerald in Kiowa, Oklahoma, a 1.4 gigawatt build described '
                              'as "over a million homes of power" [G20 Interfaith — vKL16CLe02E @ '
                              '00:16:16], noting "They\'re not actually putting water back into the '
                              "environment because once the water that they consume is consumed, it's "
                              'polluted forever" [G20 Interfaith — vKL16CLe02E @ 00:18:44]. Lidka calls '
                              'the water-positive claim flatly untrue [G20 Interfaith — vKL16CLe02E @ '
                              '00:29:00].',
                              "The second failure mode is believing a vendor's technical label. Dr. Alexis "
                              'Archambault, Braveheart hydrologist since August 2024, warns the '
                              'closed-loop name "is a bit misleading" and that "closed loop systems do '
                              'actually in fact require water and a lot of it" [Native Organizers Alliance '
                              '— 69LpmkDhLIE @ 00:51:19], with the open second heat-exchanger loop '
                              'responsible for data centers consuming 60% of the water they withdraw '
                              'through evaporation [Native Organizers Alliance — 69LpmkDhLIE @ 00:51:51]. '
                              'Elijah Small, six years with Braveheart and a decade and a half in '
                              'ecological restoration, states the biological consequence: "if you were to '
                              "ask me to design a system to destroy a river, I couldn't think of a better "
                              'tool than an AI data center" [Native Organizers Alliance — 69LpmkDhLIE @ '
                              '01:00:42], and counts "51 of the 67 species... are either functionally '
                              'extinct, extinct all the way, or are within 5 to 10 years of disappearing" '
                              '[Native Organizers Alliance — 69LpmkDhLIE @ 01:07:32]. His tipping-point '
                              'number is operational, not rhetorical: 20 data centers between the Missouri '
                              'headwaters and Fort Randall Dam flips a cold-water fishery to warm water, '
                              'and "we have seven right now on the system" [Native Organizers Alliance — '
                              '69LpmkDhLIE @ 01:23:30]. Lidka\'s complementary warning is political: "big '
                              'greens" including Sierra Club and NRDC signed an agreement with Anthropic, '
                              'Microsoft and Google [G20 Interfaith — vKL16CLe02E @ 00:25:31].',
                              "The third set of traps is contractual and procedural. Pickens' worked Tier "
                              'One enrollment example surfaced four gaps from five questions with only one '
                              'good audit result [Open Sovereignty Lab — iXmwsfkahl8 @ 00:50:27], and his '
                              'disaster-recovery check is "Trust but verify," with the observation that '
                              '"99% of the time, I think you\'ll find people aren\'t testing them" [Open '
                              'Sovereignty Lab — iXmwsfkahl8 @ 01:05:38]. He flags the bankruptcy-style '
                              'exposure directly, naming Anthropic\'s IPO intent and concluding "Those are '
                              'probably not the best stewards of our data" [Open Sovereignty Lab — '
                              'iXmwsfkahl8 @ 00:56:08]; Dashields supplies the realized version, where the '
                              '23andMe bankruptcy sold "15 million people\'s genetic data" as a company '
                              'asset and voided the privacy agreement [Native Organizers Alliance — '
                              '69LpmkDhLIE @ 00:11:30]. On the legislative clock, Tribal Energy Resource '
                              'notes the Senate voted 73 to 25 to take up the permitting bill rewriting '
                              'section 106, that the vote was procedural and cleared the first 60 vote '
                              'hurdle with the rewrite still inside [Tribal Energy Resource LLC — '
                              'lSZ08TKLDr8 @ 00:00:20], and that if a tribal office misses a deadline the '
                              'agency could consult the Preservation Council instead [Tribal Energy '
                              'Resource LLC — lSZ08TKLDr8 @ 00:00:38]. The counter-lever is early '
                              'engagement, still "the surest way to keep a project on schedule" [Tribal '
                              'Energy Resource LLC — lSZ08TKLDr8 @ 00:01:36].'],
               'table': {'caption': 'Firsthand failure modes and the practitioner-stated check for each '
                                    '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:45] [Open '
                                    'Sovereignty Lab — iXmwsfkahl8 @ 01:05:38]',
                         'headers': ['Failure Mode',
                                     'How It Showed Up',
                                     'Practitioner Check',
                                     'Expert Source'],
                         'rows': [['NDA signed before the real project is disclosed',
                                   'Solar pitch converts to hyperscale data center after signature',
                                   'Ask whether the agreement includes an NDA and exactly who it binds',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:05]'],
                                  ['Construction job promises collapse after ribbon cutting',
                                   'Rapid City: 1500 jobs promised, only three continued post construction',
                                   'Push for a task force before any council vote happens',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:45]'],
                                  ['Closed-loop and water-positive marketing taken at face value',
                                   'Second heat exchanger loop is open; 60% of withdrawal evaporates',
                                   'Treat the water-positivity claim as untrue until measured locally',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:51:51]'],
                                  ['Vendor custody of sovereign data during corporate events',
                                   "23andMe bankruptcy sold 15 million people's genetic data as an asset",
                                   'Remove AI-training clauses and demand vendor holds no keys',
                                   '[Native Organizers Alliance — 69LpmkDhLIE @ 00:11:30]'],
                                  ['Untested recovery and restore commitments',
                                   'Nobody rehearses the restore, so the service agreement is unproven',
                                   'Run a tabletop and request a decryptable backup to verify',
                                   '[Open Sovereignty Lab — iXmwsfkahl8 @ 01:05:38]'],
                                  ['Missed consultation deadlines under the section 106 rewrite',
                                   'Agency may consult the Preservation Council instead of the tribal '
                                   'office',
                                   'Engage early, which keeps project schedules intact best',
                                   '[Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:38]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before Any Signature, Lease, or Interconnect',
                           'body': 'Every gate below is a pitfall a named practitioner already hit or '
                                   'watched a nation hit, from NDA capture to untested restores to the '
                                   'section 106 deadline swap [Native Organizers Alliance — 69LpmkDhLIE @ '
                                   '00:33:05] [Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:00:38].',
                           'items': ['Confirm no instrument in front of council carries an NDA that makes '
                                     'elected leaders answerable to the contract and not the community '
                                     '[Native Organizers Alliance — 69LpmkDhLIE @ 00:33:05].',
                                     'Price the jobs claim against Rapid City, where 1500 jobs were '
                                     'promised and only three continued post construction [Native '
                                     'Organizers Alliance — 69LpmkDhLIE @ 00:33:45].',
                                     'Reject closed-loop assurances until the second loop is disclosed, '
                                     'since that loop drives consumption of 60% of water withdrawn through '
                                     'evaporation [Native Organizers Alliance — 69LpmkDhLIE @ 00:51:51].',
                                     'Run the five vendor questions and a restore tabletop, because 99% of '
                                     "the time people aren't testing them [Open Sovereignty Lab — "
                                     'iXmwsfkahl8 @ 01:05:38]. [Open Sovereignty Lab — iXmwsfkahl8 @ '
                                     '00:50:27]']}}],
 'pull_quote': 'Our responsibility is to be the best prepared that we can be because we cannot afford to '
               'lose. [Native American Rights Fund — _bOvYzyfaBI @ 00:02:18]',
 'diagram_id': 'diag-05',
 'action_checklist': ['Inventory the six digital-estate categories, then rate each high, medium, or low on '
                      'sovereignty significance before buying anything [Open Sovereignty Lab — iXmwsfkahl8 '
                      '@ 00:32:38]. [Open Sovereignty Lab — iXmwsfkahl8 @ 00:29:09]',
                      'Toggle encryption now as the low-effort, high-impact move, treating it as the '
                      'roughly 10-minute do-first item [Open Sovereignty Lab — iXmwsfkahl8 @ 01:15:15].',
                      'Put due dates on the soon list, because without due dates it is just a wish list '
                      '[Open Sovereignty Lab — iXmwsfkahl8 @ 01:12:55].',
                      'Ask the four questions on any hosting deal: where data resides, who controls it, '
                      'who can handle it, what it is used for [Data Centre Magazine — hs8nr5YhJwc @ '
                      '00:13:59].',
                      'Scope compute to a server room rather than data center quantity of power unless a '
                      'measured need says otherwise [Native Organizers Alliance — 69LpmkDhLIE @ 00:22:09].',
                      'Open government-to-government engagement early, which practitioners call the surest '
                      'way to keep a project on schedule [Tribal Energy Resource LLC — lSZ08TKLDr8 @ '
                      '00:01:36].'],
 'statutory_citations': [{'title': 'Tribal Energy Resource LLC — Senate votes 73-25: Section 106 rewrite '
                                   'moves ahead — what happens next [00:00:20]',
                          'url': 'https://www.youtube.com/watch?v=lSZ08TKLDr8&t=20s',
                          'relevance': 'Primary practitioner testimony on the procedural 73 to 25 vote, '
                                       'the 60 vote hurdle, and the section 106 rewrite remaining inside '
                                       'the bill.'},
                         {'title': 'Open Sovereignty Lab — Data Sovereignty, Solved: How to Classify, '
                                   "Assess, and Protect Your Tribe's Digital Estate [00:50:27]",
                          'url': 'https://www.youtube.com/watch?v=iXmwsfkahl8&t=3027s',
                          'relevance': 'Primary practitioner testimony on tiering sovereign data and '
                                       'surfacing contract and key-custody gaps.'},
                         {'title': 'Native Organizers Alliance — AI, Data Centers, and Tribal Impacts '
                                   'Webinar with Braveheart Society (2026) [00:33:05]',
                          'url': 'https://www.youtube.com/watch?v=69LpmkDhLIE&t=1985s',
                          'relevance': 'Primary practitioner testimony on the NDA-to-hyperscale developer '
                                       'pattern and measured jobs and water outcomes.'},
                         {'title': 'G20 Interfaith — AI Data Centers on Indigenous Lands [00:35:09]',
                          'url': 'https://www.youtube.com/watch?v=vKL16CLe02E&t=2109s',
                          'relevance': 'Primary practitioner testimony on asserting sovereignty and '
                                       'self-determination against hyperscale siting pressure.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'whAIeKfThLI',
                       'title': 'BAAJA heads to the House: Rules Committee meets Monday',
                       'channel': 'Tribal Energy Resource LLC',
                       'author': 'Tribal Energy Resource LLC',
                       'text': 'The time to understand what is in title 3 is now, not after the vote.',
                       'tip': 'The time to understand what is in title 3 is now, not after the vote.',
                       'timestamp': 92,
                       'timestamp_seconds': 92,
                       'timestamp_label': '[00:01:32]',
                       'url': 'https://www.youtube.com/watch?v=whAIeKfThLI&t=92s',
                       'markdown': '[00:01:32](https://www.youtube.com/watch?v=whAIeKfThLI&t=92s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'whAIeKfThLI',
                       'title': 'BAAJA heads to the House: Rules Committee meets Monday',
                       'channel': 'Tribal Energy Resource LLC',
                       'author': 'Tribal Energy Resource LLC',
                       'text': 'The Senate passed BAJA on November 19th, 62-33.',
                       'tip': 'The Senate passed BAJA on November 19th, 62-33.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=whAIeKfThLI&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=whAIeKfThLI&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-Xyx_pIplTQ',
                       'title': 'Tribal Section 17 Corporation Significance in Creating Firm Grounds for '
                                'tribal economic development',
                       'channel': 'Dennis Chappabitty',
                       'author': 'Dennis Chappabitty',
                       'text': "There's no magic to selecting the form of business.",
                       'tip': "There's no magic to selecting the form of business.",
                       'timestamp': 131,
                       'timestamp_seconds': 131,
                       'timestamp_label': '[00:02:11]',
                       'url': 'https://www.youtube.com/watch?v=-Xyx_pIplTQ&t=131s',
                       'markdown': '[00:02:11](https://www.youtube.com/watch?v=-Xyx_pIplTQ&t=131s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-Xyx_pIplTQ',
                       'title': 'Tribal Section 17 Corporation Significance in Creating Firm Grounds for '
                                'tribal economic development',
                       'channel': 'Dennis Chappabitty',
                       'author': 'Dennis Chappabitty',
                       'text': 'The harvard project in some 30 years of study has shown that you really '
                               "can't have an environment conducive to economic progress without a stable "
                               'government.',
                       'tip': 'The harvard project in some 30 years of study has shown that you really '
                              "can't have an environment conducive to economic progress without a stable "
                              'government.',
                       'timestamp': 252,
                       'timestamp_seconds': 252,
                       'timestamp_label': '[00:04:12]',
                       'url': 'https://www.youtube.com/watch?v=-Xyx_pIplTQ&t=252s',
                       'markdown': '[00:04:12](https://www.youtube.com/watch?v=-Xyx_pIplTQ&t=252s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lSZ08TKLDr8',
                       'title': 'Senate votes 73-25: Section 106 rewrite moves ahead — what happens next',
                       'channel': 'Tribal Energy Resource LLC',
                       'author': 'Tribal Energy Resource LLC',
                       'text': 'It does not pass the bill, but it clears the first 60 vote hurdle, and the '
                               'rewrite is still inside.',
                       'tip': 'It does not pass the bill, but it clears the first 60 vote hurdle, and the '
                              'rewrite is still inside.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=lSZ08TKLDr8&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=lSZ08TKLDr8&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lSZ08TKLDr8',
                       'title': 'Senate votes 73-25: Section 106 rewrite moves ahead — what happens next',
                       'channel': 'Tribal Energy Resource LLC',
                       'author': 'Tribal Energy Resource LLC',
                       'text': 'Early engagement with tribal nations is still the surest way to keep a '
                               'project on schedule.',
                       'tip': 'Early engagement with tribal nations is still the surest way to keep a '
                              'project on schedule.',
                       'timestamp': 96,
                       'timestamp_seconds': 96,
                       'timestamp_label': '[00:01:36]',
                       'url': 'https://www.youtube.com/watch?v=lSZ08TKLDr8&t=96s',
                       'markdown': '[00:01:36](https://www.youtube.com/watch?v=lSZ08TKLDr8&t=96s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dS1GzU_TrVk',
                       'title': 'MHA Nation Tribal Business Council Meeting | 11/23/2026 (Continuous of '
                                '11/19/2026)',
                       'channel': 'MHA Nation M.I.S Department',
                       'author': 'MHA Nation M.I.S Department',
                       'text': 'Court Energy has acquired a $3.7 million debt that they owe to Missouri '
                               'River Resources.',
                       'tip': 'Court Energy has acquired a $3.7 million debt that they owe to Missouri '
                              'River Resources.',
                       'timestamp': 8403,
                       'timestamp_seconds': 8403,
                       'timestamp_label': '[02:20:03]',
                       'url': 'https://www.youtube.com/watch?v=dS1GzU_TrVk&t=8403s',
                       'markdown': '[02:20:03](https://www.youtube.com/watch?v=dS1GzU_TrVk&t=8403s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dS1GzU_TrVk',
                       'title': 'MHA Nation Tribal Business Council Meeting | 11/23/2026 (Continuous of '
                                '11/19/2026)',
                       'channel': 'MHA Nation M.I.S Department',
                       'author': 'MHA Nation M.I.S Department',
                       'text': "If it was approved outside a meeting by an EA then it's not effective "
                               "until it's ratified.",
                       'tip': "If it was approved outside a meeting by an EA then it's not effective until "
                              "it's ratified.",
                       'timestamp': 3190,
                       'timestamp_seconds': 3190,
                       'timestamp_label': '[00:53:10]',
                       'url': 'https://www.youtube.com/watch?v=dS1GzU_TrVk&t=3190s',
                       'markdown': '[00:53:10](https://www.youtube.com/watch?v=dS1GzU_TrVk&t=3190s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UZXWGkN1dhc',
                       'title': 'Tribal Nations:  The Story of Federal Indian Law',
                       'channel': 'Alaska Tribal Justice Resource Center',
                       'author': 'Alaska Tribal Justice Resource Center',
                       'text': "Marshall's decision did not grant tribal sovereignty it simply recognized "
                               'something that the tribes have always inherently had.',
                       'tip': "Marshall's decision did not grant tribal sovereignty it simply recognized "
                              'something that the tribes have always inherently had.',
                       'timestamp': 805,
                       'timestamp_seconds': 805,
                       'timestamp_label': '[00:13:25]',
                       'url': 'https://www.youtube.com/watch?v=UZXWGkN1dhc&t=805s',
                       'markdown': '[00:13:25](https://www.youtube.com/watch?v=UZXWGkN1dhc&t=805s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UZXWGkN1dhc',
                       'title': 'Tribal Nations:  The Story of Federal Indian Law',
                       'channel': 'Alaska Tribal Justice Resource Center',
                       'author': 'Alaska Tribal Justice Resource Center',
                       'text': 'In the 1990s tribes lost 23 out of 28 cases in which they have appeared '
                               'before the supreme court.',
                       'tip': 'In the 1990s tribes lost 23 out of 28 cases in which they have appeared '
                              'before the supreme court.',
                       'timestamp': 2866,
                       'timestamp_seconds': 2866,
                       'timestamp_label': '[00:47:46]',
                       'url': 'https://www.youtube.com/watch?v=UZXWGkN1dhc&t=2866s',
                       'markdown': '[00:47:46](https://www.youtube.com/watch?v=UZXWGkN1dhc&t=2866s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_bOvYzyfaBI',
                       'title': '25 Years of the Tribal Supreme Court Project',
                       'channel': 'Native American Rights Fund',
                       'author': 'Native American Rights Fund',
                       'text': 'Our responsibility is to be the best prepared that we can be because we '
                               'cannot afford to lose.',
                       'tip': 'Our responsibility is to be the best prepared that we can be because we '
                              'cannot afford to lose.',
                       'timestamp': 138,
                       'timestamp_seconds': 138,
                       'timestamp_label': '[00:02:18]',
                       'url': 'https://www.youtube.com/watch?v=_bOvYzyfaBI&t=138s',
                       'markdown': '[00:02:18](https://www.youtube.com/watch?v=_bOvYzyfaBI&t=138s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'REhNSscziyo',
                       'title': 'From Tribal Sovereignty to Tech Warning Labels | November 17, 2026',
                       'channel': 'Congress in Context',
                       'author': 'Congress in Context',
                       'text': 'But under BAJA, these fast passes would allow large-scale projects like '
                               'massive AI data centers and new pipelines to avoid site-specific '
                               'environmental analysis almost entirely.',
                       'tip': 'But under BAJA, these fast passes would allow large-scale projects like '
                              'massive AI data centers and new pipelines to avoid site-specific '
                              'environmental analysis almost entirely.',
                       'timestamp': 545,
                       'timestamp_seconds': 545,
                       'timestamp_label': '[00:09:05]',
                       'url': 'https://www.youtube.com/watch?v=REhNSscziyo&t=545s',
                       'markdown': '[00:09:05](https://www.youtube.com/watch?v=REhNSscziyo&t=545s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RAu_Ze9hIjg',
                       'title': "How Native American Tribes Actually Make Money (It's Not Just Casinos)",
                       'channel': 'Neebeesh Elliott',
                       'author': 'Neebeesh Elliott',
                       'text': "Two is don't just count on one way to make money.",
                       'tip': "Two is don't just count on one way to make money.",
                       'timestamp': 615,
                       'timestamp_seconds': 615,
                       'timestamp_label': '[00:10:15]',
                       'url': 'https://www.youtube.com/watch?v=RAu_Ze9hIjg&t=615s',
                       'markdown': '[00:10:15](https://www.youtube.com/watch?v=RAu_Ze9hIjg&t=615s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'QynJvN7dgOk',
                       'title': 'Permitting Battles, Power Grids, and Tribal Sovereignty | November 16, '
                                '2026',
                       'channel': 'Congress in Context',
                       'author': 'Congress in Context',
                       'text': 'He argued that the bill fast tracks hyperscale data centers for AI on '
                               'public lands.',
                       'tip': 'He argued that the bill fast tracks hyperscale data centers for AI on '
                              'public lands.',
                       'timestamp': 507,
                       'timestamp_seconds': 507,
                       'timestamp_label': '[00:08:27]',
                       'url': 'https://www.youtube.com/watch?v=QynJvN7dgOk&t=507s',
                       'markdown': '[00:08:27](https://www.youtube.com/watch?v=QynJvN7dgOk&t=507s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iXmwsfkahl8',
                       'title': 'Data Sovereignty, Solved: How to Classify, Assess, and Protect Your '
                                'Tribe’s Digital Estate',
                       'channel': 'Open Sovereignty Lab',
                       'author': 'Open Sovereignty Lab',
                       'text': "So, see, we've worked through five questions for one data set at sovereign "
                               "data tier one, and we've got four gaps that we've surfaced that need to be "
                               'fixed.',
                       'tip': "So, see, we've worked through five questions for one data set at sovereign "
                              "data tier one, and we've got four gaps that we've surfaced that need to be "
                              'fixed.',
                       'timestamp': 3027,
                       'timestamp_seconds': 3027,
                       'timestamp_label': '[00:50:27]',
                       'url': 'https://www.youtube.com/watch?v=iXmwsfkahl8&t=3027s',
                       'markdown': '[00:50:27](https://www.youtube.com/watch?v=iXmwsfkahl8&t=3027s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iXmwsfkahl8',
                       'title': 'Data Sovereignty, Solved: How to Classify, Assess, and Protect Your '
                                'Tribe’s Digital Estate',
                       'channel': 'Open Sovereignty Lab',
                       'author': 'Open Sovereignty Lab',
                       'text': "If we don't have due dates on it, it's just a wish list we learned from "
                               'our project management days.',
                       'tip': "If we don't have due dates on it, it's just a wish list we learned from our "
                              'project management days.',
                       'timestamp': 4375,
                       'timestamp_seconds': 4375,
                       'timestamp_label': '[01:12:55]',
                       'url': 'https://www.youtube.com/watch?v=iXmwsfkahl8&t=4375s',
                       'markdown': '[01:12:55](https://www.youtube.com/watch?v=iXmwsfkahl8&t=4375s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'r1SdD6pmwI0',
                       'title': 'This Tribe Ditched Big Tech to Build Its Own Private Cloud | Tech It Out',
                       'channel': 'WION',
                       'author': 'WION',
                       'text': "And so that's why we decided to go with a micro data center.",
                       'tip': "And so that's why we decided to go with a micro data center.",
                       'timestamp': 75,
                       'timestamp_seconds': 75,
                       'timestamp_label': '[00:01:15]',
                       'url': 'https://www.youtube.com/watch?v=r1SdD6pmwI0&t=75s',
                       'markdown': '[00:01:15](https://www.youtube.com/watch?v=r1SdD6pmwI0&t=75s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6ayZrdZYZxM',
                       'title': 'How to Design Sovereign IT Architecture for Enterprises',
                       'channel': 'Equinix',
                       'author': 'Equinix',
                       'text': 'The key phrase, control plus proof.',
                       'tip': 'The key phrase, control plus proof.',
                       'timestamp': 242,
                       'timestamp_seconds': 242,
                       'timestamp_label': '[00:04:02]',
                       'url': 'https://www.youtube.com/watch?v=6ayZrdZYZxM&t=242s',
                       'markdown': '[00:04:02](https://www.youtube.com/watch?v=6ayZrdZYZxM&t=242s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ucvYnJtakvs',
                       'title': 'Deadline approaching for clean energy tax credits',
                       'channel': 'CBS Evening News',
                       'author': 'CBS Evening News',
                       'text': 'Gone through three or four different cycles similar to this.',
                       'tip': 'Gone through three or four different cycles similar to this.',
                       'timestamp': 82,
                       'timestamp_seconds': 82,
                       'timestamp_label': '[00:01:22]',
                       'url': 'https://www.youtube.com/watch?v=ucvYnJtakvs&t=82s',
                       'markdown': '[00:01:22](https://www.youtube.com/watch?v=ucvYnJtakvs&t=82s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '69LpmkDhLIE',
                       'title': 'AI, Data Centers, and Tribal Impacts Webinar with Braveheart Society '
                                '(2026)',
                       'channel': 'Native Organizers Alliance',
                       'author': 'Native Organizers Alliance',
                       'text': 'So closed loop systems do actually in fact require water and a lot of it.',
                       'tip': 'So closed loop systems do actually in fact require water and a lot of it.',
                       'timestamp': 3079,
                       'timestamp_seconds': 3079,
                       'timestamp_label': '[00:51:19]',
                       'url': 'https://www.youtube.com/watch?v=69LpmkDhLIE&t=3079s',
                       'markdown': '[00:51:19](https://www.youtube.com/watch?v=69LpmkDhLIE&t=3079s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vKL16CLe02E',
                       'title': 'AI Data Centers on Indigenous Lands',
                       'channel': 'G20 Interfaith',
                       'author': 'G20 Interfaith',
                       'text': 'And we can really encourage tribal nations to assert their sovereignty and '
                               'their self-determination by being very clear that no is a full sentence.',
                       'tip': 'And we can really encourage tribal nations to assert their sovereignty and '
                              'their self-determination by being very clear that no is a full sentence.',
                       'timestamp': 2109,
                       'timestamp_seconds': 2109,
                       'timestamp_label': '[00:35:09]',
                       'url': 'https://www.youtube.com/watch?v=vKL16CLe02E&t=2109s',
                       'markdown': '[00:35:09](https://www.youtube.com/watch?v=vKL16CLe02E&t=2109s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hs8nr5YhJwc',
                       'title': 'Sovereign Data Centres: Data Centre LIVE 2026',
                       'channel': 'Data Centre Magazine',
                       'author': 'Data Centre Magazine',
                       'text': 'I think the definition the differentiator is legal jurisdiction over the '
                               'data.',
                       'tip': 'I think the definition the differentiator is legal jurisdiction over the '
                              'data.',
                       'timestamp': 2106,
                       'timestamp_seconds': 2106,
                       'timestamp_label': '[00:35:06]',
                       'url': 'https://www.youtube.com/watch?v=hs8nr5YhJwc&t=2106s',
                       'markdown': '[00:35:06](https://www.youtube.com/watch?v=hs8nr5YhJwc&t=2106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'}]}
