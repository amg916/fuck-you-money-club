from __future__ import annotations

def build_volume_055_workbook() -> dict:
    return {'workbook_id': 'wb-055-tribal-compacts-ftz-cannabis-and-resources',
 'volume_id': 'vol-055-tribal-compacts-ftz-cannabis-and-resources',
 'title': 'Tribal Tax Compacts, FTZs, Cannabis Islands & Water/Mineral JVs — Practitioner Testimony '
          'Operator Workbook',
 'subtitle': 'Part 1: Sovereign Lawmaking, Compact Leverage, and the Federal Tax Arithmetic — worksheets '
             'for operators building cannabis enterprises under tribal ordinance, pricing the 280E '
             'gross-profit regime before the first sale, and documenting cost-of-goods positions that '
             'survive examination',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': 'Sovereign Ordinance Design, Card Programs, and the Boundary Message',
                 'purpose': 'Convert sovereign lawmaking into a licensed, stocked, staffed retail '
                            'operation. Practitioners on the Qualla Boundary report that the Eastern Band '
                            'decriminalized possession of up to an ounce, ran its own patient-card '
                            'program, held a referendum, then opened adult-use sales on July 4th, 2024 to '
                            'EBCI tribal members and members of other federally recognized tribes. This '
                            'worksheet forces you to write the ordinance, the card program, the footprint, '
                            'and the off-boundary warning before capital moves, because transportation of '
                            'product off the Qualla Boundary is treated as a federal crime.',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Work this sheet in sequence; each field assumes the ordinance decision '
                                  'above it is already written and adopted, not merely discussed in '
                                  'committee.',
                                  'Quote your own tribal code language verbatim in every answer rather '
                                  'than paraphrasing a state statute, because practitioners describe '
                                  'stripping the state rulebook instead of adopting it.',
                                  'Attach the economist engagement letter to Field 4 before you answer '
                                  'Fields 5 through 7, since footprint and labor assumptions flow from '
                                  'market sizing.',
                                  'Flag any number you cannot source to your own adopted code, your own '
                                  'enterprise board minutes, or a cited practitioner account in the '
                                  'digest.',
                                  'Route the completed sheet to tribal council, the enterprise general '
                                  'manager, and outside tribal cannabis counsel together, in one packet, '
                                  'before any grand opening date is announced.'],
                 'fields': [{'name': 'ordinance_sequencing_record',
                             'type': 'textarea',
                             'prompt': 'Write the exact sequence your nation followed or will follow from '
                                       'decriminalization to retail sales, naming each instrument, its '
                                       'adoption date, and the governing body that passed it. State '
                                       'plainly whether medical preceded adult use and why that ordering '
                                       'was chosen by your council.',
                             'example': 'Our sequence mirrors the Qualla model: possession of up to an '
                                        'ounce decriminalized first, then a tribal patient-card program, '
                                        'then a referendum, then adult-use sales. Great Smoky Mountains TV '
                                        "reports the endpoint precisely: 'On July 4th, 2024, the "
                                        'dispensary commenced adult use sales to EBCI tribal members and '
                                        "members of other federally recognized tribes' [Great Smoky "
                                        'Mountains TV — -0gBHZqjqro @ 00:00:41]. Council adopted ours in '
                                        'that same order.'},
                            {'name': 'code_extraction_from_state_rulebook',
                             'type': 'textarea',
                             'prompt': 'Document how you built your cannabis code: which outside rulebook '
                                       'you read, how many pages you reviewed, how many pages you kept, '
                                       'and what test you applied to each retained provision. Name the '
                                       'drafters and the date the extraction work was completed and signed '
                                       'off.',
                             'example': 'We copied the extraction method rather than the rules. Renner and '
                                        "Montoya 'took California's 214 pages line by line and extracted "
                                        'only what protects tribal liability and consumers, about three to '
                                        "four pages' [Zuber Lawler LLP — ksOD6EAqOXU @ 00:22:10]. Our two "
                                        'drafters applied that same two-part test, tribal liability and '
                                        'consumer protection, and kept a short code adopted by council '
                                        'resolution.'},
                            {'name': 'tribal_card_program_build',
                             'type': 'textarea',
                             'prompt': 'Describe your sovereign patient-card program: who issues the card, '
                                       'who may hold one, whether holders may purchase and depart, and '
                                       'what enrollment you project. Compare your projected book against '
                                       'the neighboring state program using only figures you can cite.',
                             'example': "We issue our own card so patients can buy and leave. Flandreau's "
                                        "attorney general reports the payoff of that choice: 'close to "
                                        "14,000 patients in our system' against 'maybe 7,500 patients in "
                                        "the state system' [Zuber Lawler LLP — ksOD6EAqOXU @ 00:18:07]. "
                                        'Our registrar issues cards in-house, and enrollment is tracked '
                                        'weekly against that comparison.'},
                            {'name': 'economist_market_sizing_engagement',
                             'type': 'textarea',
                             'prompt': 'Record the economist you retained to size the market before '
                                       'committing square footage, the scope of the engagement, and how '
                                       'cultivation, veg labs, and dispensary were priced separately. '
                                       'State what the study concluded your market actually supports and '
                                       'who reviewed it.',
                             'example': "We followed the stated gate: 'Hire an economist to size what your "
                                        'market actually supports before committing square footage, then '
                                        "price cultivation, veg labs, and dispensary separately' [Zuber "
                                        'Lawler LLP — ksOD6EAqOXU @ 00:52:55]. Our engagement produced '
                                        'three separate line budgets, cultivation, veg labs, and '
                                        'dispensary, each reviewed by the enterprise board before any '
                                        'footprint was authorized by council.'},
                            {'name': 'consultant_proposal_second_opinion_log',
                             'type': 'textarea',
                             'prompt': 'Log every consultant proposal received, its headline figure, and '
                                       'the second opinion you obtained in response. Explain the trigger '
                                       'threshold your enterprise adopted for mandatory second opinions '
                                       'and name the independent reviewer who provided each one.',
                             'example': "Our standing rule comes straight from the operator gate: 'Treat "
                                        'any 10, 20, or 30 million dollar consultant proposal as a trigger '
                                        "to seek a second opinion rather than a validated budget' [Zuber "
                                        'Lawler LLP — ksOD6EAqOXU @ 00:53:26]. Each proposal in that range '
                                        'goes to an independent reviewer retained directly by council, '
                                        'never by the consultant or the enterprise staff.'},
                            {'name': 'footprint_and_jobs_plan',
                             'type': 'textarea',
                             'prompt': 'State your planned retail footprint, the building you are '
                                       'converting, and the employment count attached to the operation. '
                                       'Explain how footprint and headcount were derived from the '
                                       'economist study rather than from a consultant deck or a '
                                       "neighboring operator's build.",
                             'example': 'Our benchmark is the Qualla buildout: a renovated bingo hall of '
                                        "more than 20,000 square feet, described as 'a full-blown farm "
                                        "plus a 20,000 square-foot dispensary' where 'the dispensary and "
                                        'farming operation transformed the economy, creating nearly 300 '
                                        "jobs' [Knoxville News Sentinel — y2V50izTcsM @ 00:01:10]. We "
                                        'scale down from that, sized to our own study.'},
                            {'name': 'supply_chain_control_and_pricing',
                             'type': 'textarea',
                             'prompt': 'Explain how controlling the supply chain lets your enterprise '
                                       'regulate product for safety and quality and set prices, and name '
                                       'the internal body that holds each of those three powers. Identify '
                                       'where outside competition could enter and how your code addresses '
                                       'it.',
                             'example': 'Knoxville News Sentinel states the structural reason we stay '
                                        "vertical: 'Because the Eastern Band controls the supply chain, "
                                        "it's able to regulate products for safety, quality, and set "
                                        "prices without outside competition' [Knoxville News Sentinel — "
                                        'y2V50izTcsM @ 00:01:24]. Our tribal regulatory authority holds '
                                        'safety and quality testing; the enterprise board holds pricing '
                                        'under council-approved policy.'},
                            {'name': 'boundary_message_and_enforcement_posture',
                             'type': 'textarea',
                             'prompt': 'Draft the boundary warning your staff delivers at every sale and '
                                       'describe where it appears in signage, packaging, and the '
                                       'point-of-sale script. Record what your police and neighboring '
                                       'jurisdictions have said they will do with product found '
                                       'off-boundary.',
                             'example': "Every sale carries the warning because 'transportation of product "
                                        "off the Qualla Boundary is treated as a federal crime' [Queen "
                                        'City News — Y_GlCxtQmXs @ 00:00:46]. Off-boundary posture is '
                                        "blunt in practitioner testimony: 'We will educate them if we "
                                        "catch them with it, we'll charge them for it' [WRAL — cZVjFGUce6E "
                                        '@ 00:00:44]. Both lines sit in our budtender script.'},
                            {'name': 'federal_conversation_record',
                             'type': 'textarea',
                             'prompt': "Record the conversations held with the United States attorney's "
                                       'office, who attended, what was disclosed, and the legal position '
                                       'you presented. State explicitly what you did not hide, and how you '
                                       'are documenting that you are not an enforcement priority.',
                             'example': "We follow the stated gate: 'Hold a confident legal position and "
                                        'make sure you are not an enforcement priority — have the '
                                        "conversations with the U.S. attorney's office instead of hiding "
                                        "anything you are doing' [Zuber Lawler LLP — ksOD6EAqOXU @ "
                                        '00:59:11]. Our general counsel keeps dated memoranda of each '
                                        'meeting, listing attendees and every operational detail '
                                        'disclosed.'},
                            {'name': 'cannabis_igra_trap_watch',
                             'type': 'textarea',
                             'prompt': 'Describe the federal framing-law scenario you are monitoring, who '
                                       'inside your organization owns that watch, and which concessions '
                                       'you will refuse because they could lay a foundation that lures you '
                                       'in. Name the trigger that convenes council on this question.',
                             'example': 'Our watch item is explicit in the testimony: concerns used to '
                                        "'influence Congress to put in some sort of federal framing law "
                                        "like a gaming IGRA that would I'm just going to call a cannabis "
                                        'IGRA with a real intent though, of course, to make sure that tax '
                                        "revenue stay with the state' [Oaksterdam University — G_yqaoK1yO8 "
                                        "@ 00:00:37]. The same source warns: 'the best traps are not "
                                        "obvious.'"}],
                 'completion_gate': 'Do not announce an opening date until all ten fields are answered and '
                                    'three documents are physically in the packet: the adopted tribal '
                                    'cannabis code with the retained provisions marked, the economist '
                                    'market-sizing study pricing cultivation, veg labs, and dispensary '
                                    'separately, and dated memoranda of the conversations held with the '
                                    "United States attorney's office. If any consultant proposal in the "
                                    '10, 20, or 30 million dollar range lacks a matching independent '
                                    'second opinion, this sheet fails. If your point-of-sale script does '
                                    'not state that transportation of product off the boundary is treated '
                                    'as a federal crime, this sheet fails.'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': 'Compacts, Off-Reservation Retail, and the Tax Stack Pro Forma',
                 'purpose': 'Price the compact before you sign it and the tax stack before you build the '
                            'pro forma. Minnesota practitioners report that sovereignty moved first: Red '
                            'Lake opened at legalization midnight while state licensing lagged, White '
                            'Earth put more than $15 million into a converted potato chip factory, and '
                            'Mille Lacs converted a fully executed compact into a maximum number of eight '
                            'dispensaries outside tribal jurisdiction. This worksheet makes you write the '
                            'code, the regulatory authority, the throughput assumptions, and the '
                            'city-registration contingency in numbers you can defend.',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ['Complete Fields 1 through 3 before negotiating any compact term, '
                                  'because the code, the regulatory authority, and seed-to-sale tracking '
                                  'are the prerequisites practitioners name repeatedly.',
                                  'Build every pro forma line from your own ledger or an executed compact '
                                  "term sheet, and mark any figure carried over from another operator's "
                                  'published results as a benchmark rather than a projection.',
                                  'Run the tax stack in Field 6 at the checkout level first, then roll it '
                                  'up, so you see what the customer actually pays before you see what the '
                                  'enterprise keeps.',
                                  'Treat each city approval as an independent variable with its own vote '
                                  'risk, and answer Field 9 separately for every proposed off-reservation '
                                  'site.',
                                  'Have the enterprise chief executive and the tribal regulatory authority '
                                  'director sign the finished sheet before capital goes in the ground.'],
                 'fields': [{'name': 'tribal_cannabis_code_and_tra',
                             'type': 'textarea',
                             'prompt': 'Name your tribal cannabis code, the in-house regulatory authority '
                                       "standing it up, and the scope of that authority's oversight. State "
                                       'specifically whether its jurisdiction reaches off-reservation '
                                       'facilities and cite the structural arrangement that permits it.',
                             'example': 'Our structure copies the Minnesota pattern. An operator explains '
                                        "it directly: 'This is a very unique setup that we are able to "
                                        'have what we call a TRA, which is our tribal regulatory '
                                        'authority, be able to actually have oversight for these off '
                                        "reservation facilities' [FOX 9 Minneapolis-St. Paul — speth1YdIbg "
                                        '@ 00:03:27]. Our code names the authority and defines that reach '
                                        'expressly.'},
                            {'name': 'house_rules_tighter_than_state',
                             'type': 'textarea',
                             'prompt': 'Identify three production or testing standards where your house '
                                       "rules are written tighter than the state's, and explain how you "
                                       'prove and show that higher standard to buyers, wholesale partners, '
                                       'and regulators. Name the document each standard lives in.',
                             'example': "The stated practice is to 'write house rules and regs tighter "
                                        "than the state's so you can prove and show a high quality "
                                        "standard in production' [Minnesota PBS — SNrr8BaE5-Y @ 00:01:29]. "
                                        'Ours run tighter on testing frequency, batch documentation, and '
                                        "sanitation sign-off, each written into the regulatory authority's "
                                        'production manual rather than left to operator discretion.'},
                            {'name': 'capital_in_the_ground_record',
                             'type': 'textarea',
                             'prompt': 'State the capital committed to cultivation and retail, the '
                                       'facility converted, and the date construction finished relative to '
                                       'state licensing of the open market. Explain why capital went in '
                                       'before the open market arrived rather than after.',
                             'example': "Our benchmark is White Earth: 'More than $15 million' reported "
                                        "into the Mahnomen grow and dispensary operation, 'built out ahead "
                                        "of state licensing of the open market' in a converted potato chip "
                                        'factory [Minnesota PBS — SNrr8BaE5-Y @ 00:01:14]. We staged our '
                                        'own build on that logic, finishing cultivation before any '
                                        'open-market license issued.'},
                            {'name': 'compact_dispensary_ceiling_and_production',
                             'type': 'textarea',
                             'prompt': 'Record what your executed compact unlocks outside tribal '
                                       'jurisdiction but inside the state market: the dispensary ceiling, '
                                       'the projected monthly flower production supporting it, and the '
                                       'wholesale commitments you have signed against that production.',
                             'example': "Mille Lacs states the term we negotiated toward: 'Now that the "
                                        'cannabis compact is fully executed, the band through Lake Leaf '
                                        'can also look to establish a maximum number of eight dispensaries '
                                        "outside of our tribal jurisdiction, but within the state market' "
                                        '[Mille Lacs Band of Ojibwe — i5B_fuiUlQE @ 00:07:49], with '
                                        "'approximately 1,200 pounds of flower per month' projected."},
                            {'name': 'throughput_and_staffing_model',
                             'type': 'textarea',
                             'prompt': 'Build your staffing and throughput model against published '
                                       'operator reality rather than a consultant forecast. State daily '
                                       'customer counts, monthly product volume, weekend-day traffic, and '
                                       'headcount, and identify which published operation each assumption '
                                       'came from.',
                             'example': "We size against the stated gate: 'up to 200 customers a day, "
                                        "nearly 125 pounds of product monthly, about 50 employees' "
                                        '[Minnesota PBS — SNrr8BaE5-Y @ 00:01:48]. Weekend peaks come from '
                                        "the on-reservation store reporting 'upwards of 300 customers' on "
                                        'an average weekend day [KSTP 5 Eyewitness News — yWH0f8lFArg @ '
                                        '00:01:07]. Our rosters are built to those peaks.'},
                            {'name': 'checkout_tax_stack_walkthrough',
                             'type': 'textarea',
                             'prompt': 'Walk the checkout tax stack line by line for a recreational '
                                       'purchase and for a medical purchase at the same counter. State '
                                       'each rate, which buyers are exempt, and what a stated purchase '
                                       'amount becomes after the stack is applied.',
                             'example': "Our register math follows the published walkthrough: a '15% "
                                        "cannabis tax plus local sales tax starting at 6.875%' turns 'a "
                                        "$100 purchase into about $122' [WCCO - CBS Minnesota — "
                                        'DmITNldlNbQ @ 00:03:05]. Medical customers at the same counter '
                                        "'are exempt from the cannabis tax and the state tax' [WCCO - CBS "
                                        'Minnesota — DmITNldlNbQ @ 00:02:43]. Both paths are scripted.'},
                            {'name': 'know_your_math_discipline',
                             'type': 'textarea',
                             'prompt': 'Document the unit economics you can recite without a spreadsheet '
                                       'open: cost per pound produced, cost per unit sold, and gross '
                                       'margin by category. Name which other adult-use states you pulled '
                                       'comparison information from and who maintains that file.',
                             'example': "We adopted the stated discipline: 'know your math from the very "
                                        'beginning or you could be setting yourself up for failure, and '
                                        "pull information from the other adult-use states' [CannaConnect — "
                                        "WV4Tw2omj6I @ 00:00:54]. Tim Gordon frames it as one of 'Tim's "
                                        "five knows.' Our controller maintains a live comparison file for "
                                        'micro, meso, retail and cultivation lines.'},
                            {'name': 'supply_shortage_and_wholesale_leverage',
                             'type': 'textarea',
                             'prompt': 'Describe the window where state-licensed retailers hold licenses '
                                       'but no inventory, what wholesale terms you offered into that '
                                       'window, and how long you expect the advantage to last. Name every '
                                       'partnership signed and the volume committed under each.',
                             'example': "The window is documented: 'The state finally began issuing those "
                                        'licenses back in June, but business owners had no supply of '
                                        "inventory' [FOX 9 Minneapolis-St. Paul — GSGJFKx6sJk @ 00:01:04], "
                                        "and the first non-tribal dispensary opened 'selling tribal "
                                        "marijuana thanks to a partnership with Minnesota tribal nations' "
                                        '[FOX 9 Minneapolis-St. Paul — mEPKgaIGiFk @ 00:00:31].'},
                            {'name': 'city_registration_contingency',
                             'type': 'textarea',
                             'prompt': 'For each proposed off-reservation site, state the city '
                                       'registration status, what has already been paid, the council vote '
                                       'scheduled or held, and your written contingency if that vote fails '
                                       'after the state license is already in hand. Name the alternate '
                                       'site.',
                             'example': 'We confirm registration before paying, because Jacob Schlichter '
                                        "'paid his 500 bucks to Albert Lea and still lost a council vote "
                                        "of three in favor and four against' [WCCO - CBS Minnesota — "
                                        'aiwPe0JX2Vg @ 00:00:49]. He called it a rug pull. Every site in '
                                        'our plan carries a named alternate location and a written '
                                        'relocation budget.'},
                            {'name': 'grand_opening_hold_and_compliance_closeout',
                             'type': 'textarea',
                             'prompt': 'List the compliance items that must be finished before the '
                                       'announced opening, who signs each one off, and the named person '
                                       'authorized to hold the opening date. State what oversaturation '
                                       'evidence would cause you to slow further store openings.',
                             'example': "We hold the date until the work is actually done: 'Hold the "
                                        'announced grand opening until the seed to sale tracking and the '
                                        'compliance to-do list are actually done, then start off on the '
                                        "right foot' [FOX 9 Minneapolis-St. Paul — speth1YdIbg @ "
                                        "00:07:22]. On saturation, an operator warns: 'There is certainly "
                                        "a tipping point' [FOX 9 Minneapolis-St. Paul — hO9pN5BWDkM @ "
                                        '00:02:15].'}],
                 'completion_gate': 'This sheet closes only when the tribal cannabis code is adopted, the '
                                    'tribal regulatory authority is staffed and named in writing, '
                                    'seed-to-sale tracking is live and tested, and the checkout tax stack '
                                    'has been run at the register with both a recreational and a medical '
                                    'transaction. Every off-reservation site must show confirmed city '
                                    'registration and a named alternate location before any payment is '
                                    'made, because a council can vote three in favor and four against '
                                    'after the state license is in hand. If your controller cannot recite '
                                    'cost per pound and gross margin by category without opening a file, '
                                    'stop and rebuild the math.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Gross-Profit Taxation: Cost of Goods, Allocation Method, and Disclosure',
                 'purpose': 'Decide the business model the federal deduction ban already decided for you. '
                            'Practitioners state the arithmetic without hedging: dispensaries and '
                            'cultivators pay an effective rate of 70% or higher against a 21% corporate '
                            'rate, and on identical books the ordinary business pays $35,000 while the '
                            'cannabis business pays $210,000. This worksheet forces the inventory '
                            'valuation method, the hours-and-square-footage allocation, the monthly close, '
                            'and the disclosure package into writing before a return is filed, and records '
                            'the sovereign comparison where section 280E does not reach at all. [Calyx CPA '
                            '— 00Hm5HV6BQs @ 00:03:25]',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ['Answer Fields 1 and 2 before touching any pro forma, because the '
                                  'effective rate and the identical-books comparison set the model, not '
                                  'the sales forecast.',
                                  'Write each allocation rule as a procedure your bookkeeper can execute '
                                  'monthly without calling counsel, then name the person who performs it '
                                  'and the person who reviews it.',
                                  'Do not enter any cost-of-goods position you cannot defend on '
                                  'examination; if the position needs a disclosure, draft the disclosure '
                                  'in the same sitting.',
                                  'Pair every aggressive position with a funded reserve for tax and '
                                  'interest, sized on the assumption that the position can fail.',
                                  'Close the sheet with the preparer, the bookkeeper, and outside counsel '
                                  'all signing the same page on the same date.'],
                 'fields': [{'name': 'effective_rate_baseline',
                             'type': 'textarea',
                             'prompt': 'State the effective tax rate your category of operation carries, '
                                       'the corporate rate you are comparing it against, and what your '
                                       'enterprise has therefore deferred or skipped. Explain how that '
                                       'rate changed your capital plan, your wage plan, and your hiring '
                                       'plan.',
                             'example': "Our baseline is stated flatly: 'Cannabis dispensaries and "
                                        'cultivators are paying an effective tax rate of 70% or higher; by '
                                        'comparison the corporate tax rate established by the Tax Cuts and '
                                        "Jobs Act of 2017 is 21%' [National Cannabis Industry Association "
                                        '— ecSfsIGqEdo @ 00:00:53]. The same source names the consequence: '
                                        "'high turnover to higher prices.' We budget to that rate."},
                            {'name': 'identical_books_comparison',
                             'type': 'textarea',
                             'prompt': 'Run two sets of books with identical sales, cost of goods, and '
                                       'sales and marketing spend, one ordinary and one cannabis, and '
                                       'state both tax results. Identify exactly which line is disallowed '
                                       'and what that disallowance does to your marketing budget.',
                             'example': "GreenGrowth walks two companies with '$1,000,000 in sales, "
                                        "$400,000 of COGS and $500,000 of sales and marketing,' then "
                                        "states the result: 'the ordinary business only pays $35,000 in "
                                        'taxes while the cannabis business pays two hundred and ten '
                                        "thousand dollars in taxes' [GreenGrowth CPAs — e0KVwNkoV_Q @ "
                                        '00:01:56], because the marketing spend is disallowed.'},
                            {'name': 'sovereign_exposure_comparison',
                             'type': 'textarea',
                             'prompt': 'Record whether your operating entity sits inside or outside the '
                                       'deduction ban, cite the structural reasoning your counsel relies '
                                       'on, and state the profitability differential that reasoning '
                                       'produces against a state-licensed competitor in the same market.',
                             'example': 'Our general counsel relies on the stated position that tribes '
                                        "'are not defined in section one of the Internal Revenue code, so "
                                        "the 280 deduction problem does not apply at all,' modeled at '100 "
                                        "more profitable than a state-run industry' [Zuber Lawler LLP — "
                                        'ksOD6EAqOXU @ 00:52:38]. That memorandum is dated, signed, and '
                                        'held with our tax file for examination.'},
                            {'name': 'inventory_valuation_method_election',
                             'type': 'textarea',
                             'prompt': 'Name the inventory valuation method you have elected, the '
                                       'regulation it rides on, the return it was elected with, and '
                                       'whether any election can be applied retroactively. State who '
                                       'signed the election and where the signed copy is filed.',
                             'example': 'Our method rides inventory valuation under 471-3 and 471-11 with '
                                        'practical-capacity cost accounting, and we treat timing as '
                                        "controlling: 'Confirm the Form 3115 inventory election rides a "
                                        "timely filed return, because it cannot be used retroactively' "
                                        '[Calyx CPA — MWVrkLKDHM4 @ 00:36:35]. Our preparer signed the '
                                        'election and holds the stamped copy.'},
                            {'name': 'labor_and_facilities_allocation_rules',
                             'type': 'textarea',
                             'prompt': 'Write the two allocation rules your bookkeeper applies monthly: '
                                       'the basis used for labor and payroll items, and the basis used for '
                                       'facilities items. Name the measurement source for each basis and '
                                       'who recertifies the measurements annually.',
                             'example': "We follow the stated method exactly: 'Allocations for items "
                                        'related to labor like direct labor and indirect labor and payroll '
                                        'taxes use hours, and for allocations related to facilities like '
                                        "rent and utilities use square footage percentages' [Ask The Green "
                                        'Leaf CPA — iEj-f-m3gXY @ 00:07:57]. Timeclock exports supply '
                                        'hours; a stamped floor plan supplies square footage.'},
                            {'name': 'metered_inventory_area_documentation',
                             'type': 'textarea',
                             'prompt': 'Document how designated inventory areas are metered and recorded '
                                       'separately from sales areas, who reads the meters, and how the '
                                       'readings reach the monthly close. Explain which utility costs ride '
                                       'in cost of goods sold and which do not.',
                             'example': "We meter separately on the stated rule: 'Meter and document the "
                                        'designated inventory areas separately, since inventory-area '
                                        'electricity rides in cost of goods sold while sales-area '
                                        "electricity does not' [GreenGrowth CPAs — e0KVwNkoV_Q @ "
                                        '00:05:38]. Our facilities lead photographs both meters monthly '
                                        'and the images attach to the close file.'},
                            {'name': 'monthly_close_cadence',
                             'type': 'textarea',
                             'prompt': 'State your close cadence, the day of the month each close must be '
                                       'finished, who performs it, and who reviews it. Explain why annual '
                                       'or quarterly accounting does not work for cost allocation in this '
                                       'industry and what breaks when a close slips.',
                             'example': "We close monthly on the stated reasoning: 'Close the books "
                                        'monthly, because doing accounting once a year or quarterly does '
                                        "not work for cannabis cost allocation' [Ask The Green Leaf CPA — "
                                        'iEj-f-m3gXY @ 00:09:36]. The same practitioner is blunt about '
                                        "staffing: 'you have to have a good a good bookkeeper and a good "
                                        "tax accountant' [Cannabis Legalization News — 8yD4eaBhpuE @ "
                                        '00:25:21].'},
                            {'name': 'prohibited_positions_and_examination_odds',
                             'type': 'textarea',
                             'prompt': 'List the cost-of-goods positions your preparer will not file, the '
                                       'case authority behind each refusal, and the examination exposure '
                                       'you are planning around. State the audit frequency you assume for '
                                       'your jurisdiction and the recovery economics driving examiner '
                                       'attention.',
                             'example': "One position is off the table: 'Also don't use 263A as it's not "
                                        "allowed and you need to see the Harborside case if you don't "
                                        "believe me' [Ask The Green Leaf CPA — iEj-f-m3gXY @ 00:10:09]. We "
                                        "assume attention, since 'one in five cannabis based businesses "
                                        'are experiencing audits by the IRS, and this is ten times the '
                                        "average' [GreenGrowth CPAs — e0KVwNkoV_Q @ 00:06:17]."},
                            {'name': 'disclosure_and_reserve_package',
                             'type': 'textarea',
                             'prompt': 'Describe the disclosure you attach to any contested position, how '
                                       'its depth scales with the dollars at stake, when an attorney tax '
                                       'opinion becomes mandatory, and the reserve you hold for tax and '
                                       'interest if the position fails. Name the signer of each document.',
                             'example': "We size disclosure to the dollars: 'Form 8275 for refunds around "
                                        'a couple hundred thousand, and an attorney tax opinion for higher '
                                        "amounts, especially over $2 million which goes to IRS review' "
                                        '[Calyx CPA — 00Hm5HV6BQs @ 00:43:46]. Our 8275-R runs as a '
                                        'multi-page legal explanation, not a checkbox [Calyx CPA — '
                                        '6sx3UwJUDr0 @ 01:12:24], with a funded reserve behind it.'},
                            {'name': 'amendment_and_refund_timing_plan',
                             'type': 'textarea',
                             'prompt': 'Set your amendment calendar: which years you will amend, which '
                                       'filing channel you will use, the processing time you have '
                                       'budgeted, and why you are filing late in the statute. Record the '
                                       'protective claim for refund you have already lodged and its date.',
                             'example': "We amend late in the statute 'so the IRS inherits a short audit "
                                        "window,' and treat the protective claim as 'the lowest risk thing "
                                        "you can do' [Calyx CPA — MWVrkLKDHM4 @ 00:55:23]. We budget the "
                                        "stated clock, 'amended returns are averaging 13 months to "
                                        "process' [Calyx CPA — 6sx3UwJUDr0 @ 01:14:52], and e-file where "
                                        'the channel is available.'}],
                 'completion_gate': 'File nothing until this sheet is signed by the preparer, the '
                                    'bookkeeper, and outside counsel on the same date. The inventory '
                                    'valuation election must sit on a timely filed return, the labor '
                                    'allocation must run on hours and the facilities allocation on square '
                                    'footage percentages, and the inventory-area meters must have a '
                                    'documented monthly reading in the close file. No position may be '
                                    'filed that cannot be defended on the face of the return, because 263A '
                                    'is not allowed and Harborside is the proof. Every contested position '
                                    'carries a drafted disclosure and a funded reserve for tax and '
                                    'interest before the return leaves the office, and the owner must be '
                                    'able to explain the cash protocol out loud in 5 minutes.'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'Zone Mechanics and the Winters Stick: Merchandise Status, Entry Discipline, and '
                          'Water Rights Enforceability',
                 'purpose': 'Force the activated-zone build and the implied-reservation water claim '
                            'through the same test the practitioners apply: prove the savings and the '
                            'entitlement from your own records, name the person who signs each number, and '
                            'write down the mechanics that will be inspected rather than the mechanics '
                            'that sound good in a pitch deck.',
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Work from primary paper only: itemized broker bills, filed admissions '
                                  'and withdrawals, council resolutions, and the opinion text itself. If a '
                                  'figure cannot be traced to a document in your own file, mark it '
                                  'unproven.',
                                  'Assign a named owner to every line. Zone administrator, licensed '
                                  'broker, shift supervisor, water resources director, outside counsel. A '
                                  'field with no human attached to it has no controls behind it.',
                                  'Answer the operating-cost question before the savings question. '
                                  'Practitioners who modeled savings against the cost to operate the zone '
                                  'survived diligence; those who modeled only the fee pitch did not.',
                                  'Treat the water fields as litigation-grade drafting. Every gallon '
                                  'figure, vote split and opinion length you record should be the figure '
                                  'you would be comfortable quoting to a negotiator or a judge.',
                                  'Finish with the walk-away language. For both the zone and any basin '
                                  'contribution, state in writing the condition under which your '
                                  'organization stops, and who has authority to call that stop.'],
                 'fields': [{'name': 'real_mpf_spend_audit',
                             'type': 'textarea',
                             'prompt': 'Pull your own broker records and state the actual merchandise '
                                       'processing fee you paid last year, entry by entry, before '
                                       'accepting any savings deck. Note whether you ever reached the '
                                       'per-entry maximum, and what weekly entry would really change.',
                             'example': 'Our broker bill shows about $30,000 a year in merchandise '
                                        'processing fee, so the 1,000 entries times $485 max pitch quoting '
                                        '$400,000 in savings collapsed to $5,000 once we ran the real '
                                        'numbers; most importers never hit the $485 max in the first place '
                                        '[Scarbrough Global - 5ezApXvRLq4 @ 00:21:26].'},
                            {'name': 'weekly_entry_cap_math',
                             'type': 'textarea',
                             'prompt': 'Document how many times per year you would pay the capped '
                                       'merchandise processing fee under weekly entry, and show the '
                                       'arithmetic from your filed shipment counts rather than a vendor '
                                       'template. Name the person who signs that calculation.',
                             'example': 'Our licensed broker priced the benefit against a maxed '
                                        'per-shipment fee of $575.35 as of October 1, paid only 52 times a '
                                        'year under weekly entry; our zone administrator signs the '
                                        'worksheet, and a separate client case saved $300,000 a year '
                                        'without any additional benefits [SupplyChainBrain - skBo_70cY3I @ '
                                        '00:06:38] [Boulder Chamber - YvJeSV-XnFU @ 00:27:02].'},
                            {'name': 'merchandise_status_election',
                             'type': 'textarea',
                             'prompt': 'Record which status you elect for each product family and why, '
                                       'including anything held for drawback. State who in your '
                                       'organization decides the election at admission and how that '
                                       'decision is evidenced in the inventory record.',
                             'example': 'Components admitted at the dutiable component rate are elected '
                                        'privileged so withdrawal of the finished good still pays only 1% '
                                        'duty rather than the 25%; anything slated for drawback is flagged '
                                        'zone restricted at admission by our compliance lead, who initials '
                                        'the admission record [Nadeem Virk - vFPCcn8XKII @ 00:02:01] '
                                        '[Nadeem Virk - vFPCcn8XKII @ 00:05:14].'},
                            {'name': 'zone_boundary_and_yard_map',
                             'type': 'textarea',
                             'prompt': 'Draw the activated boundary and list every overflow trailer slot, '
                                       'container yard and freight station you expect to use. Flag '
                                       'anything outside the designation, because cargo parked there has '
                                       'left the zone the moment it rolls.',
                             'example': 'Our site plan now pulls the north parking lot inside the '
                                        'boundary, and we added the container yard to the zone and '
                                        'container freight station designation because inbound freight '
                                        'sits in those containers two or three or four days and would '
                                        'otherwise lose the benefit [Scarbrough Global - 5ezApXvRLq4 @ '
                                        '00:05:45] [International Warehouse Logistics Association - '
                                        'iiX9lgK74_I @ 00:28:55].'},
                            {'name': 'weekly_estimate_filing_protocol',
                             'type': 'textarea',
                             'prompt': 'Write the procedure for filing the weekly estimate of removals, '
                                       'naming the filer, the cutoff, and the supplemental fix when '
                                       'actuals exceed the estimate. State explicitly which direction of '
                                       'error creates the compliance problem for us.',
                             'example': 'Our logistics manager files the weekly estimate on or before the '
                                        'seven-day period and deliberately estimates high, since the '
                                        'problem is when estimated removals are less than the actual; that '
                                        'gap is then corrected by a supplemental filing, which our broker '
                                        'documents in the weekly file [Krypt Inc - SAP Consulting Services '
                                        '- LvUtcZpixB0 @ 00:44:34].'},
                            {'name': 'inventory_system_and_floor_check',
                             'type': 'textarea',
                             'prompt': 'Describe the warehouse management system that will track entry '
                                       'numbers, products, customers and release dates, and name who '
                                       'reconciles physical stock to filed records. Confirm the '
                                       'one-container-in, one-container-out discipline your operation will '
                                       'follow at this site.',
                             'example': 'We budgeted a dedicated system because a sheet of paper and a pen '
                                        'will not work when Customs walks the floor, and our rule is '
                                        'simple: you put in a 40 foot container, you have to take out a '
                                        '40ft container, reconciled each day by the shift supervisor '
                                        '[International Warehouse Logistics Association - iiX9lgK74_I @ '
                                        '00:34:44] [Boulder Chamber - YvJeSV-XnFU @ 00:14:15].'},
                            {'name': 'operating_cost_vs_savings_case',
                             'type': 'textarea',
                             'prompt': 'State the projected annual zone savings against the projected '
                                       'annual cost to operate it, and the floor below which you will not '
                                       'proceed. Identify who approves proceeding and what evidence that '
                                       'approval rests on, in writing.',
                             'example': 'Our model follows the practitioner frame of $4.5 million in '
                                        'savings versus $400,000 to operate it, and our board set a '
                                        'walk-away floor because below upwards of fifty seventy five '
                                        'thousand dollars the administrative burden is not worth it; the '
                                        'controller signs the memo [Art of Procurement - 7Xeo68yTNCU @ '
                                        '00:11:31] [Scarbrough Global - 5ezApXvRLq4 @ 00:31:41].'},
                            {'name': 'winters_stick_and_ruling_structure',
                             'type': 'textarea',
                             'prompt': 'Summarize how the implied reservation water right survived the '
                                       'decision while enforceability did not, citing the vote split and '
                                       'opinion lengths. State what your program now assumes about suing '
                                       'for an affirmative federal duty going forward.',
                             'example': 'Counsel briefed us on a 20-year saga first filed in 2003, decided '
                                        '5-4 with a 13-page majority against a 27-page dissent, and told '
                                        'us the trust relationship alone will not compel delivery; we also '
                                        'noted executive orders and memoranda were described as not super '
                                        'enforceable [UCLA School of Law - L17bwu_8SMg @ 00:06:37] [UCLA '
                                        'School of Law - L17bwu_8SMg @ 01:08:23].'},
                            {'name': 'per_capita_use_and_need_record',
                             'type': 'textarea',
                             'prompt': 'Build the household use record you would put in front of a court '
                                       "or negotiator, comparing your members' daily gallons against "
                                       'neighboring state figures. Name the source study and who on staff '
                                       'maintains the dataset.',
                             'example': 'Counsel at argument put Navajo household use at about 7 gallons '
                                        'per day against New Mexico at 81, Utah at 169, and Arizona at 146 '
                                        'gallons, sourced to a Geological Survey study through an amicus '
                                        'brief; our water resources department now owns and updates that '
                                        'table [SCOTUS Notice - KPKMtla5qIM @ 00:00:58].'},
                            {'name': 'quantify_before_contribute_policy',
                             'type': 'textarea',
                             'prompt': 'Write your position on whether to quantify rights before joining '
                                       'any basin conservation contribution, and how a sale of use rather '
                                       'than title would be structured. Say who must approve any volume '
                                       'the nation offers.',
                             'example': 'Our council resolution mirrors the upper basin stance of refusing '
                                        "to match the lower basin's 500 plus plan for Lake Powell until "
                                        'sovereign rights are quantified first, and any deal must read '
                                        'like the Gila River transaction, where the tribe is not giving up '
                                        'its water, it is selling it [Gazette Visuals - NEcqd8cx5d4 @ '
                                        '00:02:45] [Indian Country Today - leJHQhpH80E @ 00:19:48].'}],
                 'completion_gate': 'This worksheet is complete when every field above carries a named '
                                    'owner, a document reference from your own file, and a written '
                                    'walk-away condition. The zone fields must show actual fee spend '
                                    'rather than a vendor projection, and the water fields must state '
                                    'plainly which rights are quantified, which are unquantified, and '
                                    'which instruments your counsel considers enforceable.'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Settlement Funding Architecture and Carbon Credit Diligence: From Authorization '
                          'Ask to Retirement Records',
                 'purpose': 'Build the two revenue instruments that practitioners treat as fund-based '
                            'rather than title-based: a water settlement package Congress can actually '
                            'authorize, and a carbon position a buyer can actually verify. Both live or '
                            'die on front-loaded numbers, member education, and documentation that '
                            'survives a hostile reader.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ['Separate paper entitlement from delivered product in every answer. '
                                  'Practitioners report that litigation delivers title while settlement '
                                  'delivers funds, pipe and pumping caps, and the same split applies to '
                                  'credits.',
                                  'Front-load every dollar figure, because the testimony is that parties '
                                  'rarely get another bite at the apple once an authorization ceiling is '
                                  'set and construction estimates move against them.',
                                  'Record your own spend first. Readiness money already in the ground is '
                                  'the evidence negotiators and funders credit, and it belongs in the '
                                  'packet before any ask is presented.',
                                  'On carbon, pick the market and the unit before you price anything, then '
                                  'test every offer against published benchmarks, retirement records and '
                                  'the integrity findings your counsel can cite.',
                                  'Close each field with a signature line: who presents, who certifies, '
                                  'who negotiates, and who has authority to refuse a deal that fails the '
                                  'stated test.'],
                 'fields': [{'name': 'settlement_authorization_ask',
                             'type': 'textarea',
                             'prompt': 'State the authorization amount your settlement package requests '
                                       "from Congress and your nation's share of it, then describe the "
                                       'funding architecture behind the number. Identify who presents the '
                                       'figure to council and what backup accompanies it.',
                             'example': 'Our attorney general walked council through $5 billion requested, '
                                        'with about $4.5 billion as the Navajo portion, built around a '
                                        'Lake Powell pipeline and an operation, maintenance and '
                                        'replacement trust; the backup packet includes the quantification '
                                        'tables and the Reclamation cost sheets [25th Navajo Nation '
                                        'Council - Y6E_Al4PJG8 @ 01:15:32].'},
                            {'name': 'quantified_volumes_ledger',
                             'type': 'textarea',
                             'prompt': 'Record every quantified volume in your settlement by source and '
                                       'priority, including upper basin allocation, lower basin priority '
                                       'blocks, and any aquifer pumping caps. Note which numbers are fixed '
                                       'by statute and which remain negotiable.',
                             'example': "Our ledger lists 44,700 acre-feet per year out of Arizona's "
                                        '50,000 acre-foot upper basin allocation, a 3,600 acre-foot '
                                        'fourth-priority lower basin block, and N-aquifer pumping caps of '
                                        '8,400 and 5,600 acre-feet, each tied to the page of the agreement '
                                        'where it appears [25th Navajo Nation Council - Y6E_Al4PJG8 @ '
                                        '01:32:13] [25th Navajo Nation Council - Y6E_Al4PJG8 @ 00:07:34].'},
                            {'name': 'litigation_delay_cost',
                             'type': 'textarea',
                             'prompt': 'Price the litigation path against the settlement path in elapsed '
                                       'time and spending, using your own docket history. State what your '
                                       'program concluded about paper title versus delivered water and who '
                                       'made that call on the record.',
                             'example': 'Our Little Colorado River claim was filed in 1985, and council '
                                        'was told the Nation stood almost 50 years later with millions '
                                        'spent and no funding on that path; the Department of Justice '
                                        'director delivered that assessment on the record [25th Navajo '
                                        'Nation Council - Y6E_Al4PJG8 @ 00:06:51].'},
                            {'name': 'own_funds_readiness_proof',
                             'type': 'textarea',
                             'prompt': 'Document what your government has already spent from its own funds '
                                       'to prove readiness before any federal authorization, project by '
                                       'project. Name the official who certifies the spend and where the '
                                       'invoices are held for audit.',
                             'example': "Council was shown about $80 million of the Nation's own funds "
                                        'placed into Western Navajo Pipeline phase one before '
                                        'authorization, mirrored by the Hopi Tribe drilling wells with '
                                        "Hopi's own money; our controller certifies the ledger and the "
                                        'invoices sit with the water resources department [25th Navajo '
                                        'Nation Council - Y6E_Al4PJG8 @ 00:32:36] [Morrison Institute - '
                                        '77-39Jnr3fk @ 00:48:43].'},
                            {'name': 'demand_sizing_and_authorization_ceiling',
                             'type': 'textarea',
                             'prompt': 'Size your infrastructure to real household demand rather than the '
                                       'federal minimum, and stress-test whether the authorization ceiling '
                                       'survives construction inflation. Record the planning figures you '
                                       'used and the comparison settlement that ran out of money.',
                             'example': 'We planned at about 130 gallons per person per day against the '
                                        'Indian Health Service 50 gallons per person per day standard, and '
                                        'flagged San Juan running an $800 million allocation against up to '
                                        '$1.3 billion authorized, nearly doubled, and running out of funds '
                                        'at the end of 2024 [President Buu Nygren - i3eJRuwShMQ @ '
                                        '02:51:29] [President Buu Nygren - i3eJRuwShMQ @ 01:19:26].'},
                            {'name': 'public_education_circuit',
                             'type': 'textarea',
                             'prompt': 'Lay out the member education plan for ratification, including the '
                                       'number of sessions, locations, and language handling. State who '
                                       'records questions raised and how answers get back to communities '
                                       'that could not attend in person.',
                             'example': 'We copied the circuit of 13 public education sessions, each '
                                        'running the first hour in English and the second hour of '
                                        'identical content in Navajo, with a recorder capturing every '
                                        'question; unanswered items route to the water rights unit and '
                                        'come back in writing to chapter houses [President Buu Nygren - '
                                        'i3eJRuwShMQ @ 00:25:56].'},
                            {'name': 'credit_unit_and_market_choice',
                             'type': 'textarea',
                             'prompt': 'Define the unit you are selling and choose your target market '
                                       'before spending anything, then state why compliance or voluntary '
                                       'fits your asset. Record the price benchmarks you will test '
                                       'incoming offers against during negotiation.',
                             'example': 'One credit equals one metric ton of carbon dioxide equivalent, '
                                        'and we are pricing against a compliance market reported near $1.5 '
                                        'trillion in 2024 versus a voluntary market near $2.5 billion in '
                                        '2023, with high-quality reforestation running about $24 per ton '
                                        'in 2025 [NJMH Nexus - RCEpMcJRIIQ @ 00:04:48] [We Are the Earth - '
                                        'ak55rnYyFNw @ 00:05:48].'},
                            {'name': 'integrity_and_retirement_diligence',
                             'type': 'textarea',
                             'prompt': 'Describe the diligence you run before accepting any credit claim, '
                                       'including retirement records, serial numbers, and the published '
                                       'critiques of credit quality. Name who signs off before money moves '
                                       'out the door.',
                             'example': 'A buyer claiming neutrality that cannot produce retirement '
                                        'records is making a claim it cannot substantiate, so we pull the '
                                        'serial and the public retirement entry ourselves; we treat the '
                                        'estimate that at least 90% of these credits have been absolutely '
                                        'worthless as the default suspicion [Carbon University - '
                                        'nK9Umt8yor0 @ 00:01:07] [The Timberland Investor - -16WeVNI5Mg @ '
                                        '00:04:43].'},
                            {'name': 'price_premium_and_supply_alignment',
                             'type': 'textarea',
                             'prompt': 'Test whether buyers in your channel will pay more for low-risk '
                                       'tonnes and whether your developer can supply at that price. Record '
                                       'the survey evidence you relied on and the named insured in any '
                                       'policy.',
                             'example': 'Parallel surveys of project developers and corporate buyers found '
                                        '55% of buyers willing to spend $60 to $90 per tonne more for '
                                        'near-risk-free credits while 87% of developers say they can '
                                        'produce at that price, and we name the buyer or standard one step '
                                        'removed as insured [Stanford Woods Institute for the Environment '
                                        '- 7CmgwbVeCRs @ 00:02:53].'},
                            {'name': 'revenue_split_and_feasibility_gate',
                             'type': 'textarea',
                             'prompt': 'State the revenue share you will accept, the fee traps you '
                                       'screened for, and the independent feasibility study you funded '
                                       'before committing acreage or capital. Identify who negotiates the '
                                       'split and what walk-away terms apply.',
                             'example': 'We negotiate the split in the 60 to 80% range rather than '
                                        'accepting the first offer, screen for costs taken before the '
                                        'split, perpetual exclusivity and registry lock-in, and model the '
                                        'worked case of 100,000 tonnes a year at $20 CAD with an 85% share '
                                        '[Suomi Group - E7ql35IJEIg @ 00:07:22] [Suomi Group - E7ql35IJEIg '
                                        '@ 00:08:53].'}],
                 'completion_gate': 'Sign off only when the settlement fields show quantified volumes, an '
                                    'authorization ask with its backup, and readiness money already '
                                    'certified, and when the carbon fields show a chosen market, a '
                                    'benchmarked price test, retirement-record diligence and a negotiated '
                                    'split with written walk-away terms. Any field resting on a '
                                    "counterparty's deck rather than your own documents stays open."},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Forest Carbon Project Economics and In-House Restoration Capacity: Gates, '
                          'Buffers, Crews and Long-Horizon Liability',
                 'purpose': 'Put the forest carbon deal and the restoration enterprise through the '
                            'operator gates practitioners actually use: acreage floors, upfront '
                            'development spend, verification cycles, buffer withholding, leakage honesty, '
                            'crew capacity, and the decades-long obligations that attach once your '
                            'government signs.',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Clear the economic gates before the marketing conversation. Acreage '
                                  'floor, upfront cost, easement compatibility and break-even price all '
                                  'precede any discussion of who buys your tonnes.',
                                  'Write the monitoring and verification obligations in the same document '
                                  'as the revenue, so the people approving income are the people accepting '
                                  'the long-horizon commitment on the land.',
                                  'Recalculate every additionality number using the more conservative '
                                  'leakage assumption the critics use, then decide whether the project '
                                  'still stands on the reduced volume.',
                                  'Build capacity in-house wherever the work is repeatable. The '
                                  'restoration testimony is that owning the crews, the equipment and the '
                                  'data is what keeps the value and the tolerances inside the tribe.',
                                  'Budget the whole liability horizon, not the grant cycle. Living '
                                  'collections, monitoring terms and maintenance obligations outlast the '
                                  'officials who sign for them.'],
                 'fields': [{'name': 'acreage_and_upfront_cost_gate',
                             'type': 'textarea',
                             'prompt': 'Confirm your tract clears the operator acreage floor and price the '
                                       'development spend honestly before signing anything. State who '
                                       'funds the upfront cost and what happens to the project if that '
                                       'budget slips mid-cycle.',
                             'example': 'Our tribal forestry program paused the project because '
                                        'development may cost up to $500,000 in upfront costs, and because '
                                        'the practitioner finding is that a project is not economic below '
                                        'about 3000 acres; the enterprise board funds the first phase '
                                        '[U.S. Endowment for Forestry and Communities - 5hgZY4i4nFo @ '
                                        '00:22:01] [U.S. Endowment for Forestry and Communities - '
                                        '5hgZY4i4nFo @ 00:23:49].'},
                            {'name': 'baseline_and_monitoring_term',
                             'type': 'textarea',
                             'prompt': 'Describe how credits are issued only for carbon above a modeled '
                                       'baseline, the accounting horizon, and the total monitoring period '
                                       'you are committing the land to. Name the officer who accepts that '
                                       'long-term obligation in writing.',
                             'example': 'The protocol measures the carbon in the trees and calculates that '
                                        'over 100 years, and our developer runs 42 operational projects on '
                                        'nearly 1 million acres under a 40-year total monitoring period; '
                                        'our tribal chairman signed the commitment after counsel reviewed '
                                        'the term [California Air Resources Board - xbjmbqTdXN0 @ '
                                        '00:00:48] [Project videos and market insights from Anew - '
                                        't4AtTaKY2LU @ 00:20:21].'},
                            {'name': 'verification_and_inventory_method',
                             'type': 'textarea',
                             'prompt': 'Set out the field verification cycle, the sampling design, and the '
                                       'measurement conventions your inventory crews will use. Record who '
                                       'holds verifier correspondence and how plot data is archived for '
                                       'the next on-site assessment visit.',
                             'example': 'On-site assessments occur at least every six years, and diameter '
                                        'is taken at breast height, which is 4.5 feet off the ground or '
                                        '1.3 meters; because we harvest, we run grid-based permanent plots '
                                        'rather than random sampling, and our forester archives every plot '
                                        'sheet [SCS Global Services - fW2eD5m-pmg @ 00:00:52] [Project '
                                        'videos and market insights from Anew - t4AtTaKY2LU @ 00:46:34].'},
                            {'name': 'buffer_pool_and_harvest_limits',
                             'type': 'textarea',
                             'prompt': 'State the share of issued credits withheld to the buffer pool and '
                                       'the harvest constraints the protocol imposes on your stands. '
                                       'Identify who explains to members that buffer tonnes cannot be sold '
                                       'or monetized later.',
                             'example': 'Our developer set the buffer pool at around 18% of total credits, '
                                        'so on 100 tons, 18 tons go to the buffer pool as insurance '
                                        'against unintentional loss, and the protocol bars removing more '
                                        'than 25% of basal area from any single harvest [Project videos '
                                        'and market insights from Anew - t4AtTaKY2LU @ 00:53:23] [The '
                                        'Timberland Investor - -16WeVNI5Mg @ 00:07:33].'},
                            {'name': 'payment_benchmark_and_breakeven',
                             'type': 'textarea',
                             'prompt': 'Compare the per-acre payments and per-ton price offered to you '
                                       'against published benchmarks and a stated break-even before '
                                       'committing acreage. Record who recalculates the deal if prices '
                                       'fall below that line at any point.',
                             'example': 'Membership programs reported average annual payments of 20 to $30 '
                                        'per acre per year in the southeastern US and closer to $15 per '
                                        "acre per year in the northeast, and the pilot group's break-even "
                                        'carbon price was about twenty dollars per ton, which is our '
                                        'walk-away line [Forest Landowners - LtXvr2TMT50 @ 00:16:34] [Yale '
                                        'Center for Business and the Environment - UwRcmfRClBw @ '
                                        '00:25:52].'},
                            {'name': 'leakage_and_easement_screen',
                             'type': 'textarea',
                             'prompt': 'Rerun your additional tonnage using the higher leakage assumption '
                                       'rather than the figure the protocols permit, and check easement '
                                       'compatibility before listing. Name who re-signs the project '
                                       'economics after that recalculation is complete.',
                             'example': "Our analyst reran the tonnage at the economist's leakage figure "
                                        'closer to 80%, not the 40% the protocols permit; we also '
                                        'confirmed that forest legacy easements and carbon projects are '
                                        'not compatible, since an easement raises the baseline and reduces '
                                        'viability [Cary Institute of Ecosystem Studies - Ag7AbF9bs9U @ '
                                        '00:32:48] [U.S. Endowment for Forestry and Communities - '
                                        '5hgZY4i4nFo @ 00:25:51].'},
                            {'name': 'acquisition_financing_structure',
                             'type': 'textarea',
                             'prompt': 'Describe how you would finance a land-back acquisition and what '
                                       'revenue streams repay it, including loan term and interest. State '
                                       'who negotiates with the lender and what collateral or program '
                                       'conditions apply to the deal.',
                             'example': 'Western Rivers Conservancy secured an $18.75 million loan on a '
                                        '20-year term at zero percent interest for the Yurok Tribe because '
                                        'of a severely economically depressed community and working with a '
                                        'tribe, repaid by forestry harvest and carbon offset sales; our '
                                        'finance director leads that negotiation [U.S. Endowment for '
                                        'Forestry and Communities - 5hgZY4i4nFo @ 00:16:32].'},
                            {'name': 'in_house_crew_capacity',
                             'type': 'textarea',
                             'prompt': 'Inventory the equipment, crew size and operator experience your '
                                       'restoration arm can field, and where you recruit heavy-equipment '
                                       'talent. State the tolerance your restoration work must hold and '
                                       'who verifies it on site daily.',
                             'example': 'Our construction corporation runs 22 pieces of equipment with '
                                        "about 30 to 35 people in the foreman's circle, recruits from the "
                                        'tribal watersheds summer operator school alongside operators '
                                        'carrying 20-plus years, and holds a tolerance of less than 1/2 a '
                                        'foot while moving the river [Yurok Tribe - jccJUNyD0ZE @ '
                                        '00:01:59] [Yurok Tribe - jccJUNyD0ZE @ 00:03:17].'},
                            {'name': 'restoration_scope_and_outcome_check',
                             'type': 'textarea',
                             'prompt': 'Quantify the earthwork and habitat scope of your flagship '
                                       'restoration build, then state the outcome you will check for and '
                                       'when crews observed fish returning. Note who logs those '
                                       'observations against the design intent.',
                             'example': 'Our main stem rebuild moved close to 250,000 yards of dirt adding '
                                        'meander, side channel and floodplain, and the crew notes 23 acres '
                                        'will not be that great for fish unless roughness is created all '
                                        'over it; crews logged salmon within 2 months of the work [Yurok '
                                        'Tribe - jccJUNyD0ZE @ 00:00:26] [Yurok Tribe - 1JsL9d6Y8H4 @ '
                                        '00:01:39].'},
                            {'name': 'enterprise_liability_and_startup_floor',
                             'type': 'textarea',
                             'prompt': 'Price the minimum capital and the full liability horizon for any '
                                       'new tribal enterprise or living collection you take on, naming '
                                       'funding sources. State who signs the long-term care obligation and '
                                       'how it is reviewed.',
                             'example': 'Staff stated at minimum $400,000 for construction and startup '
                                        'operations, funded by tribal dollars plus a Fish and Wildlife '
                                        'Service tribal wildlife grant reapplied for in 2009 for a 2010 '
                                        'award, and we budget the full horizon because an eagle in a '
                                        'captive environment can live well over 50 years [Tribal '
                                        'Self-Governance - UWjDMhSPJU0 @ 00:05:09] [Tribal Self-Governance '
                                        '- UWjDMhSPJU0 @ 00:04:36].'}],
                 'completion_gate': 'Consider this worksheet closed only when the carbon fields clear the '
                                    'acreage floor, the upfront spend, the easement screen, the '
                                    'conservative leakage rerun and the stated break-even price, and when '
                                    'the enterprise fields name the crews, the tolerances, the repayment '
                                    'streams and the official who accepts the full care horizon. Any '
                                    'unfunded obligation left unnamed keeps the project on hold.'}]}
