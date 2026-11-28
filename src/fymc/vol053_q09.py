from __future__ import annotations

CHAPTER_9 = {'id': 'Q9',
 'chapter_id': 'Q9',
 'chapter_number': 9,
 'question_number': 9,
 'slug': 'fqhc-rhc-encounter-payment-clinic-pharmacy-remote-monitoring',
 'question_prompt': 'How do FQHCs and Rural Health Clinics get paid, and how do they add pharmacy and '
                    "remote monitoring service lines on top of the clinic's encounter payment?",
 'kicker': 'Q9 / THE BIG MONEY PLAYBOOKS',
 'title': 'FQHC and RHC Service Lines: Encounter Payment, Clinic Pharmacy, and Remote Monitoring',
 'subtitle': 'What an FQHC is and how health centers operate, RHC Medicare billing basics and payment for '
             'RHC services, coding updates, Medicaid wraparound payment, Rural Health Transformation '
             'Program funding, opening and staffing a pharmacy at a health center, clinical pharmacy '
             'services and specialty pharmacy growth under 340B, and Epic RPM integration with flowsheets '
             'and DFT billing',
 'layout_template': 'tool_resource_directory',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners across both benefit structures converge on a single truth: the '
                      'encounter, not the code level, is the unit of revenue, and everything profitable '
                      'gets built on top of it. Amanda Dennison teaches operators to forecast Medicare '
                      'collections by multiplying the all-inclusive rate by 78.4% rather than the posted '
                      'rate, while Marty Ross and Tom Ryan walk that same money through deductible, '
                      'coinsurance and sequestration layers. Jamie Kim shows where real margin lives, '
                      'moving 340B employee-script capture from less than 30% to over 85% with a co-pay '
                      'waiver initiative. Charles James supplies the counterweight: G0511 was cut to $54, '
                      'roughly a 30% loss, and remote monitoring now has to be unbundled line by line. '
                      'Disagreements run hot on telehealth encounter status, closed-versus-open-door '
                      'pharmacy, and whether coding effort matters when every visit pays the same. '
                      '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:33:39] [FQHC 340B — abpg3Rqerac '
                      '@ 00:07:52] [Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:22:21]',
 'key_metrics': [{'label': 'Medicare cash yield on the all-inclusive rate',
                  'metric': 'Medicare cash yield on the all-inclusive rate',
                  'value': '78.4%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Amanda Dennison's forecasting rule: take the all-inclusive rate, multiply it "
                             'by 78.4%, and that is what the clinic can expect Medicare to pay.',
                  'source': '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:33:39]'},
                 {'label': '340B employee-script capture rate after co-pay waiver',
                  'metric': '340B employee-script capture rate after co-pay waiver',
                  'value': 'over 85%, up from less than 30%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jamie Kim used self-insured employee prescriptions as the test bed, then '
                             'drove capture up with a co-pay waiver initiative before scaling the tactic.',
                  'source': '[FQHC 340B — abpg3Rqerac @ 00:07:52]'},
                 {'label': 'G0511 care-management rate after the cut',
                  'metric': 'G0511 care-management rate after the cut',
                  'value': '$54, a loss of about 30%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Charles James reported the bundled care-management rate dropping to $54, '
                             'which is what forces clinics onto the unbundled detail codes.',
                  'source': '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:22:21]'},
                 {'label': 'Entity-owned pharmacy opening timeline',
                  'metric': 'Entity-owned pharmacy opening timeline',
                  'value': '6 to 9 months',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Logan Yoho tells clients to expect this window, driven by state license '
                             'turnaround, because the licensing steps are strictly sequential.',
                  'source': '[FQHC 340B — TRV1nV67ZTk @ 00:10:35]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every encounter-payment practitioner starts from the same mechanical '
                              'premise: the clinic is paid a single all-inclusive rate per visit '
                              'regardless of the type of practitioner or the complexity of the service, '
                              'which is why a 99212 and a 99215 with surgical procedures attached settle '
                              'for exactly the same money [WI Office of Rural Health — Rj0-lU_jZ28 @ '
                              '00:01:33]. Amanda Dennison converts that premise into a cash-forecasting '
                              'rule operators can run in their heads: take the all-inclusive rate, '
                              'multiply it by 78.4%, and that is what you can expect to get paid from '
                              'Medicare [Healthcare Business Specialists — bUlzCuAay_Q @ 00:33:39]. Marty '
                              'Ross stacks the identical arithmetic in a different order: Medicare pays '
                              '80% of the all-inclusive rate, sequestration shaves 2%, beneficiary '
                              "coinsurance is 20% of the clinic's charges rather than 20% of the rate, the "
                              'Part B deductible sits at $240, and a preventive service pays 100% of the '
                              'rate only when it is the sole service furnished that day [Texas A&M Health '
                              'Rural Engagement Program — aQmHN2n848Q @ 00:25:11]. Tom Ryan frames the '
                              'rate itself as a single set amount per visit established by Congress, with '
                              'durable medical equipment, ambulance and laboratory technical work '
                              'deliberately sitting outside it [WPS Government Services – Medicare — '
                              'sonubIq7wHw @ 00:37:48]. Four speakers, four framings, one shared '
                              'conclusion: the visit is the revenue unit.',
                              'The prerequisites behind that rate are recited almost identically by every '
                              'speaker. Marty Ross anchors certification on rural location plus a '
                              'shortage-area designation obtained within the last four years, with the '
                              'operating standards living in 42 CFR part 491 [Texas A&M Health Rural '
                              'Engagement Program — aQmHN2n848Q @ 00:06:32]. Tom Ryan stresses the '
                              'staffing floor: the clinic must employ a nurse practitioner or physician '
                              'assistant, and an NP, PA or certified nurse midwife must be working at the '
                              'clinic at least 50% of the time the clinic is operating, with practitioner '
                              'availability expected across operating hours even though those hours need '
                              'not be consistent day to day [WPS Government Services – Medicare — '
                              'sonubIq7wHw @ 00:13:22]. Ross layers the service-mix test on top: the '
                              'practitioner onsite requirement runs against 50% of open hours, primary '
                              'care must account for at least 51% of practitioner hours, and every '
                              'permanent location gets separately certified [Texas A&M Health Rural '
                              'Engagement Program — aQmHN2n848Q @ 00:10:29]. Ryan then closes the door on '
                              "hybrid ambitions in the bluntest line in the whole body of teaching: 'you "
                              "cannot be both you can be one or the other but you can't be both' [WPS "
                              'Government Services – Medicare — sonubIq7wHw @ 00:08:58]. Operators pick a '
                              'lane before they model a dollar.',
                              'Consensus then shifts to where the money actually compounds. Omni Family '
                              'Health runs retail dispensing across seven pharmacy locations, uses 340B '
                              'funding to compensate clinical pharmacists for medication management that '
                              'no fee schedule pays for, and operates a courier that delivers to over 600 '
                              'patients each day into communities that have no pharmacy at all [Omni '
                              'Family Health — gsDDfJ3hJKk @ 00:01:13]. Felicity Homestead, with over a '
                              'decade in the 340B space, frames the staffing economics the same way '
                              'practitioners frame pharmacy itself: for the cost of an entry-level '
                              'employee you gain access to a suite of experts, because centers treat the '
                              'program as a critical revenue source without the internal bench to defend '
                              'it [FQHC 340B — oKqoiXNNqZ8 @ 00:02:08]. On the Medicaid side, Jennifer '
                              'Smith describes the state obligation plainly: with 90% of the covered '
                              'population assigned to a coordinated care organization, the state must make '
                              'the clinic whole at least every four months through wraparound [Oregon '
                              'Office of Rural Health — JihX6K2Kf0c @ 00:05:41]. The scale underneath all '
                              'of it, per Neighborhood Health Center: over 30 million people served, one '
                              'in 11 people, one in six Medicaid beneficiaries, one in five uninsured '
                              'persons [Neighborhood Health Center — -l2u3KB35IE @ 00:00:40].'],
               'table': {'caption': 'Baseline encounter-payment and certification mechanics multiple '
                                    'practitioners teach identically [WI Office of Rural Health — '
                                    'Rj0-lU_jZ28 @ 00:01:33]',
                         'headers': ['Mechanic',
                                     'What Practitioners Report',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['All-inclusive rate per qualifying visit',
                                   'A 99212 and a 99215 with surgical procedures pay the identical rate',
                                   'Code level never changes the encounter payment amount itself',
                                   '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:01:33]'],
                                  ['How the rate is actually built',
                                   'Determined by dividing total allowable cost by the number of total '
                                   'visits',
                                   'Inflated visit counts mean you receive less than what you should',
                                   '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:02:51]'],
                                  ['Expected Medicare cash on an encounter',
                                   'Multiply the all-inclusive rate by 78.4% to model the remittance',
                                   'Budget collections off 78.4%, never off the posted rate',
                                   '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:33:39]'],
                                  ['Beneficiary coinsurance base',
                                   'Obligation is 20% of the clinic charges, not 20% of the rate',
                                   'Charge-master decisions move patient liability without moving revenue',
                                   '[Texas A&M Health Rural Engagement Program — aQmHN2n848Q @ 00:25:30]'],
                                  ['Deductible sequencing against the rate',
                                   'Billed charge $115, rate $75, deductible $115, beneficiary owes $115',
                                   'Provider is reimbursed $40 after the deductible eats the charge',
                                   '[WPS Government Services – Medicare — sonubIq7wHw @ 00:49:44]'],
                                  ['Practitioner staffing floor',
                                   'NP, PA or certified nurse midwife at the clinic at least 50% of '
                                   'operating time',
                                   'Build the master schedule around holding that 50% threshold '
                                   'continuously',
                                   '[WPS Government Services – Medicare — sonubIq7wHw @ 00:13:22]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Claim construction is where the teaching gets granular. Dennison runs '
                              'operators through institutional enrollment on the 855A and then through '
                              'bill-type discipline: 711 for an original claim, 710 for a no-pay or '
                              'advance-notice claim, 717 for an adjustment and 718 to cancel [Healthcare '
                              'Business Specialists — bUlzCuAay_Q @ 00:15:20]. Marty Ross pairs that with '
                              'the revenue-code spine, 0521 for the standard clinic encounter and 0900 for '
                              'behavioral health, so the line items match the benefit category being '
                              'billed [Texas A&M Health Rural Engagement Program — aQmHN2n848Q @ '
                              '00:36:19]. The rollup itself is the piece newcomers miss: Dennison walks a '
                              '$100 service plus a $150 service rolling up to a $250 line, and separately '
                              'a $207 rollup, demonstrating that the detail lines are informational while '
                              'the rolled amount carries the encounter [Healthcare Business Specialists — '
                              'bUlzCuAay_Q @ 00:47:37]. Ross makes the stakes of that rollup explicit: it '
                              'is the CG modifier line, not the total cost line at the bottom, that is '
                              'used to calculate coinsurance, which means a sloppy rollup silently '
                              'overcharges the patient [Texas A&M Health Rural Engagement Program — '
                              'aQmHN2n848Q @ 00:30:40].',
                              'Care management and remote monitoring are the live arbitrage. Charles James '
                              'reports the bundled care-management code dropped to $54, a loss of about '
                              '30%, which is the economic trigger pushing clinics onto detail codes rather '
                              'than the comfortable single line they billed for years [Burrows Consulting '
                              '(part of VMG Health) — qB4RYpaaRM0 @ 00:22:21]. In the same teaching he '
                              'keeps psychiatric coordination of care at $139 and still in place, then '
                              'flags that remote monitoring became billable individually from January 1 '
                              'where it previously sat as three to five additional line items underneath '
                              'the bundled code, with blood-pressure cuffs, scales and glucose monitors as '
                              'the device set [Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ '
                              '00:24:35]. Tom Ryan explains the payment stack those codes ride on: the '
                              'clinic is paid 80% of its rate for the visit subject to payment limitations '
                              'plus 80% of the charge for the care-management service, which is why they '
                              'sit outside the all-inclusive rate [WPS Government Services – Medicare — '
                              'sonubIq7wHw @ 00:53:53]. Marty Ross leaves the upside as an open question '
                              'operators should be modeling: once you initiate a monitoring program, do '
                              'you in fact have an opportunity in some months to bill four units [Texas '
                              'A&M Health Rural Engagement Program — aQmHN2n848Q @ 00:52:10].',
                              'The pharmacy and data build run on parallel tracks. Logan Yoho sets '
                              'expectations at 6 to 9 months to open an entity-owned pharmacy, driven by '
                              'which state you are in and how fast licenses come back, because the steps '
                              'are strictly sequential, one license before the next [FQHC 340B — '
                              "TRV1nV67ZTk @ 00:10:35]. Jamie Kim's clinical build started as a pilot "
                              'program with two clinical pharmacists in the clinics, expanded to six, and '
                              'showed value fast enough that a value-based star rating moved from less '
                              'than two to five within months of pharmacists taking over panels under '
                              'collaborative practice agreements [FQHC 340B — aAKJXr9mUXQ @ 00:00:52]. On '
                              'the dispensing side she proved the economics on her own employees first, '
                              'taking capture from less than 30% to over 85% before scaling the playbook '
                              'outward [FQHC 340B — abpg3Rqerac @ 00:07:52]. The monitoring revenue only '
                              'lands if the plumbing lands: the Connect Health walkthrough shows vitals '
                              'writing to flowsheets while the financial track emits a detailed financial '
                              'transaction message whose FT1 segment contains CPT code 99454, pushed over '
                              'a dedicated port such as 50002 assigned by the bridges team [Mindbowser Inc '
                              '— m1dTuBS5ORk @ 00:05:16].'],
               'table': {'caption': 'Line-item mechanics, posted rates and build timelines as taught by '
                                    'the practitioners [Burrows Consulting (part of VMG Health) — '
                                    'qB4RYpaaRM0 @ 00:22:21]',
                         'headers': ['Mechanic / Line Item',
                                     'Exact Numbers Taught',
                                     'Execution Note',
                                     'Expert Source'],
                         'rows': [['Bundled care-management code repricing',
                                   'Cut to $54, which is a loss of about 30%',
                                   'Rewrite practice-management rules to bill the detail codes instead',
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:22:21]'],
                                  ['Psychiatric coordination of care code',
                                   '$139 and that one is still in place',
                                   'Keep the psych coordination line live while monitoring unbundles',
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:24:35]'],
                                  ['Telehealth G-code payment basis',
                                   'National average of 270 some odd telehealth services, $95 right now',
                                   'Not encounter-based, so it is pulled out of rate calculations',
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:10:14]'],
                                  ['Category II quality reporting on the institutional claim',
                                   'Reported as a penny because line items must be greater than zero; A1C '
                                   'greater than 9%, mammogram within last 15 months',
                                   'Report the qualifying codes on the claim instead of split billing',
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:47:55]'],
                                  ['Remote monitoring automated charge capture',
                                   'FT1 segment contains CPT code 99454 confirming the procedure for '
                                   'billing',
                                   'Financial feed rides its own dedicated port, for example 50002',
                                   '[Mindbowser Inc — m1dTuBS5ORk @ 00:05:16]'],
                                  ['Entity-owned pharmacy opening runway',
                                   'Clients told to expect 6 to 9 months depending on state',
                                   'Sequence the licenses, since one must land before the next',
                                   '[FQHC 340B — TRV1nV67ZTk @ 00:10:35]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Four Moves the Practitioners Actually Run',
                           'body': 'The operators teaching this material all push the same sequencing '
                                   'instinct: rewrite the system rules first, then prove the new line '
                                   'items in a small controlled batch before touching production volume, '
                                   'because time documentation is a hard stop and claim edits fail quietly '
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:59:18].',
                           'items': ["Batch-test, never bulk-launch: 'Don't run out and do 500 line items "
                                     "at once, you know, do five line items at once and test' before any "
                                     'mass submission [Burrows Consulting (part of VMG Health) — '
                                     'qB4RYpaaRM0 @ 00:59:18].',
                                     'Sequence the wellness visit first with the CG modifier at $240, '
                                     'leaving the sick-visit line informational, so the patient does not '
                                     'pick up coinsurance on a preventive service even if the CFO dislikes '
                                     'the optics [Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ '
                                     '00:43:18].',
                                     'Prove pharmacy capture on your own self-insured employee scripts '
                                     'first, where capture ran less than 30% and a co-pay waiver '
                                     'initiative pushed it to over 85%, then export the tactic to the '
                                     'patient panel [FQHC 340B — abpg3Rqerac @ 00:07:52].',
                                     'Put the pharmacy front and center near the front desk, right inside '
                                     'the doors, because a pharmacist with over 13 years of experience '
                                     'warns that if it sits in the back of the building or a basement your '
                                     'patients will not even know you have it [FQHC 340B — TRV1nV67ZTk @ '
                                     '00:00:52].']},
               'sop_steps': [{'step': 1,
                              'title': 'Define the qualifying encounter before touching the claim',
                              'action': 'Rebuild the internal visit definition and stop treating the '
                                        'published code list as authoritative.',
                              'detail': 'Dennison reports the qualifying visit list was built with roughly '
                                        '30 codes and that they basically stopped updating this list on '
                                        'August 1st of 2016, leaving it seven years stale when she taught '
                                        'it, so operators must define encounters from the benefit rules '
                                        'rather than the stale list [Healthcare Business Specialists — '
                                        'bUlzCuAay_Q @ 00:25:28].'},
                             {'step': 2,
                              'title': 'Construct the institutional claim and the rollup correctly',
                              'action': 'Map detail lines to the encounter line and validate the rolled '
                                        'amount before submission.',
                              'detail': 'Dennison walks the rollup live: a $100 service plus a $150 '
                                        'service rolls to a $250 encounter line, with a separate $207 '
                                        'rollup shown, demonstrating that the rolled figure is what '
                                        'adjudicates while the detail lines stay informational [Healthcare '
                                        'Business Specialists — bUlzCuAay_Q @ 00:47:37].'},
                             {'step': 3,
                              'title': 'Unbundle care management and remote monitoring',
                              'action': 'Split the legacy bundled line into individually billable detail '
                                        'codes with timed documentation.',
                              'detail': 'Charles James reports remote monitoring became billable '
                                        'individually from January 1 where it had previously been three to '
                                        'five additional line items under the bundled code, with 20% '
                                        'coinsurance attaching and device-based monitoring especially '
                                        'valuable inside an accountable care arrangement [Burrows '
                                        'Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:26:01].'},
                             {'step': 4,
                              'title': 'Wire the monitoring data path to both the chart and the biller',
                              'action': 'Split the device webhook into a clinical track and a revenue '
                                        'track so neither blocks the other.',
                              'detail': 'The Connect Health build splits the workflow into two parallel '
                                        'tracks, keeping billing triggers isolated so data always flows to '
                                        'the chart even if no billing event occurred, while the revenue '
                                        'track emits a detailed financial transaction whose FT1 segment '
                                        'carries CPT code 99454 [Mindbowser Inc — m1dTuBS5ORk @ 00:04:32]. '
                                        '[Texas A&M Health Rural Engagement Program — aQmHN2n848Q @ '
                                        '00:30:40]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in encounter-payment economics is whether coding effort '
                              'matters at all once the all-inclusive rate is fixed. The WI Office of Rural '
                              'Health presenter states flatly that RHC services are reimbursed under an '
                              'all-inclusive payment rate per visit regardless of the type of practitioner '
                              '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:00:45], and that the rate is '
                              'determined by dividing the total allowable cost by the number of total '
                              'visits [WI Office of Rural Health — Rj0-lU_jZ28 @ 00:02:51] — then turns '
                              'around and attacks the obvious conclusion, warning that Medicare considers '
                              'overcoding a violation of fraud and abuse [WI Office of Rural Health — '
                              'Rj0-lU_jZ28 @ 00:09:59] and that undercoding is equally a violation because '
                              'it encourages patients to overuse the clinic [WI Office of Rural Health — '
                              'Rj0-lU_jZ28 @ 00:10:23]. Charles James pushes the same logic in the '
                              'opposite direction, telling operators that if you are billing a lot of '
                              '99213s for your Medicare patients, you are probably under coding [Burrows '
                              'Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:34:38]. Amanda Dennison '
                              'adds the behavioral check that keeps both camps honest: just because you '
                              "got paid for something doesn't mean you were supposed to get paid for "
                              'something [Healthcare Business Specialists — bUlzCuAay_Q @ 00:31:14]. '
                              'Annette Bush reports the same reckoning from the FQHC side, where "we\'ve '
                              'always done it this way" produces overpayment requests because just because '
                              "you got paid doesn't mean that you're going to get to keep that [Stirling "
                              'Global Solutions LLC — iMkNJile3gw @ 00:17:05].',
                              'Rate ceilings are the second fault line, and the playbooks diverge by '
                              'structure rather than by opinion. The WI Office of Rural Health presenter '
                              'puts the freestanding upper payment limit for calendar year 2018 at 83 '
                              'dollars and 45 cents, the maximum received less co-pays and deductibles [WI '
                              'Office of Rural Health — Rj0-lU_jZ28 @ 00:03:37], while Marty Ross '
                              'describes grandfathered provider-based clinics holding cost-based rates in '
                              'the "200 250 range" and notes all other RHCs, including non-grandfathered '
                              'provider-based and all independent RHCs, receive the standardized national '
                              'rate [Texas A&M Health Rural Engagement Program — aQmHN2n848Q @ 00:15:45]. '
                              'The WPS Government Services presenter frames the same fork as a hard '
                              'exception rather than a strategy, describing a cost-report rate for clinics '
                              'under 50 beds, filed and adjusted annually [WPS Government Services – '
                              'Medicare — sonubIq7wHw @ 00:39:00]. Dennison works the arithmetic the '
                              'opposite way, teaching that you take the all-inclusive rate, multiply it by '
                              "78.4% and that's what you can expect to get paid from Medicare [Healthcare "
                              "Business Specialists — bUlzCuAay_Q @ 00:33:39]. Jennifer Smith's Oregon "
                              'alternative skips rate chasing entirely: the state is required to make the '
                              'clinic whole at least every four months [Oregon Office of Rural Health — '
                              'JihX6K2Kf0c @ 00:05:41], with wraparound paid in aggregate and not per '
                              'claim [Oregon Office of Rural Health — JihX6K2Kf0c @ 00:17:03].',
                              'Pharmacy build strategy splits along inventory, door policy, and who sells '
                              'the program internally. Logan Yoho tells operators to put the pharmacy '
                              'front and center, near the front desk, right inside the doors [FQHC 340B — '
                              'TRV1nV67ZTk @ 00:00:37], and prescribes physically separate inventory for a '
                              'very low cost of inventory at startup with little staff training on which '
                              'inventory to pull from [FQHC 340B — TRV1nV67ZTk @ 00:01:25], while '
                              'conceding that closed-door operators must contract individually with each '
                              'pharmacy benefit manager, which can be very labor intensive [FQHC 340B — '
                              "TRV1nV67ZTk @ 00:03:27]. Jamie Kim's Legacy playbook starts clinical "
                              'instead of dispensing, launching as a pilot program with two clinical '
                              'pharmacists and then expanding to six [FQHC 340B — aAKJXr9mUXQ @ 00:00:52]. '
                              'Her co-host disagrees with the vocabulary itself, objecting that the first '
                              'problem was the term clinical pharmacist because all pharmacists are '
                              'clinical [FQHC 340B — aAKJXr9mUXQ @ 00:04:12]. Michael Gonzalez sells a '
                              'third route — outsourcing the department, arguing that for the cost of an '
                              'entry-level employee you gain access to a suite of 340B experts [FQHC 340B '
                              '— oKqoiXNNqZ8 @ 00:02:08] — while the FQHC 340B pharmacy services team '
                              'insists the goal is never to operate your pharmacy for you but to empower '
                              'your pharmacy staff with the tools they need [FQHC 340B — KAZcBhPsUdA @ '
                              '00:01:14].'],
               'key_metrics': [{'label': 'Freestanding RHC upper payment limit, CY2018',
                                'metric': 'Freestanding RHC upper payment limit, CY2018',
                                'value': '$83.45',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Described as the maximum received, less co-pays and '
                                           'deductibles, for freestanding clinics.',
                                'source': '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:03:37]'},
                               {'label': 'Expected Medicare share of the all-inclusive rate',
                                'metric': 'Expected Medicare share of the all-inclusive rate',
                                'value': '78.4%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Multiply the all-inclusive rate by this figure to project the '
                                           'Medicare payment.',
                                'source': '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:33:39]'},
                               {'label': 'Clinical pharmacist pilot headcount growth at Legacy',
                                'metric': 'Clinical pharmacist pilot headcount growth at Legacy',
                                'value': '2 to 6 pharmacists',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Pilot began with two clinical pharmacists in the clinics and '
                                           'expanded after showing value.',
                                'source': '[FQHC 340B — aAKJXr9mUXQ @ 00:00:52]'},
                               {'label': 'Oregon wraparound make-whole interval',
                                'metric': 'Oregon wraparound make-whole interval',
                                'value': 'At least every four months',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'State Medicaid agency obligation to reconcile clinic payment '
                                           'to the cost-based encounter rate.',
                                'source': '[Oregon Office of Rural Health — JihX6K2Kf0c @ 00:05:41]'}],
               'table': {'caption': 'Competing encounter-payment and pharmacy playbooks as taught by named '
                                    'practitioners [WI Office of Rural Health — Rj0-lU_jZ28 @ 00:03:37]',
                         'headers': ['Decision Point',
                                     'Playbook A',
                                     'Playbook B',
                                     'Reported Outcome',
                                     'Expert Source'],
                         'rows': [['Rate ceiling by clinic structure',
                                   'Freestanding clinics capped at the upper payment limit',
                                   'Provider-based clinics under 50 beds receive actual cost with no upper '
                                   'limit',
                                   'CY2018 freestanding limit stated as 83 dollars and 45 cents, less '
                                   'co-pays and deductibles',
                                   '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:03:37]'],
                                  ['Grandfathered versus standardized rate',
                                   'Grandfathered provider-based clinics keep cost-based rates in the 200 '
                                   '250 range',
                                   'All independent and non-grandfathered provider-based clinics take the '
                                   'standardized national rate',
                                   'Grandfathered sites may relocate but cannot add new sites',
                                   '[Texas A&M Health Rural Engagement Program — aQmHN2n848Q @ 00:15:45]'],
                                  ['Does coding level matter under a flat rate',
                                   'Code to the documented level because fraud and abuse exposure runs '
                                   'both directions',
                                   'Operators assume the level is irrelevant since the encounter rate is '
                                   'identical',
                                   'Overcoding and undercoding both treated as violations, undercoding '
                                   'encouraging patients to overuse the clinic',
                                   '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:10:23]'],
                                  ['Medicare coding posture for established patients',
                                   'Assume moderate decision-making with two or more chronic conditions',
                                   'Default to the familiar mid-level office visit for every Medicare '
                                   'patient',
                                   'Heavy reliance on 99213s flagged as probable under coding',
                                   '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:34:38]'],
                                  ['Pharmacy inventory architecture at startup',
                                   'Physically separate inventory for very low startup inventory cost and '
                                   'minimal staff training',
                                   'Virtual inventory when a large share of patients are retail, accepting '
                                   'a larger startup cost',
                                   'Separate inventory removes the decision about which inventory to pull '
                                   'the drug from',
                                   '[FQHC 340B — TRV1nV67ZTk @ 00:01:25]'],
                                  ['Who builds and runs the 340B function',
                                   'Outsource the department to an expert bench for the cost of an '
                                   'entry-level employee',
                                   'Train and empower internal pharmacy staff rather than operating the '
                                   'pharmacy for them',
                                   'Both models target compliance comfort plus getting the most of the '
                                   'program',
                                   '[FQHC 340B — oKqoiXNNqZ8 @ 00:02:08]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive firsthand loss reported is on the pharmacy side. Jamie '
                              'Kim says Legacy actually lost a lot of money at the beginning when it '
                              'started the injectable, because you have to bill both the pharmacy side and '
                              'medical billing [FQHC 340B — abpg3Rqerac @ 00:09:58], and the exposure '
                              'scaled with drug cost — "now we\'re talking about thousands of dollars of '
                              'drugs in each administration" [FQHC 340B — abpg3Rqerac @ 00:10:33]. The '
                              'system migration compounded it: the Athena-to-Epic transition was very '
                              'difficult, consuming months of revenue cycle, pharmacy and medical work on '
                              'charge capture, referrals and authorization numbers. Kim also reports the '
                              'capture-rate trap directly, with less than 30% capture rate on all employee '
                              'scripts at the outset [FQHC 340B — abpg3Rqerac @ 00:07:35] before a co-pay '
                              'waiver initiative moved capture to over 85% [FQHC 340B — abpg3Rqerac @ '
                              '00:07:52]. The FQHC 340B pharmacy services team names the upstream cause of '
                              'these stumbles — pharmacists recruited from retail have never handled '
                              'contracting or credentialing because a corporate office did it [FQHC 340B — '
                              'KAZcBhPsUdA @ 00:00:15] — and Yoho warns that adding pharmacy is '
                              'intimidating and that pharmacy schools lack the entrepreneurial and '
                              'pharmacy administration side [FQHC 340B — TRV1nV67ZTk @ 00:07:33].',
                              'Encounter-side traps cluster around modifiers, stale code lists, and '
                              'patient liability. Dennison warns that 25 and 59 misuse is rampant and that '
                              'we should very rarely be using 25 and 59 because they should only be used '
                              'for subsequent illness or injury examples [Healthcare Business Specialists '
                              '— bUlzCuAay_Q @ 00:30:56]. She also kills a popular revenue idea outright: '
                              'forcing a service onto the claim means you are not going to generate '
                              'additional reimbursement from Medicare but you are going to increase your '
                              'patient co-insurance [Healthcare Business Specialists — bUlzCuAay_Q @ '
                              '00:45:28]. Both she and Charles James flag the Qualifying Visit List as a '
                              'decayed asset — she notes they basically stopped updating this list on '
                              'August 1st of 2016 [Healthcare Business Specialists — bUlzCuAay_Q @ '
                              '00:25:28], and James calls it almost 10 years old [Burrows Consulting (part '
                              'of VMG Health) — qB4RYpaaRM0 @ 00:13:34]. The deductible mechanic burns '
                              'operators who model off the rate instead of the charge: the WPS presenter '
                              'states the deductible is applied to the billed charge, not to the '
                              'all-inclusive rate [WPS Government Services – Medicare — sonubIq7wHw @ '
                              '00:49:08], illustrating with a total billed amount of $115, an '
                              'all-inclusive amount of 75, a patient deductible of $115, and beneficiary '
                              'responsibility of $115 [WPS Government Services – Medicare — sonubIq7wHw @ '
                              '00:49:44].',
                              'Care-management and remote monitoring economics are where the floor moved '
                              'under operators mid-year. James reports G0511 cut to $54, a loss of about '
                              '30% [Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:22:21], '
                              'while G0512 psychiatric coordination of care holds at $139 and is still in '
                              'place [Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:24:35]. '
                              "His implementation discipline is explicit: don't run out and do 500 line "
                              'items at once, do five line items at once and test [Burrows Consulting '
                              '(part of VMG Health) — qB4RYpaaRM0 @ 00:59:18]. Marty Ross leaves the '
                              'unbundling upside genuinely open, framing it as the open question of '
                              'whether initiating a remote monitoring program creates an opportunity in '
                              'some months to bill four units [Texas A&M Health Rural Engagement Program — '
                              'aQmHN2n848Q @ 00:52:10]. Kim confirms the operational reality underneath: '
                              'billing has been such a big problem, and while some chronic care codes now '
                              'reimburse, remote patient monitoring is still a struggle, contract- and '
                              'state-dependent [FQHC 340B — aAKJXr9mUXQ @ 00:07:15]. The Connect Health '
                              'demonstrator isolates the fix at the interface layer, splitting the '
                              'pipeline so data always flows to the chart even if no billing event '
                              'occurred [Mindbowser Inc — m1dTuBS5ORk @ 00:04:32].'],
               'key_metrics': [{'label': 'G0511 care-management rate reduction',
                                'metric': 'G0511 care-management rate reduction',
                                'value': '$54, a loss of about 30%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Reported cut to the bundled care-management code as operators '
                                           'moved to unbundled line items.',
                                'source': '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ '
                                          '00:22:21]'},
                               {'label': 'Employee script capture rate before intervention',
                                'metric': 'Employee script capture rate before intervention',
                                'value': 'Less than 30%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Baseline capture on all self-insured employee prescriptions '
                                           'used as the pharmacy test bed.',
                                'source': '[FQHC 340B — abpg3Rqerac @ 00:07:35]'},
                               {'label': 'Deductible applied to billed charge example',
                                'metric': 'Deductible applied to billed charge example',
                                'value': '$115 billed, $115 beneficiary responsibility',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Shows the deductible hitting the billed charge rather than the '
                                           'all-inclusive amount of 75.',
                                'source': '[WPS Government Services – Medicare — sonubIq7wHw @ 00:49:44]'},
                               {'label': 'Test batch size before bulk claim submission',
                                'metric': 'Test batch size before bulk claim submission',
                                'value': 'Five line items, not 500',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Staged testing rule for pushing newly unbundled line items '
                                           'through the claims path.',
                                'source': '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ '
                                          '00:59:18]'}],
               'table': {'caption': 'Firsthand failure modes and the economics checks practitioners ran '
                                    'afterward [FQHC 340B — abpg3Rqerac @ 00:09:58]',
                         'headers': ['Failure Mode',
                                     'How It Surfaced',
                                     'Practitioner Correction',
                                     'Expert Source'],
                         'rows': [['Injectable launch bled cash from day one',
                                   'Both pharmacy-side and medical billing required for the same '
                                   'administration',
                                   'Rebuilt billing before scaling, noting thousands of dollars of drugs '
                                   'in each administration',
                                   '[FQHC 340B — abpg3Rqerac @ 00:09:58]'],
                                  ['Employee prescription capture stalled',
                                   'Capture rate under 30% on all employee scripts in the internal test '
                                   'bed',
                                   'Co-pay waiver initiative pushed capture to over 85%',
                                   '[FQHC 340B — abpg3Rqerac @ 00:07:52]'],
                                  ['Modifier 25 and 59 misuse running rampant',
                                   'Modifiers applied outside subsequent illness or injury scenarios',
                                   'Restrict both modifiers to genuine subsequent illness or injury cases '
                                   'only',
                                   '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:30:56]'],
                                  ['Forcing extra services onto the claim',
                                   'No additional Medicare reimbursement generated by the added line',
                                   'Stop the practice because it only increases patient co-insurance',
                                   '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:45:28]'],
                                  ['Qualifying Visit List treated as current guidance',
                                   'Updating stopped on August 1st of 2016, leaving the list stale',
                                   'Treat the list as non-exclusive rather than a complete billing '
                                   'authority',
                                   '[Healthcare Business Specialists — bUlzCuAay_Q @ 00:25:28]'],
                                  ['Inflated visit counts on the cost report',
                                   'Rate equals total allowable cost divided by total visits',
                                   'Scrub the visit count because inflation means receiving less than what '
                                   'you should',
                                   '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:03:13]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Pre-Launch Gate for Encounter, Pharmacy and Remote Monitoring Lines',
                           'body': 'Before any line goes live, run the checks the practitioners learned '
                                   'the hard way: billing has been such a big problem that remote patient '
                                   'monitoring remained a struggle even after chronic care codes started '
                                   'reimbursing [FQHC 340B — aAKJXr9mUXQ @ 00:07:15], and the deductible '
                                   'is applied to the billed charge, not to the all-inclusive rate [WPS '
                                   'Government Services – Medicare — sonubIq7wHw @ 00:49:08].',
                           'items': ['Confirm you can bill both the pharmacy side and medical billing '
                                     'before launching any injectable, because that gap is where the money '
                                     'was actually lost at the beginning [FQHC 340B — abpg3Rqerac @ '
                                     '00:09:58].',
                                     'Push five line items at once and test rather than running out and '
                                     'doing 500 line items at once, so claim failures surface cheaply '
                                     '[Burrows Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:59:18].',
                                     'Audit visit counts on the cost report, because if they are inflated '
                                     'you are going to be receiving less than what you should [WI Office '
                                     'of Rural Health — Rj0-lU_jZ28 @ 00:03:13].',
                                     'Split the integration so billing triggers are isolated from the '
                                     'clinical payload, ensuring data always flows to the chart even if no '
                                     'billing event occurred [Mindbowser Inc — m1dTuBS5ORk @ '
                                     '00:04:32].']}}],
 'pull_quote': 'non rhc does not mean non-payable, it simply means that the payment mechanism for those '
               'non rhc services is outside the structure for your rhc reimbursement [Healthcare Business '
               'Specialists — bUlzCuAay_Q @ 00:34:56].',
 'diagram_id': 'diag-05',
 'action_checklist': ['Model every Medicare encounter by taking the all-inclusive rate and multiplying it '
                      'by 78.4% to set the expected collection [Healthcare Business Specialists — '
                      'bUlzCuAay_Q @ 00:33:39].',
                      'Reconcile the deductible against the billed charge, not the rate, using the worked '
                      'case of $115 billed, 75 all-inclusive, and $115 beneficiary responsibility [WPS '
                      'Government Services – Medicare — sonubIq7wHw @ 00:49:44].',
                      'Submit wraparound raw data on the monthly cadence and hold the state to making the '
                      'clinic whole at least every four months [Oregon Office of Rural Health — '
                      'JihX6K2Kf0c @ 00:05:41].',
                      'Place the in-house pharmacy front and center, near the front desk, right inside the '
                      'doors so patients see it first [FQHC 340B — TRV1nV67ZTk @ 00:00:37].',
                      'Start clinical pharmacy as a pilot with two clinical pharmacists, prove value, then '
                      'expand to six [FQHC 340B — aAKJXr9mUXQ @ 00:00:52].',
                      'Wire the remote monitoring feed so the FT1 segment contains a CPT code 99454 '
                      'confirming the procedure for billing [Mindbowser Inc — m1dTuBS5ORk @ 00:05:16].'],
 'statutory_citations': [{'title': 'Healthcare Business Specialists — RHC Billing 101 – The Basics of '
                                   'Medicare billing for RHCs (December 2023) [00:33:39]',
                          'url': 'https://www.youtube.com/watch?v=bUlzCuAay_Q&t=2019s',
                          'relevance': 'Primary practitioner testimony on projecting Medicare collections '
                                       'off the all-inclusive rate.'},
                         {'title': 'WPS Government Services – Medicare — Rural Health Clinic (RHC) - '
                                   'Getting Started [00:49:44]',
                          'url': 'https://www.youtube.com/watch?v=sonubIq7wHw&t=2984s',
                          'relevance': 'Primary practitioner testimony on deductible application to billed '
                                       'charges versus the all-inclusive rate.'},
                         {'title': 'Burrows Consulting (part of VMG Health) — RHC Billing Coding Update '
                                   '2025 [00:22:21]',
                          'url': 'https://www.youtube.com/watch?v=qB4RYpaaRM0&t=1341s',
                          'relevance': 'Primary practitioner testimony on care-management rate cuts and '
                                       'unbundled line-item billing.'},
                         {'title': 'FQHC 340B — How 340B Fuels Specialty Pharmacy Growth [00:09:58]',
                          'url': 'https://www.youtube.com/watch?v=abpg3Rqerac&t=598s',
                          'relevance': 'Primary practitioner testimony on dual pharmacy and medical '
                                       'billing losses during an injectable launch.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'bUlzCuAay_Q',
                       'title': 'RHC Billing 101 – The Basics of Medicare billing for RHCs (December 2023)',
                       'channel': 'Healthcare Business Specialists',
                       'author': 'Healthcare Business Specialists',
                       'text': "When you do that math you're basically going to take your all-inclusive "
                               "rate multiply it by 78.4% and that's what you can expect to get paid from "
                               'Medicare.',
                       'tip': "When you do that math you're basically going to take your all-inclusive "
                              "rate multiply it by 78.4% and that's what you can expect to get paid from "
                              'Medicare.',
                       'timestamp': 2019,
                       'timestamp_seconds': 2019,
                       'timestamp_label': '[00:33:39]',
                       'url': 'https://www.youtube.com/watch?v=bUlzCuAay_Q&t=2019s',
                       'markdown': '[00:33:39](https://www.youtube.com/watch?v=bUlzCuAay_Q&t=2019s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bUlzCuAay_Q',
                       'title': 'RHC Billing 101 – The Basics of Medicare billing for RHCs (December 2023)',
                       'channel': 'Healthcare Business Specialists',
                       'author': 'Healthcare Business Specialists',
                       'text': "We should very rarely be using 25 and 59 and it's because they should only "
                               'be used for these subsequent illness or injury examples.',
                       'tip': "We should very rarely be using 25 and 59 and it's because they should only "
                              'be used for these subsequent illness or injury examples.',
                       'timestamp': 1856,
                       'timestamp_seconds': 1856,
                       'timestamp_label': '[00:30:56]',
                       'url': 'https://www.youtube.com/watch?v=bUlzCuAay_Q&t=1856s',
                       'markdown': '[00:30:56](https://www.youtube.com/watch?v=bUlzCuAay_Q&t=1856s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KAZcBhPsUdA',
                       'title': 'Pharmacy Services with FQHC 340B Compliance',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'We offer month-to-month services with no long-term contracts.',
                       'tip': 'Our goal is never to operate your pharmacy for you but to empower your '
                              'pharmacy staff with the tools that they need to successfully manage your '
                              'pharmacy.',
                       'timestamp': 74,
                       'timestamp_seconds': 74,
                       'timestamp_label': '[00:01:14]',
                       'url': 'https://www.youtube.com/watch?v=KAZcBhPsUdA&t=74s',
                       'markdown': '[00:01:14](https://www.youtube.com/watch?v=KAZcBhPsUdA&t=74s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KAZcBhPsUdA',
                       'title': 'Pharmacy Services with FQHC 340B Compliance',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'Often our health centers are finding pharmacists from the retail pharmacy '
                               'sector.',
                       'tip': 'Often our health centers are finding pharmacists from the retail pharmacy '
                              'sector.',
                       'timestamp': 15,
                       'timestamp_seconds': 15,
                       'timestamp_label': '[00:00:15]',
                       'url': 'https://www.youtube.com/watch?v=KAZcBhPsUdA&t=15s',
                       'markdown': '[00:00:15](https://www.youtube.com/watch?v=KAZcBhPsUdA&t=15s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'abpg3Rqerac',
                       'title': 'How 340B Fuels Specialty Pharmacy Growth',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'We actually lost a lot of money at the beginning when we started that '
                               'injectable because you actually have to bill both pharmacy side and '
                               'medical billing.',
                       'tip': 'We actually lost a lot of money at the beginning when we started that '
                              'injectable because you actually have to bill both pharmacy side and medical '
                              'billing.',
                       'timestamp': 598,
                       'timestamp_seconds': 598,
                       'timestamp_label': '[00:09:58]',
                       'url': 'https://www.youtube.com/watch?v=abpg3Rqerac&t=598s',
                       'markdown': '[00:09:58](https://www.youtube.com/watch?v=abpg3Rqerac&t=598s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'abpg3Rqerac',
                       'title': 'How 340B Fuels Specialty Pharmacy Growth',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'Now our capture rate is over 85%.',
                       'tip': 'Now our capture rate is over 85%.',
                       'timestamp': 472,
                       'timestamp_seconds': 472,
                       'timestamp_label': '[00:07:52]',
                       'url': 'https://www.youtube.com/watch?v=abpg3Rqerac&t=472s',
                       'markdown': '[00:07:52](https://www.youtube.com/watch?v=abpg3Rqerac&t=472s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gsDDfJ3hJKk',
                       'title': 'Benefits of 340B Drug Pricing Program',
                       'channel': 'Omni Family Health',
                       'author': 'Omni Family Health',
                       'text': 'So we have a courier service that allows us to deliver to over 600 '
                               'patients each day.',
                       'tip': 'So we have a courier service that allows us to deliver to over 600 patients '
                              'each day.',
                       'timestamp': 73,
                       'timestamp_seconds': 73,
                       'timestamp_label': '[00:01:13]',
                       'url': 'https://www.youtube.com/watch?v=gsDDfJ3hJKk&t=73s',
                       'markdown': '[00:01:13](https://www.youtube.com/watch?v=gsDDfJ3hJKk&t=73s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'gsDDfJ3hJKk',
                       'title': 'Benefits of 340B Drug Pricing Program',
                       'channel': 'Omni Family Health',
                       'author': 'Omni Family Health',
                       'text': 'All these actually done by the funding of the 340B program, it enables us '
                               'to actually compensate the clinical pharmacist to do these services for '
                               'the patient.',
                       'tip': 'All these actually done by the funding of the 340B program, it enables us '
                              'to actually compensate the clinical pharmacist to do these services for the '
                              'patient.',
                       'timestamp': 55,
                       'timestamp_seconds': 55,
                       'timestamp_label': '[00:00:55]',
                       'url': 'https://www.youtube.com/watch?v=gsDDfJ3hJKk&t=55s',
                       'markdown': '[00:00:55](https://www.youtube.com/watch?v=gsDDfJ3hJKk&t=55s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'oKqoiXNNqZ8',
                       'title': 'FQHC 340B Compliance',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'One of the reasons our service is a great option for community health '
                               'centers is because for the cost of an entry-level employee you gain access '
                               'to a suite of 340B experts.',
                       'tip': 'One of the reasons our service is a great option for community health '
                              'centers is because for the cost of an entry-level employee you gain access '
                              'to a suite of 340B experts.',
                       'timestamp': 128,
                       'timestamp_seconds': 128,
                       'timestamp_label': '[00:02:08]',
                       'url': 'https://www.youtube.com/watch?v=oKqoiXNNqZ8&t=128s',
                       'markdown': '[00:02:08](https://www.youtube.com/watch?v=oKqoiXNNqZ8&t=128s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JihX6K2Kf0c',
                       'title': 'Medicaid Wraparound Payment Process',
                       'channel': 'Oregon Office of Rural Health',
                       'author': 'Oregon Office of Rural Health',
                       'text': 'So we are required as a state Medicaid agency to make the clinic whole, '
                               "you'll hear that term a lot, at least every four months.",
                       'tip': 'So we are required as a state Medicaid agency to make the clinic whole, '
                              "you'll hear that term a lot, at least every four months.",
                       'timestamp': 341,
                       'timestamp_seconds': 341,
                       'timestamp_label': '[00:05:41]',
                       'url': 'https://www.youtube.com/watch?v=JihX6K2Kf0c&t=341s',
                       'markdown': '[00:05:41](https://www.youtube.com/watch?v=JihX6K2Kf0c&t=341s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JihX6K2Kf0c',
                       'title': 'Medicaid Wraparound Payment Process',
                       'channel': 'Oregon Office of Rural Health',
                       'author': 'Oregon Office of Rural Health',
                       'text': 'And then again wraparound payments are made in aggregate and not per '
                               'claim.',
                       'tip': 'And then again wraparound payments are made in aggregate and not per claim.',
                       'timestamp': 1023,
                       'timestamp_seconds': 1023,
                       'timestamp_label': '[00:17:03]',
                       'url': 'https://www.youtube.com/watch?v=JihX6K2Kf0c&t=1023s',
                       'markdown': '[00:17:03](https://www.youtube.com/watch?v=JihX6K2Kf0c&t=1023s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Ytr3WXweah4',
                       'title': "Don't Miss the Rural Health Transformation Program - $50B In Funding",
                       'channel': 'The Mobile Healthcare Channel: Mobile Medical Vans',
                       'author': 'The Mobile Healthcare Channel: Mobile Medical Vans',
                       'text': 'The federal government is sending out $10 billion per year for the next 5 '
                               'years.',
                       'tip': 'The federal government is sending out $10 billion per year for the next 5 '
                              'years.',
                       'timestamp': 102,
                       'timestamp_seconds': 102,
                       'timestamp_label': '[00:01:42]',
                       'url': 'https://www.youtube.com/watch?v=Ytr3WXweah4&t=102s',
                       'markdown': '[00:01:42](https://www.youtube.com/watch?v=Ytr3WXweah4&t=102s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'sonubIq7wHw',
                       'title': 'Rural Health Clinic (RHC) - Getting Started',
                       'channel': 'WPS Government Services – Medicare',
                       'author': 'WPS Government Services – Medicare',
                       'text': 'The deductible is applied to the billed charge not to the all-inclusive '
                               'rate.',
                       'tip': 'The deductible is applied to the billed charge not to the all-inclusive '
                              'rate.',
                       'timestamp': 2948,
                       'timestamp_seconds': 2948,
                       'timestamp_label': '[00:49:08]',
                       'url': 'https://www.youtube.com/watch?v=sonubIq7wHw&t=2948s',
                       'markdown': '[00:49:08](https://www.youtube.com/watch?v=sonubIq7wHw&t=2948s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'sonubIq7wHw',
                       'title': 'Rural Health Clinic (RHC) - Getting Started',
                       'channel': 'WPS Government Services – Medicare',
                       'author': 'WPS Government Services – Medicare',
                       'text': 'The total billed amount was $115, the air amount is 75, the patient '
                               "deductible is $115, the beneficiary's responsibility will be $115.",
                       'tip': 'The total billed amount was $115, the air amount is 75, the patient '
                              "deductible is $115, the beneficiary's responsibility will be $115.",
                       'timestamp': 2984,
                       'timestamp_seconds': 2984,
                       'timestamp_label': '[00:49:44]',
                       'url': 'https://www.youtube.com/watch?v=sonubIq7wHw&t=2984s',
                       'markdown': '[00:49:44](https://www.youtube.com/watch?v=sonubIq7wHw&t=2984s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Rj0-lU_jZ28',
                       'title': 'Medicare Billing for Rural Health Clinics, Pt 4:  Medicare Payment for '
                                'RHC Services',
                       'channel': 'WI Office of Rural Health',
                       'author': 'WI Office of Rural Health',
                       'text': 'These total visits that you claim on your cost report are very important, '
                               'if they are inflated you are going to be receiving less than what you '
                               'should.',
                       'tip': 'These total visits that you claim on your cost report are very important, '
                              'if they are inflated you are going to be receiving less than what you '
                              'should.',
                       'timestamp': 193,
                       'timestamp_seconds': 193,
                       'timestamp_label': '[00:03:13]',
                       'url': 'https://www.youtube.com/watch?v=Rj0-lU_jZ28&t=193s',
                       'markdown': '[00:03:13](https://www.youtube.com/watch?v=Rj0-lU_jZ28&t=193s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Rj0-lU_jZ28',
                       'title': 'Medicare Billing for Rural Health Clinics, Pt 4:  Medicare Payment for '
                                'RHC Services',
                       'channel': 'WI Office of Rural Health',
                       'author': 'WI Office of Rural Health',
                       'text': 'For freestanding RHC the upper payment limit for the calendar year 2018 is '
                               '83 dollars and 45 cents, this is the maximum that you would receive less '
                               'co-pays and deductibles.',
                       'tip': 'For freestanding RHC the upper payment limit for the calendar year 2018 is '
                              '83 dollars and 45 cents, this is the maximum that you would receive less '
                              'co-pays and deductibles.',
                       'timestamp': 217,
                       'timestamp_seconds': 217,
                       'timestamp_label': '[00:03:37]',
                       'url': 'https://www.youtube.com/watch?v=Rj0-lU_jZ28&t=217s',
                       'markdown': '[00:03:37](https://www.youtube.com/watch?v=Rj0-lU_jZ28&t=217s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aQmHN2n848Q',
                       'title': 'Rural Health Clinic Reimbursement Updates 2024',
                       'channel': 'Texas A&M Health Rural Engagement Program',
                       'author': 'Texas A&M Health Rural Engagement Program',
                       'text': 'All other RHCs, so including any non-grandfathered provider-based RHCs as '
                               'well as all independent RHCs, receive the standardized national air.',
                       'tip': 'All other RHCs, so including any non-grandfathered provider-based RHCs as '
                              'well as all independent RHCs, receive the standardized national air.',
                       'timestamp': 945,
                       'timestamp_seconds': 945,
                       'timestamp_label': '[00:15:45]',
                       'url': 'https://www.youtube.com/watch?v=aQmHN2n848Q&t=945s',
                       'markdown': '[00:15:45](https://www.youtube.com/watch?v=aQmHN2n848Q&t=945s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-l2u3KB35IE',
                       'title': 'What is a Federally Qualified Health Center (FQHC)? #healthcareforall '
                                '#communityhealth',
                       'channel': 'Neighborhood Health Center',
                       'author': 'Neighborhood Health Center',
                       'text': 'Most FQHC patients are uninsured or publicly insured, 48 are on Medicaid, '
                               '23 uninsured, 10 Medicare, 19 private insurance, 1 other public insurance.',
                       'tip': 'Most FQHC patients are uninsured or publicly insured, 48 are on Medicaid, '
                              '23 uninsured, 10 Medicare, 19 private insurance, 1 other public insurance.',
                       'timestamp': 129,
                       'timestamp_seconds': 129,
                       'timestamp_label': '[00:02:09]',
                       'url': 'https://www.youtube.com/watch?v=-l2u3KB35IE&t=129s',
                       'markdown': '[00:02:09](https://www.youtube.com/watch?v=-l2u3KB35IE&t=129s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iMkNJile3gw',
                       'title': 'What in the FQHCs? | Federally Qualified Health Centers',
                       'channel': 'Stirling Global Solutions LLC',
                       'author': 'Stirling Global Solutions LLC',
                       'text': 'In healthcare is that everything changes and just because you got paid '
                               "doesn't mean that you're going to get to keep that or that it was "
                               'processed right.',
                       'tip': 'In healthcare is that everything changes and just because you got paid '
                              "doesn't mean that you're going to get to keep that or that it was processed "
                              'right.',
                       'timestamp': 1025,
                       'timestamp_seconds': 1025,
                       'timestamp_label': '[00:17:05]',
                       'url': 'https://www.youtube.com/watch?v=iMkNJile3gw&t=1025s',
                       'markdown': '[00:17:05](https://www.youtube.com/watch?v=iMkNJile3gw&t=1025s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'qB4RYpaaRM0',
                       'title': 'RHC Billing Coding Update 2025',
                       'channel': 'Burrows Consulting (part of VMG Health)',
                       'author': 'Burrows Consulting (part of VMG Health)',
                       'text': "Don't run out and do 500 line items at once, you know, do five line items "
                               'at once and test, for example, on any of these test to make sure the '
                               'claims go through.',
                       'tip': "Don't run out and do 500 line items at once, you know, do five line items "
                              'at once and test, for example, on any of these test to make sure the claims '
                              'go through.',
                       'timestamp': 3558,
                       'timestamp_seconds': 3558,
                       'timestamp_label': '[00:59:18]',
                       'url': 'https://www.youtube.com/watch?v=qB4RYpaaRM0&t=3558s',
                       'markdown': '[00:59:18](https://www.youtube.com/watch?v=qB4RYpaaRM0&t=3558s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TRV1nV67ZTk',
                       'title': 'Everything You Need To Know When Opening a Pharmacy at your FQHC',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'So we generally tell clients they can expect 6 to 9 months and a lot of '
                               "that depends on the state you're in, some states are quicker than others "
                               'at getting the licenses back that we need to get open.',
                       'tip': 'So we generally tell clients they can expect 6 to 9 months and a lot of '
                              "that depends on the state you're in, some states are quicker than others at "
                              'getting the licenses back that we need to get open.',
                       'timestamp': 635,
                       'timestamp_seconds': 635,
                       'timestamp_label': '[00:10:35]',
                       'url': 'https://www.youtube.com/watch?v=TRV1nV67ZTk&t=635s',
                       'markdown': '[00:10:35](https://www.youtube.com/watch?v=TRV1nV67ZTk&t=635s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aAKJXr9mUXQ',
                       'title': 'Optimizing Clinical Pharmacy Services Under 340B: Strategies & Best '
                                'Practices',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': "So in the data that we've actually pulled, if the patient sees our "
                               'clinical pharmacy specialists for three times or more, 80% of them '
                               'actually get better or reach their goal.',
                       'tip': "So in the data that we've actually pulled, if the patient sees our clinical "
                              'pharmacy specialists for three times or more, 80% of them actually get '
                              'better or reach their goal.',
                       'timestamp': 483,
                       'timestamp_seconds': 483,
                       'timestamp_label': '[00:08:03]',
                       'url': 'https://www.youtube.com/watch?v=aAKJXr9mUXQ&t=483s',
                       'markdown': '[00:08:03](https://www.youtube.com/watch?v=aAKJXr9mUXQ&t=483s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'm1dTuBS5ORk',
                       'title': 'Epic RPM Integration Demo | HL7 Flowsheets + DFT Billing',
                       'channel': 'Mindbowser Inc',
                       'author': 'Mindbowser Inc',
                       'text': 'The FT1 segment contains a CPT code 99454 confirming the procedure for '
                               'billing.',
                       'tip': 'The FT1 segment contains a CPT code 99454 confirming the procedure for '
                              'billing.',
                       'timestamp': 316,
                       'timestamp_seconds': 316,
                       'timestamp_label': '[00:05:16]',
                       'url': 'https://www.youtube.com/watch?v=m1dTuBS5ORk&t=316s',
                       'markdown': '[00:05:16](https://www.youtube.com/watch?v=m1dTuBS5ORk&t=316s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'}]}
