from __future__ import annotations

CHAPTER_6 = {'id': 'Q6',
 'chapter_id': 'Q6',
 'chapter_number': 6,
 'question_number': 6,
 'slug': 'ftz-duty-tariff-mitigation-practitioner-playbook',
 'question_prompt': 'How does a foreign-trade zone cut duty, tariff, and inventory-tax cost for an '
                    'importer, and how do you decide whether activating one pays?',
 'kicker': 'Q6 / THE BIG MONEY PLAYBOOKS',
 'title': 'Foreign-Trade Zones as a Duty and Tariff Mitigation Tool',
 'subtitle': 'Duty deferral, inversion and elimination on scrap, waste and re-exports, weekly entry and '
             'merchandise processing fee savings, general-purpose zone versus subzone and the alternative '
             'site framework, cost modeling in a high-tariff environment, state and local inventory tax '
             'relief, Census and FTZ Board reporting obligations, and zone examples from Arizona, Texas, '
             'Ohio and chamber-led programs',
 'layout_template': 'step_by_step_blueprint',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners running zones, consultancies and 3PL warehouses converge on one '
                      'point: a Foreign-Trade Zone is territory inside the United States treated as '
                      'outside customs territory for tariff purposes, so admission is not entry and duty '
                      'is not owed until merchandise leaves for US consumption. Curtis Spencer frames the '
                      'urgency in rate math: average duty of 2.5% before Trump won, 20 to 25% in the '
                      "second half of 2026, a 10x jump that makes zones 'make 10 times as much sense.' "
                      'Zone administrators quantify the four levers — deferral, elimination on export and '
                      'scrap, inverted-tariff relief, and weekly entry against the merchandise processing '
                      'fee. They disagree sharply on bonded warehouses, drawback reliability, and whether '
                      'small importers clear the economics. All agree the zone is no loophole around 232, '
                      '301 or antidumping. [FreightWaves — 3-SLpfqGLcw @ 00:02:47] [FreightWaves — '
                      '3-SLpfqGLcw @ 00:03:08] [International Trade Administration — XTa71-8--Sw @ '
                      '00:08:23] [International Trade Administration — XTa71-8--Sw @ 00:13:46]',
 'key_metrics': [{'label': 'Average US tariff rate before Trump won',
                  'metric': 'Average US tariff rate before Trump won',
                  'value': '2 and 1/2%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Curtis Spencer of IMS Worldwide states the average tariff rate before Trump '
                             'won was 2 and 1/2%, and projects 20 to 25% for the second half of 2026 in '
                             'the same breath.',
                  'source': '[FreightWaves — 3-SLpfqGLcw @ 00:02:47]'},
                 {'label': 'Weekly-entry MPF savings on 2,000 entries per year',
                  'metric': 'Weekly-entry MPF savings on 2,000 entries per year',
                  'value': '2,000 entries down to 52',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'QAD FTZ solution engineer Matty describes a client paying the merchandise '
                             'processing fee on 2,000 entries a year, with a cap of $634, collapsed to one '
                             'entry a week.',
                  'source': '[SupplyChainBrain — aq2F5Cq_P7U @ 00:04:49]'},
                 {'label': 'Pharma inverted-tariff savings in one year',
                  'metric': 'Pharma inverted-tariff savings in one year',
                  'value': '$1.5 million',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Chattanooga Chamber session describes an active pharmaceutical ingredient '
                             'dutiable at 70% going into a flea and tick finished good at 0%, saving 1.5 '
                             'million in a single year.',
                  'source': '[Chattanooga Chamber — dCvpPxXMJLI @ 00:11:54]'},
                 {'label': "Companies using zones in the FTZ Board's last report",
                  'metric': "Companies using zones in the FTZ Board's last report",
                  'value': '3,200 companies and about 450,000 employees',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "FTZ Board staffer Liz cites the last annual report's count of companies "
                             'operating in zones and the associated employment figure.',
                  'source': '[International Trade Administration — XTa71-8--Sw @ 00:34:06]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every operator teaching this material starts from the same legal fiction '
                              'and refuses to let clients romanticize it. A zone is a designated '
                              'geographic area inside the United States that is treated as outside customs '
                              'territory strictly for duty-payment purposes, and the Chattanooga grantee '
                              "is blunt that it is outside customs territory 'only for tariff purposes' "
                              "and that 'It can do nothing illegal in an FTZ' [Chattanooga Chamber — "
                              'dCvpPxXMJLI @ 00:00:51]. FTZ Board staffer Liz hammers the same point from '
                              "the regulator's chair: zones sit inside US territory and remain subject to "
                              'all federal, state and local law, with no different labor or tax regime the '
                              'way some foreign free zones operate [International Trade Administration — '
                              'XTa71-8--Sw @ 00:02:00]. The Foresmart explainer states the customs-law '
                              "consequence plainly — 'In terms of customs law, FTDs are treated as if they "
                              "are outside the United States' — so goods are not in-country until they "
                              'leave and enter domestic commerce [Foresmart Forwarding LTD — xQis-DqT_F4 @ '
                              '00:01:01]. The FTZ Corporation principal adds the strategic frame '
                              'practitioners repeat to boards: a zone is both a geographical place and a '
                              "trade program, and it is 'the opposite of Outsourcing,' built to pull "
                              'production and distribution back onshore [Foreign-Trade Zone Corporation — '
                              'lmNp8ddfSGQ @ 00:00:03].',
                              'The second consensus item is the benefit stack, which practitioners '
                              'enumerate in nearly identical order. Duty is not paid until merchandise '
                              'leaves the zone for consumption in the United States [Foreign-Trade Zone '
                              'Corporation — lmNp8ddfSGQ @ 00:01:36]. Liz distinguishes admission from '
                              "entry and notes that on re-export 'you've never filed an entry' "
                              '[International Trade Administration — XTa71-8--Sw @ 00:08:23]. Brandy '
                              'Stoddard of Copper Hill compresses the export and waste lever into one line '
                              "— 'Exports and scrap are 100% duty avoidance' — and calls scrap 'huge' "
                              '[FuzeHub — dDmu0Ao3_XM @ 00:20:50]. Census Bureau anchors list the same '
                              'trio of headline attractions companies chase: relief from inverted tariffs, '
                              'duty exemption on re-exports, and cash flow savings [U.S. Census Bureau — '
                              "mIYoM0i7nok @ 00:06:30]. The Cincinnati port authority counts 'ten ways' a "
                              'zone saves money, including tax benefits, no time constraints on storage, '
                              'easier direct delivery, improved inventory control and duty deferral on '
                              'imported production equipment [The Port - Cincinnati — UQMdReKjkp4 @ '
                              '00:01:52]. Nobody in this group sells deferral alone; they sell the stack.',
                              'Third, and most emphatically, consensus holds that the program is not a '
                              'loophole. Liz states that antidumping and countervailing duties and Section '
                              '201, 301 and 232 actions survive the zone because special status locks the '
                              "merchandise identity, and that 'the FTZ cannot be a loophole around them' "
                              '[International Trade Administration — XTa71-8--Sw @ 00:13:46]. The FTZ 147 '
                              "administrator in South Central Pennsylvania says it the same way — 'the "
                              "program can't get you around those duties' — alongside the prohibition on "
                              'retail trade and on circumventing US trade policy [Greater Reading Chamber '
                              'Alliance — tZdDQHRm9uM @ 00:20:07]. The baseline prerequisites are equally '
                              'agreed: a two-step path where you get status designated and then activate '
                              'with US Customs [International Trade Administration — XTa71-8--Sw @ '
                              "00:03:08], plus a third leg the FTZ Corporation insists on — 'your systems' "
                              '— because inventory control determines how much duty the government '
                              'collects [Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:07:34]. '
                              'Stoddard sharpens the systems prerequisite: zones must run in an accounting '
                              'FIFO methodology [FuzeHub — dDmu0Ao3_XM @ 00:22:36]. [Greater Reading '
                              'Chamber Alliance — tZdDQHRm9uM @ 00:05:44]'],
               'table': {'caption': 'Consensus pillars named by zone administrators, consultants and '
                                    'operators, each as spoken [International Trade Administration — '
                                    'XTa71-8--Sw @ 00:03:08] [U.S. Census Bureau — mIYoM0i7nok @ 00:02:45]',
                         'headers': ['Consensus Pillar',
                                     'What Practitioners Literally Say',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['Outside customs territory for tariff purposes only',
                                   'Zone is outside customs territory only for tariff purposes and can do '
                                   'nothing illegal',
                                   'Kill client fantasies about labor, tax or regulatory arbitrage inside '
                                   'the fence',
                                   '[Chattanooga Chamber — dCvpPxXMJLI @ 00:00:51]'],
                                  ['Admission replaces entry in the paperwork chain',
                                   'Word admission used instead of entry to avoid confusion with CBP entry '
                                   'processes',
                                   'File the 214 on arrival and reserve the 7501 for the consumption event',
                                   '[U.S. Census Bureau — mIYoM0i7nok @ 00:02:09]'],
                                  ['Duty timing moves to the exit door',
                                   'Duty not paid until merchandise leaves the zone for consumption in the '
                                   'United States',
                                   'Working capital stays in the business until an invoice funds the duty',
                                   '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:01:36]'],
                                  ['Exports and scrap carry zero duty exposure',
                                   'Exports and scrap are 100% duty avoidance, and scrap is described as '
                                   'huge',
                                   'Route export orders and yield loss through the zone rather than '
                                   'domestic entry',
                                   '[FuzeHub — dDmu0Ao3_XM @ 00:20:50]'],
                                  ['No loophole around trade remedy actions',
                                   'The FTZ cannot be a loophole around antidumping, 201, 301 and 232 '
                                   'actions',
                                   'Model savings without assuming remedy tariffs vanish inside the zone',
                                   '[International Trade Administration — XTa71-8--Sw @ 00:13:46]'],
                                  ['Two-step establishment plus a third systems leg',
                                   'Step one get it designated, step two activate with US Customs, then '
                                   'your systems',
                                   'Budget designation, activation and inventory control as one project '
                                   'not three',
                                   '[International Trade Administration — XTa71-8--Sw @ 00:03:08]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The weekly-entry play is where practitioners show the cleanest arithmetic, '
                              'and they show it with real client files. Matty, the FTZ solution engineer '
                              'at QAD, walks a client with 2,000 entries a year paying a merchandise '
                              "processing fee he quotes as '3464%' of entry value with a cap of $634; in a "
                              "zone 'you just make one entry a week,' which 'now brings that 2,000 down to "
                              "52,' savings that often pay for the program itself and all of the initial "
                              'startup costs [SupplyChainBrain — aq2F5Cq_P7U @ 00:04:49]. The FTZ 147 '
                              'administrator runs the same model with different inputs: MPF at 0.3464% '
                              'capped at $634.62, shipment values around $230,000 to $240,000, 260 entries '
                              "costing $165,000 a year versus 52 entries at $33,000 — '$132,000 savings "
                              "and all you did was reduce the amount of work' [Greater Reading Chamber "
                              'Alliance — tZdDQHRm9uM @ 00:44:24]. Chattanooga runs it at scale: 1,000 '
                              'entries near $634,000 cut to roughly $33,000 for a savings of $600,000, and '
                              "insists the zone program is 'the only program that allows a program called "
                              "weekly entry' [Chattanooga Chamber — dCvpPxXMJLI @ 00:18:27]. [Greater "
                              'Reading Chamber Alliance — tZdDQHRm9uM @ 00:37:36]',
                              "Inverted tariff relief is the manufacturer's lever, and the mechanic is a "
                              "change in tariff classification. FTZ 147 defines it flatly: 'Manufacturing "
                              'in a foreign trade zone is anything that changes the tariff classification '
                              "of the merchandise,' then prices it with Italian circuit breakers at 5% "
                              "entering treadmills dutiable at 2% for 'a million and a half dollars' of "
                              'savings [Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:37:36]. Liz '
                              'teaches the same with autos: cars carry a 2.5% duty rate while hypothetical '
                              'radios sit at 5%, so the finished classification governs [International '
                              'Trade Administration — XTa71-8--Sw @ 00:10:32]. Ed Park at ATMS Logistics '
                              'gives the generic shape — component rate 10%, finished product 3%, pay 3% '
                              'instead of 10% [ATMS LOGISTICS, INC. — ACipgLYvE0M @ 00:04:34] — and '
                              'Stoddard adds the vacuum-cleaner build where the handle is 10%, the motor '
                              '5% and the finished good 0%, while warning that privileged foreign status '
                              "neutralizes the benefit [FuzeHub — dDmu0Ao3_XM @ 00:15:13]. Chattanooga's "
                              'pharma file is the standout: active ingredient at 70%, finished flea and '
                              'tick product at 0% [Chattanooga Chamber — dCvpPxXMJLI @ 00:11:40].',
                              'Deferral economics scale with the cost of money, and the operators quote '
                              'their inputs. FTZ 147 models $50 million of imports, two inventory turns, a '
                              '5% duty rate and 4% borrowing cost for $50,000 of savings, then shows duty '
                              'elimination on that same $50 million at 5% producing a $2.5 million '
                              'liability and an immediate $2.5 million saving [Greater Reading Chamber '
                              'Alliance — tZdDQHRm9uM @ 00:33:09]. Spencer updates the assumptions for '
                              "today's market: when duty was 2.5% against 5% interest the benefit was "
                              "small, but 'Today the interest rate 7 and 1/2% and my duty rate is 10 times "
                              "what it used to be' [FreightWaves — 3-SLpfqGLcw @ 00:04:32]. Stoddard uses "
                              'an 8% cost of capital with goods stored at least a year [FuzeHub — '
                              "dDmu0Ao3_XM @ 00:17:18]. At the warehouse level, James Peacock's Arizona "
                              'site shows the retail-scale version: $100,000 of goods would draw a '
                              "'$25,000 bill just for tariffs,' but in the zone the company does not pay "
                              'the 25 grand upfront and it is divided over time as each item sells '
                              '[Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM @ 00:01:35]. [Greater Reading '
                              'Chamber Alliance — tZdDQHRm9uM @ 00:28:49] [Greater Reading Chamber '
                              'Alliance — tZdDQHRm9uM @ 00:37:36]'],
               'table': {'caption': 'Street-level unit economics and tooling as priced by each '
                                    'practitioner [SupplyChainBrain — aq2F5Cq_P7U @ 00:04:49]',
                         'headers': ['Mechanic', 'Inputs As Spoken', 'Stated Outcome', 'Expert Source'],
                         'rows': [['Weekly entry against MPF cap',
                                   'Client with 2,000 entries a year, fee cap of $634 per entry',
                                   'One entry a week brings that 2,000 down to 52',
                                   '[SupplyChainBrain — aq2F5Cq_P7U @ 00:04:49]'],
                                  ['Weekly entry at mid-market volume',
                                   '260 entries at $165,000 a year versus 52 entries at $33,000',
                                   '$132,000 savings purely from reducing entry workload',
                                   '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:44:24]'],
                                  ['Duty deferral carry cost model',
                                   '$50 million imports, two inventory turns, 5% duty, 4% borrowing',
                                   '$50,000 of annual savings from deferral alone',
                                   '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:28:49]'],
                                  ['Inverted tariff on pharma inputs',
                                   'Active ingredient at 70%, finished flea and tick good at 0%',
                                   'Saved 1.5 million in one year by leveraging the program',
                                   '[Chattanooga Chamber — dCvpPxXMJLI @ 00:11:54]'],
                                  ['MPF maximum per entry today',
                                   'Fee described as now over $635 per entry max on high-value shipments',
                                   'Paying four times instead of 100 times saves hundreds of thousands '
                                   'yearly',
                                   '[FreightWaves — 3-SLpfqGLcw @ 00:05:37]'],
                                  ['Filing stack and software leg',
                                   'FTZ module supporting filings 214 and 7501 inside supply chain '
                                   'software',
                                   'Partner acts as trusted advisor rather than a software vendor only',
                                   '[SupplyChainBrain — aq2F5Cq_P7U @ 00:06:57]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Operators Do Before They Ever Touch A Designation '
                                    'Application',
                           'body': 'The fastest money in this program is found in a broker invoice and a '
                                   'classification sheet, not in the zone itself. Matty tells importers to '
                                   'demand the itemized broker bill rather than accept baked-in '
                                   'statements, because the merchandise processing fee hides inside '
                                   'blended charges [SupplyChainBrain — aq2F5Cq_P7U @ 00:05:24]. '
                                   'Chattanooga and FTZ 147 both lead with a savings model before any '
                                   'paperwork moves [Chattanooga Chamber — dCvpPxXMJLI @ 00:25:00]. '
                                   '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:37:36]',
                           'items': ['Pull the itemized broker bill line by line instead of the summary '
                                     'statement so the merchandise processing fee and broker fee per entry '
                                     'are visible before you model weekly entry [SupplyChainBrain — '
                                     'aq2F5Cq_P7U @ 00:05:24].',
                                     'Take the free feasibility study: Chattanooga offers the analysis at '
                                     'no charge and notes the old screen of $100,000 in first-year savings '
                                     'has been relaxed [Chattanooga Chamber — dCvpPxXMJLI @ 00:25:28].',
                                     'Verify your HTS codes against the current revision before you price '
                                     'anything, because Don Lynch flags revision 13 this year versus a '
                                     'typical one to two revisions per year [FuzeHub — dDmu0Ao3_XM @ '
                                     '00:29:35].',
                                     'Get the systems leg right on day one: bad setup means you pay for it '
                                     "'not for the first year but for 10 years to come,' and remediation "
                                     'of existing operations almost always captures additional savings '
                                     '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:04:08].']},
               'sop_steps': [{'step': 1,
                              'title': 'Model the four levers against your actual entry and duty profile',
                              'action': 'Quantify deferral, export and scrap elimination, inverted tariff '
                                        'and MPF before applying.',
                              'detail': 'Build the case the way the consultants do: a cost-benefit '
                                        "analysis determines 'if the program truly is beneficial' "
                                        '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:04:46], and '
                                        'screen volume the way Cincinnati does with imports worth more '
                                        'than 3 million dollars annually or over 500 shipments per year '
                                        '[The Port - Cincinnati — UQMdReKjkp4 @ 00:00:38].'},
                             {'step': 2,
                              'title': 'Get status designated through the grantee and the FTZ Board',
                              'action': 'Route the application through your local grantee, then size the '
                                        'timeline by geography.',
                              'detail': 'All applications must come through the grantee and zone board '
                                        '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:08:07]; site '
                                        'designation can land within 30 days [International Trade '
                                        'Administration — XTa71-8--Sw @ 00:22:57], while sitting outside '
                                        "the rapid counties means 'a 90-day period to establish a sub "
                                        "zone' [Chattanooga Chamber — dCvpPxXMJLI @ 00:03:12]."},
                             {'step': 3,
                              'title': 'Activate with CBP and accept the bond and spot-check regime',
                              'action': 'Complete activation on goods security, with the operator holding '
                                        'the customs bond.',
                              'detail': "Activation runs 'About a month or so, maybe two' and centers on "
                                        'security of the goods [Chattanooga Chamber — dCvpPxXMJLI @ '
                                        '00:04:47]; the facility stays under a customs bond and open to '
                                        'spot checks [International Trade Administration — XTa71-8--Sw @ '
                                        '00:04:00], and if you want direct delivery you tell customs 30 '
                                        'days ahead [Greater Reading Chamber Alliance — tZdDQHRm9uM @ '
                                        '00:45:28].'},
                             {'step': 4,
                              'title': 'Stand up the inventory control and recordkeeping system and file '
                                       'electronically',
                              'action': 'Implement a compliant ICRS on accounting FIFO and move filings to '
                                        'e214.',
                              'detail': 'Chattanooga requires implementation of compliant software, an '
                                        "'inventory control and recordkeeping system or an ICRS system' "
                                        '[Chattanooga Chamber — dCvpPxXMJLI @ 00:05:18]; Stoddard notes '
                                        'ERP and WMS platforms cannot comply and the zone must run '
                                        'accounting FIFO [FuzeHub — dDmu0Ao3_XM @ 00:22:36]; approximately '
                                        '95% of zone filers already use the CBP e214 process [U.S. Census '
                                        'Bureau — mIYoM0i7nok @ 00:04:46].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in the field is FTZ versus bonded warehouse, and the '
                              'practitioners do not agree on where the line sits. Matty K at QAD argues '
                              'bonded facilities are structurally weaker because "you can\'t coingle them '
                              'merchandise" [SupplyChainBrain — aq2F5Cq_P7U @ 00:01:10], forcing operators '
                              'to fence off or segregate areas inside already-limited warehouse space, and '
                              'he flags a hard 5-year limit to get merchandise out [SupplyChainBrain — '
                              'aq2F5Cq_P7U @ 00:01:26] against an FTZ where "you can have goods sit there '
                              'till the dawn of time" [SupplyChainBrain — aq2F5Cq_P7U @ 00:01:40]. Yet he '
                              'concedes bonded is "quicker to set up" and "might work um if you want '
                              'something quick and easy" [SupplyChainBrain — aq2F5Cq_P7U @ 00:02:10]. Ed '
                              'Park at ATMS Logistics lands in the same place from a different angle: '
                              'bonded storage runs typically up to five years, manufacturing is generally '
                              'restricted, weekly entries are unavailable, and yet for short-term storage '
                              'of small quantities without processing a bonded warehouse may simply be '
                              'more practical [ATMS LOGISTICS, INC. — ACipgLYvE0M @ 00:07:40]. Anderson '
                              'Trucking Service draws the same boundary for shippers: in an FTZ "you can '
                              'test, assemble, or modify goods and store them as long as you want" '
                              '[Anderson Trucking Service — rU5-3nN1j_A @ 00:00:38], while "bonded '
                              'warehouses work better for simpler operations and short-term storage" '
                              '[Anderson Trucking Service — rU5-3nN1j_A @ 00:00:50].',
                              'The second fault line is drawback versus the zone. Matty K frames drawback '
                              'as a trap of time-value: importers enter US commerce, pay the tariff, '
                              'export, then chase a refund that is arduous and paperwork-heavy, with the '
                              'check arriving a year later and no interest attached [SupplyChainBrain — '
                              'aq2F5Cq_P7U @ 00:03:16]; inside a zone "the money never left your pocket" '
                              'and can fund capital investment or more product [SupplyChainBrain — '
                              'aq2F5Cq_P7U @ 00:03:30], and he notes "you only get 99% back" '
                              '[SupplyChainBrain — aq2F5Cq_P7U @ 00:06:10]. The Chattanooga Chamber '
                              'grantee side goes further with observed data: clients are promised 99% back '
                              'but "they average about 50% because only 50% of the vendors are willing to '
                              'give them that data" [Chattanooga Chamber — dCvpPxXMJLI @ 00:16:40], and he '
                              'openly disputes the policy where some new tariffs disallow drawback '
                              'entirely — "I don\'t get because we\'re supposed to be promoting exports" '
                              '[Chattanooga Chamber — dCvpPxXMJLI @ 00:16:09]. The Greater Reading Chamber '
                              'Alliance administrator runs the arithmetic in parallel: $50 million at a 5% '
                              'duty rate is a $2.5 million liability, and on re-export "the immediate '
                              'savings is $2.5 million" while drawback recovers only up to 99% [Greater '
                              'Reading Chamber Alliance — tZdDQHRm9uM @ 00:33:09].',
                              'A third disagreement is categorical: what kind of program this even is. The '
                              'FTZ 147 administrator insists the zone is a trade program, not a customs '
                              'program like duty drawback or a bonded warehouse [Greater Reading Chamber '
                              'Alliance — tZdDQHRm9uM @ 00:05:44], and FTZ Corporation frames it as both '
                              'place and program at once — "more than one thing it\'s a Zone because it\'s '
                              'a geographical place but it\'s also a trade program" and "the opposite of '
                              'Outsourcing" [Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:00:03]. Liz '
                              'at the FTZ Board pushes back on the idea that the designation buys foreign '
                              'ground rules at all: zones sit inside US territory under all federal, state '
                              'and local laws, with no different labor or tax laws unlike other countries '
                              '[International Trade Administration — XTa71-8--Sw @ 00:02:00]. Entry '
                              'thresholds also diverge. The Port of Cincinnati publishes a hard numeric '
                              'screen — product worth more than 3 million dollars annually, or over 500 '
                              'shipments per year [The Port - Cincinnati — UQMdReKjkp4 @ 00:00:38] — while '
                              'the Chattanooga grantee has loosened his: "It used to be my threshold was '
                              'always $100,000" in first-year savings [Chattanooga Chamber — dCvpPxXMJLI @ '
                              '00:25:28]. Foresmart rejects the size filter outright: FTZs "are not just '
                              'for big business" [Foresmart Forwarding LTD — xQis-DqT_F4 @ 00:08:06].'],
               'table': {'caption': 'Side-by-side practitioner positions on zone versus alternatives, '
                                    'thresholds, and refund mechanics [SupplyChainBrain — aq2F5Cq_P7U @ '
                                    '00:01:26]',
                         'headers': ['Contested Question',
                                     'Position A',
                                     'Position B / Counter',
                                     'Expert Source'],
                         'rows': [['Storage horizon inside the facility',
                                   'FTZ goods may sit there till the dawn of time with no clock running',
                                   'Bonded warehouse imposes a hard 5-year limit to get merchandise out',
                                   '[SupplyChainBrain — aq2F5Cq_P7U @ 00:01:40]'],
                                  ['Speed versus long-run agility of setup',
                                   'Bonded is quicker to set up and easier for something quick and easy',
                                   'FTZ carries upfront costs but wins on commingling and storage agility',
                                   '[SupplyChainBrain — aq2F5Cq_P7U @ 00:02:10]'],
                                  ['Actual recovery rate on export refunds',
                                   'Drawback is promised at 99% back to the exporting importer',
                                   'Observed average is about 50% because only 50% of vendors share data',
                                   '[Chattanooga Chamber — dCvpPxXMJLI @ 00:16:40]'],
                                  ['Who should even apply for zone status',
                                   'Screen on product worth more than 3 million dollars annually',
                                   'Alternative screen is receipt of over 500 shipments per year',
                                   '[The Port - Cincinnati — UQMdReKjkp4 @ 00:00:38]'],
                                  ['Minimum savings worth chasing the program',
                                   'Old grantee threshold was always $100,000 of first-year savings',
                                   'That threshold has since been relaxed for smaller applicants',
                                   '[Chattanooga Chamber — dCvpPxXMJLI @ 00:25:28]'],
                                  ['Program category and what it can override',
                                   'Zone is a trade program, not a customs program like bonded or drawback',
                                   'Zones still sit inside US territory under all federal, state and local '
                                   'laws',
                                   '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:05:44]']]},
               'key_metrics': [{'label': 'Bonded warehouse storage ceiling',
                                'metric': 'Bonded warehouse storage ceiling',
                                'value': '5 years',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Matty K cites a hard 5-year limit to get merchandise out of '
                                           'bonded space, against unlimited FTZ dwell.',
                                'source': '[SupplyChainBrain — aq2F5Cq_P7U @ 00:01:26]'},
                               {'label': 'Observed drawback recovery versus promise',
                                'metric': 'Observed drawback recovery versus promise',
                                'value': 'about 50% against 99% promised',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Chattanooga grantee says only 50% of vendors will hand over '
                                           'the data needed to claim.',
                                'source': '[Chattanooga Chamber — dCvpPxXMJLI @ 00:16:40]'},
                               {'label': 'Immediate duty elimination on re-export',
                                'metric': 'Immediate duty elimination on re-export',
                                'value': '$2.5 million',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'FTZ 147 administrator on $50 million of merchandise carrying a '
                                           '5% duty rate.',
                                'source': '[Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:33:09]'},
                               {'label': 'Cincinnati shipment-count qualification screen',
                                'metric': 'Cincinnati shipment-count qualification screen',
                                'value': 'over 500 shipments per year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The Port states this alongside product worth more than 3 '
                                           'million dollars annually.',
                                'source': '[The Port - Cincinnati — UQMdReKjkp4 @ 00:00:38]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive failure mode reported is a bad day-one build. FTZ '
                              'Corporation is blunt: "if you don\'t set up your foreign trade zone from '
                              "day one in an efficient and compliant manner you're going to pay for that "
                              'for the rest of the time your operation runs" — not for the first year but '
                              'for 10 years to come [Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ '
                              '00:04:08]. The driver is that inventory control determines how much duty '
                              'the government collects, so "Uncle Sam is very interested in getting every '
                              'nickel that is due him" and inaccurate systems produce non-compliance, '
                              'inaccurate reporting, penalties and additional fees [Foreign-Trade Zone '
                              'Corporation — lmNp8ddfSGQ @ 00:07:53], escalating to fines, penalties and '
                              'liquidated damages [Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ '
                              '00:11:08]. Brandy Stoddard of Copper Hill names the specific technical '
                              'trap: the zone must run on an accounting FIFO methodology [FuzeHub — '
                              'dDmu0Ao3_XM @ 00:22:36], which is why standard ERP and WMS stacks cannot '
                              'comply and separate inventory tracking software is required [FuzeHub — '
                              'dDmu0Ao3_XM @ 00:23:00]. The Chattanooga grantee lists that same build as '
                              'step three of the workflow — implementation of a compliant inventory '
                              'control and recordkeeping system, an ICRS [Chattanooga Chamber — '
                              'dCvpPxXMJLI @ 00:05:18].',
                              'The second trap is believing the zone neutralizes trade-remedy tariffs. Liz '
                              'is explicit that there is no loophole around antidumping and countervailing '
                              'duties or Section 201, 301 and 232 actions, because special status locks '
                              'the identity of the goods: "But the FTZ cannot be a loophole around them" '
                              '[International Trade Administration — XTa71-8--Sw @ 00:13:46]. The FTZ 147 '
                              'administrator says the same of trade policy generally — "So, the program '
                              'can\'t get you around those duties" [Greater Reading Chamber Alliance — '
                              'tZdDQHRm9uM @ 00:20:07] — and lists steel, aluminum and sugar restrictions '
                              'alongside the flat bar on retail trade [Greater Reading Chamber Alliance — '
                              'tZdDQHRm9uM @ 00:04:23]. The Chattanooga grantee reduces it to one '
                              'sentence: "It can do nothing illegal in an FTZ" [Chattanooga Chamber — '
                              'dCvpPxXMJLI @ 00:00:51]. Stoddard adds a timing trap that burns operators '
                              'who expect relief to arrive retroactively: the FTZ duty rate is locked at '
                              'the admission date, so goods already admitted get no benefit from '
                              'exclusions granted later [FuzeHub — dDmu0Ao3_XM @ 00:50:02], the mirror '
                              'image of bonded warehouse goods assessed at the removal date [FuzeHub — '
                              'dDmu0Ao3_XM @ 00:52:37].',
                              'Third are the operational and economic checks that kill otherwise '
                              'attractive projects. Stoddard describes a medical device distributor with '
                              'no financial benefit at all while awaiting FDA approval [FuzeHub — '
                              'dDmu0Ao3_XM @ 00:25:45], and warns that an amendable weekly entry '
                              'application for FDA goods waives the inspection right [FuzeHub — '
                              'dDmu0Ao3_XM @ 00:53:36]. On the warehouse floor, James Peacock of Skew '
                              'Distributions reports the liability directly: "So, there\'s actually a '
                              'liability involved with this" [Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM '
                              '@ 00:02:08], everything needs to match on the inside, and Border Patrol can '
                              'show up whenever and could issue big fines if things are not matching up '
                              '[Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM @ 00:02:25]. Capacity is its '
                              'own ceiling — "We\'ll probably at some point be maxed out" [Arizona’s '
                              'Family (3TV / CBS 5) — MB9pfGlT8AM @ 00:02:08]. Peacock also describes zone '
                              'software directly connected to CBP, where anything nefarious triggers a '
                              'call inviting inspection [12 News — qeWPa6BoFeM @ 00:02:47], and the Census '
                              'filing desk reports a recurring data failure: many e214 filers are entering '
                              'invalid FTZ Identifiers into a five-position alphanumeric field [U.S. '
                              'Census Bureau — mIYoM0i7nok @ 00:07:30].'],
               'table': {'caption': 'Firsthand failure modes and the economics check each one breaks '
                                    '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:04:08]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Reported Consequence',
                                     'Expert Source'],
                         'rows': [['Sloppy day-one zone setup and procedures',
                                   'Operation never gets rebuilt once volume starts flowing through it',
                                   'You pay for it not for the first year but for 10 years to come',
                                   '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:04:08]'],
                                  ['Inaccurate inventory control and reporting',
                                   'System understates the duty the government expects to collect',
                                   'Non-compliance, penalties, additional fees and liquidated damages',
                                   '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:07:53]'],
                                  ['Treating the zone as a trade-remedy loophole',
                                   'Special status locks identity of antidumping and Section 301 goods',
                                   'No relief at all, since the program cannot get you around those duties',
                                   '[International Trade Administration — XTa71-8--Sw @ 00:13:46]'],
                                  ['Running the zone on a standard ERP or WMS',
                                   'Stack cannot hold an accounting FIFO methodology for admitted lots',
                                   'Separate FTZ inventory tracking software becomes mandatory',
                                   '[FuzeHub — dDmu0Ao3_XM @ 00:22:36]'],
                                  ['Admitting goods before an exclusion lands',
                                   'Duty rate is fixed at the admission date and never re-rated',
                                   'Zone user captures no benefit from later tariff exclusions',
                                   '[FuzeHub — dDmu0Ao3_XM @ 00:50:02]'],
                                  ['Physical inventory not matching the filed records',
                                   'Border Patrol can just show up whenever at the activated facility',
                                   'Big fines if things are not matching up on the inside',
                                   '[Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM @ 00:02:25]']]},
               'key_metrics': [{'label': 'Cost horizon of a bad day-one build',
                                'metric': 'Cost horizon of a bad day-one build',
                                'value': '10 years to come',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'FTZ Corporation says an inefficient or non-compliant setup is '
                                           'paid for far beyond year one.',
                                'source': '[Foreign-Trade Zone Corporation — lmNp8ddfSGQ @ 00:04:08]'},
                               {'label': 'Share of e214 filers using the electronic process',
                                'metric': 'Share of e214 filers using the electronic process',
                                'value': 'approximately 95%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Census Foreign Trade Division notes near-universal e214 '
                                           'adoption while invalid identifier fields persist.',
                                'source': '[U.S. Census Bureau — mIYoM0i7nok @ 00:04:46]'},
                               {'label': 'Upfront tariff exposure deferred on a sample load',
                                'metric': 'Upfront tariff exposure deferred on a sample load',
                                'value': '$25,000 on $100,000 of goods',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Skew Distributions example: the 25 grand is not paid upfront '
                                           'and is divided up over time as each item sells.',
                                'source': '[Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM @ 00:01:35]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before You Activate',
                           'body': 'Every gate below is a pitfall a named operator actually hit, starting '
                                   'with the rule that the zone can do nothing illegal and will not '
                                   'rewrite trade policy [Chattanooga Chamber — dCvpPxXMJLI @ 00:00:51] '
                                   'and ending with the floor-level liability the warehouse owner carries '
                                   'once goods are admitted [Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM '
                                   '@ 00:02:08].',
                           'items': ['Do not model antidumping, countervailing, Section 201, 301 or 232 '
                                     'savings into the business case, because special status locks '
                                     'identity and the FTZ cannot be a loophole around them [International '
                                     'Trade Administration — XTa71-8--Sw @ 00:13:46].',
                                     'Budget a dedicated FTZ inventory system before activation, since the '
                                     'zone must run on an accounting FIFO methodology that standard ERP '
                                     'and WMS stacks cannot comply with [FuzeHub — dDmu0Ao3_XM @ '
                                     '00:23:00].',
                                     'Fix the admission-date rate trap in your sequencing: the duty rate '
                                     'locks at admission, so goods already in the zone see no benefit from '
                                     'exclusions granted afterward [FuzeHub — dDmu0Ao3_XM @ 00:50:02].',
                                     'Reconcile physical stock to filed records daily, because Border '
                                     'Patrol can just show up whenever and could issue big fines if things '
                                     'are not matching up [Arizona’s Family (3TV / CBS 5) — MB9pfGlT8AM @ '
                                     '00:02:25].']}}],
 'pull_quote': '"So, I\'m I\'m a finance major, so time value of money means a lot to me. Um, you only get '
               '99% back" — on why drawback loses to the zone [SupplyChainBrain — aq2F5Cq_P7U @ 00:06:10].',
 'diagram_id': 'diag-02',
 'action_checklist': ['Pull the itemized broker bill instead of accepting baked-in statements, so you can '
                      'see the merchandise processing fee you are actually paying per entry '
                      '[SupplyChainBrain — aq2F5Cq_P7U @ 00:05:24].',
                      'Run the two-step sequence in order: "So step one -- get it designated; step two -- '
                      'activate with US Customs" [International Trade Administration — XTa71-8--Sw @ '
                      '00:03:08].',
                      'Count your annual entries against the weekly-entry play, as one client went from '
                      '2,000 entries a year down to 52 [SupplyChainBrain — aq2F5Cq_P7U @ 00:04:49].',
                      'Check whether your service area qualifies for the alternative site framework, where '
                      'you can become FTZ designated in 30 days or under in most cases [FuzeHub — '
                      'dDmu0Ao3_XM @ 00:55:52].',
                      'File admissions electronically through the e214 program rather than paper CBP Forms '
                      '214 and 214A, and complete every field [U.S. Census Bureau — mIYoM0i7nok @ '
                      '00:02:45].',
                      'Keep your customs broker in the loop rather than replacing them when the zone goes '
                      'live [Greater Reading Chamber Alliance — tZdDQHRm9uM @ 00:13:11].'],
 'statutory_citations': [{'title': 'International Trade Administration — Foreign-Trade Zones (FTZ) '
                                   '[00:13:46]',
                          'url': 'https://www.youtube.com/watch?v=XTa71-8--Sw&t=826s',
                          'relevance': 'Primary practitioner testimony on the hard limit that special '
                                       'status prevents the zone from functioning as a loophole around '
                                       'trade-remedy duties.'},
                         {'title': 'Greater Reading Chamber Alliance — Navigating Foreign Trade Zones '
                                   '(Webinar) [00:33:09]',
                          'url': 'https://www.youtube.com/watch?v=tZdDQHRm9uM&t=1989s',
                          'relevance': 'Primary practitioner testimony on duty elimination math and why '
                                       'drawback recovery of up to 99% trails outright elimination.'},
                         {'title': 'Foreign-Trade Zone Corporation — Explanation of Foreign Trade Zones '
                                   '[00:04:08]',
                          'url': 'https://www.youtube.com/watch?v=lmNp8ddfSGQ&t=248s',
                          'relevance': 'Primary practitioner testimony on day-one setup failure and the '
                                       'decade-long cost of a non-compliant zone build.'},
                         {'title': 'SupplyChainBrain — How can a Foreign Trade Zone (FTZ) help mitigate '
                                   'tariffs and reduce import costs? [00:04:49]',
                          'url': 'https://www.youtube.com/watch?v=aq2F5Cq_P7U&t=289s',
                          'relevance': 'Primary practitioner testimony on weekly entry arbitrage and the '
                                       'alternative-playbook contrast with bonded warehousing.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'aq2F5Cq_P7U',
                       'title': 'How can a Foreign Trade Zone (FTZ) help mitigate tariffs and reduce '
                                'import costs?',
                       'channel': 'SupplyChainBrain',
                       'author': 'SupplyChainBrain',
                       'text': "And the reason they aren't as they aren't as agile is because you can't "
                               'coingle them merchandise.',
                       'tip': "And the reason they aren't as they aren't as agile is because you can't "
                              'coingle them merchandise.',
                       'timestamp': 70,
                       'timestamp_seconds': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=aq2F5Cq_P7U&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=aq2F5Cq_P7U&t=70s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aq2F5Cq_P7U',
                       'title': 'How can a Foreign Trade Zone (FTZ) help mitigate tariffs and reduce '
                                'import costs?',
                       'channel': 'SupplyChainBrain',
                       'author': 'SupplyChainBrain',
                       'text': 'So that now brings that 2,000 down to 52.',
                       'tip': 'So that now brings that 2,000 down to 52.',
                       'timestamp': 289,
                       'timestamp_seconds': 289,
                       'timestamp_label': '[00:04:49]',
                       'url': 'https://www.youtube.com/watch?v=aq2F5Cq_P7U&t=289s',
                       'markdown': '[00:04:49](https://www.youtube.com/watch?v=aq2F5Cq_P7U&t=289s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3-SLpfqGLcw',
                       'title': 'Why Foreign Trade Zones Are Now ESSENTIAL for Importers',
                       'channel': 'FreightWaves',
                       'author': 'FreightWaves',
                       'text': "So, where it's foreign trade zones made a lot of sense before Trump won, "
                               'they make 10 times as much sense after Trump won.',
                       'tip': "So, where it's foreign trade zones made a lot of sense before Trump won, "
                              'they make 10 times as much sense after Trump won.',
                       'timestamp': 188,
                       'timestamp_seconds': 188,
                       'timestamp_label': '[00:03:08]',
                       'url': 'https://www.youtube.com/watch?v=3-SLpfqGLcw&t=188s',
                       'markdown': '[00:03:08](https://www.youtube.com/watch?v=3-SLpfqGLcw&t=188s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3-SLpfqGLcw',
                       'title': 'Why Foreign Trade Zones Are Now ESSENTIAL for Importers',
                       'channel': 'FreightWaves',
                       'author': 'FreightWaves',
                       'text': 'That fee is now over $635 per entry max.',
                       'tip': 'That fee is now over $635 per entry max.',
                       'timestamp': 337,
                       'timestamp_seconds': 337,
                       'timestamp_label': '[00:05:37]',
                       'url': 'https://www.youtube.com/watch?v=3-SLpfqGLcw&t=337s',
                       'markdown': '[00:05:37](https://www.youtube.com/watch?v=3-SLpfqGLcw&t=337s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'XTa71-8--Sw',
                       'title': 'Foreign-Trade Zones (FTZ)',
                       'channel': 'International Trade Administration',
                       'author': 'International Trade Administration',
                       'text': 'But the FTZ cannot be a loophole around them.',
                       'tip': 'But the FTZ cannot be a loophole around them.',
                       'timestamp': 826,
                       'timestamp_seconds': 826,
                       'timestamp_label': '[00:13:46]',
                       'url': 'https://www.youtube.com/watch?v=XTa71-8--Sw&t=826s',
                       'markdown': '[00:13:46](https://www.youtube.com/watch?v=XTa71-8--Sw&t=826s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'XTa71-8--Sw',
                       'title': 'Foreign-Trade Zones (FTZ)',
                       'channel': 'International Trade Administration',
                       'author': 'International Trade Administration',
                       'text': 'So step one -- get it designated; step two -- activate with US Customs.',
                       'tip': 'So step one -- get it designated; step two -- activate with US Customs.',
                       'timestamp': 188,
                       'timestamp_seconds': 188,
                       'timestamp_label': '[00:03:08]',
                       'url': 'https://www.youtube.com/watch?v=XTa71-8--Sw&t=188s',
                       'markdown': '[00:03:08](https://www.youtube.com/watch?v=XTa71-8--Sw&t=188s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tZdDQHRm9uM',
                       'title': 'Navigating Foreign Trade Zones (Webinar)',
                       'channel': 'Greater Reading Chamber Alliance',
                       'author': 'Greater Reading Chamber Alliance',
                       'text': 'So, the immediate savings is $2.5 million.',
                       'tip': 'So, the immediate savings is $2.5 million.',
                       'timestamp': 1989,
                       'timestamp_seconds': 1989,
                       'timestamp_label': '[00:33:09]',
                       'url': 'https://www.youtube.com/watch?v=tZdDQHRm9uM&t=1989s',
                       'markdown': '[00:33:09](https://www.youtube.com/watch?v=tZdDQHRm9uM&t=1989s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tZdDQHRm9uM',
                       'title': 'Navigating Foreign Trade Zones (Webinar)',
                       'channel': 'Greater Reading Chamber Alliance',
                       'author': 'Greater Reading Chamber Alliance',
                       'text': "So, the program can't get you around those duties.",
                       'tip': "So, the program can't get you around those duties.",
                       'timestamp': 1207,
                       'timestamp_seconds': 1207,
                       'timestamp_label': '[00:20:07]',
                       'url': 'https://www.youtube.com/watch?v=tZdDQHRm9uM&t=1207s',
                       'markdown': '[00:20:07](https://www.youtube.com/watch?v=tZdDQHRm9uM&t=1207s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lmNp8ddfSGQ',
                       'title': 'Explanation of Foreign Trade Zones',
                       'channel': 'Foreign-Trade Zone Corporation',
                       'author': 'Foreign-Trade Zone Corporation',
                       'text': "the bottom line is if you don't set up your foreign trade zone from day "
                               "one in an efficient and compliant manner you're going to pay for that for "
                               'the rest of the time your operation runs.',
                       'tip': "the bottom line is if you don't set up your foreign trade zone from day one "
                              "in an efficient and compliant manner you're going to pay for that for the "
                              'rest of the time your operation runs.',
                       'timestamp': 248,
                       'timestamp_seconds': 248,
                       'timestamp_label': '[00:04:08]',
                       'url': 'https://www.youtube.com/watch?v=lmNp8ddfSGQ&t=248s',
                       'markdown': '[00:04:08](https://www.youtube.com/watch?v=lmNp8ddfSGQ&t=248s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lmNp8ddfSGQ',
                       'title': 'Explanation of Foreign Trade Zones',
                       'channel': 'Foreign-Trade Zone Corporation',
                       'author': 'Foreign-Trade Zone Corporation',
                       'text': 'so Uncle Sam is very interested in getting every nickel that is due him '
                               "obviously you're interested in Saving every nickel that you can.",
                       'tip': 'so Uncle Sam is very interested in getting every nickel that is due him '
                              "obviously you're interested in Saving every nickel that you can.",
                       'timestamp': 473,
                       'timestamp_seconds': 473,
                       'timestamp_label': '[00:07:53]',
                       'url': 'https://www.youtube.com/watch?v=lmNp8ddfSGQ&t=473s',
                       'markdown': '[00:07:53](https://www.youtube.com/watch?v=lmNp8ddfSGQ&t=473s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dDmu0Ao3_XM',
                       'title': 'Foreign Trade Zone Strategies Webinar | May 2025',
                       'channel': 'FuzeHub',
                       'author': 'FuzeHub',
                       'text': "What makes FTZ's a little unique is you do need to operate the zone in an "
                               'accounting FIFO methodology.',
                       'tip': "What makes FTZ's a little unique is you do need to operate the zone in an "
                              'accounting FIFO methodology.',
                       'timestamp': 1356,
                       'timestamp_seconds': 1356,
                       'timestamp_label': '[00:22:36]',
                       'url': 'https://www.youtube.com/watch?v=dDmu0Ao3_XM&t=1356s',
                       'markdown': '[00:22:36](https://www.youtube.com/watch?v=dDmu0Ao3_XM&t=1356s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dDmu0Ao3_XM',
                       'title': 'Foreign Trade Zone Strategies Webinar | May 2025',
                       'channel': 'FuzeHub',
                       'author': 'FuzeHub',
                       'text': 'In fact, you can become an FTZ designated in 30 days or under in most '
                               'cases.',
                       'tip': 'In fact, you can become an FTZ designated in 30 days or under in most '
                              'cases.',
                       'timestamp': 3352,
                       'timestamp_seconds': 3352,
                       'timestamp_label': '[00:55:52]',
                       'url': 'https://www.youtube.com/watch?v=dDmu0Ao3_XM&t=3352s',
                       'markdown': '[00:55:52](https://www.youtube.com/watch?v=dDmu0Ao3_XM&t=3352s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dCvpPxXMJLI',
                       'title': 'Foreign Trade Zones: A Path to Mitigating the Impact of Tariffs',
                       'channel': 'Chattanooga Chamber',
                       'author': 'Chattanooga Chamber',
                       'text': 'It used to be my threshold was always $100,000.',
                       'tip': 'It used to be my threshold was always $100,000.',
                       'timestamp': 1528,
                       'timestamp_seconds': 1528,
                       'timestamp_label': '[00:25:28]',
                       'url': 'https://www.youtube.com/watch?v=dCvpPxXMJLI&t=1528s',
                       'markdown': '[00:25:28](https://www.youtube.com/watch?v=dCvpPxXMJLI&t=1528s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dCvpPxXMJLI',
                       'title': 'Foreign Trade Zones: A Path to Mitigating the Impact of Tariffs',
                       'channel': 'Chattanooga Chamber',
                       'author': 'Chattanooga Chamber',
                       'text': 'It can do nothing illegal in an FTZ.',
                       'tip': 'It can do nothing illegal in an FTZ.',
                       'timestamp': 51,
                       'timestamp_seconds': 51,
                       'timestamp_label': '[00:00:51]',
                       'url': 'https://www.youtube.com/watch?v=dCvpPxXMJLI&t=51s',
                       'markdown': '[00:00:51](https://www.youtube.com/watch?v=dCvpPxXMJLI&t=51s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'MB9pfGlT8AM',
                       'title': 'Foreign trade zones could help businesses save money amid tariffs',
                       'channel': 'Arizona’s Family (3TV / CBS 5)',
                       'author': 'Arizona’s Family (3TV / CBS 5)',
                       'text': "So, there's actually a liability involved with this.",
                       'tip': "So, there's actually a liability involved with this.",
                       'timestamp': 128,
                       'timestamp_seconds': 128,
                       'timestamp_label': '[00:02:08]',
                       'url': 'https://www.youtube.com/watch?v=MB9pfGlT8AM&t=128s',
                       'markdown': '[00:02:08](https://www.youtube.com/watch?v=MB9pfGlT8AM&t=128s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'qeWPa6BoFeM',
                       'title': 'What is a foreign trade zone and can you find one in Arizona?',
                       'channel': '12 News',
                       'author': '12 News',
                       'text': "Uh, if it's going back out of the country, the tariffs never apply.",
                       'tip': "Uh, if it's going back out of the country, the tariffs never apply.",
                       'timestamp': 106,
                       'timestamp_seconds': 106,
                       'timestamp_label': '[00:01:46]',
                       'url': 'https://www.youtube.com/watch?v=qeWPa6BoFeM&t=106s',
                       'markdown': '[00:01:46](https://www.youtube.com/watch?v=qeWPa6BoFeM&t=106s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mIYoM0i7nok',
                       'title': 'Foreign Trade Zones',
                       'channel': 'U.S. Census Bureau',
                       'author': 'U.S. Census Bureau',
                       'text': 'The Census Bureau reports that many e214 filers are reporting invalid '
                               'entries into the Foreign Trade Zone Identifier field.',
                       'tip': 'The Census Bureau reports that many e214 filers are reporting invalid '
                              'entries into the Foreign Trade Zone Identifier field.',
                       'timestamp': 450,
                       'timestamp_seconds': 450,
                       'timestamp_label': '[00:07:30]',
                       'url': 'https://www.youtube.com/watch?v=mIYoM0i7nok&t=450s',
                       'markdown': '[00:07:30](https://www.youtube.com/watch?v=mIYoM0i7nok&t=450s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rU5-3nN1j_A',
                       'title': 'How Importers Are Cutting Costs with Free Trade Zones [FTZ Explained]',
                       'channel': 'Anderson Trucking Service',
                       'author': 'Anderson Trucking Service',
                       'text': 'In a bonded warehouse, on the other hand, goods must stay in their '
                               'original form and can only be stored for up to 5 years.',
                       'tip': 'In a bonded warehouse, on the other hand, goods must stay in their original '
                              'form and can only be stored for up to 5 years.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=rU5-3nN1j_A&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=rU5-3nN1j_A&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'xQis-DqT_F4',
                       'title': 'What Is an FTZ (Free Trade Zone)? Everything You Need to Know to Save on '
                                'Shipping & Duties',
                       'channel': 'Foresmart Forwarding LTD',
                       'author': 'Foresmart Forwarding LTD',
                       'text': 'They are not just for big business.',
                       'tip': 'They are not just for big business.',
                       'timestamp': 486,
                       'timestamp_seconds': 486,
                       'timestamp_label': '[00:08:06]',
                       'url': 'https://www.youtube.com/watch?v=xQis-DqT_F4&t=486s',
                       'markdown': '[00:08:06](https://www.youtube.com/watch?v=xQis-DqT_F4&t=486s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UQMdReKjkp4',
                       'title': 'Foreign Trade Zones Explained',
                       'channel': 'The Port - Cincinnati',
                       'author': 'The Port - Cincinnati',
                       'text': 'FTZs are designed to make importing cost-efficient, easier, and faster.',
                       'tip': 'FTZs are designed to make importing cost-efficient, easier, and faster.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=UQMdReKjkp4&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=UQMdReKjkp4&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ACipgLYvE0M',
                       'title': '48E. U.S. FREE TRADE ZONE, FTZ',
                       'channel': 'ATMS LOGISTICS, INC.',
                       'author': 'ATMS LOGISTICS, INC.',
                       'text': 'Overall free trade zones offer greater flexibility and broader industrial '
                               'application.',
                       'tip': 'Overall free trade zones offer greater flexibility and broader industrial '
                              'application.',
                       'timestamp': 460,
                       'timestamp_seconds': 460,
                       'timestamp_label': '[00:07:40]',
                       'url': 'https://www.youtube.com/watch?v=ACipgLYvE0M&t=460s',
                       'markdown': '[00:07:40](https://www.youtube.com/watch?v=ACipgLYvE0M&t=460s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Oz3gGfaWAuo',
                       'title': 'Unraveling the Mystery of Foreign Trade Zones for Customs Clearance',
                       'channel': 'e Customs Clearing',
                       'author': 'e Customs Clearing',
                       'text': "it's essential to conduct thorough research and seek guidance from "
                               'industry experts.',
                       'tip': "it's essential to conduct thorough research and seek guidance from industry "
                              'experts.',
                       'timestamp': 137,
                       'timestamp_seconds': 137,
                       'timestamp_label': '[00:02:17]',
                       'url': 'https://www.youtube.com/watch?v=Oz3gGfaWAuo&t=137s',
                       'markdown': '[00:02:17](https://www.youtube.com/watch?v=Oz3gGfaWAuo&t=137s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tK-Qkj_34fk',
                       'title': 'What is a foreign trade zone in Texas?',
                       'channel': 'WFAA',
                       'author': 'WFAA',
                       'text': 'TISISWA ENCORGSFORIN+@ TAD.',
                       'tip': 'TISISWA ENCORGSFORIN+@ TAD.',
                       'timestamp': 193,
                       'timestamp_seconds': 193,
                       'timestamp_label': '[00:03:13]',
                       'url': 'https://www.youtube.com/watch?v=tK-Qkj_34fk&t=193s',
                       'markdown': '[00:03:13](https://www.youtube.com/watch?v=tK-Qkj_34fk&t=193s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q6.'}]}
