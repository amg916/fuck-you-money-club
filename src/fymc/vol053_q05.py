from __future__ import annotations

CHAPTER_5 = {'id': 'Q5',
 'chapter_id': 'Q5',
 'chapter_number': 5,
 'question_number': 5,
 'slug': '340b-covered-entity-eligibility-and-discount-economics',
 'question_prompt': 'What is the 340B Drug Pricing Program, who qualifies as a covered entity, and where '
                    'does the money in the 340B prescription dollar actually come from and go?',
 'kicker': 'Q5 / THE BIG MONEY PLAYBOOKS',
 'title': '340B Foundations: Covered Entity Eligibility and the Economics of the Discount',
 'subtitle': 'Program statute and history, covered entity and child site eligibility determination, '
             'in-house versus contract pharmacy purchasing mechanisms, the 340B prescription dollar and '
             'spread, DIR fees in plain English, hidden costs for employers and health plans, program '
             'expansion strategies, and plain-English explainers for hospitals, health centers, and '
             'pharmacy technicians',
 'layout_template': 'case_study',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners on both sides of the 340B table describe the same machine. Consensus: '
                      'manufacturers must discount outpatient drugs as the price of Medicaid '
                      'participation, taxpayers fund none of it, and the covered entity buys low, bills '
                      'the payer at its normal rate, and keeps the spread. The street mechanics are '
                      'calendar-locked, with quarterly registration windows, site-level listings, '
                      'recertification, and wholesaler addresses matched to the database, and the per-fill '
                      'math is taught as hard waterfalls: a $100 drug priced down to a $71 ceiling, a '
                      '$1,000 drug leaving $400 with the health center. Where they split is depth and '
                      'legitimacy. Chuck Melendi puts the average discount around 59% and counts over '
                      '100,000 contract pharmacy arrangements, roughly 75% owned by Fortune 25 chains, '
                      'while covered-entity consultants call that same spread mission funding. [NCSD — '
                      'HcTdu0YsCp8 @ 00:06:01] [Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                      '00:18:25] [Maynard Nexsen — SLl90pfAKdQ @ 00:05:32]',
 'key_metrics': [{'label': 'Statutory 340B discount floor',
                  'metric': 'Statutory 340B discount floor',
                  'value': '13% off AMP on generics and 23.1% on brand name drugs',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Stephanie Arnold Pang teaches the required discount percentages off AMP to '
                             'covered entities, then adds the penny-pricing and inflation add-ons that '
                             'drive ceilings lower than the headline figures.',
                  'source': '[NCSD — HcTdu0YsCp8 @ 00:04:02]'},
                 {'label': '340B share of total US drug sales',
                  'metric': '340B share of total US drug sales',
                  'value': 'Less than 3% of the $457 billion in US drug sales',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "AAMC's defensive stat against the claim that the program has ballooned, "
                             'delivered as the share of national drug sales that moves through 340B '
                             'pricing.',
                  'source': '[AAMCtoday — SpeqIW7ALr8 @ 00:02:13]'},
                 {'label': 'Average realized 340B discount per Chuck Melendi',
                  'metric': 'Average realized 340B discount per Chuck Melendi',
                  'value': 'Around 59%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Melendi, after 25 years at Johnson & Johnson, states the blended discount '
                             'manufacturers are actually absorbing on 340B volume and says manufacturers '
                             'are definitely taking a hit.',
                  'source': '[Maynard Nexsen — SLl90pfAKdQ @ 00:05:32] [Maynard Nexsen — SLl90pfAKdQ @ '
                            '00:02:46]'},
                 {'label': 'Referral capture revenue at two rural sites',
                  'metric': 'Referral capture revenue at two rural sites',
                  'value': 'Just over $174,000, roughly $80,000 to $90,000 per clinic',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Burrows Consulting's registered-nurse referral capture workflow across two "
                             'rural sites staffed with two to three providers each, reported as realized '
                             'shared savings.',
                  'source': '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:17:13]'}],
 'sections': [{'title': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every practitioner who teaches this program opens at the same coordinate. '
                              'Congress passed Section 340B of the Public Health Service Act, President '
                              'Bush signed it, and the statute requires pharmaceutical companies to '
                              'discount outpatient drugs for providers serving large numbers of uninsured '
                              'and underinsured patients, with the discount flowing directly to covered '
                              'entities as a condition for participating in Medicaid [AAMCtoday — '
                              "SpeqIW7ALr8 @ 00:01:08]. Montebello's walkthrough fixes the same signature "
                              'inside the Veterans Health Care Act, frames the discount as the toll '
                              'manufacturers pay for Medicaid participation, and answers the cost question '
                              'flatly: nothing beyond the modest administration of the program itself '
                              '[Montebello Media — C6YoM2AdT6g @ 00:01:47]. Dr. Eric Bricker names the '
                              'Veterans Healthcare Act of 1992 and counts roughly 1,300 participating '
                              'hospitals, noting that just a few years ago it was like half that number, '
                              'and those hospitals pull about $30 billion of discounted drugs a year from '
                              'manufacturers [AHealthcareZ - Healthcare Finance Explained — 0UPOC67WTds @ '
                              '00:01:08]. The second agreed coordinate is the funding source, and '
                              'Stephanie Arnold Pang hammers it for her covered-entity audience: the '
                              'discounts are not funded by the taxpayers, which is the single line that '
                              'reframes the whole conversation with a board or a payer [NCSD — HcTdu0YsCp8 '
                              '@ 00:02:50].',
                              'The second consensus layer is how deep the discount actually cuts, and the '
                              'figures practitioners quote vary by vantage point rather than by '
                              'disagreement over the mechanism. Bricker states the floor mechanically: a '
                              '13% discount on generics and a 23% discount on brand name medications, '
                              'triggered by the rule that if you are going to participate in the Medicaid '
                              'program then you need to discount [AHealthcareZ - Healthcare Finance '
                              'Explained — 0UPOC67WTds @ 00:00:48]. Arnold Pang teaches that same '
                              'statutory floor with the decimal intact, 13% off AMP for generics and 23.1% '
                              'for brand, then layers on the penny-pricing and inflation add-ons that pull '
                              'real ceiling prices below the headline [NCSD — HcTdu0YsCp8 @ 00:04:02]. '
                              'Operators quoting realized acquisition spreads go higher. Ask RX Mike puts '
                              'the discounts at 20 to 50 percent off average wholesale price depending on '
                              'the drug and manufacturer, and sets the entry test as being a public or '
                              'non-profit entity with a high volume of low-income and uninsured patients '
                              '[CPhT Connect: The Channel for Pharmacy Technicians — 0fTciIxpdo0 @ '
                              '00:01:01]. Burrows Consulting cites the same HRSA-estimated 20 to 50 '
                              'percent savings band and immediately conditions it: it depends on your '
                              'providers, your payor mix, the drugs you prescribe, and the patient '
                              'population you serve [Burrows Consulting (part of VMG Health) — nbOdgNrQKwk '
                              '@ 00:05:54].',
                              'Third, there is no fight over the entity taxonomy or the shape of the '
                              "arbitrage. Global Frontier's eligibility screen runs the groups in order: "
                              'primary and community health centers including FQHCs, FQHC look-alikes, '
                              "Native Hawaiian Health Centers, rural hospitals, children's hospitals and "
                              'clinics in low-income areas; specialized clinics covering Title X family '
                              'planning, Ryan White HIV/AIDS grantees, HIV early intervention and STI '
                              'clinics; disease-specific tuberculosis clinics and hemophilia treatment '
                              'centers; tribal health centers and tribal contract or compact health '
                              'centers; and occupational health plus black lung clinics tied to coal '
                              'mining, each group carrying its own criteria [Global Frontier — _DZRFwFvW9Q '
                              '@ 00:00:56]. AAMC tracks the expansion from safety net and teaching '
                              "hospitals and their outpatient clinics out to children's hospitals, "
                              'outpatient cancer center hospitals, Medicare-designated critical access '
                              'hospitals, rural referral centers and sole community hospitals [AAMCtoday — '
                              'SpeqIW7ALr8 @ 00:01:08]. The mechanic itself is stated identically by '
                              'advocate and critic. Travis Frost: the covered entity buys discounted, '
                              'bills insurance at the normal rate, keeps the spread, and the contract '
                              'pharmacy takes a negotiated percentage [PharmRenew — 6jwlSTpIHgo @ '
                              "00:03:40]. CancerCare's panel says it with the gloves off, calling it a "
                              'revenue program rather than a savings program and describing entities '
                              'arbitraging the discounts, buying low and selling high [CancerCare — '
                              'YI3ksMtH5X4 @ 00:05:18].'],
               'table': {'caption': 'Where the practitioners converge on statutory trigger, funding '
                                    'source, discount depth, and program scale [AAMCtoday — SpeqIW7ALr8 @ '
                                    '00:01:55]',
                         'headers': ['Consensus Point',
                                     'What The Practitioners Actually Say',
                                     'Why It Matters To The Operator',
                                     'Expert Source'],
                         'rows': [['Statutory trigger for the discount',
                                   'Manufacturers discount outpatient drugs as a condition for '
                                   'participating in Medicaid',
                                   'No Medicaid participation means no mandated price, so the leverage '
                                   'sits with the entity',
                                   '[AAMCtoday — SpeqIW7ALr8 @ 00:01:08]'],
                                  ['Who actually funds the discount',
                                   'Cost to taxpayers is nothing beyond modest program administration '
                                   'expense',
                                   'Kills the federal subsidy framing when a board or payer pushes back '
                                   'hard',
                                   '[Montebello Media — C6YoM2AdT6g @ 00:01:47]'],
                                  ['Required statutory discount floor',
                                   '13% off AMP on generics and 23.1% off AMP on brand name drugs',
                                   'Treat the floor as a ceiling-price input, never as realized program '
                                   'savings',
                                   '[NCSD — HcTdu0YsCp8 @ 00:04:02]'],
                                  ['Realized savings band on acquisition',
                                   'HRSA-estimated savings of 20 to 50 percent, varying by drug and payor '
                                   'mix',
                                   'Model a band rather than one blended discount before building any pro '
                                   'forma',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:05:54]'],
                                  ['Scale of hospital participation',
                                   'Roughly 1,300 hospitals participating and about $30 billion of '
                                   'discounted drugs yearly',
                                   'A crowded field means capture rate, not eligibility, decides the '
                                   'margin',
                                   '[AHealthcareZ - Healthcare Finance Explained — 0UPOC67WTds @ '
                                   '00:01:08]'],
                                  ['Share of national drug spending',
                                   'Total 340B sales are less than 3% of the $457 billion in US drug sales',
                                   'The defensive number operators cite against claims the program has '
                                   'ballooned',
                                   '[AAMCtoday — SpeqIW7ALr8 @ 00:02:13]']]}},
              {'title': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Execution starts with a calendar lock, not a contract. Burrows Consulting '
                              'warns that registration opens only four times a year, during the first 15 '
                              'days of each quarter, and that the wholesaler account address must exactly '
                              'match what sits in the 340B database or the order prices wrong before a '
                              'single script moves [Burrows Consulting (part of VMG Health) — nbOdgNrQKwk '
                              '@ 00:08:37]. Stephanie Arnold Pang runs the same clock from the grantee '
                              'side: register during the first two weeks of January, April, July or '
                              'October, understand that registration is site-level and becomes effective '
                              'the following quarter, and accept that you are not able to purchase or '
                              'dispense 340B drugs until your registration becomes effective [NCSD — '
                              'HcTdu0YsCp8 @ 00:08:57]. She also hard-codes the governance split, '
                              'insisting the authorizing official and the primary contact be two different '
                              'people, and flags recertification as pass-or-terminate rather than '
                              'paperwork [NCSD — HcTdu0YsCp8 @ 00:11:39]. Burrows adds the recertification '
                              'requirement plus the ownership rule operators keep getting wrong: it is the '
                              "covered entity's responsibility, not the pharmacy's responsibility, to make "
                              'sure everything is set up properly, which means the entity eats any '
                              'registration defect it never created [Burrows Consulting (part of VMG '
                              'Health) — nbOdgNrQKwk @ 00:11:03].',
                              'The money math gets taught with concrete waterfalls, not adjectives. Arnold '
                              'Pang walks a $100 drug: WAC sits at $100, AMP at $92, the 340B ceiling '
                              "price lands at $71, and the patient's copay might be $10, $15 or $20 "
                              'depending on the plan [NCSD — HcTdu0YsCp8 @ 00:06:01]. Later in the same '
                              'session she closes the loop on that fill: add a $5 dispensing fee, collect '
                              '$105 of insurance reimbursement, and the covered entity books $34 of '
                              'program income on one prescription [NCSD — HcTdu0YsCp8 @ 00:41:30]. Burrows '
                              'Consulting runs the identical arithmetic at health center scale on a $1,000 '
                              'drug, where the insurer pays $900, the patient pays $100, the manufacturer '
                              'gets $600 after the discount, and the health center keeps $400; the same '
                              'walkthrough warns that a lot of people leave money on the table by failing '
                              'to capture specialty providers, right after reporting just over $174,000 '
                              'pulled across two rural sites staffed with two to three providers each '
                              '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:18:25]. Bricker '
                              'stacks the hospital version and the critique in one breath: a drug costs '
                              '$5, the insurer pays $10, the hospital pockets the difference, and '
                              'system-wide about $60 billion gets spent on the $30 billion worth of 340B '
                              'drugs [AHealthcareZ - Healthcare Finance Explained — 0UPOC67WTds @ '
                              '00:02:21].',
                              'Once the plumbing holds, operators scale through stacked capture levers. '
                              "Angela DeAni's first move is clinic conversions, flipping a physician-based "
                              'or freestanding clinic into a provider-based department of a 340B hospital, '
                              'which qualifies both the clinic-administered medications and the '
                              'prescriptions written there; when conversion is blocked, referral capture '
                              'takes over, because if the right documentation and workflows are present '
                              'that care the patient received in non-340B space can qualify for your 340B '
                              'program, and medication therapy management clinics get structured so 340B '
                              'savings fund their operating costs [Visante — FJhzTC8HEoQ @ 00:01:09]. '
                              'Travis Frost describes the downstream split plainly: the covered entity and '
                              'the pharmacy then share the profits at a negotiated percentage [PharmRenew '
                              '— 6jwlSTpIHgo @ 00:04:16]. Burrows quantifies the build decision for small '
                              'rural systems, saying about 95% of the time it makes financial sense for a '
                              'critical access hospital, and warning that whoever claims the script first '
                              'is the party that reaps that shared savings [Burrows Consulting (part of '
                              'VMG Health) — nbOdgNrQKwk @ 00:23:06]. The ceiling claim is the loudest one '
                              'in the room: over 90 percent of their clients now make more money from 340B '
                              'than from grant funding [Burrows Consulting (part of VMG Health) — '
                              'nbOdgNrQKwk @ 00:36:25].'],
               'table': {'caption': 'Registration plumbing, per-fill waterfall math, and capture yields '
                                    'exactly as the practitioners state them [NCSD — HcTdu0YsCp8 @ '
                                    '00:09:48]',
                         'headers': ['Mechanic Or Lever',
                                     'Exact Figures And Terms Spoken',
                                     'Execution Note From The Speaker',
                                     'Expert Source'],
                         'rows': [['Quarterly registration window',
                                   'Four registration windows yearly, opening the first 15 days of each '
                                   'quarter',
                                   'Missing the window pushes discounted purchasing out by a full quarter',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:08:37]'],
                                  ['Effective date and site-level listing',
                                   'Register the first two weeks of January, April, July or October, '
                                   'effective next quarter',
                                   'No purchasing or dispensing happens until the registration actually '
                                   'becomes effective',
                                   '[NCSD — HcTdu0YsCp8 @ 00:08:57]'],
                                  ['Ceiling price waterfall on the example drug',
                                   'WAC $100, AMP $92, 340B ceiling price $71, copay $10, $15 or $20',
                                   'Build acquisition models off the ceiling price, then layer dispensing '
                                   'economics on top',
                                   '[NCSD — HcTdu0YsCp8 @ 00:06:01]'],
                                  ['Per-fill program income',
                                   '$5 dispensing fee, $105 insurance reimbursement, $34 of program income '
                                   'booked',
                                   "One fill's net income is the unit every expansion projection should "
                                   'scale from',
                                   '[NCSD — HcTdu0YsCp8 @ 00:41:30]'],
                                  ['Health center spread on a branded script',
                                   '$1,000 drug: insurer $900, patient $100, manufacturer $600, entity '
                                   'keeps $400',
                                   'The spread survives after the manufacturer takes its discounted '
                                   'acquisition payment',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:18:25]'],
                                  ['Referral capture yield at rural sites',
                                   'Just over $174,000 across two rural sites with two to three providers '
                                   'each',
                                   'Registered-nurse referral workflow converts specialty prescribing into '
                                   'captured shared savings',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:17:13]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Operators Do Before They Ever Touch A Contract Pharmacy',
                           'body': 'The entities that out-earn their grant lines run 340B as a '
                                   'claims-capture engine locked to a quarterly calendar, which is why '
                                   'Burrows reports over 90 percent of its clients making more money from '
                                   '340B than from grants [Burrows Consulting (part of VMG Health) — '
                                   'nbOdgNrQKwk @ 00:36:25].',
                           'items': ['Match the wholesaler account address to the 340B database exactly, '
                                     'because a mismatch prices the order wrong before a single script '
                                     'moves [Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                                     '00:09:16].',
                                     'Split the authorizing official and the primary contact between two '
                                     "different people so recertification never stalls inside one person's "
                                     'inbox [NCSD — HcTdu0YsCp8 @ 00:11:39].',
                                     'Chase specialty and referral scripts first: Burrows pulled just over '
                                     '$174,000 from two rural sites running two to three providers each '
                                     '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:17:13].',
                                     'Convert freestanding clinics into provider-based departments so both '
                                     'clinic-administered medications and prescriptions written there '
                                     'qualify [Visante — FJhzTC8HEoQ @ 00:00:21].']},
               'sop_steps': [{'step': 1,
                              'title': 'Place the organization inside a covered entity category',
                              'action': 'Name the exact category and verify its own criteria before '
                                        'anything else gets built.',
                              'detail': "Global Frontier's screen runs health centers including FQHCs and "
                                        'FQHC look-alikes, Title X family planning and Ryan White '
                                        'grantees, tuberculosis and hemophilia centers, tribal health '
                                        'centers and tribal contract or compact health centers, and black '
                                        'lung clinics tied to coal mining, with each group carrying its '
                                        'own criteria [Global Frontier — _DZRFwFvW9Q @ 00:00:56].'},
                             {'step': 2,
                              'title': 'Hit the quarterly registration window and match the wholesaler '
                                       'record',
                              'action': 'Register at site level in the window, then reconcile the '
                                        'wholesaler address to the database.',
                              'detail': 'Registration opens four times a year during the first 15 days of '
                                        'each quarter, and the wholesaler address must exactly match the '
                                        '340B database [Burrows Consulting (part of VMG Health) — '
                                        'nbOdgNrQKwk @ 00:08:37]; purchasing and dispensing stay frozen '
                                        'until the registration becomes effective the following quarter '
                                        '[NCSD — HcTdu0YsCp8 @ 00:08:57].'},
                             {'step': 3,
                              'title': 'Build the per-fill waterfall before projecting program income',
                              'action': 'Price one representative script end to end and use it as the '
                                        'scaling unit.',
                              'detail': "Arnold Pang's worked fill adds a $5 dispensing fee against $105 "
                                        'of insurance reimbursement to leave $34 of program income [NCSD — '
                                        "HcTdu0YsCp8 @ 00:41:30], while Burrows' $1,000 drug sends $900 "
                                        'from the insurer and $100 from the patient, pays the manufacturer '
                                        '$600, and keeps $400 at the health center [Burrows Consulting '
                                        '(part of VMG Health) — nbOdgNrQKwk @ 00:18:25].'},
                             {'step': 4,
                              'title': 'Open the capture channels and set the split',
                              'action': 'Stack conversions, referrals and prescription capture, then '
                                        'negotiate the pharmacy share.',
                              'detail': "DeAni's levers are clinic conversions, referral capture with the "
                                        'right documentation and workflows, medication therapy management '
                                        'clinics funded by 340B savings, and overall prescription capture '
                                        '[Visante — FJhzTC8HEoQ @ 00:01:09]; Frost notes the covered '
                                        'entity and the pharmacy then share the profits at a negotiated '
                                        'percentage [PharmRenew — 6jwlSTpIHgo @ 00:04:16]. [NCSD — '
                                        'HcTdu0YsCp8 @ 00:06:01]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The first live disagreement is over how deep the discount actually runs. '
                              'Dr. Eric Bricker frames it in its narrowest statutory terms: a 13 discount '
                              'on generics and a 23 discount on brand name medications, owed by any '
                              'manufacturer that wants to keep selling into Medicaid [AHealthcareZ - '
                              'Healthcare Finance Explained — 0UPOC67WTds @ 00:00:48]. Stephanie Arnold '
                              'Pang teaches that same floor to sexual health programs, 13% on generics and '
                              '23.1% on brand off average manufacturer price, with penny pricing and '
                              'inflation add-ons stacked on top [NCSD — HcTdu0YsCp8 @ 00:04:02]. She then '
                              'walks the arithmetic that makes the floor look modest: a drug carrying a '
                              '$100 WAC against a $92 AMP produces a 340B ceiling price of $71 [NCSD — '
                              'HcTdu0YsCp8 @ 00:06:01]. Chuck Melendi, arguing from the manufacturer side '
                              'of the table, puts the realized number far higher — the average discount is '
                              'around 59%, and in his words manufacturers are definitely taking a hit '
                              '[Maynard Nexsen — SLl90pfAKdQ @ 00:05:32]. Same statute, three different '
                              'numbers: the floor an entity can demand, the ceiling math that governs a '
                              'single product, and the blended give that lands on a pharmaceutical '
                              "company's results. Operators modeling a program need to know which of the "
                              'three they are quoting to their board.',
                              'The second disagreement is about the range operators should plan around, '
                              'and who ends up holding the margin. Ask RX Mike tells pharmacy technicians '
                              'the discounts can range from 20 to 50 percent off the average wholesale '
                              'price depending on the drug and manufacturer [CPhT Connect: The Channel for '
                              'Pharmacy Technicians — 0fTciIxpdo0 @ 00:01:01]. Burrows Consulting quotes '
                              'the same HRSA-estimated 20 to 50% band to critical access hospitals and '
                              'health centers, then immediately refuses to promise it — it depends on your '
                              'providers, it depends on your payer mix, it depends on the drugs you '
                              'prescribe, and it depends on the client population you serve [Burrows '
                              'Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:05:54]. On the employer '
                              'side, Sarah Hudson and Brendan Hurley describe covered entities acquiring '
                              'at sometimes 50, 60, 70% off normal acquisition cost, and treat the program '
                              'as one lever among many for plan sponsors [Beyond The Renewal — tAfJB3Dm2dQ '
                              "@ 00:01:27]. CancerCare's panel takes the same spread and reframes its "
                              "purpose outright: discounts sometimes reach 60%, and the panel's blunt "
                              'verdict is that it is not a savings program, it is a revenue program '
                              '[CancerCare — YI3ksMtH5X4 @ 00:05:18]. That gap between a planning '
                              'assumption and a revenue thesis is exactly where entity and critic part '
                              'company.',
                              'Alternative playbooks diverge on where the incremental script is supposed '
                              "to come from. Angela DeAni's first move is clinic conversions — turning a "
                              'physician-based or freestanding clinic into a provider-based department of '
                              'a 340B hospital so that both clinic-administered medications and '
                              'prescriptions written there qualify [Visante — FJhzTC8HEoQ @ 00:00:21]. '
                              'When conversion is impossible she runs referral capture, then medication '
                              'therapy management clinics staffed by pharmacists, then raw prescription '
                              'capture across contract, in-house retail and wholly owned pharmacies, while '
                              'conceding that manufacturer restrictions have really changed the landscape '
                              'of contract pharmacy expansion, which pushes her specialty pharmacy team '
                              'and infusion strategy team to drive scripts back internally [Visante — '
                              'FJhzTC8HEoQ @ 00:02:37]. Burrows Consulting ran the referral play at ground '
                              'level: a registered-nurse referral-capture workflow across two rural sites '
                              'with two to three providers each produced just over a hundred and seventy '
                              'four thousand dollars [Burrows Consulting (part of VMG Health) — '
                              'nbOdgNrQKwk @ 00:17:13]. Hudson and Hurley invert the model entirely — '
                              'instead of owning the entity, they evaluate partnering with local FQHCs or '
                              'covered entities to build a shared savings program, and they will source '
                              "medications from Canada and the UK shipped straight to the member's door "
                              'because those are significantly less cost [Beyond The Renewal — tAfJB3Dm2dQ '
                              '@ 00:04:23].'],
               'table': {'caption': 'Rival practitioner positions on discount depth, spread capture, and '
                                    'reform direction [Maynard Nexsen — SLl90pfAKdQ @ 00:04:14]',
                         'headers': ['Disputed Question',
                                     'Position A As Spoken',
                                     'Position B As Spoken',
                                     'Expert Source'],
                         'rows': [['How deep is the real 340B discount',
                                   'Statutory floor is a 13 discount on generics and a 23 discount on '
                                   'brand name drugs',
                                   'Average discount lands around 59% and manufacturers are definitely '
                                   'taking a hit',
                                   '[AHealthcareZ - Healthcare Finance Explained — 0UPOC67WTds @ '
                                   '00:00:48]; [Maynard Nexsen — SLl90pfAKdQ @ 00:05:32]'],
                                  ['Who captures the contract pharmacy spread',
                                   'The covered entity and the pharmacy share the profits at a negotiated '
                                   'percentage',
                                   'Contract pharmacy fees run 12 to 16% of WAC, roughly $1,200 on a '
                                   '$100,000 drug',
                                   '[PharmRenew — 6jwlSTpIHgo @ 00:04:16]; [CancerCare — YI3ksMtH5X4 @ '
                                   '00:35:39]'],
                                  ['Does program growth prove success or drift',
                                   'Hospital participation moved from under 10% in 2004 to over 60% by '
                                   '2020, which is unsustainable',
                                   'Total 340B sales still represent less than 3% of the 457 billion in US '
                                   'drug sales',
                                   '[Maynard Nexsen — SLl90pfAKdQ @ 00:03:52]; [AAMCtoday — SpeqIW7ALr8 @ '
                                   '00:02:13]'],
                                  ['Savings program or revenue program',
                                   'Savings fund free or discounted drugs, prevention primary care, '
                                   'substance use and mental health services',
                                   'Entities are arbitrageing the discounts, buying low and selling high '
                                   'across the book',
                                   '[AAMCtoday — SpeqIW7ALr8 @ 00:01:40]; [CancerCare — YI3ksMtH5X4 @ '
                                   '00:05:38]'],
                                  ['What direction should reform take',
                                   'Any effort to change the program should strengthen it and not '
                                   'undermine it',
                                   'Take it back to the original intent so everybody has to play by the '
                                   'same rules',
                                   '[AAMCtoday — SpeqIW7ALr8 @ 00:03:19]; [Maynard Nexsen — SLl90pfAKdQ @ '
                                   '00:17:28]'],
                                  ['Best expansion route under manufacturer restrictions',
                                   'Convert freestanding clinics into provider-based hospital departments '
                                   'so administered drugs and scripts qualify',
                                   'Push volume back in-house through the specialty pharmacy team and '
                                   'infusion strategy team',
                                   '[Visante — FJhzTC8HEoQ @ 00:00:21]; [Visante — FJhzTC8HEoQ @ '
                                   '00:02:52]']]},
               'key_metrics': [{'label': 'Average 340B discount as reported from the manufacturer side',
                                'metric': 'Average 340B discount as reported from the manufacturer side',
                                'value': 'around 59%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Chuck Melendi puts the blended give at around 59% and says '
                                           'manufacturers are definitely taking a hit.',
                                'source': '[Maynard Nexsen — SLl90pfAKdQ @ 00:05:32]'},
                               {'label': 'HRSA-estimated drug savings band quoted to covered entities',
                                'metric': 'HRSA-estimated drug savings band quoted to covered entities',
                                'value': '20 to 50%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Burrows Consulting repeats the HRSA-estimated 20 to 50% '
                                           'savings range when sizing a program for a rural client.',
                                'source': '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                                          '00:05:54]'},
                               {'label': '340B share of total United States drug sales',
                                'metric': '340B share of total United States drug sales',
                                'value': 'less than 3% of the 457 billion in US drug sales',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'AAMCtoday argues the share has remained steady while '
                                           'pharmaceutical companies held profit margins between 15 to 20 '
                                           'percent.',
                                'source': '[AAMCtoday — SpeqIW7ALr8 @ 00:02:13]'},
                               {'label': 'Contract pharmacy fee load on a high-cost script',
                                'metric': 'Contract pharmacy fee load on a high-cost script',
                                'value': '12 to 16% of WAC, about $1,200 on a $100,000 drug',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "CancerCare's panel contrasts that fee load against a proposed "
                                           'flat Medicaid-equivalent fee of about $11.50.',
                                'source': '[CancerCare — YI3ksMtH5X4 @ 00:35:39]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The failure mode every speaker names first is the duplicate discount. Chuck '
                              'Melendi points out the law shipped with very few guardrails, and the one '
                              'hard rule is that you cannot stack a 340B discount and a Medicaid rebate on '
                              'the same unit [Maynard Nexsen — SLl90pfAKdQ @ 00:02:46]. Stephanie Arnold '
                              'Pang converts that into an operating decision — carve in or carve out, keep '
                              'the Medicaid exclusion file current, and accept that you cannot pick a '
                              'choose, you have to either pick Medicaid or 340b [NCSD — HcTdu0YsCp8 @ '
                              '00:15:34]. Burrows Consulting states the same prohibition to critical '
                              'access hospital clients as a flat no Medicaid double dip, and pairs it with '
                              'a clinical instruction that keeps diversion pressure off prescribers: '
                              'prescribe the best drug, do not let cost be a factor [Burrows Consulting '
                              '(part of VMG Health) — nbOdgNrQKwk @ 00:32:24]. Diversion is the twin trap '
                              'and it bites where operators least expect it. Arnold Pang warns that a '
                              'grantee combining purchasing and distribution across its network counts as '
                              'diversion unless HRSA pre-approved the arrangement, which is the exact '
                              'structure a well-meaning program builds when it tries to centralize '
                              'inventory for its sub-recipients [NCSD — HcTdu0YsCp8 @ 00:30:24].',
                              'The second cluster of traps is structural and procedural, and it costs '
                              'quarters rather than dollars. Burrows Consulting notes registration opens '
                              'only four times a year, in the first 15 days of each quarter, and that the '
                              'wholesaler address must exactly match what sits in the 340B database or '
                              'orders will not price correctly [Burrows Consulting (part of VMG Health) — '
                              'nbOdgNrQKwk @ 00:08:37]. Arnold Pang closes the window on anyone who tries '
                              'to jump early: you are not able to purchase or dispense 340b drugs until '
                              'your registration becomes effective [NCSD — HcTdu0YsCp8 @ 00:09:48]. '
                              'Burrows is equally blunt about who eats the error — it is the covered '
                              "entity's responsibility, not the pharmacy's responsibility, to make sure "
                              'everything is set up properly, and he tells clients not to register '
                              'pharmacies their patients do not actually use [Burrows Consulting (part of '
                              'VMG Health) — nbOdgNrQKwk @ 00:11:03]. Travis Frost catalogs the external '
                              'shock that broke many expansion plans outright: the 2020 manufacturer '
                              'restrictions limited entities to a single contract pharmacy, demanded '
                              'claims data through designated platforms, and imposed geographic radius '
                              'limits, drawing HRSA violation letters and split appellate rulings '
                              '[PharmRenew — 6jwlSTpIHgo @ 00:04:33].',
                              'The economics only hold if the operator runs the waterfall on their own '
                              'payer mix. Burrows walks a $1,000 drug: the insurer pays $900, the patient '
                              'pays $100, the manufacturer gets $600, and the health center keeps $400 '
                              '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:18:25]. Arnold '
                              'Pang runs a smaller and less flattering version on a $100 drug, where a $5 '
                              'dispensing fee and a $105 insurance reimbursement leave program income at '
                              "$34 [NCSD — HcTdu0YsCp8 @ 00:41:30]. Bricker's aggregate audit shows where "
                              'the rest of the spread goes: hospitals take in about 30 billion dollars of '
                              'discounted drugs while roughly 60 billion is spent on those same '
                              'medications, a markup he puts near two times acquisition based on a '
                              'pharma-sponsored study of what insurers actually paid [AHealthcareZ - '
                              "Healthcare Finance Explained — 0UPOC67WTds @ 00:02:21]. Frost's warning is "
                              'that the dispensing side can go negative independent of 340B — the first '
                              'half of 2024 stacked 2023 clawbacks on top of lower 2024 reimbursement, '
                              'retroactive fees landed after the claim margin was already booked, and some '
                              'independent pharmacies reported taking out loans to manage the resulting '
                              'cash flow crunch [PharmRenew — 6jwlSTpIHgo @ 00:02:44].'],
               'table': {'caption': 'Firsthand traps reported by operators running covered entity '
                                    'programs, where every 340b program is different [NCSD — HcTdu0YsCp8 @ '
                                    '00:48:36]',
                         'headers': ['Failure Mode Or Trap',
                                     'Firsthand Consequence Described',
                                     'Operator Check Taught',
                                     'Expert Source'],
                         'rows': [['Grantee pools purchasing and distribution across sites',
                                   'Combined purchasing and distribution counts as diversion unless HRSA '
                                   'pre-approved the arrangement',
                                   'Secure HRSA pre-approval in writing before centralizing inventory for '
                                   'sub-recipients',
                                   '[NCSD — HcTdu0YsCp8 @ 00:30:24]'],
                                  ['Duplicate discount on a Medicaid claim',
                                   'You cannot pick a choose, you have to either pick Medicaid or 340b for '
                                   'that population',
                                   'Set carve-in or carve-out by state and keep the Medicaid exclusion '
                                   'file accurate',
                                   '[NCSD — HcTdu0YsCp8 @ 00:15:34]; [Burrows Consulting (part of VMG '
                                   'Health) — nbOdgNrQKwk @ 00:32:24]'],
                                  ['Registration window missed by a few days',
                                   'No purchasing and no dispensing of 340b drugs until the registration '
                                   'becomes effective',
                                   'File inside the first 15 days of the quarter, since registration opens '
                                   'four times a year',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:08:37]; '
                                   '[NCSD — HcTdu0YsCp8 @ 00:09:48]'],
                                  ['Wholesaler account does not match the database',
                                   'Orders fail to price at 340B because the wholesaler address differs '
                                   'from the registry entry',
                                   'Reconcile every ship-to address against the 340B database before the '
                                   'first order',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:09:16]'],
                                  ['Contract pharmacy sprawl with no patient flow',
                                   'Registering pharmacies that patients never use adds audit surface '
                                   'without adding scripts',
                                   'Register only pharmacies your patients actually walk into, since the '
                                   'entity owns compliance',
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:12:04]; '
                                   '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:11:03]'],
                                  ['Expansion thesis built on open contract pharmacy access',
                                   '2020 restrictions forced single contract pharmacy, claims-data '
                                   'platforms and geographic radius limits',
                                   'Model restriction terms first, then shift volume to specialty pharmacy '
                                   'and infusion strategy',
                                   '[PharmRenew — 6jwlSTpIHgo @ 00:04:33]; [Visante — FJhzTC8HEoQ @ '
                                   '00:02:37]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Four Checks Before The First 340B Order Ships',
                           'body': 'These are the checks the speakers learned by running programs and '
                                   'getting audited, stated plainly because every 340b program is '
                                   'different and one question leads to about 17 others [NCSD — '
                                   'HcTdu0YsCp8 @ 00:48:36].',
                           'items': ['Run the three-prong patient definition on every script before '
                                     'claiming it: a medical record relationship with the entity, a '
                                     'provider employed or under contract with the entity, and a service '
                                     'consistent with the grant scope [NCSD — HcTdu0YsCp8 @ 00:13:20].',
                                     "Accept that it is the covered entity's responsibility, not the "
                                     "pharmacy's responsibility, to make sure everything is set up "
                                     'properly, and stop registering pharmacies your patients do not use '
                                     '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:11:03].',
                                     'Price the decision before building: Burrows says about 95% of the '
                                     'time it makes financial sense for a critical access hospital, and '
                                     'whoever claims the script first is the one that reaps that shared '
                                     'savings [Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                                     '00:23:06].',
                                     'Keep vaccines out of the purchasing account entirely, because '
                                     'generally vaccines are not permitted within the 340b program [NCSD — '
                                     'HcTdu0YsCp8 @ 00:34:39].']},
               'key_metrics': [{'label': 'Entity retained margin on the worked $1,000 drug example',
                                'metric': 'Entity retained margin on the worked $1,000 drug example',
                                'value': '$400 kept by the health center',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Burrows walks the split where the insurer pays $900, the '
                                           'patient pays $100, and the manufacturer gets $600.',
                                'source': '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                                          '00:18:25]'},
                               {'label': 'Program income on the worked $100 drug waterfall',
                                'metric': 'Program income on the worked $100 drug waterfall',
                                'value': '$34 of program income',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Arnold Pang nets a $5 dispensing fee against a $105 insurance '
                                           'reimbursement to land at $34.',
                                'source': '[NCSD — HcTdu0YsCp8 @ 00:41:30]'},
                               {'label': 'Referral-capture revenue produced across two rural sites',
                                'metric': 'Referral-capture revenue produced across two rural sites',
                                'value': 'just over a hundred and seventy four thousand dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Two rural sites with two to three providers each ran a '
                                           'registered-nurse referral-capture workflow.',
                                'source': '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ '
                                          '00:17:13]'},
                               {'label': 'Payer spend against discounted acquisition in the aggregate',
                                'metric': 'Payer spend against discounted acquisition in the aggregate',
                                'value': '60 billion dollars spent on 30 billion dollars of 340B drugs',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Bricker cites a pharma-sponsored study showing hospital '
                                           'markups near two times acquisition on the amounts insurers '
                                           'paid.',
                                'source': '[AHealthcareZ - Healthcare Finance Explained — 0UPOC67WTds @ '
                                          '00:02:21]'}]}],
 'pull_quote': "It's not a savings program. It's a revenue program. [CancerCare — YI3ksMtH5X4 @ 00:05:18]",
 'diagram_id': 'diag-05',
 'action_checklist': ['Place your organization inside one of the enumerated covered entity categories '
                      'first, because to qualify for the 340b program your organization must be a covered '
                      'entity and each group has its own criteria [Global Frontier — _DZRFwFvW9Q @ '
                      '00:00:18].',
                      'File site-level registration inside the first 15 days of the quarter, since '
                      'registration opens only four times a year and takes effect the following quarter '
                      '[Burrows Consulting (part of VMG Health) — nbOdgNrQKwk @ 00:08:37].',
                      'Hold every purchase until registration becomes effective, because you are not able '
                      'to purchase or dispense 340b drugs before that date [NCSD — HcTdu0YsCp8 @ '
                      '00:09:48].',
                      'Pick Medicaid or 340B for each state population and keep the exclusion file clean, '
                      'because you cannot pick a choose on duplicate discounts [NCSD — HcTdu0YsCp8 @ '
                      '00:15:34].',
                      'Stand up a registered-nurse referral-capture workflow on specialty providers, the '
                      'play that produced just over a hundred and seventy four thousand dollars across two '
                      'rural sites with two to three providers each [Burrows Consulting (part of VMG '
                      'Health) — nbOdgNrQKwk @ 00:17:13].',
                      'Convert a physician-based or freestanding clinic into a provider-based department '
                      'of the 340B hospital so clinic-administered medications and prescriptions written '
                      'there both qualify [Visante — FJhzTC8HEoQ @ 00:00:21].'],
 'statutory_citations': [{'title': 'Burrows Consulting (part of VMG Health) — Introduction to Covered '
                                   'Entities and the 340B Drug Pricing Program - Burrows Consulting '
                                   '[00:08:37]',
                          'url': 'https://www.youtube.com/watch?v=nbOdgNrQKwk&t=517s',
                          'relevance': 'Primary practitioner testimony on quarterly registration windows, '
                                       'wholesaler address matching and covered entity setup mechanics.'},
                         {'title': 'NCSD — The ABCs of 340B: A 101 Webinar on the 340B Drug Discount '
                                   'Program [00:15:34]',
                          'url': 'https://www.youtube.com/watch?v=HcTdu0YsCp8&t=934s',
                          'relevance': 'Primary practitioner testimony on duplicate discount avoidance, '
                                       'carve-in versus carve-out and the Medicaid exclusion file.'},
                         {'title': 'Maynard Nexsen — Episode 239: Understanding the 340B Pricing Program '
                                   'with Chuck Melendi of Disruptive Dialogue [00:05:32]',
                          'url': 'https://www.youtube.com/watch?v=SLl90pfAKdQ&t=332s',
                          'relevance': 'Primary practitioner testimony on realized discount depth and the '
                                       'manufacturer-side view of program growth.'},
                         {'title': 'CancerCare — 340B Drug Pricing Program Webinar (June 2026) [00:35:39]',
                          'url': 'https://www.youtube.com/watch?v=YI3ksMtH5X4&t=2139s',
                          'relevance': 'Primary practitioner testimony on contract pharmacy fee loads and '
                                       'proposed flat dispensing fee alternatives.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'SpeqIW7ALr8',
                       'title': '340B Simplified',
                       'channel': 'AAMCtoday',
                       'author': 'AAMCtoday',
                       'text': 'Total 340b sales represent less than 3% of the 457 billion under US drug '
                               'sales.',
                       'tip': 'Total 340b sales represent less than 3% of the 457 billion under US drug '
                              'sales.',
                       'timestamp': 133,
                       'timestamp_seconds': 133,
                       'timestamp_label': '[00:02:13]',
                       'url': 'https://www.youtube.com/watch?v=SpeqIW7ALr8&t=133s',
                       'markdown': '[00:02:13](https://www.youtube.com/watch?v=SpeqIW7ALr8&t=133s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'wbi99lvQMDU',
                       'title': 'Webinar: 340B 101 - What you need to know',
                       'channel': 'Genoa Healthcare',
                       'author': 'Genoa Healthcare',
                       'text': '340B 101, what you need to know.',
                       'tip': '340B 101, what you need to know.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=wbi99lvQMDU&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=wbi99lvQMDU&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0UPOC67WTds',
                       'title': 'Hospital 340B Drug Program Explained',
                       'channel': 'AHealthcareZ - Healthcare Finance Explained',
                       'author': 'AHealthcareZ - Healthcare Finance Explained',
                       'text': 'Now it is a 13 discount on generics and it is a 23 discount on brand name '
                               'medications.',
                       'tip': 'Now it is a 13 discount on generics and it is a 23 discount on brand name '
                              'medications.',
                       'timestamp': 48,
                       'timestamp_seconds': 48,
                       'timestamp_label': '[00:00:48]',
                       'url': 'https://www.youtube.com/watch?v=0UPOC67WTds&t=48s',
                       'markdown': '[00:00:48](https://www.youtube.com/watch?v=0UPOC67WTds&t=48s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '11EVWnJxPNA',
                       'title': 'Setting Up Contract Pharmacies And Purchasing Mechanisms For The 340B '
                                'Drug Pricing Program',
                       'channel': 'Global Frontier',
                       'author': 'Global Frontier',
                       'text': 'Setting up contract pharmacies and purchasing mechanisms for the 340B Drug '
                               'Pricing Program.',
                       'tip': 'Setting up contract pharmacies and purchasing mechanisms for the 340B Drug '
                              'Pricing Program.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=11EVWnJxPNA&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=11EVWnJxPNA&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0fTciIxpdo0',
                       'title': 'What is the 340B Drug Pricing Program and How Does it Work?',
                       'channel': 'CPhT Connect: The Channel for Pharmacy Technicians',
                       'author': 'CPhT Connect: The Channel for Pharmacy Technicians',
                       'text': 'The discounts offered through the 340b program can range from 20 to 50 '
                               'percent off the average wholesale price depending on the drug and '
                               'manufacturer.',
                       'tip': 'The discounts offered through the 340b program can range from 20 to 50 '
                              'percent off the average wholesale price depending on the drug and '
                              'manufacturer.',
                       'timestamp': 61,
                       'timestamp_seconds': 61,
                       'timestamp_label': '[00:01:01]',
                       'url': 'https://www.youtube.com/watch?v=0fTciIxpdo0&t=61s',
                       'markdown': '[00:01:01](https://www.youtube.com/watch?v=0fTciIxpdo0&t=61s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gw7DISN2Dpw',
                       'title': 'The Hidden Cost of 340B for Employers and Health Plans',
                       'channel': 'Drug Channels',
                       'author': 'Drug Channels',
                       'text': 'The hidden cost of 340B for employers and health plans.',
                       'tip': 'The hidden cost of 340B for employers and health plans.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=gw7DISN2Dpw&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=gw7DISN2Dpw&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nbOdgNrQKwk',
                       'title': 'Introduction to Covered Entities and the 340B Drug Pricing Program - '
                                'Burrows Consulting',
                       'channel': 'Burrows Consulting (part of VMG Health)',
                       'author': 'Burrows Consulting (part of VMG Health)',
                       'text': "It is the covered entity's responsibility not the pharmacy's "
                               'responsibility to make sure everything is set up properly.',
                       'tip': "It is the covered entity's responsibility not the pharmacy's responsibility "
                              'to make sure everything is set up properly.',
                       'timestamp': 663,
                       'timestamp_seconds': 663,
                       'timestamp_label': '[00:11:03]',
                       'url': 'https://www.youtube.com/watch?v=nbOdgNrQKwk&t=663s',
                       'markdown': '[00:11:03](https://www.youtube.com/watch?v=nbOdgNrQKwk&t=663s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nbOdgNrQKwk',
                       'title': 'Introduction to Covered Entities and the 340B Drug Pricing Program - '
                                'Burrows Consulting',
                       'channel': 'Burrows Consulting (part of VMG Health)',
                       'author': 'Burrows Consulting (part of VMG Health)',
                       'text': 'But a lot of people leave money on the table with capturing these '
                               'specialty providers.',
                       'tip': 'But a lot of people leave money on the table with capturing these specialty '
                              'providers.',
                       'timestamp': 1083,
                       'timestamp_seconds': 1083,
                       'timestamp_label': '[00:18:03]',
                       'url': 'https://www.youtube.com/watch?v=nbOdgNrQKwk&t=1083s',
                       'markdown': '[00:18:03](https://www.youtube.com/watch?v=nbOdgNrQKwk&t=1083s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YI3ksMtH5X4',
                       'title': '340B Drug Pricing Program Webinar (June 2026)',
                       'channel': 'CancerCare',
                       'author': 'CancerCare',
                       'text': "It's not a savings program. It's a revenue program.",
                       'tip': "It's not a savings program. It's a revenue program.",
                       'timestamp': 318,
                       'timestamp_seconds': 318,
                       'timestamp_label': '[00:05:18]',
                       'url': 'https://www.youtube.com/watch?v=YI3ksMtH5X4&t=318s',
                       'markdown': '[00:05:18](https://www.youtube.com/watch?v=YI3ksMtH5X4&t=318s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '_DZRFwFvW9Q',
                       'title': 'How To Determine Eligibility For The 340B Drug Pricing Program',
                       'channel': 'Global Frontier',
                       'author': 'Global Frontier',
                       'text': 'To qualify for the 340b program your organization must be a cover entity '
                               'but what does that mean.',
                       'tip': 'To qualify for the 340b program your organization must be a cover entity '
                              'but what does that mean.',
                       'timestamp': 18,
                       'timestamp_seconds': 18,
                       'timestamp_label': '[00:00:18]',
                       'url': 'https://www.youtube.com/watch?v=_DZRFwFvW9Q&t=18s',
                       'markdown': '[00:00:18](https://www.youtube.com/watch?v=_DZRFwFvW9Q&t=18s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6jwlSTpIHgo',
                       'title': 'Shorts: DIR Fees & 340b, In Plain English',
                       'channel': 'PharmRenew',
                       'author': 'PharmRenew',
                       'text': 'The covered entity and the pharmacy then share the profits at a negotiated '
                               'percentage.',
                       'tip': 'The covered entity and the pharmacy then share the profits at a negotiated '
                              'percentage.',
                       'timestamp': 256,
                       'timestamp_seconds': 256,
                       'timestamp_label': '[00:04:16]',
                       'url': 'https://www.youtube.com/watch?v=6jwlSTpIHgo&t=256s',
                       'markdown': '[00:04:16](https://www.youtube.com/watch?v=6jwlSTpIHgo&t=256s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tAfJB3Dm2dQ',
                       'title': '340B, Explained',
                       'channel': 'Beyond The Renewal',
                       'author': 'Beyond The Renewal',
                       'text': "It's becoming a real issue, and I think historically employers spend in "
                               'pharmacy was maybe 25%, right?',
                       'tip': "It's becoming a real issue, and I think historically employers spend in "
                              'pharmacy was maybe 25%, right?',
                       'timestamp': 206,
                       'timestamp_seconds': 206,
                       'timestamp_label': '[00:03:26]',
                       'url': 'https://www.youtube.com/watch?v=tAfJB3Dm2dQ&t=206s',
                       'markdown': '[00:03:26](https://www.youtube.com/watch?v=tAfJB3Dm2dQ&t=206s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SLl90pfAKdQ',
                       'title': 'Episode 239: Understanding the 340B Pricing Program with Chuck Melendi of '
                                'Disruptive Dialogue',
                       'channel': 'Maynard Nexsen',
                       'author': 'Maynard Nexsen',
                       'text': 'Manufacturers are definitely taking a hit.',
                       'tip': 'Manufacturers are definitely taking a hit.',
                       'timestamp': 332,
                       'timestamp_seconds': 332,
                       'timestamp_label': '[00:05:32]',
                       'url': 'https://www.youtube.com/watch?v=SLl90pfAKdQ&t=332s',
                       'markdown': '[00:05:32](https://www.youtube.com/watch?v=SLl90pfAKdQ&t=332s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SLl90pfAKdQ',
                       'title': 'Episode 239: Understanding the 340B Pricing Program with Chuck Melendi of '
                                'Disruptive Dialogue',
                       'channel': 'Maynard Nexsen',
                       'author': 'Maynard Nexsen',
                       'text': "Everybody should have to play by the same rules if they're going to do "
                               'that.',
                       'tip': "Everybody should have to play by the same rules if they're going to do "
                              'that.',
                       'timestamp': 1147,
                       'timestamp_seconds': 1147,
                       'timestamp_label': '[00:19:07]',
                       'url': 'https://www.youtube.com/watch?v=SLl90pfAKdQ&t=1147s',
                       'markdown': '[00:19:07](https://www.youtube.com/watch?v=SLl90pfAKdQ&t=1147s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'C6YoM2AdT6g',
                       'title': 'Understanding the 340B Drug Pricing Program',
                       'channel': 'Montebello Media',
                       'author': 'Montebello Media',
                       'text': "These savings must be used to support the entity's mission of serving the "
                               'underserved population such as expanding Health Services or education.',
                       'tip': "These savings must be used to support the entity's mission of serving the "
                              'underserved population such as expanding Health Services or education.',
                       'timestamp': 161,
                       'timestamp_seconds': 161,
                       'timestamp_label': '[00:02:41]',
                       'url': 'https://www.youtube.com/watch?v=C6YoM2AdT6g&t=161s',
                       'markdown': '[00:02:41](https://www.youtube.com/watch?v=C6YoM2AdT6g&t=161s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HcTdu0YsCp8',
                       'title': 'The ABCs of 340B: A 101 Webinar on the 340B Drug Discount Program',
                       'channel': 'NCSD',
                       'author': 'NCSD',
                       'text': 'You cannot pick a choose you have to either pick Medicaid or 340b.',
                       'tip': 'You cannot pick a choose you have to either pick Medicaid or 340b.',
                       'timestamp': 934,
                       'timestamp_seconds': 934,
                       'timestamp_label': '[00:15:34]',
                       'url': 'https://www.youtube.com/watch?v=HcTdu0YsCp8&t=934s',
                       'markdown': '[00:15:34](https://www.youtube.com/watch?v=HcTdu0YsCp8&t=934s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HcTdu0YsCp8',
                       'title': 'The ABCs of 340B: A 101 Webinar on the 340B Drug Discount Program',
                       'channel': 'NCSD',
                       'author': 'NCSD',
                       'text': "And you're not able to purchase or dispense 340b drugs until your "
                               'registration becomes effective.',
                       'tip': "And you're not able to purchase or dispense 340b drugs until your "
                              'registration becomes effective.',
                       'timestamp': 588,
                       'timestamp_seconds': 588,
                       'timestamp_label': '[00:09:48]',
                       'url': 'https://www.youtube.com/watch?v=HcTdu0YsCp8&t=588s',
                       'markdown': '[00:09:48](https://www.youtube.com/watch?v=HcTdu0YsCp8&t=588s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FJhzTC8HEoQ',
                       'title': '4 strategies to expand your 340B program',
                       'channel': 'Visante',
                       'author': 'Visante',
                       'text': 'Manufacturer restrictions have really changed the landscape of contract '
                               "Pharmacy expansion however we're still able to find opportunity for "
                               'clients.',
                       'tip': 'Manufacturer restrictions have really changed the landscape of contract '
                              "Pharmacy expansion however we're still able to find opportunity for "
                              'clients.',
                       'timestamp': 157,
                       'timestamp_seconds': 157,
                       'timestamp_label': '[00:02:37]',
                       'url': 'https://www.youtube.com/watch?v=FJhzTC8HEoQ&t=157s',
                       'markdown': '[00:02:37](https://www.youtube.com/watch?v=FJhzTC8HEoQ&t=157s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'z64oeLsBNp4',
                       'title': 'What is a Contract Pharmacy',
                       'channel': 'AIR340B',
                       'author': 'AIR340B',
                       'text': 'These pharmacies are sharing in billions of dollars in discounts hospitals '
                               "get through the program but they don't have to use any of that money to "
                               'lower the cost of medicines for patients.',
                       'tip': 'These pharmacies are sharing in billions of dollars in discounts hospitals '
                              "get through the program but they don't have to use any of that money to "
                              'lower the cost of medicines for patients.',
                       'timestamp': 59,
                       'timestamp_seconds': 59,
                       'timestamp_label': '[00:00:59]',
                       'url': 'https://www.youtube.com/watch?v=z64oeLsBNp4&t=59s',
                       'markdown': '[00:00:59](https://www.youtube.com/watch?v=z64oeLsBNp4&t=59s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'}]}
