from __future__ import annotations

CHAPTER_10 = {'id': 'Q10',
 'chapter_id': 'Q10',
 'chapter_number': 10,
 'question_number': 10,
 'slug': 'carbon-markets-compliance-systems-voluntary-demand-credit-integrity',
 'question_prompt': 'How do compliance and voluntary carbon markets actually price, verify, and move a '
                    'credit, and which integrity questions kill a transaction?',
 'kicker': 'Q10 / THE BIG MONEY PLAYBOOKS',
 'title': 'Carbon Markets: Compliance Systems, Voluntary Demand, and Credit Integrity',
 'subtitle': 'Cap-and-trade versus baseline-and-credit systems, allowances compared with offsets, '
             'registries and standards including Verra, Gold Standard and ACR, additionality and '
             'permanence tests, who does what among developers, brokers, verifiers and corporate buyers, '
             'greenwashing critiques and research on how few credits represent real reductions, '
             'reforestation risk and the path to scale, project registration walkthroughs, and carbon '
             'pathways for tribes, First Nations and Alaska Natives',
 'layout_template': 'expert_commentary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one unit of account — one metric ton of CO2 equivalent '
                      'per credit — then split hard on whether that ton is real. Compliance desks describe '
                      'mandatory caps that decrease every year, allowances priced $15-50 per tonne, and a '
                      'compliance market value reported near $1.5 trillion in 2024 against a voluntary '
                      'market near $2.5 billion in 2023. Integrity researchers report a 2024 study finding '
                      'under 16% of credits real and a Science finding of 13% of tradable forest credits '
                      'real. Developers and insurers counter that the binding constraint is risk '
                      'perception, not science: Stanford surveys found 55% of buyers willing to pay $60 to '
                      '$90 per tonne more for nearly risk-free credits while 87% of developers claim they '
                      'can supply at that price. [Carbon Decoded — 174n70UVVCA @ 00:00:18] [NJMH Nexus — '
                      'RCEpMcJRIIQ @ 00:04:48] [Stanford Woods Institute for the Environment — 7CmgwbVeCRs '
                      '@ 00:02:53] [We Are the Earth — ak55rnYyFNw @ 00:03:39]',
 'key_metrics': [{'label': 'Buyer Premium for Near-Risk-Free Reforestation Tonnes',
                  'metric': 'Buyer Premium for Near-Risk-Free Reforestation Tonnes',
                  'value': '55% of buyers willing to spend $60 to $90 per tonne more; 87% of developers '
                           'say they can produce at that price',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Connor Nolan reporting headline price-alignment result from parallel online '
                             'surveys of 100 project developers and 100 corporate buyers',
                  'source': '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ 00:02:53]'},
                 {'label': 'Compliance vs Voluntary Market Value Gap',
                  'metric': 'Compliance vs Voluntary Market Value Gap',
                  'value': 'Compliance market 2024 about $1.5 trillion',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'NJMH Nexus contrasting allowance-based compliance turnover with the '
                             'credit-based voluntary market while explaining allowances versus credits',
                  'source': '[NJMH Nexus — RCEpMcJRIIQ @ 00:04:48]'},
                 {'label': 'Issuance Collapse From Peak',
                  'metric': 'Issuance Collapse From Peak',
                  'value': 'Peak about 500 million tons in 2021 falling to closer to 300 million ton last '
                           'year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Gautam Jane describing the issuance drop he calls a huge drop, alongside '
                             'roughly 2.5 billion credits issued since 2018',
                  'source': '[Center on Global Energy Policy — BKwL72_yc0A @ 00:07:45] [NJMH Nexus — '
                            'RCEpMcJRIIQ @ 00:07:06]'},
                 {'label': 'Tribal Share of California-Issued US Forest Credits',
                  'metric': 'Tribal Share of California-Issued US Forest Credits',
                  'value': 'About 42% — roughly 96.8 million of 230.5 million credits',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Suomi Group quantifying tribal and Alaska Native project share of US forest '
                             'credits issued under the California program',
                  'source': '[Suomi Group — E7ql35IJEIg @ 00:00:18]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every speaker starts from the same atomic unit and builds divergent '
                              'businesses on top of it. A credit is one metric ton of CO2 equivalent '
                              'removed, reduced, or avoided against an established baseline [Center on '
                              'Global Energy Policy — BKwL72_yc0A @ 00:05:56], and South Pole frames '
                              'issuance routes as planting trees, stopping deforestation, or replacing '
                              'open fires with efficient cookstoves, with credit count based strictly on '
                              'the tons of CO2 a project saves [South Pole — JXcp-E1bJzg @ 00:00:43]. Kate '
                              'Bakal draws the distinction that compliance desks live or die by: an '
                              'allowance is a permit to emit one ton CO2e for a period, while a credit is '
                              'a certificate for one metric ton of reduction [Kate Bakal — oCbICKT-BdY @ '
                              '00:01:28]. NJMH Nexus hammers the same split and calls it a key difference, '
                              'adding that one market is a requirement and the other is a choice [NJMH '
                              'Nexus — RCEpMcJRIIQ @ 00:01:50]. Carbon University closes the loop on '
                              'bookkeeping: every credit issued under a major standard is assigned a '
                              'unique serial number, and the registry is the public ledger system of the '
                              'carbon market, the primary mechanism preventing double counting [Carbon '
                              'University — nK9Umt8yor0 @ 00:00:17].',
                              'Consensus number two: compliance markets are mandatory, supervised, and '
                              'tighten on a schedule. Kate Bakal states that compliance markets are '
                              'strictly regulated and supervised by governmental bodies, that emitters '
                              'must hold allowances for every ton of greenhouse gas they emit, and that '
                              'the cap decreases every year ensuring total emissions fall [Kate Bakal — '
                              'oCbICKT-BdY @ 00:02:02]. Carbon Market News is blunt about why the label '
                              "exists — compliance because it's mandatory — and warns there is not one "
                              'compliance carbon market but many around the globe, each acting '
                              'independently [Carbon Market News — W006Mvsoujc @ 00:02:47]. NJMH Nexus '
                              'places the EU ETS as the biggest, running since 2005, with the EU cutting '
                              '62% by 2030, and California beginning in 2013 covering 76% of state '
                              'emissions and linked to Quebec [NJMH Nexus — RCEpMcJRIIQ @ 00:03:07]. '
                              'allaboutsustainability reduces the design to a permission slip for one ton '
                              'of CO2 and notes the cap gets lower over time, pushing everyone to pollute '
                              'less [allaboutsustainability — Ooidj1zP4JQ @ 00:01:57].',
                              'Consensus number three is the integrity test itself, and here supply-side '
                              'regulators and project auditors use nearly identical language. Kate Bakal '
                              'lists four criteria — real, additional, verifiable, permanent — plus no '
                              'negative local-community impact [Kate Bakal — oCbICKT-BdY @ 00:05:20]. '
                              'Jason Lee reports Singapore drew its eligibility criteria from CORSIA and '
                              'ICVCM: no double counting, additional, real, quantified, verified, '
                              'permanent, no net harm, no leakage, and he makes no bones about the goal of '
                              'not getting rubbish credits into the system backing a 5% allowance [Center '
                              'on Global Energy Policy — BKwL72_yc0A @ 00:20:11]. Gautam Jane found broad '
                              'alignment across jurisdictions on the core integrity features on the supply '
                              'side, while demand-side rules lag [Center on Global Energy Policy — '
                              "BKwL72_yc0A @ 00:11:39]. Carbon Decoded supplies the auditor's working "
                              'version: the regulatory test and the financial test [Carbon Decoded — '
                              '174n70UVVCA @ 00:01:42]. South Pole confirms standards verify that projects '
                              'could not have been developed without carbon revenue [South Pole — '
                              'JXcp-E1bJzg @ 00:01:03].'],
               'table': {'caption': 'Baseline architecture every speaker treats as prerequisite before a '
                                    'single tonne is priced [Kate Bakal — oCbICKT-BdY @ 00:01:28] [Carbon '
                                    'University — nK9Umt8yor0 @ 00:00:17]',
                         'headers': ['Building Block',
                                     'Practitioner Definition',
                                     'Why It Is Prerequisite',
                                     'Expert Source'],
                         'rows': [['The credit unit',
                                   'One metric ton CO2 equivalent removed, reduced, or avoided versus an '
                                   'established baseline',
                                   'Without a fixed unit nothing can be serialized, traded, or retired '
                                   'across registries',
                                   '[Center on Global Energy Policy — BKwL72_yc0A @ 00:05:56]'],
                                  ['Allowance versus credit',
                                   'Allowance is a permit to emit one ton CO2e for a period; credit is a '
                                   'certificate for one ton of reduction',
                                   'Confusing the two mixes a mandatory holding obligation with a '
                                   'voluntary claim instrument',
                                   '[Kate Bakal — oCbICKT-BdY @ 00:01:28]'],
                                  ['Falling cap mechanics',
                                   'Emitters must hold allowances for every ton emitted and the cap '
                                   'decreases every year',
                                   'The annual decline is what forces abatement spend rather than '
                                   'indefinite permit recycling',
                                   '[Kate Bakal — oCbICKT-BdY @ 00:02:02]'],
                                  ['Serialization and registry ledger',
                                   'Every credit under a major standard gets a unique serial number inside '
                                   'a public ledger system',
                                   'It is the primary mechanism preventing double counting across '
                                   'issuance, transfer, and retirement',
                                   '[Carbon University — nK9Umt8yor0 @ 00:00:17]'],
                                  ['Additionality screening',
                                   'Auditors apply the regulatory test and the financial test before a '
                                   'methodology issues anything',
                                   'Projects that would have happened anyway create paper tonnes that '
                                   'buyers later write off',
                                   '[Carbon Decoded — 174n70UVVCA @ 00:01:42]'],
                                  ['Third-party validation then verification',
                                   'Auditors validate documentation plus a site visit, then verify '
                                   'reported tonnage before issuance and sale',
                                   'Separating validation from verification stops self-reported tonnage '
                                   'from reaching buyers unchecked',
                                   '[Kate Bakal — fCGN_UhVZw0 @ 00:03:00]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Carbon Market News teaches the compliance arithmetic with a worked example '
                              'operators can run on a napkin: a cap of 100 tons per year, Company A on '
                              'coal emitting 150 tons, Company B on wind emitting 50 tons and granted 50 '
                              'extra tons of allowances to sell or bank, leaving A to source 50 tons by '
                              'buying allowances or developing projects [Carbon Market News — W006Mvsoujc '
                              '@ 00:01:41]. allaboutsustainability runs the mirror version — Company A '
                              'emits 50 of 100 allowed leaving 50 extra credits, Company B emits 120 '
                              'against 100 and buys the 50 — and calls it trading baseball cards but for '
                              'saving the planet [allaboutsustainability — Ooidj1zP4JQ @ 00:01:00]. '
                              'Chandrashekhar Chincholkar runs the Indian CCTS version: a company allowed '
                              '1,000 tons that emits only 800 is issued certificates for the 200 surplus '
                              'and can trade them [The Institute of Company Secretaries of India — '
                              'rJaRdXXtpFo @ 00:30:12]. Access is gated: Carbon Market News states a '
                              'private investor cannot directly participate and must buy the ETFs, while '
                              'professionals reach the European Energy Exchange [Carbon Market News — '
                              'W006Mvsoujc @ 00:07:06].',
                              'Pricing is where the speakers get specific and openly contradictory. Kate '
                              'Bakal puts the compliance range at $15 to $50 per tCO2e [Kate Bakal — '
                              'oCbICKT-BdY @ 00:08:39], while NJMH Nexus quotes allowances at $35 to about '
                              '$100 per ton against voluntary credits at $5 to $15 [NJMH Nexus — '
                              'RCEpMcJRIIQ @ 00:05:59]. Chincholkar reports EU ETS historically at a €20 '
                              'low and a €120 high, Germany moving €25 to €55 by 2026-27, and India likely '
                              'starting at $10 to $15 [The Institute of Company Secretaries of India — '
                              'rJaRdXXtpFo @ 00:26:17]; separately he puts removal credits at $120, $140, '
                              'and $180 per certificate [The Institute of Company Secretaries of India — '
                              'rJaRdXXtpFo @ 00:45:14]. Suomi Group gives tribal desks the live marks: '
                              'voluntary US forest at $7.75 for avoidance and $18.25 for removal in early '
                              'November 2026 [Suomi Group — E7ql35IJEIg @ 00:06:40]. '
                              'RegenerativeagricultureX reports an Australian spot price moving from about '
                              '15 over the past year to 41.50, which it attributes to lack of supply plus '
                              'high demand [RegenerativeagricultureX — c4EcfBa2qhc @ 00:05:27].',
                              'Project-side mechanics are a sequence with a funding hole in the middle. '
                              'Kate Bakal lists the developer duties — vision, location, business and '
                              'financial model, go-to-market, partners, in-house versus outsource, '
                              'registration — then warns of a cash gap of up to several years to first '
                              'revenue plus a fee stack of registration and issuance fees to the program, '
                              'consultants, auditors, auditor accreditation and annual fees, buyer account '
                              'registration fees, and exchange listing fees [Kate Bakal — fCGN_UhVZw0 @ '
                              '00:06:34]. RegenerativeagricultureX documents the field version at Sturt '
                              'Vale station, 290 kilometres northeast of Adelaide and approximately 100 '
                              'square kilometres, where the Human Induced Regeneration method requires '
                              'woody vegetation currently below 2 metres with potential to reach 2 metres '
                              'and 20% canopy cover over the 25-year project period '
                              '[RegenerativeagricultureX — c4EcfBa2qhc @ 00:03:21]. Miguel Moraes states '
                              'Re.green jumped straight to operations, then closed the commercial deal, '
                              'then went to the finance sector, while his ideal order is secure finance, '
                              'then commercial deal, then implement [Stanford Woods Institute for the '
                              'Environment — 7CmgwbVeCRs @ 00:28:44]. Rachel Dunkel adds that carbon '
                              'market insurance has been fully available for about three years [Stanford '
                              'Woods Institute for the Environment — 7CmgwbVeCRs @ 00:16:28]. '
                              '[RegenerativeagricultureX — c4EcfBa2qhc @ 00:02:02]'],
               'table': {'caption': 'Live price marks, fee stacks, and access routes as the operators '
                                    'quoted them [Kate Bakal — oCbICKT-BdY @ 00:08:39] [Suomi Group — '
                                    'E7ql35IJEIg @ 00:06:40]',
                         'headers': ['Mechanic or Instrument',
                                     'Exact Number Spoken',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['Compliance allowance price band',
                                   'Compliance price range of $15 to $50 per tCO2e',
                                   'Sets the ceiling an emitter will pay before abating in-house instead',
                                   '[Kate Bakal — oCbICKT-BdY @ 00:08:39]'],
                                  ['Allowance versus voluntary spread',
                                   'Allowances $35 to about $100 per ton against voluntary credits at $5 '
                                   'to $15',
                                   'The spread is why compliance eligibility is the single biggest value '
                                   'lever on a project',
                                   '[NJMH Nexus — RCEpMcJRIIQ @ 00:05:59]'],
                                  ['Voluntary US forest marks',
                                   '$7.75 for avoidance and $18.25 for removal in early November 2026',
                                   'Removal framing roughly doubles realized revenue per tonne on the same '
                                   'acreage',
                                   '[Suomi Group — E7ql35IJEIg @ 00:06:40]'],
                                  ['Removal credit premium',
                                   'Removal carbon trading in the range of $120, $140, $180 per '
                                   'certificate',
                                   'Durable removals clear far above compliance allowances, pulling '
                                   'capital toward engineered storage',
                                   '[The Institute of Company Secretaries of India — rJaRdXXtpFo @ '
                                   '00:45:14]'],
                                  ['Australian spot repricing',
                                   'Spot price moved from about 15 over the past year to 41.50 today',
                                   'Supply shortage plus corporate social-responsibility demand repriced '
                                   'existing contracted projects',
                                   '[RegenerativeagricultureX — c4EcfBa2qhc @ 00:05:27]'],
                                  ['Indigenous revenue split negotiation',
                                   'ABSA partners keep 80 to 90% of offset revenue; BC paid $10 CAD per '
                                   'ton in FY2025-26',
                                   'The split and the fixed forward price together decide whether the '
                                   'project is worth signing',
                                   '[Suomi Group — E7ql35IJEIg @ 00:02:50]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the Operators Do Before They Sign Anything',
                           'body': 'Suomi Group tells Indigenous counterparties to confirm entitlement in '
                                   'writing, pick the market first, and fund an independent feasibility '
                                   'study, and to watch for fee traps, costs taken before the split, '
                                   'perpetual exclusivity, lock in to one registry and low fixed forward '
                                   'prices [Suomi Group — E7ql35IJEIg @ 00:08:53] [Suomi Group — '
                                   'E7ql35IJEIg @ 00:07:22]. Carbon University adds that due diligence on '
                                   'the standard is as important as due diligence on the individual '
                                   'project [Carbon University — nK9Umt8yor0 @ 00:05:22].',
                           'items': ['Own the carbon outright where possible and negotiate the split in '
                                     'the 60 to 80% range rather than accepting the first offer [Suomi '
                                     'Group — E7ql35IJEIg @ 00:07:22]',
                                     'Demand retirement records before accepting any neutrality claim — a '
                                     'company that cannot produce them is making a claim it cannot '
                                     'substantiate [Carbon University — nK9Umt8yor0 @ 00:01:07]',
                                     'Price-sanity test the offer: a couple of dollars signals corners '
                                     'cut, and high-quality reforestation ran about $24 per ton in 2025 '
                                     '[We Are the Earth — ak55rnYyFNw @ 00:05:48]',
                                     'Name the insured party deliberately — insuring the buyer or the '
                                     'carbon standard one step removed lets the policy cover all causes of '
                                     'non-delivery, under-delivery, or reversal [Stanford Woods Institute '
                                     'for the Environment — 7CmgwbVeCRs @ 00:19:57]']},
               'sop_steps': [{'step': 1,
                              'title': 'Pick the market and the standard before touching land',
                              'action': 'Decide compliance versus voluntary, then select the registry '
                                        'whose methodology and eligibility actually fit the asset.',
                              'detail': 'Suomi Group instructs operators to pick the market first and fund '
                                        'an independent feasibility study [Suomi Group — E7ql35IJEIg @ '
                                        '00:08:53]. Carbon University notes standard selection is a '
                                        'material procurement decision across methodology quality, '
                                        'co-benefit frameworks, and compliance eligibility, with ACR '
                                        'eligible in certain California cap-and-trade compliance pathways '
                                        '[Carbon University — nK9Umt8yor0 @ 00:04:29].'},
                             {'step': 2,
                              'title': 'Run the satellite screen, then ground-truth it',
                              'action': "Order a Stage 1 satellite carbon assessment against the method's "
                                        'eligibility thresholds, then verify on foot.',
                              'detail': 'At Sturt Vale the Human Induced Regeneration method required '
                                        'woody vegetation below 2 metres with potential to reach 2 metres '
                                        'and 20% canopy cover over the 25-year project period, and once '
                                        'contracts were sorted a ground-truthing team came out to confirm '
                                        'the satellite assessment [RegenerativeagricultureX — c4EcfBa2qhc '
                                        '@ 00:03:21] [RegenerativeagricultureX — c4EcfBa2qhc @ 00:03:35].'},
                             {'step': 3,
                              'title': 'Clear registration, methodology, monitoring, and independent '
                                       'verification',
                              'action': 'Move through the issuance chain in order and keep the auditor '
                                        'split between validation and verification.',
                              'detail': 'Chincholkar sequences it as identify project, registration, '
                                        'methodology, DMR monitoring, independent verification, issuance '
                                        'in demat, then trading or retirement [The Institute of Company '
                                        'Secretaries of India — rJaRdXXtpFo @ 00:47:26]. Kate Bakal '
                                        'specifies that third-party auditors validate documentation plus a '
                                        'site visit, then verify the reported tonnage before issuance and '
                                        'sale [Kate Bakal — fCGN_UhVZw0 @ 00:03:00].'},
                             {'step': 4,
                              'title': 'Bridge the cash gap with offtake plus risk transfer',
                              'action': 'Lock a bankable offtake with milestone-based payments and attach '
                                        'the insurance the lender will ask for.',
                              'detail': 'Kate Bakal warns of a cash gap of up to several years to first '
                                        'revenue, and that the right partner gives not only money but '
                                        'expertise of launching and running projects similar to yours '
                                        '[Kate Bakal — fCGN_UhVZw0 @ 00:06:34]. Connor Nolan lists '
                                        'offtakes with milestone-based payments rather than '
                                        'pay-on-delivery only, plus grants and loans for feasibility and '
                                        'capacity [Stanford Woods Institute for the Environment — '
                                        '7CmgwbVeCRs @ 00:05:00], and Rachel Dunkel reports banks ask '
                                        'whether nonpayment insurance is available as a requirement for '
                                        'debt financing [Stanford Woods Institute for the Environment — '
                                        '7CmgwbVeCRs @ 00:35:04].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ["The sharpest split is over what a tonne should cost. Carbon Decoded's "
                              'analyst treats price as a permanence signal: engineered storage such as '
                              'direct air capture runs several hundred dollars a tonne, and the verdict is '
                              'blunt, cheap credits are cheap for a reason, with the $2 credit and the '
                              'hundreds-of-dollars credit described as different products rather than '
                              'different discounts [Carbon Decoded — 174n70UVVCA @ 00:07:23]. We Are the '
                              "Earth's host DG lands in a narrower band, pricing high-quality "
                              'reforestation at roughly $24 a tonne in 2025 and noting removals carry a '
                              'significant premium, while insisting a cheap credit and an honest credit '
                              'are rarely the same thing [We Are the Earth — ak55rnYyFNw @ 00:05:48]. '
                              'Against both, the compliance-side numbers look almost conservative: '
                              'allowances trade from $35 up to about $100 a ton while voluntary credits '
                              'sit at $5 to $15 [NJMH Nexus — RCEpMcJRIIQ @ 00:05:59], and Kate Bakal puts '
                              'the compliance range at $15 to $50 per tCO2e [Kate Bakal — oCbICKT-BdY @ '
                              '00:08:39]. So the disagreement is not merely numeric. One camp prices '
                              'certainty of storage, the other prices a legal obligation to surrender, and '
                              'the two curves barely touch.',
                              'On who should carry the risk, the Stanford panel openly split. Connor '
                              "Nolan's parallel surveys of 100 project developers and 100 corporate buyers "
                              'found 55% of buyers willing to spend $60 to $90 per tonne more for credits '
                              'with the risk stripped out, and 87% of developers claiming they could '
                              'produce them at that price, an apparent match that dissolved once '
                              'responsibility was assigned, because responsibility generally flows '
                              'outward, with demand pushing risk down to developers and suppliers pushing '
                              'it back toward third parties and buyers [Stanford Woods Institute for the '
                              'Environment — 7CmgwbVeCRs @ 00:02:53]. Rachel Dunkel of Kita rejects that '
                              'default: you cannot get insurance for you doing the bad thing, so a '
                              'developer policy covers only unavoidable reversals, whereas insuring the '
                              'buyer or the carbon standard, one step removed, lets a single policy cover '
                              'every cause of non-delivery, under-delivery or reversal [Stanford Woods '
                              'Institute for the Environment — 7CmgwbVeCRs @ 00:18:46]. Miguel Moraes of '
                              'Re.green pushes the fight upstream, arguing raters assess contextual '
                              "landscape risk instead of the residual risk left after a project's own "
                              'mitigation [Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                              '00:30:47]. Julia Strong answers with bankable offtakes and creditworthy '
                              'buyers; Moraes answers that mobilization is very slow and not a short-term '
                              'reality [Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                              '00:32:09].',
                              'The third fault line is whether credits reach buyers through a government '
                              'turnstile or an open market. Jason Lee describes Singapore letting taxable '
                              'emitters settle only 5% of the bill with international carbon credits, '
                              'screened so that, in his blunt phrasing, rubbish credits do not get into '
                              'the system [Center on Global Energy Policy — BKwL72_yc0A @ 00:20:11]. '
                              'Eligibility is fixed by a working group of about 70 experts drawing on '
                              'CORSIA and ICVCM criteria, and supply arrives through highly negotiated '
                              'government-to-government implementation agreements with 11 countries that '
                              'name projects, methodologies and corresponding-adjustment mechanics [Center '
                              "on Global Energy Policy — BKwL72_yc0A @ 00:22:31]. Andrea Clark's EU design "
                              'is tighter still: international credits only from 2036, capped at up to 5% '
                              'of net greenhouse gas emissions, with 260 million allowances set aside, '
                              'procurement run through a Commission-managed facility, and a separate '
                              'legislative proposal towards the end of the year [Center on Global Energy '
                              "Policy — BKwL72_yc0A @ 00:48:38]. Kate Bakal's voluntary route needs no "
                              'turnstile at all: buy direct, through an exchange, or through retailers '
                              'that work best for small amounts at prices higher than exchange, with '
                              'brokers assembling diversified portfolios [Kate Bakal — fCGN_UhVZw0 @ '
                              '00:06:02]. Same commodity, three entirely different access doors.'],
               'key_metrics': [{'label': 'Buyer premium for de-risked reforestation tonnes',
                                'metric': 'Buyer premium for de-risked reforestation tonnes',
                                'value': '$60 to $90 per tonne more, cited by 55% of buyers',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Connor Nolan's parallel surveys of 100 developers and 100 "
                                           'corporate buyers found buyers willing to pay that uplift for '
                                           'credits with risk stripped out.',
                                'source': '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                                          '00:02:53]'},
                               {'label': 'Developers claiming they can supply at that premium',
                                'metric': 'Developers claiming they can supply at that premium',
                                'value': '87% of developers surveyed',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Supply-side respondents said they could produce such credits '
                                           'at the same price band buyers named, which is why Nolan called '
                                           'the gap a disagreement about risk, not price.',
                                'source': '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                                          '00:02:53]'},
                               {'label': 'Singapore ceiling for international credits against carbon tax',
                                'metric': 'Singapore ceiling for international credits against carbon tax',
                                'value': '5% of the taxable bill',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Jason Lee ties the narrow ceiling to Singapore's "
                                           'alternative-energy constraints and to keeping low-quality '
                                           'credits out of the system.',
                                'source': '[Center on Global Energy Policy — BKwL72_yc0A @ 00:20:11]'},
                               {'label': 'Australian spot price move reported by a station manager',
                                'metric': 'Australian spot price move reported by a station manager',
                                'value': 'about 15 up to 41.50',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Simon Robinson checked the spot price the day of filming and '
                                           'attributed the move to lack of supply plus demand from '
                                           'corporate social responsibility pressure.',
                                'source': '[RegenerativeagricultureX — c4EcfBa2qhc @ 00:05:27]'}],
               'table': {'caption': 'Side-by-side playbooks where the practitioners openly diverge on '
                                    'price, risk-holding, capital order and market access [Stanford Woods '
                                    'Institute for the Environment — 7CmgwbVeCRs @ 00:18:46]',
                         'headers': ['Fault Line In Dispute',
                                     'Playbook A And Who Runs It',
                                     'Playbook B And Who Runs It',
                                     'Expert Source'],
                         'rows': [['What a credible tonne should actually cost',
                                   'Pay several hundred dollars a tonne for engineered storage certainty',
                                   'Buy the $2 credit and absorb the integrity discount later',
                                   '[Carbon Decoded — 174n70UVVCA @ 00:07:23]'],
                                  ['Which party should be the named insured',
                                   'Insure the buyer or standard one step removed, covering all causes',
                                   'Insure the developer, limited strictly to unavoidable reversals only',
                                   '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                                   '00:18:46]'],
                                  ['Order of operations for a restoration project',
                                   'Ideal order: secure finance, then commercial deal, then implement '
                                   'planting',
                                   'What Re.green actually did: straight to operations, then deal, then '
                                   'finance',
                                   '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                                   '00:28:44]'],
                                  ['Which finance template unlocks nature-based removal',
                                   'Infrastructure finance and low-cost debt, with bankable offtakes '
                                   'acting like power purchase agreements',
                                   'Venture-style upfront equity, which Moraes calls very slow to mobilize',
                                   '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ '
                                   '00:32:09]'],
                                  ['How credits should reach a corporate buyer',
                                   'State turnstile: prescriptive government-to-government agreements with '
                                   '11 countries naming projects',
                                   'Open access: buy direct, via exchange, or via retailers and brokers',
                                   '[Center on Global Energy Policy — BKwL72_yc0A @ 00:22:31]; [Kate Bakal '
                                   '— fCGN_UhVZw0 @ 00:05:08]'],
                                  ['Who owns the next decade of issuance',
                                   'Article 6.4 credits carrying automatic corresponding adjustments '
                                   'capture compliance buyers',
                                   'Private standards keep the bulk of corporate demand if the UN '
                                   'mechanism drags',
                                   '[Carbon University — nK9Umt8yor0 @ 00:06:17]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive firsthand failure is paying for tonnes that were never '
                              'there. Carbon Decoded walks through the January 2023 Guardian, Die Zeit and '
                              'SourceMaterial nine-month probe that concluded more than 90% of the '
                              'rainforest credits examined were phantom credits, then through Kariba in '
                              'Zimbabwe, bought by Gucci, Volkswagen and Nestle, suspended in 2023 and '
                              'found after a two-year review to have 57% of nearly 27 million credits in '
                              'excess, with developer Carbon Green Investments disputing the finding '
                              "[Carbon Decoded — 174n70UVVCA @ 00:03:59]. We Are the Earth's host puts the "
                              'same wound into sampled numbers: 52 Verra forest projects across 14 '
                              'tropical countries, only 21 of 66 units beating expectation, about 17% '
                              'showing more deforestation, roughly a third using inflated baselines and '
                              'only 19% meeting targets [We Are the Earth — ak55rnYyFNw @ 00:03:39]. Of up '
                              'to 228 million credits issued by the end of 2022, about 35 million were '
                              "judged real [We Are the Earth — ak55rnYyFNw @ 00:03:58]. Carbon Decoded's "
                              'one-line description of the leakage mechanism doubles as a screening '
                              'question for any forest offer on the table: on paper, the project saved '
                              'trees [Carbon Decoded — 174n70UVVCA @ 00:05:30].',
                              "Reversal is where the buffer math breaks. Carbon Decoded cites CarbonPlan's "
                              "2022 finding that wildfires used at least 95% of California's 100-year "
                              'reserve in under ten years, warns that buffers can run dry, and concludes '
                              'this is why permanence drives price when biochar and geologic storage hold '
                              'carbon for hundreds to thousands of years [Carbon Decoded — 174n70UVVCA @ '
                              "00:04:51]. Suomi Group's tribal review supplies the live case: Colville's "
                              'wildfire reversals of 5.53 million tons were covered by the buffer, inside '
                              'an issuance stack where Ahtna and Sealaska each exceed 15 million, Colville '
                              'sits near 14.8 million and White Mountain Apache near 11.6 million [Suomi '
                              "Group — E7ql35IJEIg @ 00:05:30]. Rachel Dunkel's answer is to stop treating "
                              "the standard's pool as the only backstop: Kita writes buffer insurance that "
                              'backstops standard-run buffer pools and is building a permanence trust with '
                              'the American Forest Foundation, endowment-style, to cover long-term '
                              'non-permanence [Stanford Woods Institute for the Environment — 7CmgwbVeCRs '
                              '@ 00:47:47]. Her discipline on political and carbon-rights exposure is '
                              "identical, including a government's power to legislate: you cannot reduce "
                              'that risk to zero, so know your own risk tolerance [Stanford Woods '
                              'Institute for the Environment — 7CmgwbVeCRs @ 00:51:16].',
                              "The final trap is arithmetic. Kate Bakal's warning to developers is the "
                              'huge cash gap, up to several years before first revenue, while fees stack '
                              'from registration and issuance charges to consultants, auditors, auditor '
                              'accreditation and annual fees, buyer account registration and exchange '
                              'listing fees [Kate Bakal — fCGN_UhVZw0 @ 00:06:34]. Suomi Group converts '
                              'that into deal terms: watch for fee traps, costs taken before the split, '
                              'perpetual exclusivity, lock in to one registry and low fixed forward '
                              'prices, negotiate a 60 to 80% share, and better still, own the carbon '
                              'outright [Suomi Group — E7ql35IJEIg @ 00:07:22]. Its worked case runs '
                              '10,000 hectares in Ontario at 1 credit per hectare per year, $30 CAD a '
                              'credit and a 70% share for about $210,000 CAD a year [Suomi Group — '
                              'E7ql35IJEIg @ 00:08:14]. CS Dr. Chandrashekhar Chincholkar prices the '
                              'downside of missing a target in India at up to twice the credit cost: $15 '
                              'at 90 rupees a dollar is 1,350 rupees per carbon certificate, 2,700 rupees '
                              'doubled, carried across 10,000 tons [The Institute of Company Secretaries '
                              'of India — rJaRdXXtpFo @ 00:58:18]. Model the fees, the split and the '
                              'penalty before you model the tonnes.'],
               'key_metrics': [{'label': 'Kariba credits found in excess after suspension',
                                'metric': 'Kariba credits found in excess after suspension',
                                'value': '57% of nearly 27 million credits',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Carbon Decoded reports the Zimbabwe project was suspended in '
                                           '2023 and a two-year review found the excess, while the '
                                           'developer disputes it.',
                                'source': '[Carbon Decoded — 174n70UVVCA @ 00:03:59]'},
                               {'label': 'California 100-year reserve consumed by wildfire',
                                'metric': 'California 100-year reserve consumed by wildfire',
                                'value': 'at least 95% in under ten years',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "CarbonPlan's 2022 work is cited as the reason buffers can run "
                                           'dry and permanence drives price.',
                                'source': '[Carbon Decoded — 174n70UVVCA @ 00:04:51]'},
                               {'label': 'Colville wildfire reversals absorbed by the buffer pool',
                                'metric': 'Colville wildfire reversals absorbed by the buffer pool',
                                'value': '5.53 million tons',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Suomi Group logs the reversal against a tribal issuance stack '
                                           'where Colville sits near 14.8 million tons overall.',
                                'source': '[Suomi Group — E7ql35IJEIg @ 00:05:50]'},
                               {'label': 'Ontario worked case net revenue to the proponent',
                                'metric': 'Ontario worked case net revenue to the proponent',
                                'value': 'about $210,000 CAD a year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Ten thousand hectares at one credit per hectare per year, $30 '
                                           'CAD a credit and a 70% share before costs.',
                                'source': '[Suomi Group — E7ql35IJEIg @ 00:08:14]'}],
               'table': {'caption': 'Failure modes the speakers lived through, with the economics check '
                                    'each one taught afterwards [We Are the Earth — ak55rnYyFNw @ '
                                    '00:03:19]',
                         'headers': ['Failure Mode Reported',
                                     'What Actually Happened On The Ground',
                                     'Economics Check The Speaker Teaches',
                                     'Expert Source'],
                         'rows': [['Inflated baselines turning credits into paper',
                                   'Roughly a third of sampled projects used inflated baselines and only '
                                   '19% met targets',
                                   'Interrogate the baseline method first, because an inflated baseline '
                                   'makes the credits paper',
                                   '[We Are the Earth — ak55rnYyFNw @ 00:03:19]'],
                                  ['Whole methodology families struck from the market',
                                   'ICVCM rejected 8 renewable methodologies, about a third of the market, '
                                   'roughly 236 million unused credits',
                                   'Ask whether your vintage survives a rulebook rejection before you '
                                   'prepay for it',
                                   '[Carbon Decoded — 174n70UVVCA @ 00:02:32]'],
                                  ['Cookstove over-issuance wiping out a category',
                                   'Berkeley found cookstoves averaged more than ten times over-issuance '
                                   'across the sample',
                                   'March 2025 ICVCM ruling knocked out two rulebooks covering 64% of '
                                   'cookstove offsets',
                                   '[We Are the Earth — ak55rnYyFNw @ 00:04:38]'],
                                  ['Buffer pool exhaustion from repeated wildfire',
                                   "Wildfires used at least 95% of California's 100-year reserve in under "
                                   'ten years',
                                   'Buy a buffer insurance backstop over the standard-run pool rather than '
                                   'trusting it alone',
                                   '[Carbon Decoded — 174n70UVVCA @ 00:04:51]; [Stanford Woods Institute '
                                   'for the Environment — 7CmgwbVeCRs @ 00:47:28]'],
                                  ['Developer cash gap before any credit sells',
                                   'First revenue can sit up to several years out while program and audit '
                                   'fees stack',
                                   'Budget registration, issuance, consultant, auditor accreditation and '
                                   'exchange listing fees upfront',
                                   '[Kate Bakal — fCGN_UhVZw0 @ 00:06:34]'],
                                  ["Contract traps swallowing the landowner's share",
                                   'Costs taken before the split, perpetual exclusivity, single-registry '
                                   'lock in, low fixed forward prices',
                                   'Negotiate 60 to 80% of revenue, or better still own the carbon '
                                   'outright',
                                   '[Suomi Group — E7ql35IJEIg @ 00:07:22]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Gates The Speakers Learned By Losing',
                           'body': 'Every one of these gates exists because a named practitioner watched '
                                   'money or credibility disappear through it, and the shortest version of '
                                   'the lesson is that cheap credits are cheap for a reason and you are '
                                   'paying for certainty when you pay up [Carbon Decoded — 174n70UVVCA @ '
                                   '00:06:34].',
                           'items': ['Gate 1, retirement records or no deal: a company claiming to be '
                                     'carbon neutral that cannot produce retirement records is making a '
                                     'claim it cannot substantiate, so pull the serial and the public '
                                     'retirement entry yourself [Carbon University — nK9Umt8yor0 @ '
                                     '00:01:07].',
                                     'Gate 2, insurance will not rescue bad design: you cannot get '
                                     'insurance for you doing the bad thing, so a developer policy only '
                                     'reaches unavoidable reversals and the rest has to be engineered out '
                                     'or shifted to a named insured one step removed [Stanford Woods '
                                     'Institute for the Environment — 7CmgwbVeCRs @ 00:18:13].',
                                     'Gate 3, entitlement and feasibility before spend: confirm '
                                     'entitlement in writing, pick the market first and fund an '
                                     'independent feasibility study, which is exactly how Suomi Group '
                                     'frames the 100,000 tonne a year case at $20 CAD and an 85% share '
                                     '[Suomi Group — E7ql35IJEIg @ 00:08:53].',
                                     'Gate 4, price the penalty, not just the credit: at $15 and 90 rupees '
                                     'a dollar the exposure is 1,350 rupees per carbon certificate, '
                                     'doubling to 2,700 rupees under a penalty of up to twice credit cost '
                                     'before you multiply by 10,000 tons [The Institute of Company '
                                     'Secretaries of India — rJaRdXXtpFo @ 00:58:18]. [The Institute of '
                                     'Company Secretaries of India — rJaRdXXtpFo @ 00:45:14]']}}],
 'pull_quote': 'The tool is not the scam, using it as a permission slip is. [We Are the Earth — '
               'ak55rnYyFNw @ 00:06:25]',
 'diagram_id': 'diag-02',
 'action_checklist': ["Run the auditor's questions on every offer before you wire money, starting with the "
                      'regulatory test and the financial test [Carbon Decoded — 174n70UVVCA @ 00:01:42].',
                      'Pull the registry record and verify the unique serial number plus the public '
                      'retirement date before accepting any neutrality claim from a counterparty [Carbon '
                      'University — nK9Umt8yor0 @ 00:01:07].',
                      'Apply the four-step buyer test: cut first, prefer removal over avoidance, demand an '
                      'independent ICVCM label, and treat a couple of dollars a tonne as corners cut [We '
                      'Are the Earth — ak55rnYyFNw @ 00:07:01].',
                      'Structure offtakes with milestone-based payments rather than pay-on-delivery only, '
                      'and chase grants and loans for feasibility and capacity work [Stanford Woods '
                      'Institute for the Environment — 7CmgwbVeCRs @ 00:05:00].',
                      'Name a single insured party per policy, the entity best placed to absorb that '
                      'liability [Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ 00:17:21], '
                      'and confirm nonpayment insurance is available before you approach a lender '
                      '[Stanford Woods Institute for the Environment — 7CmgwbVeCRs @ 00:35:04].',
                      'Negotiate a 60 to 80% share of offset revenue, refuse costs taken before the split, '
                      'and reject perpetual exclusivity or single-registry lock in [Suomi Group — '
                      'E7ql35IJEIg @ 00:07:22].'],
 'statutory_citations': [{'title': 'Center on Global Energy Policy — Carbon Markets Webinar: The Path '
                                   'Forward for Carbon Credit Markets [00:20:11]',
                          'url': 'https://www.youtube.com/watch?v=BKwL72_yc0A&t=1211s',
                          'relevance': "Primary practitioner testimony on Singapore's 5% international "
                                       'credit ceiling and screening low-quality credits out of a carbon '
                                       'tax system.'},
                         {'title': 'Stanford Woods Institute for the Environment — Risk, responsibility, '
                                   'and the path to scale for reforestation carbon credits | Webinar '
                                   '[00:02:53]',
                          'url': 'https://www.youtube.com/watch?v=7CmgwbVeCRs&t=173s',
                          'relevance': 'Primary practitioner testimony on surveyed buyer premiums, '
                                       'developer supply claims and how reforestation risk responsibility '
                                       'flows outward.'},
                         {'title': 'Suomi Group — Can US & Canadian First Nations and Tribes benefit from '
                                   'Carbon Credits? [00:07:22]',
                          'url': 'https://www.youtube.com/watch?v=E7ql35IJEIg&t=442s',
                          'relevance': 'Primary practitioner testimony on revenue-split negotiating '
                                       'ranges, fee traps, exclusivity and registry lock in for landowning '
                                       'sovereigns.'},
                         {'title': 'Carbon University — Verra, Gold Standard, ACR et al: Carbon Registries '
                                   '& Standards Explained (Carbon Offsets 101, Pt4/5) [00:05:22]',
                          'url': 'https://www.youtube.com/watch?v=nK9Umt8yor0&t=322s',
                          'relevance': 'Primary practitioner testimony on registry mechanics, '
                                       'serialization, retirement records and standard-level due '
                                       'diligence.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '174n70UVVCA',
                       'title': 'What Is Additionality in Carbon Credits? (And Why It Matters)',
                       'channel': 'Carbon Decoded',
                       'author': 'Carbon Decoded',
                       'text': 'Cheap credits are cheap for a reason.',
                       'tip': 'Cheap credits are cheap for a reason.',
                       'timestamp': 394,
                       'timestamp_seconds': 394,
                       'timestamp_label': '[00:06:34]',
                       'url': 'https://www.youtube.com/watch?v=174n70UVVCA&t=394s',
                       'markdown': '[00:06:34](https://www.youtube.com/watch?v=174n70UVVCA&t=394s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RCEpMcJRIIQ',
                       'title': 'Carbon Markets Explained: Voluntary vs. Compliance Markets (Updated '
                                'Guide) | NJMH Nexus',
                       'channel': 'NJMH Nexus',
                       'author': 'NJMH Nexus',
                       'text': "That's trillion with a T.",
                       'tip': "That's trillion with a T.",
                       'timestamp': 288,
                       'timestamp_seconds': 288,
                       'timestamp_label': '[00:04:48]',
                       'url': 'https://www.youtube.com/watch?v=RCEpMcJRIIQ&t=288s',
                       'markdown': '[00:04:48](https://www.youtube.com/watch?v=RCEpMcJRIIQ&t=288s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ziq6yQ3iudM',
                       'title': 'The Importance of the Voluntary Carbon Market',
                       'channel': 'ISDA',
                       'author': 'ISDA',
                       'text': 'having one set of documents allows users to trade carbon credits more '
                               'easily and globally.',
                       'tip': 'having one set of documents allows users to trade carbon credits more '
                              'easily and globally.',
                       'timestamp': 57,
                       'timestamp_seconds': 57,
                       'timestamp_label': '[00:00:57]',
                       'url': 'https://www.youtube.com/watch?v=ziq6yQ3iudM&t=57s',
                       'markdown': '[00:00:57](https://www.youtube.com/watch?v=ziq6yQ3iudM&t=57s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JXcp-E1bJzg',
                       'title': 'Carbon credits explained',
                       'channel': 'South Pole',
                       'author': 'South Pole',
                       'text': 'once issued each credit is assigned a unique identifier and registered in '
                               'publicly available Registries.',
                       'tip': 'once issued each credit is assigned a unique identifier and registered in '
                              'publicly available Registries.',
                       'timestamp': 80,
                       'timestamp_seconds': 80,
                       'timestamp_label': '[00:01:20]',
                       'url': 'https://www.youtube.com/watch?v=JXcp-E1bJzg&t=80s',
                       'markdown': '[00:01:20](https://www.youtube.com/watch?v=JXcp-E1bJzg&t=80s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'W006Mvsoujc',
                       'title': 'Compliance Carbon Markets explained | Carbon Credit Investing 2021',
                       'channel': 'Carbon Market News',
                       'author': 'Carbon Market News',
                       'text': "if you're a private investor you cannot directly participate in this you "
                               'have to buy the etfs.',
                       'tip': "if you're a private investor you cannot directly participate in this you "
                              'have to buy the etfs.',
                       'timestamp': 426,
                       'timestamp_seconds': 426,
                       'timestamp_label': '[00:07:06]',
                       'url': 'https://www.youtube.com/watch?v=W006Mvsoujc&t=426s',
                       'markdown': '[00:07:06](https://www.youtube.com/watch?v=W006Mvsoujc&t=426s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Ooidj1zP4JQ',
                       'title': 'How Carbon Markets Work: Explained Simply!',
                       'channel': 'allaboutsustainability',
                       'author': 'allaboutsustainability',
                       'text': 'The cap gets lower over time, pushing everyone to pollute less.',
                       'tip': 'The cap gets lower over time, pushing everyone to pollute less.',
                       'timestamp': 117,
                       'timestamp_seconds': 117,
                       'timestamp_label': '[00:01:57]',
                       'url': 'https://www.youtube.com/watch?v=Ooidj1zP4JQ&t=117s',
                       'markdown': '[00:01:57](https://www.youtube.com/watch?v=Ooidj1zP4JQ&t=117s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'oCbICKT-BdY',
                       'title': 'Compliance carbon markets: Definition, Trading systems (Cap and Trade, '
                                'Baseline and Credit), Size',
                       'channel': 'Kate Bakal',
                       'author': 'Kate Bakal',
                       'text': 'the cap decreases every year ensuring that total emissions fall.',
                       'tip': 'the cap decreases every year ensuring that total emissions fall.',
                       'timestamp': 122,
                       'timestamp_seconds': 122,
                       'timestamp_label': '[00:02:02]',
                       'url': 'https://www.youtube.com/watch?v=oCbICKT-BdY&t=122s',
                       'markdown': '[00:02:02](https://www.youtube.com/watch?v=oCbICKT-BdY&t=122s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fCGN_UhVZw0',
                       'title': 'VOLUNTARY CARBON MARKET participants - who does what',
                       'channel': 'Kate Bakal',
                       'author': 'Kate Bakal',
                       'text': 'but one of them is a huge cash gap.',
                       'tip': 'but one of them is a huge cash gap.',
                       'timestamp': 394,
                       'timestamp_seconds': 394,
                       'timestamp_label': '[00:06:34]',
                       'url': 'https://www.youtube.com/watch?v=fCGN_UhVZw0&t=394s',
                       'markdown': '[00:06:34](https://www.youtube.com/watch?v=fCGN_UhVZw0&t=394s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fCGN_UhVZw0',
                       'title': 'VOLUNTARY CARBON MARKET participants - who does what',
                       'channel': 'Kate Bakal',
                       'author': 'Kate Bakal',
                       'text': 'typically carbon retailers work best if you want to purchase small amount '
                               'of carbon credits.',
                       'tip': 'typically carbon retailers work best if you want to purchase small amount '
                              'of carbon credits.',
                       'timestamp': 362,
                       'timestamp_seconds': 362,
                       'timestamp_label': '[00:06:02]',
                       'url': 'https://www.youtube.com/watch?v=fCGN_UhVZw0&t=362s',
                       'markdown': '[00:06:02](https://www.youtube.com/watch?v=fCGN_UhVZw0&t=362s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'E7ql35IJEIg',
                       'title': 'Can US & Canadian First Nations and Tribes benefit from Carbon Credits?',
                       'channel': 'Suomi Group',
                       'author': 'Suomi Group',
                       'text': 'Watch for fee traps, costs taken before the split, perpetual exclusivity, '
                               'lock in to one registry and low fixed forward prices.',
                       'tip': 'Watch for fee traps, costs taken before the split, perpetual exclusivity, '
                              'lock in to one registry and low fixed forward prices.',
                       'timestamp': 442,
                       'timestamp_seconds': 442,
                       'timestamp_label': '[00:07:22]',
                       'url': 'https://www.youtube.com/watch?v=E7ql35IJEIg&t=442s',
                       'markdown': '[00:07:22](https://www.youtube.com/watch?v=E7ql35IJEIg&t=442s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'e2oG8EykRXo',
                       'title': 'Are Carbon Credits Greenwashing? CARBON EXPERT Answers Your Questions on '
                                'Carbon Credits',
                       'channel': 'Tree Aid',
                       'author': 'Tree Aid',
                       'text': 'In carbon, we call this permanence.',
                       'tip': 'In carbon, we call this permanence.',
                       'timestamp': 157,
                       'timestamp_seconds': 157,
                       'timestamp_label': '[00:02:37]',
                       'url': 'https://www.youtube.com/watch?v=e2oG8EykRXo&t=157s',
                       'markdown': '[00:02:37](https://www.youtube.com/watch?v=e2oG8EykRXo&t=157s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ak55rnYyFNw',
                       'title': 'Is Carbon Offsetting a Scam? The Honest Answer',
                       'channel': 'We Are the Earth',
                       'author': 'We Are the Earth',
                       'text': 'The tool is not the scam, using it as a permission slip is.',
                       'tip': 'The tool is not the scam, using it as a permission slip is.',
                       'timestamp': 385,
                       'timestamp_seconds': 385,
                       'timestamp_label': '[00:06:25]',
                       'url': 'https://www.youtube.com/watch?v=ak55rnYyFNw&t=385s',
                       'markdown': '[00:06:25](https://www.youtube.com/watch?v=ak55rnYyFNw&t=385s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ak55rnYyFNw',
                       'title': 'Is Carbon Offsetting a Scam? The Honest Answer',
                       'channel': 'We Are the Earth',
                       'author': 'We Are the Earth',
                       'text': 'A cheap credit and an honest credit are rarely the same thing.',
                       'tip': 'A cheap credit and an honest credit are rarely the same thing.',
                       'timestamp': 348,
                       'timestamp_seconds': 348,
                       'timestamp_label': '[00:05:48]',
                       'url': 'https://www.youtube.com/watch?v=ak55rnYyFNw&t=348s',
                       'markdown': '[00:05:48](https://www.youtube.com/watch?v=ak55rnYyFNw&t=348s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'BKwL72_yc0A',
                       'title': 'Carbon Markets Webinar: The Path Forward for Carbon Credit Markets',
                       'channel': 'Center on Global Energy Policy',
                       'author': 'Center on Global Energy Policy',
                       'text': "Now uh you start from there and that's also the the issue is okay if we're "
                               'going to do 5% uh and we want to also make sure that we are not getting '
                               'and I make no bones about it rubbish credits into the system.',
                       'tip': "Now uh you start from there and that's also the the issue is okay if we're "
                              'going to do 5% uh and we want to also make sure that we are not getting and '
                              'I make no bones about it rubbish credits into the system.',
                       'timestamp': 1211,
                       'timestamp_seconds': 1211,
                       'timestamp_label': '[00:20:11]',
                       'url': 'https://www.youtube.com/watch?v=BKwL72_yc0A&t=1211s',
                       'markdown': '[00:20:11](https://www.youtube.com/watch?v=BKwL72_yc0A&t=1211s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'BKwL72_yc0A',
                       'title': 'Carbon Markets Webinar: The Path Forward for Carbon Credit Markets',
                       'channel': 'Center on Global Energy Policy',
                       'author': 'Center on Global Energy Policy',
                       'text': "Um just like you know I use the example if you're going to pay taxes you "
                               "won't pay it with fraud with uh fake money right or counterfeit money.",
                       'tip': "Um just like you know I use the example if you're going to pay taxes you "
                              "won't pay it with fraud with uh fake money right or counterfeit money.",
                       'timestamp': 1562,
                       'timestamp_seconds': 1562,
                       'timestamp_label': '[00:26:02]',
                       'url': 'https://www.youtube.com/watch?v=BKwL72_yc0A&t=1562s',
                       'markdown': '[00:26:02](https://www.youtube.com/watch?v=BKwL72_yc0A&t=1562s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7CmgwbVeCRs',
                       'title': 'Risk, responsibility, and the path to scale for reforestation carbon '
                                'credits | Webinar',
                       'channel': 'Stanford Woods Institute for the Environment',
                       'author': 'Stanford Woods Institute for the Environment',
                       'text': "So you can't get insurance for you doing the bad thing essentially.",
                       'tip': "So you can't get insurance for you doing the bad thing essentially.",
                       'timestamp': 1093,
                       'timestamp_seconds': 1093,
                       'timestamp_label': '[00:18:13]',
                       'url': 'https://www.youtube.com/watch?v=7CmgwbVeCRs&t=1093s',
                       'markdown': '[00:18:13](https://www.youtube.com/watch?v=7CmgwbVeCRs&t=1093s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7CmgwbVeCRs',
                       'title': 'Risk, responsibility, and the path to scale for reforestation carbon '
                                'credits | Webinar',
                       'channel': 'Stanford Woods Institute for the Environment',
                       'author': 'Stanford Woods Institute for the Environment',
                       'text': 'So I think we need to adjust those risk assessment frameworks to make sure '
                               'that we are looking to the residual risk rather than contextual risk by, '
                               'by itself, you know.',
                       'tip': 'So I think we need to adjust those risk assessment frameworks to make sure '
                              'that we are looking to the residual risk rather than contextual risk by, by '
                              'itself, you know.',
                       'timestamp': 1847,
                       'timestamp_seconds': 1847,
                       'timestamp_label': '[00:30:47]',
                       'url': 'https://www.youtube.com/watch?v=7CmgwbVeCRs&t=1847s',
                       'markdown': '[00:30:47](https://www.youtube.com/watch?v=7CmgwbVeCRs&t=1847s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rJaRdXXtpFo',
                       'title': 'Live Webinar on Carbon Trading: Introduction and National & International '
                                'Perspective',
                       'channel': 'The Institute of Company Secretaries of India',
                       'author': 'The Institute of Company Secretaries of India',
                       'text': 'Compliance on paper always looks good.',
                       'tip': 'Compliance on paper always looks good.',
                       'timestamp': 3183,
                       'timestamp_seconds': 3183,
                       'timestamp_label': '[00:53:03]',
                       'url': 'https://www.youtube.com/watch?v=rJaRdXXtpFo&t=3183s',
                       'markdown': '[00:53:03](https://www.youtube.com/watch?v=rJaRdXXtpFo&t=3183s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'c4EcfBa2qhc',
                       'title': 'How to register a successful carbon credit project | Case Study | Ep 3',
                       'channel': 'RegenerativeagricultureX',
                       'author': 'RegenerativeagricultureX',
                       'text': 'the spot price has gone from about 15 i think today i had a look it was '
                               '41.50.',
                       'tip': 'the spot price has gone from about 15 i think today i had a look it was '
                              '41.50.',
                       'timestamp': 327,
                       'timestamp_seconds': 327,
                       'timestamp_label': '[00:05:27]',
                       'url': 'https://www.youtube.com/watch?v=c4EcfBa2qhc&t=327s',
                       'markdown': '[00:05:27](https://www.youtube.com/watch?v=c4EcfBa2qhc&t=327s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nK9Umt8yor0',
                       'title': 'Verra, Gold Standard, ACR et al: Carbon Registries & Standards Explained '
                                '(Carbon Offsets 101, Pt4/5)',
                       'channel': 'Carbon University',
                       'author': 'Carbon University',
                       'text': 'Due diligence on the standard is as important as due diligence on the '
                               'individual project.',
                       'tip': 'Due diligence on the standard is as important as due diligence on the '
                              'individual project.',
                       'timestamp': 322,
                       'timestamp_seconds': 322,
                       'timestamp_label': '[00:05:22]',
                       'url': 'https://www.youtube.com/watch?v=nK9Umt8yor0&t=322s',
                       'markdown': '[00:05:22](https://www.youtube.com/watch?v=nK9Umt8yor0&t=322s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'}]}
