from __future__ import annotations

def build_volume_052_workbook() -> dict:
    return {'workbook_id': 'wb-052-tribal-trust-land-ai-datacenters-and-energy',
 'volume_id': 'vol-052-tribal-trust-land-ai-datacenters-and-energy',
 'title': 'Tribal Trust-Land AI Data Centers & Direct-Pay Microgrids — Practitioner Testimony Operator '
          'Workbook',
 'subtitle': 'Worksheets for tribal energy offices, Section 17 corporations and trust-land development '
             'teams pricing islanded microgrids, behind-the-meter generation for AI compute, HEARTH Act '
             'leasing structures and direct-pay credit claims, built only from what named practitioners '
             'said on the record about outage records, interconnection queues, lease terms, moratorium '
             'votes and Treasury checks',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': 'Baseline Your Own Load, Outage Record, and Island Architecture',
                 'purpose': 'Force a written baseline before any equipment is specified, using the same '
                            "evidence practitioners used: Colusa's record of more than 14 years without a "
                            'single power interruption after more than 50 outages a year, Colville elders '
                            "paying $500, $600 a month in the winter, and Bad River's 500 kilowatts of "
                            'solar with over a thousand kilowatt hours of battery storage at three crucial '
                            'facilities. You will log interval data, name critical facilities, set the '
                            'depth-of-discharge rule, and commit the monitoring staffing model. [Leo Cui, '
                            'Ph.D., CFA — ckoi0RTEgcY @ 00:11:20] [The Strategic Investor — hual4NsxpAI @ '
                            '00:04:04]',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Pull a full year of interval data before you write a single line of '
                                  'equipment specification, because the stated ideal is 15-minute '
                                  'increments for finding where and when peak use actually occurs.',
                                  'Write every number you enter next to the practitioner citation it came '
                                  'from, and leave the field blank rather than inventing a figure you '
                                  'cannot attribute.',
                                  'Name actual buildings in the critical-facility fields, following the '
                                  'pattern of an admin building, a wastewater plant, and a health and '
                                  'wellness center.',
                                  'Answer the load-trimming field before the storage-sizing field, since a '
                                  '10 percent load cut is reported as a tremendous improvement and a 20 '
                                  'percent cut approaches indefinite year-round operation.',
                                  'Record your monitoring answer honestly: if you cannot staff screens, '
                                  'say so, because monitoring capacity will drive how complex your '
                                  'microgrid can be.'],
                 'fields': [{'name': 'interval_data_pull_status',
                             'type': 'textarea',
                             'prompt': 'Document the status of your interval-data pull. State which meters '
                                       'you have, how many months of history you actually hold, and '
                                       'whether the increments match the stated ideal. Name the person who '
                                       'owns the request and the date the full year becomes available to '
                                       'your engineers.',
                             'example': 'We hold nine months at hourly increments on the casino meter and '
                                        'nothing on the clinic. Our utility liaison requested the balance '
                                        'on the 14th. We are following the instruction to pull a full year '
                                        'before specifying anything, because 15-minute increments would be '
                                        'ideal for finding where and when peak use actually occurs '
                                        '[leephillipsdesign — 5uSOp9tvVrA @ 00:04:13]. Engineers receive '
                                        'the file next cycle.'},
                            {'name': 'outage_history_baseline',
                             'type': 'textarea',
                             'prompt': 'Count your interruptions over the last twelve months from utility '
                                       'records, not memory. State the number, the longest single event, '
                                       'and which loads dropped. Then write the operating record you '
                                       'intend to hold yourself to once the island is commissioned and who '
                                       'verifies it.',
                             'example': 'Utility records show 23 interruptions last year, longest 31 '
                                        'hours, clinic and pump house both dropped. Our target is the '
                                        'record Ken Ammon states: from more than 50 outages a year to more '
                                        'than 14 years without a single power interruption [OATI — '
                                        'ybZ1_ByD4y8 @ 00:00:56]. The tribal utility board reviews the log '
                                        'quarterly and signs it.'},
                            {'name': 'member_bill_burden',
                             'type': 'textarea',
                             'prompt': 'Record what members and elders actually pay in your highest-cost '
                                       'season, pulled from real billing statements you have permission to '
                                       'use. Note the season, the household type, and whether a large '
                                       'generating facility sits on or near your own reservation lands.',
                             'example': 'Three elder households shared December statements; we are logging '
                                        'them against the testimony that drove the Colville push, where '
                                        'Chairman Jared Michael Ericson reported some of our elders at '
                                        '$500, $600 a month in the winter for electrical bill [OATI — '
                                        '-K8WHNTrg6g @ 00:06:04]. The largest power producing facility in '
                                        'our area sits inside our exterior boundary, which we will cite in '
                                        'council.'},
                            {'name': 'critical_facility_list',
                             'type': 'textarea',
                             'prompt': 'List the facilities that must stay energized, ranked, with square '
                                       'footage and the service each delivers during an event. Keep the '
                                       'list short enough to actually build, and mark which ones your '
                                       'community would shelter in during a multiple-day interruption.',
                             'example': 'Ranked: health clinic, water treatment, tribal administration, '
                                        'then the community center as warming shelter. We are following '
                                        'the Bad River package of 500 kilowatts of solar with over a '
                                        'thousand kilowatt hours of battery storage at three crucial '
                                        'facilities [Clean Energy Group / Clean Energy States Alliance — '
                                        '2hjEYU50W6U @ 00:26:25], so our build list stops at three for '
                                        'phase one.'},
                            {'name': 'load_trim_before_storage',
                             'type': 'textarea',
                             'prompt': 'Before sizing storage, identify the loads you can cut and quantify '
                                       'the percentage reduction each one delivers. State your target cut, '
                                       'the measures that get you there, and what that cut does to your '
                                       'expected run time during an islanded event.',
                             'example': 'Lighting retrofit and setback schedules give us roughly eight '
                                        'percent; swapping the clinic rooftop units targets the rest. Amy '
                                        'Simkins reports a 10% load cut is a tremendous improvement and a '
                                        '20% cut approaches indefinite year-round operation at Bad River '
                                        '[Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U '
                                        '@ 01:03:42]. We are writing 20 percent into the design brief.'},
                            {'name': 'islanding_control_scheme',
                             'type': 'textarea',
                             'prompt': 'Describe how your system senses utility loss and forms an island. '
                                       'Name the transfer switch location, the grid-forming inverter, and '
                                       'what happens to any third-party rooftop array when the battery '
                                       'approaches a high state of charge during the island.',
                             'example': 'Transfer switch at the clinic service entrance, grid-forming '
                                        'inverter carries the island. We wrote in the back-feed ceiling '
                                        'practitioners described: once the battery reaches 90% state of '
                                        'charge the third-party rooftop solar must shut off to keep a '
                                        'safety margin against back-feed, cited against UL 1741 compliance '
                                        'and trip thresholds [GreenHome Institute — LUDtiMlNKhk @ '
                                        '00:48:12].'},
                            {'name': 'depth_of_discharge_rule',
                             'type': 'text',
                             'prompt': 'Write the depth-of-discharge floor into operations now, before '
                                       'commissioning, and state the state of charge at which a generator '
                                       'starts. Name the operator who enforces it and where the rule lives '
                                       'in your written operations manual.',
                             'example': 'Rule entered in section four of the O and M manual, enforced by '
                                        'the facilities lead on daily check-in: do not let the batteries '
                                        'get below sixty percent, typically seventy percent before kicking '
                                        'a generator on [U.S. Department of Energy — lsiQLo3g9ww @ '
                                        '01:44:23]. We also log the warning that leaving a battery at 100% '
                                        'state of charge for 10 years shortens life [GreenHome Institute — '
                                        'LUDtiMlNKhk @ 00:50:05].'},
                            {'name': 'charging_stage_commissioning_check',
                             'type': 'textarea',
                             'prompt': 'Record the commissioning test that proves your controllers '
                                       'actually charge. List each stage you will witness, who signs the '
                                       'test sheet, and what happens to final payment if the controllers '
                                       'fail to reach every stage during the witnessed run.',
                             'example': 'We hold five percent retention until we witness all three stages, '
                                        'because practitioners warn you must confirm the controllers '
                                        'actually reach all three charging stages of bulk, absorbent, '
                                        'float before accepting commissioning, since the original two '
                                        'controllers never really charged the batteries [U.S. Department '
                                        'of Energy — lsiQLo3g9ww @ 01:39:45]. The tribal engineer and the '
                                        'EPC superintendent both sign.'},
                            {'name': 'export_and_interconnection_ceiling',
                             'type': 'textarea',
                             'prompt': 'State the export ceiling your interconnecting utility imposes and '
                                       'whether you were given a technical justification. Describe the '
                                       'energy management approach you will use to stay under the limit '
                                       'and who negotiates to lift it later.',
                             'example': 'Our utility letter caps export, with no engineering study '
                                        'attached. One operator reported being able to export up to 100 '
                                        'kilowatts with no actual technological reason for that limit '
                                        '[U.S. Department of Energy — lsiQLo3g9ww @ 01:56:06], and another '
                                        'said because the local utility limits exports 100 kilowatts, '
                                        "we're incorporating an advanced energy management system [Big "
                                        'Shine Energy — A5ufkahfI0c @ 00:00:44].'},
                            {'name': 'monitoring_staffing_commitment',
                             'type': 'textarea',
                             'prompt': 'Commit your monitoring model in writing. State whether you will '
                                       'staff a control room or run daily check-ins, name the position '
                                       'responsible, and explain how that staffing answer constrains the '
                                       'complexity you allow into the final design.',
                             'example': 'We are not staffing screens. Jana reports daily check-ins '
                                        'instead, since monitoring capacity will drive how complex your '
                                        'microgrid can be, and the idea is to check in on a daily basis '
                                        'without a person sitting there watching screens all the time '
                                        '[U.S. Department of Energy — lsiQLo3g9ww @ 01:48:08]. Our '
                                        'facilities technician owns the morning check and the weekly '
                                        'log.'}],
                 'completion_gate': 'This worksheet is complete when all ten fields are filled with cited '
                                    'figures, the depth-of-discharge rule is written into the operations '
                                    'manual before equipment is ordered, the three-stage charging test is '
                                    'attached to retention, and your monitoring answer is daily check-ins '
                                    'rather than a control room unless you have funded staff. Do not '
                                    'advance to Worksheet 2 until a full year of interval data is in hand '
                                    'and your critical-facility list stops at the number of buildings you '
                                    'can actually serve, following the three crucial facilities pattern.'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': 'Behind-the-Meter Power for Compute, and the Land-Use Fight That Comes First',
                 'purpose': 'Work the two screens practitioners say decide these deals: whether power can '
                            'be delivered at all, and whether the site survives the zoning hearing. You '
                            'will price the interconnection wait of two to five to even seven years, the '
                            '$15 million ten-mile pipeline lateral, the 250 ton per year air threshold, '
                            'the moratorium range of 30 days to 36 months, and the megawatt trigger that '
                            'halted development at 10 megawatts of power or more.',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ['Screen land on gas permittability and proximity to firm transport '
                                  'first, because practitioners note 10,000 acres with no gas within miles '
                                  'gets expensive fast.',
                                  'Run the air permit in parallel with equipment selection, since '
                                  'sequencing them is reported to kill the schedule.',
                                  'Treat every siting answer as a land-use answer before an energy answer, '
                                  'because by-right industrial zoning treats these facilities as de facto '
                                  'approved.',
                                  'Fill the bankability field before the revenue field, since the single '
                                  'most critical screen named is bankability, meaning tier one EPCs, '
                                  'OEM-direct equipment and long-term service agreements.',
                                  'Check which regulator actually controls load and rates before promising '
                                  'any energy condition, because one council was told the city has no say '
                                  'on energy impact.'],
                 'fields': [{'name': 'interconnection_queue_position',
                             'type': 'textarea',
                             'prompt': 'State your current queue position, the study phase you are in, and '
                                       'the firm-power date your utility will put in writing. Then record '
                                       'the practitioner timeline you are benchmarking against and what '
                                       'the gap does to your offtake negotiation.',
                             'example': 'We are in cluster study with no energization date in writing. '
                                        'Jamie Smith of Stella Power puts grid interconnection at two to '
                                        'five to even seven years or beyond [Phillips Lytle LLP — '
                                        "W3zDXWoxRMs @ 00:05:57], and another practitioner notes it's not "
                                        'unusual to see interconnection details take 18 months or so to '
                                        'work themselves out [Bennett Jones — QuxY0RCh6o8 @ 00:26:16].'},
                            {'name': 'gas_proximity_and_lateral_cost',
                             'type': 'textarea',
                             'prompt': 'Measure the distance from your candidate tract to firm gas '
                                       'transport and price the lateral at the per-mile figure '
                                       'practitioners use. State whether that capital sits in your budget '
                                       'and what bridge option you price against it instead.',
                             'example': 'Our tract sits well off the lateral, so we priced it the way '
                                        'Scott Johnson frames it: $1.5 million per mile, and if that '
                                        'pipeline is 10 miles away, do they have it in their budget for '
                                        '$15 million [Not Your Story — dmsXvhw5aBc @ 00:11:00]. We are '
                                        'pricing the bridge against avoided CapEx rather than against '
                                        'commodity gas, per the same practitioner.'},
                            {'name': 'virtual_pipeline_logistics',
                             'type': 'textarea',
                             'prompt': 'If you are bridging with trucked gas, document trailer payload, '
                                       'fill rate, and daily trailer count against your load. Note the '
                                       'road access, the turnaround geometry, and who holds the transport '
                                       'contract through the bridge period.',
                             'example': 'Our logistics plan uses the trailer volume Johnson gives: 450,000 '
                                        'to 470,000 cubic feet at roughly 90% fill, because heat of '
                                        'compression limits usable fill [Not Your Story — dmsXvhw5aBc @ '
                                        '00:08:40]. He also reports being able to run a 50 or 100 MW data '
                                        "center in a matter of days is not just achievable, it's being "
                                        'done [Not Your Story — dmsXvhw5aBc @ 00:52:23].'},
                            {'name': 'storage_to_generation_ratio',
                             'type': 'text',
                             'prompt': 'Record the storage you will pair with each unit of on-site '
                                       'generation, including duration, and explain what the storage is '
                                       'there to do during engine starts and block load steps. Name the '
                                       'design engineer who signed the ratio.',
                             'example': "Design brief locks Stella's standard architecture as described by "
                                        'Smith: one megawatt of storage, two hour duration per megawatt of '
                                        'generation [Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24]. Our '
                                        'consulting engineer signed it, and we also logged the '
                                        "behind-the-meter definition he gives, that you're producing "
                                        'electricity and consuming it on the site [Phillips Lytle LLP — '
                                        'W3zDXWoxRMs @ 00:06:46].'},
                            {'name': 'air_permit_threshold_screen',
                             'type': 'textarea',
                             'prompt': 'Identify your attainment status and the annual tonnage ceiling '
                                       'that governs your equipment list. State who is running the permit '
                                       'application, and confirm in writing that permitting and equipment '
                                       'selection are moving in parallel rather than in sequence.',
                             'example': 'Pooya Kabiri treats the 250 ton per year air threshold as a '
                                        'design input, noting Wyoming caps at 250 tons per year while '
                                        'Dallas, in severe non-attainment, allows roughly 70 tons per year '
                                        '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                                        '00:14:37]. Our consultant runs the permit in parallel with '
                                        'equipment selection, since sequencing them kills the schedule.'},
                            {'name': 'zoning_pathway_and_use_definition',
                             'type': 'textarea',
                             'prompt': 'Write how the use is classified in the governing code: by-right '
                                       'industrial, conditional use permit, or a dedicated district. State '
                                       'whether the definition is drawn expansively or narrowly, and who '
                                       'holds the burden of proof at hearing.',
                             'example': 'We are defining the use expansively rather than narrowly, because '
                                        'a tight label lets the next filing walk around it [AI Now '
                                        'Institute — Q6VtfP8W5XA @ 00:17:27]. Our model follows the town '
                                        'package where land has to be rezoned as either a solar energy '
                                        'district or a data center district [WHAS11 — k6pCU5MJQ8s @ '
                                        '00:00:16], with a conditional use permit shifting burden onto the '
                                        'developer.'},
                            {'name': 'moratorium_or_standards_decision',
                             'type': 'textarea',
                             'prompt': 'Decide and justify whether you are pursuing a temporary pause or a '
                                       'standards package. State the duration you will request, the '
                                       'mandatory deliverables attached, and acknowledge in writing what a '
                                       'pause does not accomplish.',
                             'example': 'We are requesting a pause with deliverables, logging that '
                                        'organizers report moratoria ranging from 30 days to 36 months '
                                        'with the working best practice being one year plus mandatory '
                                        'deliverables [AI Now Institute — by8MtKCdEd4 @ 00:07:21]. We '
                                        'state plainly that a pause is not a ban and is not retroactive, '
                                        "and that any moratorium passed now wouldn't stop construction of "
                                        'Project Trident [CBS Colorado — VaUDaA07DiM @ 00:01:44].'},
                            {'name': 'load_trigger_and_setback_numbers',
                             'type': 'textarea',
                             'prompt': 'Write the numeric triggers into your draft ordinance language: the '
                                       'load threshold that pulls a project into review, the setback '
                                       'distance from homes, and the noise boundary. Cite the '
                                       'jurisdictions whose numbers you are borrowing.',
                             'example': 'Our draft uses a megawatt trigger rather than square footage, '
                                        'following Broomfield city leaders who voted unanimously to halt '
                                        'development for any data center at 10 megawatts of power or more '
                                        '[Denver7 — 9Gptw3B5Od4 @ 00:02:39]. For noise we copy the package '
                                        'where noise level limits are listed with a 1000 ft boundary '
                                        'distance from residential properties [WHAS11 — k6pCU5MJQ8s @ '
                                        '00:01:41].'},
                            {'name': 'penalty_and_enforcement_realism',
                             'type': 'textarea',
                             'prompt': "Price your enforcement mechanism against the counterparty's "
                                       'balance sheet. State the daily penalty, the escalation ladder, the '
                                       'bond or escrow you require, and why you believe the number will '
                                       'actually change operator behavior.',
                             'example': 'We rejected a nominal daily fine because practitioners warn that '
                                        "$1,000/day fines are useless against the world's wealthiest "
                                        'companies [AI Now Institute — by8MtKCdEd4 @ 00:20:06]. Instead we '
                                        'flip the presumption so a data center is presumed rejected unless '
                                        'it abides by the accountability metrics put in through the '
                                        'permitting process [The Hum — 0lMTulnVRLA @ 00:00:45], backed by '
                                        'escrow.'},
                            {'name': 'bankability_and_counterparty_screen',
                             'type': 'textarea',
                             'prompt': 'Screen the counterparty and the build team before you screen the '
                                       'revenue. Name the EPC tier, whether equipment is OEM-direct, the '
                                       'service agreement term, and how you will separate serious '
                                       'offtakers from inquiries that bleed engineering time.',
                             'example': "Jamie Smith's single most critical screen as people enter these "
                                        'projects is bankability, which means tier one EPCs, OEM-direct '
                                        'equipment and long-term service agreements [Phillips Lytle LLP — '
                                        'W3zDXWoxRMs @ 00:51:12]. We also vet inquiries hard, because '
                                        'tire-kickers create cycles stretching past a year that bleed '
                                        'engineering resources and end with them moving on [Data Center '
                                        'Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:30:24].'}],
                 'completion_gate': 'Complete when the interconnection date is either in writing from the '
                                    'utility or replaced by a priced on-site plan, the lateral cost is '
                                    'tested against the $1.5 million per mile figure, the air tonnage '
                                    'ceiling for your attainment zone is named, and the draft ordinance '
                                    'language carries a load trigger and a boundary distance drawn from '
                                    'cited jurisdictions. You must also confirm whether the facility '
                                    'already holds approval, because little can be done about a data '
                                    'center that already has approval in the town, and confirm which '
                                    'regulator controls load and rates before promising any energy '
                                    'condition.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Trust-Land Leasing, Sovereign Data Terms, and the Direct-Pay Claim File',
                 'purpose': 'Convert sovereignty into enforceable paper and cash. You will choose between '
                            'a tribal leasing code capped at 25 years with two options to renew 25 years, '
                            'up to 75 years and a 415(a) secretarial lease at a 99-year term, track the '
                            '120 day secretarial review clock, interrogate vendors on data terms, and '
                            'build the elective-pay file that turns a 30% credit into a Treasury check '
                            'arriving closer to 60 days after filing. [Illinois Power Agency — ZrLwrxU4460 '
                            '@ 00:53:47]',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ['Confirm the tract is 100% tribally owned trust land before anything '
                                  'else, since regulations can only apply to 100% owned tribal land and '
                                  'minerals are out entirely.',
                                  'Keep 162 live for any deal needing a 99-year term, because under the '
                                  'HEARTH Act there is no 99 year lease term.',
                                  'Pull the most recently approved codes off the HEARTH Act Leasing tab '
                                  'rather than requesting a template, since no sample leasing regulations '
                                  'are provided.',
                                  'Put environmental review, Section 106 consultation and cultural '
                                  'resource work early in the schedule, not after the route is already '
                                  'set.',
                                  'Confirm ownership of the energy property with no lease or PPA wrapper '
                                  'in the chain of title before you claim elective payment.'],
                 'fields': [{'name': 'trust_status_and_ownership_check',
                             'type': 'textarea',
                             'prompt': "Document the tract's trust status, the ownership percentage, and "
                                       'whether any mineral interest is severed. Attach the title evidence '
                                       'you relied on and name the person who verified it against the '
                                       'realty record rather than a map.',
                             'example': 'Realty pulled the title status report confirming the tract is '
                                        'wholly tribal trust. We applied the gate that the tract must be '
                                        '100% tribally owned trust land, since regulations can only apply '
                                        'to 100% owned tribal land and minerals are out entirely [Bureau '
                                        'of Indian Affairs — fRJvAJQfhZ0 @ 00:22:55]. Our land director '
                                        'signed the verification memo, not the GIS layer.'},
                            {'name': 'hearth_vs_415a_term_decision',
                             'type': 'textarea',
                             'prompt': 'Choose your leasing authority and justify it on term length. State '
                                       'the maximum term each path offers, the term your counterparty '
                                       'requires for financing, and which authority you will actually '
                                       'issue the lease under.',
                             'example': 'Caris lays out the structure: lease limited to 25 years with two '
                                        'options to renew 25 years for at least up to 75 years, which is '
                                        'different than under 415a, which tribes utilize to issue their '
                                        'own leases, set at a 99-year term [National Congress of American '
                                        'Indians — CHI5BHyLrWI @ 00:03:33]. Our lender wants the longer '
                                        'term, so we keep 162 live.'},
                            {'name': 'leasing_code_review_clock',
                             'type': 'textarea',
                             'prompt': 'Track the secretarial review clock on your submitted leasing '
                                       'ordinance. State the submission date, when the official period '
                                       'actually starts, the paperwork format required, and the scheduling '
                                       'window for the review call.',
                             'example': 'Lindbergh walks the 415(h) window of 120 days [American Land '
                                        'Title Association — sbAB-nYA6OU @ 00:50:11], and BIA confirms the '
                                        'official 120 day review period begins only when the package is '
                                        'received at central office [Bureau of Indian Affairs — '
                                        'AlRIO1nuazI @ 00:06:26]. We sent originals to Central Office '
                                        'only, a Word copy for the Solicitor, then 30 days plus the 15 to '
                                        'schedule the call.'},
                            {'name': 'best_interest_and_lending_provisions',
                             'type': 'textarea',
                             'prompt': 'Quote the code language defining best interest of the tribe and '
                                       'the provision authorizing lending on leasehold interests. Explain '
                                       'what each clause preserves for the tribe and what happens '
                                       'procedurally if the lending clause is missing.',
                             'example': 'We wrote a best interest definition in, because it is what gives '
                                        'the tribe room for nominal rent and for waiving a performance '
                                        'bond or insurance later [Bureau of Indian Affairs — fRJvAJQfhZ0 @ '
                                        '00:37:22]. We also confirmed the lending provision, since if it '
                                        'is missing the lease and mortgage run through 162 and the '
                                        'Secretary signs rather than the tribal chairman [Bureau of Indian '
                                        'Affairs — fRJvAJQfhZ0 @ 00:51:08].'},
                            {'name': 'environmental_review_schedule',
                             'type': 'textarea',
                             'prompt': 'Schedule environmental review, consultation and cultural resource '
                                       'work at the front of the development timeline. State who performs '
                                       'the review, the turnaround you are targeting, and the rent '
                                       'exposure if a federal statement runs instead.',
                             'example': 'Navajo built its own environmental review office, reporting our '
                                        'environmental review process has really been expedited to a '
                                        "really short time frame, and I think it's like 20 to 30 days "
                                        '[National Congress of American Indians — CHI5BHyLrWI @ 00:23:50]. '
                                        'Pilar Thomas prices the alternative at $3 million a year in rent '
                                        'forgone while an EIS runs [Indian Land Tenure — Yg4FKnObPNE @ '
                                        '00:29:25].'},
                            {'name': 'council_instrument_and_nda_screen',
                             'type': 'textarea',
                             'prompt': 'Screen every instrument in front of council for confidentiality '
                                       'terms, ratification defects, and jobs claims. State who reviewed '
                                       'it, what was struck, and how the community sees the terms before a '
                                       'vote is taken.',
                             'example': 'Counsel confirmed no instrument carries an NDA that makes elected '
                                        'leaders answerable to the contract and not the community [Native '
                                        'Organizers Alliance — 69LpmkDhLIE @ 00:33:05]. We priced the jobs '
                                        'claim against Rapid City, where 1500 jobs were promised and only '
                                        'three continued post construction [Native Organizers Alliance — '
                                        '69LpmkDhLIE @ 00:33:45], and noted that if approved outside a '
                                        'meeting by an EA it is not effective until ratified.'},
                            {'name': 'water_and_closed_loop_disclosure',
                             'type': 'textarea',
                             'prompt': 'Record the water disclosure you require before any compute tenancy '
                                       'is approved. Distinguish the legal right from actual delivered '
                                       'supply, and state what you demand on closed-loop claims and '
                                       'consumption through evaporation.',
                             'example': 'We reject closed-loop assurances until the second loop is '
                                        'disclosed, since that loop drives consumption of 60% of water '
                                        'withdrawn through evaporation [Native Organizers Alliance — '
                                        '69LpmkDhLIE @ 00:51:51]. We also separate what planners call '
                                        'paper water, the legal right to use the water, versus wet water, '
                                        'the actual water flowing through the tap [PlanningWebcastSeries — '
                                        '4vcm9lu4u-U @ 01:19:17].'},
                            {'name': 'vendor_data_sovereignty_questions',
                             'type': 'textarea',
                             'prompt': 'Log the written answers you received from each cloud or compute '
                                       'vendor on key location, compelled use, training clauses, '
                                       'termination return format, and sub-processors. Note any refusal to '
                                       'answer in writing and what you did about it.',
                             'example': 'We demanded written answers to the five vendor interrogation '
                                        'questions on key location, compelled use without notice, '
                                        'AI-training clause removal, termination return format, and '
                                        'sub-processors; a refusal to answer in writing tells you '
                                        'everything you need to know about their values [Open Sovereignty '
                                        'Lab — iXmwsfkahl8 @ 01:08:35]. One vendor refused, so we dropped '
                                        'them from the shortlist.'},
                            {'name': 'internal_sovereignty_hardening_tasks',
                             'type': 'textarea',
                             'prompt': 'List the internal controls you are hardening now, with due dates '
                                       'and owners. Cover encryption and key management, administrative '
                                       'rights, offboarding speed, and whether you have actually run a '
                                       'restore test rather than assuming one works.',
                             'example': 'Encryption and key management goes first because it is the '
                                        'low-effort, high-impact item described as a 10-minute change, '
                                        'then admin rights and offboarding so a casino worker leaving '
                                        'Friday cannot log in Saturday [Open Sovereignty Lab — iXmwsfkahl8 '
                                        '@ 01:15:15]. We scheduled a restore tabletop, because 99% of the '
                                        "time people aren't testing them, and put due dates on every soon "
                                        'item.'},
                            {'name': 'elective_pay_claim_file',
                             'type': 'textarea',
                             'prompt': 'Assemble the direct-pay file: ownership evidence with no lease or '
                                       'PPA wrapper, pre-filing registration timing, the credit rate and '
                                       'adders you claim, the funding classification of every dollar in '
                                       'the stack, and your expected cash timing.',
                             'example': 'We own the property outright and registered after starting work, '
                                        'since they are asking folks to do this after they have already '
                                        'started the project [Communities First — nJ9H5PvUJ8Y @ 00:02:46]. '
                                        'We model 30% plus adders, noting the tribal lands stack reaching '
                                        '70 percent off project costs [U.S. Department of Energy — '
                                        'csUX8d2Y894 @ 00:15:35], and budget cash closer to 60 days after '
                                        'filing.'}],
                 'completion_gate': 'Complete when trust status is verified as wholly tribal, the leasing '
                                    'authority is chosen on the term the lender requires with 162 kept '
                                    'live for any 99-year need, the 120 day clock start date is logged '
                                    'from receipt at central office, the underlying ground lease has been '
                                    'read even where you are insuring a sublease because if the lease '
                                    'fails the sublease also fails, every vendor has answered the five '
                                    'questions in writing, and the direct-pay file shows clean ownership '
                                    'with no lease or PPA wrapper plus a classification for every dollar '
                                    'entering the project, since a loan is not a restricted tax exempt '
                                    'amount while an earmarked donation is.'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'Ground Lease Economics and Household Electrification Reality Check',
                 'purpose': 'Convert the headline per-acre or per-megawatt number into the actual '
                            'phase-structured payment you will collect, and set the honest household '
                            'baseline beside it. Civil Renewables reports private wind leases at $5000 to '
                            '$8000 per megawatt per year; Light Up Navajo crews report $35,000 per mile to '
                            'extend the grid out of the household pocket. This worksheet forces both '
                            'numbers onto the same page before any signature, so lease revenue, acreage '
                            'shrinkage, phase control shifts, decommissioning security and off-grid load '
                            'ceilings are all priced from cited practitioner testimony rather than from a '
                            "land agent's deadline pressure.",
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Work the fields in order; do not skip to rent math before you have '
                                  'written the phase map, because practitioners track exactly when control '
                                  'shifts to the developer.',
                                  'Every number you enter must trace to a cited practitioner quote in the '
                                  'digest, with the channel, video ID and timestamp written beside it in '
                                  'your answer.',
                                  'Treat any signing deadline as theater and record it as such: the Farm '
                                  'Lawyer testimony is that a push to sign in the next 15 days is false '
                                  'urgency because they will come back.',
                                  'Where two practitioners disagree, write both positions down rather than '
                                  'averaging them, then name which one your own acreage and load data '
                                  'supports.',
                                  'Finish the household electrification fields even if your project is '
                                  'utility-scale, because the off-grid load ceiling testimony is what '
                                  'keeps families from buying appliances they can never run.'],
                 'fields': [{'name': 'wind_rent_per_megawatt_basis',
                             'type': 'textarea',
                             'prompt': 'Write out the per-megawatt rent range you are negotiating against, '
                                       'then convert it onto your own turbine nameplate exactly as the '
                                       'practitioner did. State which end of the range your project sits '
                                       'at and the single reason you believe that, citing the source '
                                       'timestamp.',
                             'example': 'Civil Renewables reports lease terms and payment amounts vary but '
                                        'range from $5000 to $8000 per megawatt per year, and converts '
                                        'that on 5 megawatt turbines to $25,000 to $40,000 per turbine per '
                                        'year [Civil Renewables, Inc. — 6KXxc85f7qg @ 00:01:39]. Our '
                                        'eight-machine layout uses the same 5 megawatt class, so we model '
                                        'the low end first and treat anything above it as negotiated, not '
                                        'assumed.'},
                            {'name': 'acreage_shrinkage_model',
                             'type': 'textarea',
                             'prompt': 'Model what happens to your annual payment when the due diligence '
                                       'period cuts the signed acreage down to the actual construction '
                                       'take. Show the signed acres, the per-acre figure offered, the '
                                       'shrunken acres and both annual totals side by side.',
                             'example': 'Jason Wagner walks through a land agent asking for all 400 acres '
                                        'at an example $1,000 an acre, then due diligence cutting the '
                                        'actual take to 76 acres, which ends up as 76 acres and $76,000 a '
                                        'year instead of $400,000 a year [Farm Lawyer — VOI3t-EhOlg @ '
                                        '00:02:33]. We ran our own 400-acre parcel through the same '
                                        'arithmetic before the option was signed, and the spread changed '
                                        'our entire answer.'},
                            {'name': 'royalty_versus_flat_rent',
                             'type': 'textarea',
                             'prompt': 'Compare a flat annual rent per megawatt against a production '
                                       "royalty on the same machines, using the practitioner's valuation "
                                       'spread. State which structure you are asking for and what you will '
                                       'trade to get it, with the citation attached.',
                             'example': 'Brad Hay compares an annual revenue stream of $1,000 per megawatt '
                                        'against a 5% royalty on the same machines and reports it is '
                                        'nearly a difference in six times in value [MWECwebinars — '
                                        '23smI1knKGc @ 00:24:06]. We are asking for the royalty and '
                                        'conceding a longer exclusivity window, because the contracted '
                                        'revenue stream, not a comparable-lease shortcut, is what our '
                                        'council can actually audit.'},
                            {'name': 'gross_revenue_definition',
                             'type': 'textarea',
                             'prompt': 'Draft the gross revenue definition you will insist on, listing '
                                       'every category the practitioner sweeps in. Then name the '
                                       'carve-outs you expect the developer to insert and how you intend '
                                       'to hunt them line by line in the draft.',
                             'example': 'Accept only the definition where gross is gross, sweeping in '
                                        'curtailment payments, business interruption insurance and '
                                        'turbine-manufacturer payments made in lieu of power sales, then '
                                        'hunt the carve-outs [MWECwebinars — 23smI1knKGc @ 00:25:32]. Our '
                                        'redline marks every exclusion clause and requires the developer '
                                        'to justify each in writing before we return the document to '
                                        'counsel.'},
                            {'name': 'purchase_option_exposure',
                             'type': 'textarea',
                             'prompt': 'Document the utility purchase option in your draft and what it '
                                       'does to your payment when it opens. State the floor payment the '
                                       'practitioner warns about and whether your draft contains a '
                                       'comparable step-down clause you had not read.',
                             'example': 'Really think about utility purchase issues up front, because the '
                                        'purchase option opening in year 15 can drop the payment to a '
                                        'minimum of $2,000 or $3,000 per megawatt installed [MWECwebinars '
                                        '— 23smI1knKGc @ 00:31:39]. Our draft carried the same structure '
                                        'buried in an exhibit, so we flagged it and asked for the floor to '
                                        'be raised before discussing any other commercial term with the '
                                        'land agent.'},
                            {'name': 'solar_footprint_and_term',
                             'type': 'textarea',
                             'prompt': 'Record the acres per megawatt your solar layout assumes and the '
                                       'lease duration you are being asked to accept. Note the '
                                       'utility-scale threshold the practitioner uses and whether your '
                                       'project clears it, with sources cited.',
                             'example': 'Chantal Welch cites the Solar Energies Industry Association '
                                        'figure of three and a half to 16 and a half acres per megawatt '
                                        'depending on panel location, alongside the utility-scale '
                                        'threshold of typically greater than 5 megawatts [AmericanFarmland '
                                        '— yoS0ZUChQUY @ 00:22:38]. She also notes solar leases generally '
                                        'last between 25 to 30 years but can last upwards of 40 '
                                        '[AmericanFarmland — yoS0ZUChQUY @ 00:23:34].'},
                            {'name': 'reserved_rights_and_legal_costs',
                             'type': 'textarea',
                             'prompt': 'List the rights you are reserving inside the solar footprint and '
                                       'the mechanism you will use to make the developer fund your '
                                       'counsel. Note when these provisions must be negotiated relative to '
                                       'the option to lease.',
                             'example': 'Reserve agrivoltaics, pollinator habitat and solar grazing '
                                        'rights, including the right to sublease within the solar '
                                        'footprint, because those provisions must be negotiated before '
                                        'signing the option to lease [AmericanFarmland — yoS0ZUChQUY @ '
                                        '00:29:57]. Developers often provide a few thousand dollars for '
                                        'attorney costs, and some Pacific Northwest farmers had all legal '
                                        'costs covered, so advocate for it and get it in writing '
                                        '[AmericanFarmland — yoS0ZUChQUY @ 00:42:48].'},
                            {'name': 'decommissioning_security',
                             'type': 'textarea',
                             'prompt': 'Specify the decommissioning security instrument you require and '
                                       'why you rank it as a top priority. Name the counterparty quality '
                                       'concern the practitioner raises and the exact instrument you will '
                                       'accept at signature.',
                             'example': 'Lock decommissioning security through escrow or a surety bond as '
                                        'a top priority, since many of these solar companies are '
                                        'entrepreneurial startups [AmericanFarmland — yoS0ZUChQUY @ '
                                        '00:54:54]. We will accept a surety bond naming the tribe as '
                                        'obligee, funded at notice to proceed, and we will not rely on a '
                                        'parent guarantee from an entity whose balance sheet we have never '
                                        'been shown.'},
                            {'name': 'household_grid_extension_cost',
                             'type': 'textarea',
                             'prompt': 'Price the grid alternative against the household wallet for your '
                                       'most remote service area. State the per-mile figure, who pays it, '
                                       'and the waiting-time testimony you will read aloud when the '
                                       'program is presented to community members.',
                             'example': 'Extending the grid runs $35,000 per mile straight out of the '
                                        'pocket of the individual household rather than the utility '
                                        '[Cronkite News — WJt0-YUZW6o @ 00:02:13]. A Navajo Tribal Utility '
                                        'Authority crew member reports families saying they had been '
                                        'waiting 30 years for power, with parents passing away waiting for '
                                        'the process to be completed [Navajo Tribal Utility Authority — '
                                        'uvUE7Mz8ArA @ 00:03:00].'},
                            {'name': 'offgrid_load_ceiling_handoff',
                             'type': 'textarea',
                             'prompt': 'Write the load ceiling statement you will hand each household in '
                                       'writing at energization, plus the install size and travel '
                                       'logistics your crew is budgeting. Include what the system will not '
                                       'run and the annual return visit plan.',
                             'example': 'State in writing that a 1 kW system is not going to power your '
                                        'washer, your dryer, and your water heater, because families lose '
                                        'money buying appliances they can never run [AtlanticCouncil — '
                                        '8AsPPdRdhvU @ 00:10:31]. Native Renewables installed 18 off-grid '
                                        'solar units at about 2.4 kilowatts sized for a refrigerator, '
                                        'lights and device charging [AtlanticCouncil — 8AsPPdRdhvU @ '
                                        '00:13:45], and crews plan to come back every year [The YEARS '
                                        'Project — XwBnAdFgMQU @ 00:05:26].'}],
                 'completion_gate': 'Gate passes only when all ten fields carry a channel, video ID and '
                                    'timestamp citation; when your acreage shrinkage model shows both '
                                    'annual totals the way Jason Wagner showed 76 acres and $76,000 a year '
                                    'instead of $400,000 a year [Farm Lawyer — VOI3t-EhOlg @ 00:02:33]; '
                                    'when decommissioning security is named as escrow or a surety bond '
                                    '[AmericanFarmland — yoS0ZUChQUY @ 00:54:54]; and when the written '
                                    'load ceiling statement for households exists on paper before any '
                                    'system is energized [AtlanticCouncil — 8AsPPdRdhvU @ 00:10:31]. If a '
                                    'land agent has set a deadline, record it and proceed anyway, because '
                                    'practitioners report they will come back [Farm Lawyer — VOI3t-EhOlg @ '
                                    '00:05:24].'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Loan Guarantees, Grant Desks, and Elective Pay Mechanics',
                 'purpose': 'Build the capital stack from the two federal channels practitioners actually '
                            'describe: Loan Programs Office debt and Treasury elective payment. Jigar Shah '
                            'reports the tribal energy loan guarantee program moving from $2 billion worth '
                            'of resources up to $20 billion with all application and maintenance fees '
                            'waived; Bob Markham sets debt up to 80 percent of project costs. On the '
                            'credit side, practitioners report checks arriving only after completion. This '
                            'worksheet makes you write the registration clock, the match, the advance '
                            'rate, the restriction classification and the payment lag down before the '
                            'board votes.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ['Fill the debt fields before the credit fields, because practitioners '
                                  'describe the loan as the sizing instrument and the credit as a '
                                  'reimbursement that lands after completion.',
                                  'Attach the exact cited figure to every percentage and dollar amount; do '
                                  'not round, restate or illustrate a number that does not appear in the '
                                  'quote you cite.',
                                  'For each federal registration, write the stated processing window and '
                                  'the renewal interval, then back-date your submission calendar from the '
                                  'application deadline.',
                                  'Classify every dollar entering the project as restricted or '
                                  'unrestricted the way the practitioners do, and show the arithmetic of '
                                  'how that classification moves your credit.',
                                  'Record the disagreements you encounter, such as fee timing and '
                                  'diligence depth for small deals, rather than resolving them silently in '
                                  'your own favor.'],
                 'fields': [{'name': 'telgp_resource_and_innovation_screen',
                             'type': 'textarea',
                             'prompt': 'State the program resource level you are borrowing against and '
                                       'whether an innovation screen applies to your technology. Quote the '
                                       'practitioner on fees and on tax equity replacement, and note what '
                                       'that changes in your own term sheet assumptions.',
                             'example': 'Jigar Shah states that in the Inflation Reduction Act the program '
                                        'went from $2 billion worth of resources up to $20 billion worth '
                                        'of resources [U.S. Department of Energy — nNeAK9qPuC4 @ '
                                        '00:00:06], and that the tribal energy loan guarantee program '
                                        'today waves all the application and maintenance fees [U.S. '
                                        'Department of Energy — nNeAK9qPuC4 @ 00:00:40]. No innovation is '
                                        'required, so our commercial equipment selection stops being a '
                                        'disqualifier in underwriting.'},
                            {'name': 'advance_rate_and_debt_share',
                             'type': 'textarea',
                             'prompt': 'Write the advance rate against the project and the maximum debt '
                                       'share of project costs the Loan Programs Office describes, then '
                                       'show the equity gap your tribe must still fund. Cite both '
                                       'practitioners separately rather than blending their figures.',
                             'example': 'Shah states debt is available up to $20 billion for these '
                                        'projects at a 90% advance rate against the project [U.S. '
                                        'Department of Energy — nNeAK9qPuC4 @ 00:00:54]. Bob Markham, '
                                        'Chief Operating Officer of the Loan Programs Office, states that '
                                        'depending on the circumstances the debt amount can be up to 80 '
                                        'percent of project costs [U.S. Department of Energy — I6Ae0s_-rxs '
                                        '@ 00:06:37], so we model both and size equity to the stricter '
                                        'case.'},
                            {'name': 'pre_application_consultation_decision',
                             'type': 'textarea',
                             'prompt': 'Decide whether you will use the pre-application consultation or '
                                       'move straight into application, and justify it against the '
                                       "practitioner's own instruction. Describe what readiness evidence "
                                       'you hold that supports the path you chose.',
                             'example': 'Markham says they are available for pre-application consultations '
                                        'on a no-cost basis [U.S. Department of Energy — I6Ae0s_-rxs @ '
                                        '00:07:12], but his instruction is to skip it and move directly '
                                        'into application when the project is ready [U.S. Department of '
                                        'Energy — I6Ae0s_-rxs @ 00:07:12]. We hold signed interconnection '
                                        'correspondence and a term sheet, so we file rather than consult.'},
                            {'name': 'cash_flow_certainty_file',
                             'type': 'textarea',
                             'prompt': 'Describe the underwriting file you are assembling around certainty '
                                       'of cash flow, naming each contract, offtake document and service '
                                       'agreement. State which document is weakest and what you are doing '
                                       'this quarter to strengthen it.',
                             'example': 'Underwriting emphasis in initial financial viability review and '
                                        'subsequent due diligence is certainty of cash flow [U.S. '
                                        'Department of Energy — JMhpjNnb2y8 @ 00:02:36], and TELGP can '
                                        'offer partial loan guarantees of up to 90 percent of commercial '
                                        'debt [U.S. Department of Energy — JMhpjNnb2y8 @ 00:02:17]. Our '
                                        'weakest document is the operations and maintenance agreement, so '
                                        'we are converting it to a long-term form.'},
                            {'name': 'grant_match_and_scope_limits',
                             'type': 'textarea',
                             'prompt': 'Record the grant lines you are stacking, including the match '
                                       'percentage and any scope exclusion that would strand your '
                                       'generation budget. Note the capacity-grant pool size and match '
                                       'posture reported by the Bureau of Indian Affairs.',
                             'example': 'One resilience line cannot be used for new generation, and tribes '
                                        'contribute a 15% non-federal match [Tribal Energy Resource LLC — '
                                        'BIDHmUG3W30 @ 00:00:34]. The Bureau of Indian Affairs Division of '
                                        'Energy and Mineral Development reports the prior capacity '
                                        'solicitation awarded $2.8 million to 19 projects nationwide with '
                                        'no cost match [Bureau of Indian Affairs — t_g8Lrirf4k @ '
                                        '00:05:33], so we route planning dollars there.'},
                            {'name': 'registration_and_review_calendar',
                             'type': 'textarea',
                             'prompt': 'Build the registration and review calendar, including each system '
                                       'registration window, the profile active period, and the award '
                                       'review budget. State the date you must start registrations to '
                                       'clear the application deadline without a waiver.',
                             'example': 'Register SAM.gov and ASAP well ahead, since each registration '
                                        'process can take between 7 to 10 business days and profiles stay '
                                        'active only 1 calendar year [Bureau of Indian Affairs — '
                                        't_g8Lrirf4k @ 00:10:59]. Treat the submission confirmation email '
                                        'as receipt only, since it is not a letter offering award funds, '
                                        'and budget 6 to 8 weeks for review and award [Bureau of Indian '
                                        'Affairs — t_g8Lrirf4k @ 00:15:09].'},
                            {'name': 'cost_share_and_support_letters',
                             'type': 'textarea',
                             'prompt': 'Document how each dollar of cost share is verifiable at submission '
                                       'and name any support letter you are removing. Also record who may '
                                       'not advise you during the competition, so nobody on your team '
                                       'calls the wrong desk.',
                             'example': 'Make every dollar of cost share verifiable at the time of '
                                        'submission, and strip out letters of support from anyone not '
                                        'participating in the project [U.S. Department of Energy — '
                                        '7WHXfgnG5Dw @ 02:06:14]. Expect no eligibility determination '
                                        'before the due date, the risk sits with the applicant, and DOE '
                                        'employees, contractors and laboratory staff cannot advise you '
                                        '[U.S. Department of Energy — 7beDmGJU0_w @ 02:08:39].'},
                            {'name': 'elective_pay_registration_sequence',
                             'type': 'textarea',
                             'prompt': 'Write the pre-filing registration sequence in the order '
                                       'practitioners teach it, including when registration happens '
                                       'relative to construction. Name the portal and state what '
                                       'information you begin sharing at that point.',
                             'example': 'You go to IRS energy credits online and you start sharing that '
                                        'information with the IRS [Communities First — nJ9H5PvUJ8Y @ '
                                        '00:02:14], and they are asking folks to do this after they have '
                                        'already started the project [Communities First — nJ9H5PvUJ8Y @ '
                                        '00:02:46]. So our registration task is sequenced behind notice to '
                                        'proceed rather than ahead of it, and the project manager owns the '
                                        'handoff to the finance office.'},
                            {'name': 'restricted_funds_classification',
                             'type': 'textarea',
                             'prompt': 'Classify each funding source as restricted tax exempt amount or '
                                       'not, and show what each classification does to the payment you '
                                       'receive. Include the worst-case example practitioners use to '
                                       'explain the excess benefit trap.',
                             'example': 'A loan is not considered a restricted tax exempt amount, which '
                                        'preserves the full direct pay figure [CollectiveSun, LLC — '
                                        'DRgkkclzwo0 @ 00:14:39]. By contrast, if someone writes you a '
                                        'check for a 100% of your cost and it is earmarked for solar you '
                                        'do not get any direct pay benefit [CollectiveSun, LLC — '
                                        'DRgkkclzwo0 @ 00:10:26]. We therefore structured the tribal '
                                        'contribution as a loan to the project entity.'},
                            {'name': 'payment_lag_and_bridge_financing',
                             'type': 'textarea',
                             'prompt': 'State the observed payment lag after filing and how you are '
                                       'bridging construction until the check lands. Include the ownership '
                                       'and labor-path checks that must clear first, each with its own '
                                       'cited practitioner timestamp.',
                             'example': 'Cassie Rollins reports checks promised 45-plus days post-filing '
                                        'but in recent experience landing closer to 60 days after filing, '
                                        'with interest accruing past 45 days [Illinois Power Agency — '
                                        'oanLIjApWIg @ 00:40:43]. Confirm ownership of the energy property '
                                        'with no lease or PPA wrapper [Illinois Power Agency — oanLIjApWIg '
                                        '@ 00:05:57], and note projects above 1 megawatt missing '
                                        'prevailing wage and apprenticeship fall to 6 percent [Illinois '
                                        'Power Agency — oanLIjApWIg @ 00:18:43].'}],
                 'completion_gate': 'Gate passes when the debt sizing shows both the 90% advance rate '
                                    '[U.S. Department of Energy — nNeAK9qPuC4 @ 00:00:54] and the up to 80 '
                                    'percent of project costs case [U.S. Department of Energy — '
                                    'I6Ae0s_-rxs @ 00:06:37]; when every registration carries its stated 7 '
                                    'to 10 business day window and 1 calendar year active period [Bureau '
                                    'of Indian Affairs — t_g8Lrirf4k @ 00:10:59]; when each funding source '
                                    'is classified against the restricted tax exempt amount test '
                                    '[CollectiveSun, LLC — DRgkkclzwo0 @ 00:14:39]; and when a bridge '
                                    'exists for the roughly 60 days after filing before the check arrives '
                                    '[Illinois Power Agency — oanLIjApWIg @ 00:40:43]. Environmental '
                                    'review and Section 106 consultation must already sit early in the '
                                    'schedule, not after the route is set [Tribal Energy Resource LLC — '
                                    'BIDHmUG3W30 @ 00:01:15].'},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Stacking the Investment Credit, Transfer Pricing, and Filing Plumbing',
                 'purpose': 'Lock the credit rate, then prove you can actually collect it. Practitioners '
                            'place the investment credit at 30% as a base level, stacking to 40%, 50%, and '
                            'up to 70%, while warning the credit shrinks to one fifth when the labor '
                            'requirement is missed. Transfer pricing is reported at 88 to 95 cents on the '
                            'dollar, and the tax-exempt income check caps the stack. This worksheet '
                            'carries the math down into Form 5695 entries, the 25C annual ceilings and the '
                            'IRS Direct Pay identity screen where practitioners report filers get stuck '
                            'for months.',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Write the base rate first, then each adder as a separate line with its '
                                  'own citation, so the stack can be audited layer by layer rather than as '
                                  'a single assumed percentage.',
                                  'Run the labor-path decision before anything else in the stack, because '
                                  'practitioners report the penalty for missing it reduces the credit to a '
                                  'fraction of the base.',
                                  'For every monetization route, state whether your entity may legally use '
                                  'it; practitioners note elective-payment entities cannot use the '
                                  'transfer provision at all.',
                                  "Prove basis before claiming any write-off, using the practitioner's own "
                                  'audit question about a claimed deduction unsupported by the dollars '
                                  'actually invested.',
                                  'Finish with the payment plumbing fields, because practitioners teach '
                                  'that the identity screen and the tax-year selection are where otherwise '
                                  'correct filings go wrong.'],
                 'fields': [{'name': 'base_rate_and_stack_ceiling',
                             'type': 'textarea',
                             'prompt': 'State the base investment credit rate and each step the stack can '
                                       'reach, naming the approval condition for the highest tier. Then '
                                       'write the rate your own project is underwriting to and why you '
                                       'chose that rate rather than the ceiling.',
                             'example': 'Jerome Garciano states the ITC now is at 30% as a base level '
                                        '[HARC Research — LtnQ7aduCRQ @ 00:15:35], stacking to 40%, 50%, '
                                        'up to 70%. Without Treasury Department approval you can get a max '
                                        'of 50 for example with the ITC if you check all the boxes, and '
                                        'then with an allocation from the Treasury Department you can get '
                                        'up to 70 [GACC West — 3f71UYMUJUk @ 00:50:50]. We underwrite to '
                                        'the base.'},
                            {'name': 'labor_path_and_cure_cost',
                             'type': 'textarea',
                             'prompt': 'Decide the prevailing wage and apprenticeship path, then price the '
                                       'cure if you miss it. Include the apprentice staffing trigger and '
                                       'the per-worker penalty, and state where the obligation will be '
                                       'written into contractor paperwork.',
                             'example': 'Miss the requirement and the credit shrinks to one fifth: a '
                                        'thirty percent ITC becomes six percent [US Energy Weekly — '
                                        'XzsdMq0nbc8 @ 00:02:02]. Four or more staff means at least one '
                                        'apprentice and there is no excuse for prevailing wages '
                                        '[KLGatesLaw — 1h2je1S-DOw @ 00:24:09]. The cure is wage '
                                        'difference plus interest to the worker and a $5,000 per worker '
                                        'penalty to the government [GACC West — 3f71UYMUJUk @ 00:41:49].'},
                            {'name': 'project_size_aggregation_strategy',
                             'type': 'textarea',
                             'prompt': 'Explain how you are sizing or aggregating arrays relative to the '
                                       'megawatt threshold that changes the starting rate. Name the '
                                       'threshold, the two possible starting rates, and the configuration '
                                       'decision you made because of it.',
                             'example': 'Jeremy Kalin aggregates sub-1 MW community-scale projects so they '
                                        'start at 30% rather than the 6% base that applies at one megawatt '
                                        'and above [Illinois Power Agency — ZrLwrxU4460 @ 00:15:26], and '
                                        'notes the threshold measured at one megawatt AC [Illinois Power '
                                        'Agency — ZrLwrxU4460 @ 00:15:26]. Our three campus arrays were '
                                        'therefore split rather than combined into a single '
                                        'interconnection.'},
                            {'name': 'begin_construction_and_deadline',
                             'type': 'textarea',
                             'prompt': 'Document how you will establish begin construction on your system '
                                       'size and the statutory deadline driving it. State the cheap method '
                                       'practitioners describe for small systems and the date your own '
                                       'construction start must be evidenced.',
                             'example': 'At one and a half megawatts or less you can simply pay or incur '
                                        '5% of the total project costs and you have started construction '
                                        '[Illinois Power Agency — oanLIjApWIg @ 00:30:50]. Garciano warns '
                                        'CHP operators that the deadline is in the statute and '
                                        'construction must begin before the cutoff, which is the key '
                                        'takeaway he wants operators to leave with [HARC Research — '
                                        'LtnQ7aduCRQ @ 00:16:20].'},
                            {'name': 'elective_payment_conversion_math',
                             'type': 'textarea',
                             'prompt': 'Show the conversion of a nonrefundable credit into cash for your '
                                       "tax-exempt or tribal owner, using the practitioner's worked "
                                       'example. Then write your own project cost and resulting credit on '
                                       'the same arithmetic pattern.',
                             'example': 'Jeremy Kalin describes a nonprofit owner of a million-dollar '
                                        'solar project claiming a $300,000 credit that elective payment '
                                        'turns into cash [Illinois Power Agency — ZrLwrxU4460 @ 00:25:03]. '
                                        'Garciano puts it plainly: if a nonprofit owns a solar project and '
                                        'they get a million dollars of tax credits, they essentially can '
                                        'get a refund directly from the IRS for a million dollars [HARC '
                                        'Research — LtnQ7aduCRQ @ 00:35:37].'},
                            {'name': 'tax_exempt_income_cap_check',
                             'type': 'textarea',
                             'prompt': 'Run the tax-exempt income check that caps your stack, showing '
                                       'grant plus credit against total project cost. State the reduction '
                                       'you must book and which grant you would decline to preserve the '
                                       'credit if the sum overshoots.',
                             'example': "Kalin's tax-exempt income check caps the stack, so a $300,000 "
                                        'investment tax credit has to be reduced so the grant plus the '
                                        'credit do not exceed a million dollars of the project cost '
                                        '[Illinois Power Agency — ZrLwrxU4460 @ 00:33:06]. We mapped each '
                                        'award against that ceiling and identified which line to decline '
                                        'rather than discovering the haircut after the return was signed.'},
                            {'name': 'transfer_market_eligibility_and_pricing',
                             'type': 'textarea',
                             'prompt': 'State whether your entity may sell credits at all, then record '
                                       'observed transfer pricing from two practitioners and the recapture '
                                       'exposure on an early sale. Conclude with the monetization route '
                                       'you are actually taking.',
                             'example': 'Kalin notes nonprofits cannot use Section 6418 at all and must '
                                        'take the elective payment or shift ownership at placed-in-service '
                                        '[Illinois Power Agency — ZrLwrxU4460 @ 00:27:11]. US Energy '
                                        'Weekly reports transfer pricing at 88 to 95 cents on the dollar '
                                        '[US Energy Weekly — XzsdMq0nbc8 @ 00:03:21], and warns sell after '
                                        'year one and you would owe back eighty percent of the credit [US '
                                        'Energy Weekly — XzsdMq0nbc8 @ 00:05:05].'},
                            {'name': 'basis_discipline_and_cash_timing',
                             'type': 'textarea',
                             'prompt': 'Prove the basis behind every credit dollar you claim and state the '
                                       'gap between placed in service and cash received. Name who on your '
                                       'team signs off that the invested dollars support the claimed '
                                       'credit amount.',
                             'example': 'Mark Kohler audited the basis trap himself, asking how a client '
                                        'thought they were getting a $300,000 write-off with only '
                                        '$100,000, because you have to have basis [Mark J Kohler — '
                                        'zExEKBwG7Bk @ 00:16:10]. Kalin warns it could be 18 to 24 months '
                                        'between when you place a project in service and get the cash '
                                        '[Illinois Power Agency — ZrLwrxU4460 @ 00:31:45], which our '
                                        'treasurer signs off on.'},
                            {'name': 'residential_25c_ceilings_and_entries',
                             'type': 'textarea',
                             'prompt': 'Record the residential annual ceilings your housing program will '
                                       'quote to households, split by bucket, and the materials-only rule. '
                                       'Note the assessment credit and the records you will hold before '
                                       'opening the credit screens.',
                             'example': 'Jeff Ludy anchors the ceiling at $1,200 per year on 30% of '
                                        'materials only, running until 2032, with $600 for windows and '
                                        '$500 for doors [The Window Experts — L9LlN49U7FI @ 00:01:51]. The '
                                        'Strategic Investor stacks a separate $2,000 heat-pump bucket to '
                                        'reach $3,200 [The Strategic Investor — hual4NsxpAI @ 00:02:43], '
                                        'and Kane adds the 150 federal tax credit for the assessment '
                                        '[Green Homeowners United — RQwit4aLvbU @ 00:01:43].'},
                            {'name': 'direct_pay_identity_screen_protocol',
                             'type': 'textarea',
                             'prompt': 'Write the step-by-step protocol your finance office follows at the '
                                       'IRS Direct Pay identity screen, including which return year to '
                                       'select, whose identifier to use, and the address formatting rule '
                                       'that blocks filers.',
                             'example': 'Ray Kenner reports it takes anywhere from 2 to 4 months for a '
                                        'freshly filed return to show up, so he verifies using a 2023 tax '
                                        'return [Ray Kenner, CPA — xXGAeVpEyPc @ 00:04:19]. Pay under the '
                                        'taxpayer, not the spouse, or the payment lands in the wrong year '
                                        '[Ray Kenner, CPA — xXGAeVpEyPc @ 00:04:38], and type the street '
                                        'address exactly as written on the return [Ray Kenner, CPA — '
                                        'xXGAeVpEyPc @ 00:05:36].'}],
                 'completion_gate': 'Gate passes when the stack is written layer by layer from the 30% '
                                    'base level [HARC Research — LtnQ7aduCRQ @ 00:15:35] with the up to 70 '
                                    'allocation condition noted [GACC West — 3f71UYMUJUk @ 00:50:50]; when '
                                    'the labor path is chosen and the $5,000 per worker cure priced [GACC '
                                    'West — 3f71UYMUJUk @ 00:41:49]; when the tax-exempt income check '
                                    'shows grant plus credit inside project cost [Illinois Power Agency — '
                                    'ZrLwrxU4460 @ 00:33:06]; when basis is documented against the audit '
                                    'question Kohler asks [Mark J Kohler — zExEKBwG7Bk @ 00:16:10]; and '
                                    'when the Direct Pay protocol names the verification year, the '
                                    'taxpayer identifier and the address formatting rule [Ray Kenner, CPA '
                                    '— xXGAeVpEyPc @ 00:05:36].'}]}
