from __future__ import annotations

def build_volume_053_workbook() -> dict:
    return {'workbook_id': 'wb-053-tribal-638-healthcare-340b-and-fmap',
 'volume_id': 'vol-053-tribal-638-healthcare-340b-and-fmap',
 'title': 'Tribal 638 Healthcare, 100% FMAP & 340B Pharmacy MSOs — Practitioner Testimony Operator '
          'Workbook',
 'subtitle': 'Part 1 — Assumption Math, Contract Support Costs, and the Four Walls Encounter Engine: '
             'Worksheets for Operators Building a Tribal 638 Health System, Pricing 105(l) Leases, and '
             'Capturing the 100% FMAP Encounter Rate',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': 'Assumption Readiness Audit: 638 Contracting, 105(l) Lease Pricing, and the '
                          'Records Migration Budget',
                 'purpose': 'Force a documented decision on whether your tribe is ready to assume a '
                            'program or facility under Title One contract or Title Five compact, using the '
                            'practitioner-reported trajectory of net patient service revenue moving from '
                            '$6 million in 2020 toward nearly $30 million in 2026, the 105(l) workload '
                            'reality of over 1200 leases annually with three staff dedicated, and the '
                            'pricing choice between fair market rental value and direct cost '
                            'documentation. [CMSHHSgov — EjzYK_GEi4Y @ 00:05:56]',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Work this worksheet before you sign anything. The testimony is explicit '
                                  'that upfront technical assistance, a staff detail, planning funds, a '
                                  'couple of grants, proper staff and consultants, and site visits to '
                                  'best-practice tribes all belong on the pre-signature side of the line, '
                                  'not the post-signature side.',
                                  'Answer every field in writing with a named owner and a date. Build your '
                                  'internal 105(l) team out of budget and finance, facilities, the tribal '
                                  'leadership executive office, and the tribal council office, standing '
                                  'behind one strong point of contact, and record who that point of '
                                  'contact is.',
                                  'Treat the records migration as its own separately budgeted project with '
                                  'its own owner. Practitioner testimony reports that systems could not '
                                  'reliably communicate and that this crippled pharmacy operations, third '
                                  'party billing, and referrals after assumption.',
                                  'Do not restate any cost already sitting inside the compact. If a cost '
                                  'is included in the 638 contract or compact it cannot also be added to '
                                  'the lease agreement, and the analyst reviews the indirect cost pool to '
                                  'catch double dipping.',
                                  'Submit 105(l) proposals early rather than scheduling against a target '
                                  'date, and rely on backdating to the date the complete proposal was '
                                  'received. Note the queue condition reported by practitioners before you '
                                  'build your cash forecast.'],
                 'fields': [{'name': 'program_or_facility_scope_of_assumption',
                             'type': 'textarea',
                             'prompt': 'Name the exact program, service unit, or facility you intend to '
                                       'assume, and state whether you are pursuing a Title One contract or '
                                       'a Title Five compact with a funding agreement. Describe the '
                                       'service population and the current federal operator by name.',
                             'example': 'We are pursuing a Title Five compact with funding agreement for '
                                        'our 24-bed hospital and its outpatient clinic, currently '
                                        'federally operated by the area office. IHS leadership testified '
                                        'to 247 Title One contracts with 232 tribes, 114 compacts, 141 '
                                        'funding agreements, and approximately $3 billion transferred, '
                                        'with 62% of the IHS budget tribally managed [House Committee on '
                                        'Natural Resources GOP — TdLkJeBHgWQ @ 00:29:53]. We are joining '
                                        'that 62%.'},
                            {'name': 'area_office_capacity_and_willingness_check',
                             'type': 'textarea',
                             'prompt': 'Document, with names and meeting dates, your evidence that your '
                                       'area office has both the capacity and the willingness to process '
                                       'your assumption. State what you will do if either is missing, and '
                                       'who escalates above the area office.',
                             'example': 'We met the area director twice and the area had never processed a '
                                        'hospital assumption. This matches testimony that the first tribe '
                                        'to assume a hospital in the Great Plains area found the area '
                                        'lacked both capacity and willingness [House Committee on Natural '
                                        'Resources GOP — TdLkJeBHgWQ @ 01:45:48]. Our mitigation: escalate '
                                        'to headquarters, request a staff detail, and log every unanswered '
                                        'request in writing with dates.'},
                            {'name': 'preassumption_technical_assistance_package',
                             'type': 'textarea',
                             'prompt': 'List every item of upfront assistance you have actually secured in '
                                       'writing before signature, naming the source of each. Separate '
                                       'items secured from items still requested, and attach the date each '
                                       'was requested and the responsible staff member.',
                             'example': 'Secured: planning funds, two grants, and a consultant contract. '
                                        'Requested but unconfirmed: a staff detail and site visits. '
                                        'Testimony names exactly this package: upfront technical '
                                        'assistance, a staff detail, planning funds, a couple of grants, '
                                        'proper staff and consultants, and site visits to best-practice '
                                        'tribes before you sign [House Committee on Natural Resources GOP '
                                        '— TdLkJeBHgWQ @ 01:51:53]. Our director owns closing the two open '
                                        'items.'},
                            {'name': 'records_migration_project_budget',
                             'type': 'textarea',
                             'prompt': 'Budget the records migration as a standalone project with its own '
                                       'line, owner, and contingency. Identify which clinical and '
                                       'financial systems must exchange data on day one and what your '
                                       'fallback is if they cannot communicate reliably at cutover.',
                             'example': 'Records migration is funded as project RM-01 with a named IT lead '
                                        'and a contingency reserve. Practitioner testimony reports the '
                                        'failure mode directly: the disruption crippled pharmacy '
                                        'operations, third party billing and referrals, and delayed the '
                                        'transfer of complete patient records into the new system [House '
                                        'Committee on Natural Resources GOP — TdLkJeBHgWQ @ 01:19:46]. '
                                        'Fallback is manual pharmacy dispensing logs plus held billing for '
                                        '30 days.'},
                            {'name': 'third_party_revenue_trajectory_forecast',
                             'type': 'textarea',
                             'prompt': 'Build your net patient service revenue forecast by year and state '
                                       'the first year in which third-party revenue is budgeted to exceed '
                                       'the compact amount. Show the assumptions behind each year rather '
                                       'than asserting a single growth percentage.',
                             'example': 'Our model runs year one at current collections, then builds as '
                                        'billing, credentialing, and encounter capture mature. The '
                                        'reference trajectory from a council member reporting on a '
                                        'tribally assumed hospital was $6 million in 2020 moving toward '
                                        'nearly $30 million in 2026, described as the first year budgeting '
                                        'third-party revenue to exceed the compact [House Committee on '
                                        'Natural Resources GOP — TdLkJeBHgWQ @ 01:28:05].'},
                            {'name': 'immediate_capital_investment_commitment',
                             'type': 'text',
                             'prompt': 'State the capital investment your tribe will commit immediately on '
                                       'assumption, what it purchases, and where the money comes from. '
                                       'Distinguish tribal monies from federal monies, because that '
                                       'distinction controls whether principal and interest are includable '
                                       'later.',
                             'example': 'We commit tribal monies to equipment replacement and facility '
                                        'repair in the first operating year. The comparable practitioner '
                                        'figure is an $11 million immediate investment at Claremore '
                                        'following assumption [House Committee on Natural Resources GOP — '
                                        'TdLkJeBHgWQ @ 00:29:00]. We label the source tribal, because '
                                        'principal and interest costs are included for tribal monies only '
                                        'on new construction [FSA Advisory Group — 6KchbI64ZWo @ '
                                        '00:31:16].'},
                            {'name': '105l_valuation_method_election',
                             'type': 'textarea',
                             'prompt': 'Elect your 105(l) valuation method and defend it. If you choose '
                                       'fair market rental value, name the appraiser relationship you '
                                       'already hold. If you choose direct cost, list the documentation '
                                       'you can actually produce and who maintains it.',
                             'example': 'We elect fair market rental value and will use the appraiser our '
                                        'housing authority already retains. The advisory recommendation is '
                                        'explicit: FSA recommends the fair market rental value approach '
                                        'simply because it is easier and quicker to calculate and you do '
                                        'not need any direct cost documentation [FSA Advisory Group — '
                                        '6KchbI64ZWo @ 00:23:58], and it leverages an existing appraiser '
                                        'relationship [FSA Advisory Group — 6KchbI64ZWo @ 00:23:58].'},
                            {'name': 'double_dipping_screen_against_compact',
                             'type': 'textarea',
                             'prompt': 'Document the line-by-line screen proving no cost in your lease '
                                       'proposal already appears inside the compact or 638 contract. Name '
                                       'the staff member who reconciles the lease schedule against the '
                                       'indirect cost pool before submission.',
                             'example': 'Our controller reconciles each lease line against the compact '
                                        'budget and the indirect cost pool, initialing the crosswalk. The '
                                        'rule stated to tribes is that if costs are included in the 638 '
                                        'contract or compact they cannot also be added to the lease '
                                        'agreement, and the analyst reviews the indirect cost pool to '
                                        'catch double dipping [FSA Advisory Group — 6KchbI64ZWo @ '
                                        '00:26:03]. Utilities moved out of the lease after this screen.'},
                            {'name': '105l_queue_and_renewal_calendar',
                             'type': 'textarea',
                             'prompt': 'Build the submission and renewal calendar for every lease, '
                                       'recording when you filed, what backdating you rely on, and the '
                                       'notice obligation before expiration. Do not plan cash around a '
                                       'published target turnaround.',
                             'example': 'We filed early and rely on backdating to the date the complete '
                                        'proposal was received, because practitioners reported several '
                                        'hundred applications or proposals in queue and one approving '
                                        'officer, questioning whether 90 days is accurate [FSA Advisory '
                                        'Group — 6KchbI64ZWo @ 00:35:34]. Renewal notices go out because '
                                        'the tribe must provide notice of intent to renew three months '
                                        'before the current lease expires [FSA Advisory Group — '
                                        '6KchbI64ZWo @ 00:36:18].'},
                            {'name': 'internal_105l_team_and_point_of_contact',
                             'type': 'textarea',
                             'prompt': 'Name the individuals filling each seat on your internal 105(l) '
                                       'team and identify the single strong point of contact who speaks '
                                       'for the tribe. State how often the team meets and who maintains '
                                       'the lease portfolio record between meetings.',
                             'example': 'Budget and finance: our controller. Facilities: our director of '
                                        'plant operations. Executive office: the chief of staff. Council '
                                        'office: the health committee chair. Point of contact: our compact '
                                        'director. The recommended structure is budget and finance, '
                                        'facilities, tribal leadership executive office and the tribal '
                                        'council office behind one strong point of contact [FSA Advisory '
                                        'Group — 6KchbI64ZWo @ 00:29:25]. We meet monthly.'}],
                 'completion_gate': 'This worksheet is complete only when all ten fields carry a named '
                                    'owner and a date, your records migration has its own budget line, '
                                    'your 105(l) valuation method is elected in writing with the appraiser '
                                    'named, your double dipping screen is initialed by the reconciling '
                                    'staff member, and you have documented evidence of area office '
                                    'capacity and willingness rather than an assumption of it. You must '
                                    'also be able to state your third-party revenue forecast by year '
                                    'against the practitioner reference of $6 million in 2020 moving '
                                    'toward nearly $30 million in 2026 [House Committee on Natural '
                                    'Resources GOP — TdLkJeBHgWQ @ 01:28:05], and your renewal calendar '
                                    'must reflect the notice of intent to renew three months before the '
                                    'current lease expires [FSA Advisory Group — 6KchbI64ZWo @ 00:36:18].'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': 'Contract Support Cost Claim File: Third-Party Revenue, Program Enumeration, and '
                          'the Lookback Reserve',
                 'purpose': 'Build the documentary file that supports a contract support cost claim on '
                            'third-party Medicare, Medicaid, and private insurance collections, using the '
                            'practitioner framing of about 1 billion per year in baseline obligation '
                            'against total funding of 8 billion per year, an indirect cost benchmark where '
                            'the average around the United States is 25% against one client rate of 17%, '
                            'and the discipline of knowing your own claim number before argument.',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ["Start from your own scope of work, not from the agency's summary of it. "
                                  'Quote your contract language back at the agency where it requires you '
                                  'to maintain an efficient billing system to maximize third-party '
                                  'revenues, because that language converts collections into contract '
                                  'performance.',
                                  'Enumerate your program list and live inside it. Name each program and '
                                  'confirm whether it appears in your enumerated list, and record '
                                  'explicitly any program that does not appear, because third-party '
                                  'revenue has to be anchored to the enumerated programs.',
                                  'Pre-discount your base the way the agency already does, deducting '
                                  'construction cost from the cost base under the published manual '
                                  'methodology before calculating contract support cost, so the deduction '
                                  'is yours rather than a concession extracted from you.',
                                  'Know your own number. Record a dollar figure and the period it covers '
                                  'for every claim element, because answering that you do not have a '
                                  "number invites the other side's figures into the record instead.",
                                  'Build the lookback into your reserve. A forward-looking estimate '
                                  'excludes retrospective judgments, and those judgments carry a six-year '
                                  'statute of limitations, so reserve across the lookback period and not '
                                  'just the current year.'],
                 'fields': [{'name': 'secretarial_amount_and_service_level_promise',
                             'type': 'textarea',
                             'prompt': 'State the appropriated secretarial amount your organization '
                                       'receives and the service level you promised in exchange. Describe '
                                       'the specific gaps the secretarial amount does not cover, which is '
                                       'the function contract support costs are bolted on to plug.',
                             'example': 'We receive the appropriated secretarial amount and promise the '
                                        'same level of services the agency previously provided. '
                                        'Practitioners on both sides described the same plumbing: the '
                                        'agency hands the tribe the appropriated secretarial amount, the '
                                        'tribe promises the same level of services, and contract support '
                                        'costs are bolted on to plug gaps the secretarial amount never '
                                        'covered [Supreme Court of the United States — hQ1QR88yrug @ '
                                        '00:26:03]. Our gaps are insurance, audit, and procurement.'},
                            {'name': 'billing_obligation_language_citation',
                             'type': 'textarea',
                             'prompt': 'Locate and transcribe the exact contract language obligating you '
                                       'to bill and collect third-party revenue, including the page or '
                                       'section reference. Explain how that language converts collections '
                                       'activity into contract performance rather than optional revenue '
                                       'work.',
                             'example': 'Our agreement obligates an efficient billing system to maximize '
                                        'third-party revenues, mirroring the practitioner tactic of '
                                        'quoting your own scope of work back at the agency, where the '
                                        'agency demanded on page 101 that the tribe maintain an efficient '
                                        'billing system to maximize third-party revenues, converting '
                                        'collections into contract performance [SCOTUS Cases - Supreme '
                                        'Court cases — ipVg6Z_w3Ao @ 01:06:43]. We cite our section and '
                                        'page in every submission.'},
                            {'name': 'enumerated_program_list_and_exclusions',
                             'type': 'textarea',
                             'prompt': 'List every program enumerated in your agreement and mark each one '
                                       'in or out. Separately list services you deliver that are not '
                                       'enumerated, and state plainly that third-party revenue cannot be '
                                       'spent on those non-enumerated services.',
                             'example': 'Our enumerated list is transcribed verbatim with its page '
                                        'reference and includes emergency medical services. Tribal counsel '
                                        'held to the six programs at page 51 including EMS and conceded '
                                        'dental was not there [The High Court Report — RRmfO6f9q9M @ '
                                        '01:03:54]. The operator rule follows: third-party revenue has to '
                                        'be anchored to those six programs and cannot be spent on a dental '
                                        'program [Daniel Meeks — BqrvYRRu3Cs @ 01:04:01].'},
                            {'name': 'construction_cost_prededuction_schedule',
                             'type': 'textarea',
                             'prompt': 'Show the schedule where construction cost is deducted from your '
                                       'cost base before contract support cost is calculated, naming the '
                                       'methodology you followed. State separately whether you seek '
                                       'overhead on subcontracted construction and why.',
                             'example': 'We deduct construction cost from the cost base before calculating '
                                        'contract support cost, following the practice of pre-discounting '
                                        'the base the way the agency already does under the Indian Health '
                                        'Manual methodology [SCOTUS Cases - Supreme Court cases — '
                                        'ipVg6Z_w3Ao @ 00:49:39]. We do not seek overhead on subcontracted '
                                        'construction, matching counsel who answered No when asked that '
                                        'question directly [The High Court Report — RRmfO6f9q9M @ '
                                        '01:11:43].'},
                            {'name': 'indirect_cost_rate_and_benchmark_spread',
                             'type': 'text',
                             'prompt': 'State your current indirect cost rate and compare it to the '
                                       'national benchmark cited by practitioners. Explain how you will '
                                       'use the spread to answer an argument that overhead recovery is '
                                       'excessive relative to peers.',
                             'example': 'Our negotiated indirect cost rate is recorded with its approval '
                                        'date and compared to the practitioner benchmark, where the '
                                        "average around the United States is 25% and the client's rate was "
                                        '17% [Supreme Court of the United States — hQ1QR88yrug @ '
                                        '01:17:29]. Counsel used that spread to argue the bank was not '
                                        'being broken by overhead recovery, and we hold the same '
                                        'comparison ready in writing.'},
                            {'name': 'nonbeneficiary_share_documentation',
                             'type': 'textarea',
                             'prompt': 'Document precisely who among your users is not a program '
                                       'beneficiary, with counts and the percentage of total users. '
                                       'Describe the record source you will produce if the agency '
                                       'challenges your beneficiary and non-beneficiary allocation.',
                             'example': 'We count non-beneficiary users from registration records and '
                                        'report them as a share of total users, following the practice of '
                                        'documenting the non-beneficiary share precisely, where one tribe '
                                        'served only its own program employees, less than 3% of the total '
                                        'number of users [Supreme Court of the United States — hQ1QR88yrug '
                                        '@ 00:40:10]. Our source is the registration extract, retained '
                                        'with the claim file.'},
                            {'name': 'sized_claim_number_by_element',
                             'type': 'textarea',
                             'prompt': 'Record a specific dollar figure and the covered period for each '
                                       'element of your claim, with the calculation behind it. State who '
                                       'in your organization can recite these figures from memory in a '
                                       'hearing or negotiation session.',
                             'example': 'Each element carries a figure, a period, and a worksheet '
                                        'reference. The sizing discipline comes from counsel who sized his '
                                        "client's actual recovery at $1 million a year for three years "
                                        'against three-year recurring, renegotiable contracts [The High '
                                        'Court Report — RRmfO6f9q9M @ 01:14:17], and from the warning that '
                                        'We do not have a number is the answer that invites the '
                                        "government's figures instead [The High Court Report — RRmfO6f9q9M "
                                        '@ 01:20:17].'},
                            {'name': 'exposure_ratio_context_for_leadership',
                             'type': 'textarea',
                             'prompt': 'Brief your council or board on the program-wide context in which '
                                       'your claim sits, including the baseline obligation and total '
                                       'funding figures practitioners cited, and the nationwide exposure '
                                       'estimate the government advanced. Note which figure was attacked '
                                       'as unsourced.',
                             'example': 'Our briefing memo states that government counsel framed about 1 '
                                        'billion per year in contract support cost obligation against '
                                        'total funding of 8 billion per year and stressed the funding is '
                                        'discretionary under government-wide caps [Supreme Court of the '
                                        'United States — hQ1QR88yrug @ 00:26:03], and that tribal counsel '
                                        'attacked the about $800 million to $2 billion per year nationwide '
                                        'estimate as unsourced [Daniel Meeks — BqrvYRRu3Cs @ 00:11:02].'},
                            {'name': 'lookback_reserve_and_limitations_period',
                             'type': 'textarea',
                             'prompt': 'Build your reserve across the full lookback period rather than the '
                                       'current year alone. State the limitations period you are reserving '
                                       'against, which prior years remain open, and who recalculates the '
                                       'reserve each closing cycle.',
                             'example': 'Our reserve covers all open prior years, not just the forward '
                                        'estimate, because the forward-looking estimate excludes '
                                        'retrospective judgments carrying a six-year statute of '
                                        'limitations [Daniel Meeks — BqrvYRRu3Cs @ 01:24:49]. Our '
                                        'controller recalculates each closing cycle and reports the '
                                        'open-year schedule to the finance committee with the supporting '
                                        'claim file attached.'},
                            {'name': 'funding_character_and_grant_distinction',
                             'type': 'textarea',
                             'prompt': 'State in writing how your organization characterizes '
                                       'self-determination funding in internal policy and external '
                                       'correspondence. Explain why that characterization matters for how '
                                       'your finance team administers, reports, and defends the money.',
                             'example': 'Our policy manual states that self-determination funding is not '
                                        'grant funding, echoing the practitioner emphasis that '
                                        'self-determination funding is not grant funding [ABA Section of '
                                        'Civil Rights and Social Justice — 3sssA5Vgd7M @ 01:12:35]. We '
                                        'therefore do not administer it on a grant-reporting calendar, and '
                                        'our correspondence with the agency uses contract and compact '
                                        'language consistently rather than award language.'}],
                 'completion_gate': 'This worksheet is complete only when every claim element carries a '
                                    'dollar figure and a covered period, your enumerated program list is '
                                    'transcribed with its page reference and your non-enumerated services '
                                    'are listed separately, your construction cost pre-deduction schedule '
                                    'is prepared, your indirect cost rate is stated against the benchmark '
                                    "where the average around the United States is 25% and one client's "
                                    'rate was 17% [Supreme Court of the United States — hQ1QR88yrug @ '
                                    '01:17:29], your non-beneficiary share is documented with counts, and '
                                    'your reserve covers the full lookback period against the six-year '
                                    'statute of limitations [Daniel Meeks — BqrvYRRu3Cs @ 01:24:49]. A '
                                    'named officer must be able to recite the claim figures without '
                                    'notes.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Four Walls, Encounter Capture, and the 100% FMAP Build: Rate Mechanics and '
                          'Outside-Setting Documentation',
                 'purpose': 'Convert the four walls constraint into an encounter capture plan, using the '
                            'published outpatient all-inclusive rate of $667 in the lower 48 states and '
                            '$961 for Alaska, the grace period currently scheduled to end on February 11, '
                            '2025, the requirement that the beneficiary would have to be AI/AN to get that '
                            '100% FMAP, and the reported net income swing from three point five now up to '
                            'about eight point five million after an encounter-capture redesign.',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ['Begin by testing whether the rule reaches you at all. Practitioners '
                                  'were told plainly that even if you think this does not apply to you, if '
                                  'you are getting the all-inclusive rate for any services provided '
                                  'outside of your four walls, it does apply to you.',
                                  'Anchor the federal match claim to the beneficiary, not the service. To '
                                  'get that 100% FMAP, the beneficiary would have to be AI/AN, and that '
                                  'qualification is determined by IHS or tribal 638 facilities rather than '
                                  'by any outside provider.',
                                  'Document the physical setting of every outside encounter. Practitioners '
                                  'were told that services delivered in a school office were unbillable '
                                  'while a van or motor home counted as inside the four walls, so the '
                                  'setting description must be recorded contemporaneously.',
                                  'Map every overlapping time-based code before go-live, so one staff '
                                  'member does not bill the same clinical time another staff member '
                                  'already billed. The warning given was to be careful of this '
                                  'never-ending double billing.',
                                  'Size your affected population with one multiplication rather than a '
                                  'study. Take your clinic enrollment number and multiply by 0.129, or '
                                  'round up to 0.13, for a rough estimate of how many American Indian and '
                                  'Alaska Native patients are affected.'],
                 'fields': [{'name': 'four_walls_applicability_test',
                             'type': 'textarea',
                             'prompt': 'List every service you currently bill at the all-inclusive rate '
                                       'that is delivered anywhere other than inside your clinic walls. '
                                       'State for each whether the four walls policy reaches it, and name '
                                       'the staff member who signed off on the determination.',
                             'example': 'We inventoried home visits, school-based behavioral health, and '
                                        'mobile dental. Our compliance officer signed each determination. '
                                        'The applicability rule given to tribes was blunt: even if you '
                                        'think this does not apply to you, if you are getting the AIR for '
                                        'any services that are provided outside of your four walls, it '
                                        'does apply to you [CMSHHSgov — 9FQkPrb2MeY @ 00:23:54]. Three '
                                        'service lines are in scope.'},
                            {'name': 'grace_period_and_exception_tracking',
                             'type': 'textarea',
                             'prompt': 'Record the grace period end date you are operating against, how it '
                                       'was established, and which proposed exceptions your facility would '
                                       'qualify under. Identify who monitors subsequent bulletins and '
                                       'where the current status is posted internally.',
                             'example': 'We operate against a grace period currently scheduled to end on '
                                        'February 11, 2025 [CMSHHSgov — EjzYK_GEi4Y @ 00:05:56], '
                                        'established through successive bulletins. We would qualify under '
                                        'the proposed mandatory exception for IHS and tribal clinics, and '
                                        'we also track the optional behavioral health and rural '
                                        'exceptions. Our policy analyst monitors bulletins and posts '
                                        'status to the compliance board monthly.'},
                            {'name': 'all_inclusive_rate_baseline',
                             'type': 'text',
                             'prompt': 'State the published outpatient all-inclusive rate figure your '
                                       'facility bills, identify whether you fall under the lower 48 or '
                                       'Alaska figure, and name where your finance team stores the '
                                       'published rate notice for reference during disputes.',
                             'example': 'We bill under the lower 48 figure. The published rates cited to '
                                        'tribes were that for calendar year 2024, the outpatient '
                                        'all-inclusive rate, or AIR, is $667 in the lower 48 states and '
                                        '$961 for Alaska [CMSHHSgov — aLM9LiXELZ0 @ 00:05:02]. Our revenue '
                                        'cycle director stores the published notice in the rate binder and '
                                        'attaches it to every underpayment appeal we file.'},
                            {'name': 'ai_an_beneficiary_qualification_control',
                             'type': 'textarea',
                             'prompt': 'Describe the control that confirms AI/AN beneficiary status before '
                                       'any claim is submitted expecting the enhanced federal match. Name '
                                       'the system field, who verifies it, and what happens when the '
                                       'status field is blank at checkout.',
                             'example': 'Registration verifies and records beneficiary status, and claims '
                                        'with a blank field are held rather than released. The rule stated '
                                        'to tribes is that to get that 100% FMAP, the beneficiary would '
                                        'have to be AI/AN [CMSHHSgov — EjzYK_GEi4Y @ 00:28:10], and '
                                        'qualification is determined by IHS or tribal 638 facilities, so '
                                        'not any outside provider is able to provide and get reimbursed '
                                        '[CMSHHSgov — 3KtzX7izRhU @ 00:58:11].'},
                            {'name': 'encounter_capture_redesign_plan',
                             'type': 'textarea',
                             'prompt': 'Describe how you will rebuild visit capture around the encounter '
                                       'rate rather than around code level. Name the baseline net income '
                                       'figure you are starting from and the owner of each workflow change '
                                       'you intend to make.',
                             'example': 'We rebuilt scheduling, check-in, and provider sign-off around the '
                                        'encounter as the unit of revenue, with the clinic administrator '
                                        'owning each step. The reference outcome reported by a technical '
                                        'assistance consultant was a tribal health system moving net '
                                        'income from the health care setting from three point five now up '
                                        'to about eight point five million after rebuilding visit capture '
                                        'around the encounter rate [Innovations Institute TA Network — '
                                        'dEjv4fSwGgc @ 00:39:48].'},
                            {'name': 'encounters_per_day_policy',
                             'type': 'textarea',
                             'prompt': 'State how many separate encounters per day your state currently '
                                       'recognizes, what change you are seeking, and which diagnoses or '
                                       'service types would support a separate same-day encounter. Cite '
                                       'the practitioner example you are modeling on.',
                             'example': 'Our state recognizes a limited same-day count and we are pursuing '
                                        'expansion with the state agency. The mechanics taught to tribes '
                                        'included an all-inclusive rate per encounter per diagnosis per '
                                        'day, with Washington moving from two encounters a day to five '
                                        '[Innovations Institute TA Network — dEjv4fSwGgc @ 00:25:05]. We '
                                        'are documenting medical, behavioral, and dental as distinct '
                                        'encounter types.'},
                            {'name': 'outside_setting_documentation_standard',
                             'type': 'textarea',
                             'prompt': 'Write the documentation standard your clinicians must meet '
                                       'describing the physical setting of every encounter delivered away '
                                       'from the main facility. Specify which settings you have confirmed '
                                       'billable and which you have confirmed unbillable.',
                             'example': 'Clinicians must record the physical setting in the note, not just '
                                        'the address. Our confirmed guidance came from the answer that '
                                        'services delivered in a school office were unbillable while a van '
                                        'or motor home counted as inside the four walls [Innovations '
                                        'Institute TA Network — dEjv4fSwGgc @ 00:31:02]. We therefore '
                                        'moved school-based visits into our mobile unit parked onsite and '
                                        'retained photographs of the configuration.'},
                            {'name': 'outside_provider_contract_spread_model',
                             'type': 'textarea',
                             'prompt': 'If you contract an outside provider to deliver a service you bill '
                                       'at the all-inclusive rate, document the contracted rate, who holds '
                                       'the billing relationship, and your written basis for retaining the '
                                       'difference between the two amounts.',
                             'example': 'We contract the service and bill the all-inclusive rate '
                                        'ourselves, retaining the difference as program funding. The '
                                        'mechanic taught to tribes was contracting an outside provider at '
                                        '$50 per visit while billing the AIR and keeping the spread, with '
                                        'the answer given as you will bill the AIR and yes, the rest of '
                                        'the money is yours [CMSHHSgov — 9FQkPrb2MeY @ 00:36:29]. Our '
                                        'contract names the billing party explicitly.'},
                            {'name': 'double_billing_code_map',
                             'type': 'textarea',
                             'prompt': 'Map every time-based code your staff can bill against the same '
                                       'clinical minutes, and state the rule that prevents two staff '
                                       'members from billing the same time separately. Name the person who '
                                       'approves the map before go-live.',
                             'example': 'Our coding lead built a grid of overlapping time-based codes by '
                                        'staff role and locked the conflicting pairs in the claim scrubber '
                                        'before go-live. The caution given to teams was to be careful of '
                                        'this never-ending double billing when another staff member bills '
                                        'the same clinical time separately [CMSHHSgov — vSD_CrOnzjs @ '
                                        '00:44:27]. The compliance committee approved the map in writing.'},
                            {'name': 'affected_population_sizing_and_outreach',
                             'type': 'textarea',
                             'prompt': 'Size the number of American Indian and Alaska Native patients '
                                       'affected in your service area using the multiplication rule '
                                       'practitioners taught, then describe the low-cost outreach channel '
                                       'you will use instead of a full mailing.',
                             'example': 'We took our clinic enrollment number and multiplied by 0.129, '
                                        'rounding up to 0.13 for a rough estimate of how many American '
                                        'Indian and Alaska Native patients might be affected [National '
                                        'Indian Health Board — T0z5RViHr8Q @ 00:42:43]. Rather than price '
                                        'a full mailing, we added a few sentences onto mail already going '
                                        'out, as one service unit coordinator did after calling a full '
                                        'mailing a lot of work and a lot of postage [National Indian '
                                        'Health Board — T0z5RViHr8Q @ 01:13:42].'}],
                 'completion_gate': 'This worksheet is complete only when your out-of-walls service '
                                    'inventory is signed by a named compliance owner, your grace period '
                                    'tracking records the date currently scheduled as February 11, 2025 '
                                    '[CMSHHSgov — EjzYK_GEi4Y @ 00:05:56], your rate binder holds the '
                                    'published figures of $667 in the lower 48 states and $961 for Alaska '
                                    '[CMSHHSgov — aLM9LiXELZ0 @ 00:05:02], your claims are held when the '
                                    'AI/AN beneficiary field is blank because the beneficiary would have '
                                    'to be AI/AN to get that 100% FMAP [CMSHHSgov — EjzYK_GEi4Y @ '
                                    '00:28:10], your overlapping time-based code map is approved in '
                                    'writing before go-live, and your affected population estimate is '
                                    'calculated by multiplying clinic enrollment by 0.129 or 0.13 '
                                    '[National Indian Health Board — T0z5RViHr8Q @ 00:42:43].'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'Rebate Model Exposure, Duplicate Discount Controls, and Audit-Ready '
                          'Documentation',
                 'purpose': 'Convert the rebate-model transition and HRSA audit discipline into a written '
                            'operating file for your tribal covered entity. You will size the cash float '
                            'created by buying at WAC, name the owner of the weekly manual reversal '
                            'report, build the carve-in and carve-out lists, and rehearse the audit so the '
                            'sample of between 65 and 70 claims lands against documentation that already '
                            'exists. Practitioners in the digest describe a $34,320 annual compliance '
                            'estimate, a 45 day submission window, a 5% denial threshold, and 15 to 20% of '
                            'audited entities carrying duplicate discount findings since 2015. Each field '
                            'below forces one decision, one named owner, and one citation back to the '
                            'practitioner who taught it.',
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Work the fields in order; the rebate-float math in field one sets the '
                                  'cash constraint every later field has to respect.',
                                  'Write a named human owner and a named cadence into every control you '
                                  'describe, because the digest treats the weekly manual report and the '
                                  'reversal as a named job.',
                                  'Pull your own purchase and utilization data before answering: run the '
                                  'historical purchase account tool and the twelve month wholesaler '
                                  'purchase order history first.',
                                  'Use only figures you can trace to the cited practitioner window, and '
                                  'mark any number you cannot yet trace as unknown rather than estimating '
                                  'it.',
                                  'Close the worksheet by scheduling the dry run audit and the quarterly '
                                  'Medicaid exclusion file review on your actual calendar with dates and '
                                  'attendees.'],
                 'fields': [{'name': 'rebate_float_exposure',
                             'type': 'textarea',
                             'prompt': 'Calculate the working capital your entity must front if the rebate '
                                       'model replaces upfront 340B pricing on your top purchased drugs. '
                                       'State the WAC outlay, the expected rebate, the wait, and which '
                                       'reserve account absorbs denied claims before any reimbursement '
                                       'arrives.',
                             'example': 'Our top twenty NDCs would require fronting cash at WAC and '
                                        'waiting for a check. We budget for rejection because '
                                        'practitioners report up to 10% or more of those claims being '
                                        'denied and the cash was already fronted at WAC [PharmaForce — '
                                        'kGjQsQtwaho @ 00:14:27]. HRSA estimates covered entities will '
                                        'spend annually $34,320 to operate the model, which our CFO treats '
                                        'as a floor, not a ceiling [PharmaForce — kGjQsQtwaho @ '
                                        '00:11:00].'},
                            {'name': 'submission_window_owner',
                             'type': 'text',
                             'prompt': 'Name the person and backup accountable for submitting rebate '
                                       'claims inside the pilot window, and state the internal deadline '
                                       'you set ahead of the external one so nothing written before your '
                                       'start date is forfeited by a missed filing.',
                             'example': 'Our pharmacy revenue analyst owns submission with the compliance '
                                        'director as backup. Entities have 45 days to submit these claims '
                                        'to receive the rebate, and a covered entity that starts on '
                                        'February 20 forfeits everything written before it, so we set an '
                                        'internal cutoff well inside that window and log every submission '
                                        'date [DiversifyRx | Dr. Lisa Faast - The Pharmacy Badass — '
                                        'EY5ev5GBroI @ 00:19:08].'},
                            {'name': 'mfp_overlap_control',
                             'type': 'textarea',
                             'prompt': 'Describe the manual control that prevents a 340B claim from also '
                                       'generating a Maximum Fair Price rebate. Name the report, the run '
                                       'cadence, the reversal step, and the staff member who signs off '
                                       'that the reversal actually posted each cycle.',
                             'example': 'There is currently no automated mechanism to flag 340B status to '
                                        'prevent the MFP rebates, so the weekly manual report and the '
                                        "reversal have to exist as a named job [Katy's 340B Compass — "
                                        'LO-OebLQGKs @ 00:26:56]. Our analyst runs it each Monday and the '
                                        'pharmacy director signs the reversal log. Reimbursement on '
                                        "MFP-priced drugs ran about 60% lower after January 1st [Katy's "
                                        '340B Compass — LO-OebLQGKs @ 00:11:44].'},
                            {'name': 'clawback_reserve',
                             'type': 'textarea',
                             'prompt': 'Document how you will account for manufacturer clawbacks on '
                                       'rebates they deem overpaid, including which general ledger line '
                                       'absorbs the netting, who reconciles it, and how you dispute a '
                                       'deduction you believe was taken in error.',
                             'example': 'Practitioners describe the netting plainly: if your next rebate '
                                        'on that NDC is $300, they will only send you 100 because they '
                                        'deducted the 200 that they quote overpaid you [DiversifyRx | Dr. '
                                        'Lisa Faast - The Pharmacy Badass — EY5ev5GBroI @ 00:11:05]. We '
                                        'hold a rebate receivable contra account, reconcile monthly, and '
                                        'keep remittance detail per NDC so any disputed deduction has a '
                                        'paper trail ready.'},
                            {'name': 'ndc_rationalization',
                             'type': 'textarea',
                             'prompt': 'Record the result of pulling your wholesaler purchase order '
                                       'history, requesting the 340B price paid versus WAC cost, and '
                                       'cross-referencing to units. List which NDCs carry the benefit and '
                                       'which ones were actually losing the entity money.',
                             'example': 'We pulled a wholesaler purchase order history for the past 12 '
                                        'months and cross-referenced price paid to units. Michael Gonzalez '
                                        'cut health centers from 150 NDCs to 20 that provide most of the '
                                        '340B benefit and exposed NDCs where the entity was losing money '
                                        '[FQHC 340B — f0rwQqc8qzg @ 00:03:03]. Our draft short list '
                                        'mirrors that exercise and goes to the pharmacy and finance '
                                        'committee for sign-off.'},
                            {'name': 'carve_in_formulary',
                             'type': 'textarea',
                             'prompt': 'Build your clinic-administered carve-in starting list and explain '
                                       'the trackability logic behind it. State who maintains the list, '
                                       'how often it is pared down, and how the Medicaid decision '
                                       'interacts with your fee-for-service billing status.',
                             'example': 'We start the clinic-administered carve-in list with J-code '
                                        'injectables because they are trackable and reportable, then pare '
                                        'down; the common formulary is LARCs, long-acting injectable '
                                        'antipsychotics, HIV treatment and prevention, and substance use '
                                        'treatment drugs [FQHC 340B — sPHigZVKP0M @ 00:09:24]. If your '
                                        'entity chooses to use 34B drugs for Medicaid fee for service '
                                        'patients, you must carve in [FQHC 340B — zUF7U5khw-A @ '
                                        '00:01:15].'},
                            {'name': 'duplicate_discount_automation',
                             'type': 'textarea',
                             'prompt': 'State whether you will run duplicate discount prevention manually '
                                       'or automate it, justify the choice against your staffing, and give '
                                       'the implementation timeline you are committing to with the '
                                       'practitioner evidence behind that estimate.',
                             'example': 'We begin manual with a documented automation roadmap, because '
                                        'practitioners split on manual versus automated controls and one '
                                        'reported nine months to automate a single entity [340B Health — '
                                        'x3UKobRcuBU @ 00:20:27]. The urgency is the audit record: '
                                        'duplicate discount findings have hit 15 to 20% of HRSA-audited '
                                        'entities since 2015, which is why the covered entity owns the '
                                        'control [340B Health — x3UKobRcuBU @ 00:14:11].'},
                            {'name': 'purchasing_account_inventory',
                             'type': 'textarea',
                             'prompt': 'List every 340B purchasing account tied to your entity, including '
                                       'clinic accounts leadership may not know exist, and describe the '
                                       'tool run and the confirmation step proving utilizations are '
                                       'consistent with purchases before an auditor asks.',
                             'example': 'We ran a historical purchase account report to surface every '
                                        'order placed on 340B clinic accounts leadership did not know '
                                        'existed, then confirmed utilizations are consistent with '
                                        'purchases; the free Apexus tool exists so you are not surprised '
                                        'in a HRSA audit [FQHC 340B — f0rwQqc8qzg @ 00:05:37]. '
                                        'Practitioners warn there is always at least one account that '
                                        'whoever runs 340B does not know exist [FQHC 340B — TbE-09D_Dn8 @ '
                                        '00:00:59].'},
                            {'name': 'audit_dry_run_plan',
                             'type': 'textarea',
                             'prompt': 'Schedule your dress rehearsal audit. Name the internal or external '
                                       'auditor, the sample size you will pull, the portal folder '
                                       'structure you mirror year-round, and the owner assigned to each '
                                       'data request list item before deadline pressure arrives.',
                             'example': 'We run dry runs or test runs of the audit ahead of time using '
                                        'internal processes and strategy or external auditors [340B Health '
                                        '— nSd7oJvXjCg @ 00:13:37]. Our rehearsal pulls a sample of '
                                        'between 65 and 70 claims divided across universes, matching the '
                                        'real selection [RxTrail — r-AJBBdKCBo @ 00:36:25]. We mirror the '
                                        "auditor's portal folder structure year-round with a named owner "
                                        'per data request item [RxTrail — r-AJBBdKCBo @ 00:28:29].'},
                            {'name': 'audit_day_protocol',
                             'type': 'textarea',
                             'prompt': 'Write the rules your team follows on audit day, covering how hard '
                                       'questions get answered, who takes notes on suspected findings, and '
                                       'how long you expect to wait for written findings while root cause '
                                       'work proceeds without them.',
                             'example': 'Nobody answers cold. It is better to say let me look into this '
                                        'and get back to you versus giving an answer right on the spot, '
                                        'coming back after a break instead [340B Pulse by NorthArc Health '
                                        '— OnyP4cWaVHw @ 00:10:27]. Our coordinator takes notes on every '
                                        'suspected finding during audit day, because it could be 6 months, '
                                        'maybe even a year before you get your findings back [FQHC 340B — '
                                        'TbE-09D_Dn8 @ 00:05:53].'}],
                 'completion_gate': 'This worksheet is complete when all ten fields carry a named owner '
                                    'and a cited source, the historical purchase account inventory is '
                                    'attached, the weekly MFP reversal report exists as a named job on a '
                                    'real calendar, the clinic-administered carve-in list is signed by '
                                    'pharmacy and finance, the Medicaid exclusion file billing numbers are '
                                    'set for quarterly review, all 340B claims back to program start are '
                                    'downloaded and stored centrally against any administrator transition, '
                                    'and your dry run audit is scheduled with an assigned auditor and a '
                                    'sample of between 65 and 70 claims.'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Encounter Rate Service Lines: Clinic Pharmacy, Care Management, and Behavioral '
                          'Health Capture',
                 'purpose': 'Build the revenue architecture that sits on top of the encounter. This '
                            'worksheet makes you choose the service lines you will stand up, forecast the '
                            'cash each one actually yields rather than the posted rate, and prove the '
                            'billing plumbing works before go-live. Practitioners teach multiplying the '
                            'all-inclusive rate by 78.4% to forecast Medicare, driving employee script '
                            'capture from less than 30% to over 85% with a co-pay waiver, absorbing a '
                            'bundled care-management rate cut to $54, waiting 6 to 9 months on pharmacy '
                            'licensure, and billing peer support at $15 per 15 minutes. Every field ends '
                            'in a tested workflow, not an intention.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ['Answer each field with your own forecast numbers alongside the cited '
                                  'practitioner figure, keeping the two clearly separated.',
                                  'Test every new billing path on five line items before you push volume, '
                                  'and record the test result inside the field.',
                                  'Name the pharmacy side and the medical billing side owner for any '
                                  'injectable or clinic-administered drug you plan to launch.',
                                  'Match every billing guide and fee schedule reference to the service '
                                  'date span you are billing, not the current publication.',
                                  'Finish by listing which single service line you launch first and what '
                                  'evidence in your own data justified that sequence.'],
                 'fields': [{'name': 'air_cash_forecast',
                             'type': 'textarea',
                             'prompt': 'Forecast the cash your clinic actually collects per encounter '
                                       'rather than the posted rate. Show the multiplication you used, '
                                       'name the deductible, coinsurance, and sequestration layers you '
                                       'modeled, and state who signs the forecast each budget cycle.',
                             'example': 'Our finance lead forecasts collections using the practitioner '
                                        'rule: take your all-inclusive rate, multiply it by 78.4%, and '
                                        'that is what you can expect to get paid from Medicare [Healthcare '
                                        'Business Specialists — bUlzCuAay_Q @ 00:33:39]. We layer '
                                        'deductible, coinsurance and sequestration below that line, and '
                                        'the CFO signs the forecast quarterly rather than accepting the '
                                        'posted rate as a cash number.'},
                            {'name': 'encounter_capture_redesign',
                             'type': 'textarea',
                             'prompt': 'Describe how you will rebuild visit capture around the encounter '
                                       'rate, including which visit types are currently uncounted, who '
                                       'owns the daily reconciliation, and what net income movement you '
                                       'consider a realistic target based on reported practitioner '
                                       'results.',
                             'example': "One tribal health system's net income from the health care "
                                        'setting moved from three point five now up to about eight point '
                                        'five million after it rebuilt visit capture around the encounter '
                                        'rate [Innovations Institute TA Network — dEjv4fSwGgc @ 00:39:48]. '
                                        'We start by reconciling scheduled visits against billed '
                                        'encounters daily, with the business office manager owning the '
                                        'variance list and reporting weekly to the clinic director.'},
                            {'name': 'employee_script_pilot',
                             'type': 'textarea',
                             'prompt': 'Design your pharmacy capture pilot on your own self-insured '
                                       'employee prescriptions first. State the current capture rate, the '
                                       'incentive you will test, the target rate, and the date you export '
                                       'the tactic to the full patient panel.',
                             'example': 'We prove pharmacy capture on our own self-insured employee '
                                        "scripts first, where one practitioner's capture ran less than 30% "
                                        'and a co-pay waiver initiative pushed it to over 85%, then export '
                                        'the tactic to the patient panel [FQHC 340B — abpg3Rqerac @ '
                                        '00:07:52]. Our HR director co-owns the waiver communication and '
                                        'the pharmacy manager reports capture rate monthly to the health '
                                        'board.'},
                            {'name': 'injectable_dual_billing_test',
                             'type': 'textarea',
                             'prompt': 'Document the test proving you can bill both the pharmacy side and '
                                       'the medical side for a planned clinic-administered injectable. '
                                       'Name the test claims, the payers used, the result, and the person '
                                       'who authorizes full launch after the test clears.',
                             'example': 'We confirm we can bill both the pharmacy side and medical billing '
                                        'before launching any injectable, because that gap is where the '
                                        'money was actually lost at the beginning [FQHC 340B — abpg3Rqerac '
                                        '@ 00:09:58]. We push five line items at once and test rather than '
                                        'running out and doing 500 line items at once, so claim failures '
                                        'surface cheaply [Burrows Consulting (part of VMG Health) — '
                                        'qB4RYpaaRM0 @ 00:59:18].'},
                            {'name': 'care_management_unbundling',
                             'type': 'textarea',
                             'prompt': 'State how your care-management and remote monitoring revenue '
                                       'changes under the bundled rate cut, which unbundled detail codes '
                                       'you will move to, and who in the coding team validates each code '
                                       'against documentation before the first claim goes out.',
                             'example': 'The bundled care-management rate dropped to $54, which is what '
                                        'forces clinics onto the unbundled detail codes [Burrows '
                                        'Consulting (part of VMG Health) — qB4RYpaaRM0 @ 00:22:21]. Our '
                                        'coding lead maps each detail code to documentation elements and '
                                        'we split the integration so billing triggers are isolated from '
                                        'the clinical payload, ensuring data always flows to the chart '
                                        'even if no billing event occurred [Mindbowser Inc — m1dTuBS5ORk @ '
                                        '00:04:32].'},
                            {'name': 'pharmacy_licensure_timeline',
                             'type': 'textarea',
                             'prompt': 'Lay out the sequential licensing steps for an entity-owned '
                                       'pharmacy with the window you are planning against, the state '
                                       'license step that drives the critical path, and the physical '
                                       'location decision inside your building with the reasoning.',
                             'example': 'We tell leadership to expect 6 to 9 months, driven by state '
                                        'license turnaround, because the licensing steps are strictly '
                                        'sequential [FQHC 340B — TRV1nV67ZTk @ 00:10:35]. We put the '
                                        'pharmacy front and center near the front desk, right inside the '
                                        'doors, because a pharmacist with over 13 years of experience '
                                        'warns that if it sits in the back of the building or a basement '
                                        'your patients will not even know you have it [FQHC 340B — '
                                        'TRV1nV67ZTk @ 00:00:52].'},
                            {'name': 'cost_report_visit_audit',
                             'type': 'textarea',
                             'prompt': 'Describe your audit of visit counts reported on the cost report, '
                                       'naming who recounts them, what source system is treated as '
                                       'authoritative, and the correction path if the reported counts are '
                                       'found inflated relative to actual encounters.',
                             'example': 'We audit visit counts on the cost report, because if they are '
                                        'inflated you are going to be receiving less than what you should '
                                        '[WI Office of Rural Health — Rj0-lU_jZ28 @ 00:03:13]. Our '
                                        'controller recounts from the practice management system, treats '
                                        'that extract as authoritative over manual logs, and documents '
                                        'variances with explanations before the cost report is signed and '
                                        'filed.'},
                            {'name': 'peer_support_billing_setup',
                             'type': 'textarea',
                             'prompt': 'Set up behavioral health peer support billing for your program. '
                                       'State the rate structure you are billing against, how managed care '
                                       'plans are handled relative to the state system, and who verifies '
                                       'the credential reported on each encounter.',
                             'example': 'Peer support has been billable for Indian health care providers '
                                        'for roughly 10 years at $15 per 15 minutes, or $60 per hour '
                                        '[Washington State Health Care Authority — 3Hb9jyCOd38 @ '
                                        '00:03:25], and we will build the managed care plans just like we '
                                        'build provider one [Washington State Health Care Authority — '
                                        '3Hb9jyCOd38 @ 00:00:53]. Our clinical supervisor verifies the '
                                        'highest allowable credential of the staff who actually provided '
                                        'the service.'},
                            {'name': 'service_authority_mapping',
                             'type': 'textarea',
                             'prompt': 'Map each behavioral health service you intend to bill to its state '
                                       'plan authority, the governing billing guide version, and whether '
                                       'the service appears on the annual funding agreement before anyone '
                                       'claims the encounter rate for it.',
                             'example': 'We match the billing guide version to the service date span, '
                                        "never the current publication: if you're doing billing for "
                                        'January of 2025, you want to go to that billing guide for '
                                        'January, 2025 [Washington State Health Care Authority — '
                                        'Fbo01LdFOUM @ 00:20:22]. We also flip the provider crosswalk '
                                        'first, outlined starting on page 136 with the actual crosswalk on '
                                        '137 [Washington State Health Care Authority — ag78Wjq3rCg @ '
                                        '00:19:57].'},
                            {'name': 'opportunistic_screening_workflow',
                             'type': 'textarea',
                             'prompt': 'Build the workflow that captures screenings while the patient is '
                                       'already in the building, naming the trigger visit types, the staff '
                                       'member who chases providers for orders, and how the service is '
                                       'recorded so it receives credit in your reporting.',
                             'example': 'We capture opportunistic screenings while the patient is already '
                                        'in the building, so a hand x-ray visit gets checked for mammogram '
                                        'status and low-dose CT criteria, then providers are chased for '
                                        'orders [NCUIH — RCcebp9lS74 @ 00:13:55]. Our nurse coordinator '
                                        'hard-codes the screening rather than narrating it, because if you '
                                        "just write it in your notes that you did it you're not going to "
                                        'get it credit [USET Channel — 5ShyzKkqrmU @ 01:30:43].'}],
                 'completion_gate': 'Complete this worksheet when your collections forecast uses the 78.4% '
                                    'multiplier rather than the posted all-inclusive rate, every new '
                                    'billing path has passed a five line item test with the result '
                                    'recorded, the injectable dual-billing test has cleared on both the '
                                    'pharmacy and medical sides, the employee script pilot has a baseline '
                                    'capture rate and a target documented, the entity-owned pharmacy plan '
                                    'reflects the 6 to 9 month sequential licensing window and a '
                                    'front-of-building location, cost report visit counts have been '
                                    'recounted from the authoritative system, and each behavioral health '
                                    'service is matched to its authority, its date-matched billing guide, '
                                    'and the annual funding agreement.'},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Enrollment, Credentialing, and the Revenue Cycle Engine for a Tribal MSO',
                 'purpose': 'Turn enrollment sequencing and revenue cycle automation into a dated project '
                            'plan. Practitioners here insist the base state Medicaid enrollment comes '
                            'first and managed care contracts follow, that enrollment and credentialing '
                            'are separate workstreams, and that nothing counts as billable until a payer '
                            'says yes and sets an effective date. The measured clocks in the digest '
                            'include a $79 clinic or group application fee, about 4 to six weeks of state '
                            'enrollment turnaround, follow up after about 48 hours, 45 to 60 business days '
                            'of plan credentialing, and Medicare running 60 to 90 days. On the collections '
                            'side you will build the rules engine, the IHS eligible write-off path, and '
                            'the denial economics.',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Lay every enrollment and credentialing task on a dated Gantt line with '
                                  'the owner, the submitted date, the confirmation number, and the '
                                  'effective date.',
                                  'Separate enrollment from credentialing in your tracker, since the two '
                                  'run on different clocks and different owners.',
                                  'Record the exact figures you were quoted by each payer and keep them '
                                  'beside the practitioner benchmark cited in the field.',
                                  "Before counting any provider's visits as billable, attach written "
                                  'evidence that the payer said yes and assigned an effective date.',
                                  'End the worksheet by naming which automation rules you turn on first '
                                  'and which failure you deliberately leave for a human to fix.'],
                 'fields': [{'name': 'enrollment_sequence',
                             'type': 'textarea',
                             'prompt': 'Write your enrollment sequence in order, starting with base state '
                                       'Medicaid and then managed care, and explain how geography or '
                                       'county assignment changes which plans you pursue and in what order '
                                       'your team chases each contract.',
                             'example': 'We enroll with the base state Medicaid plan first, then chase '
                                        'managed care contracts, because practitioners call base Medicaid '
                                        'the foundation and warn that some state MCOs are divided by '
                                        'county [Missouri Coalition for Oral Health — Yyp3otbmq6s @ '
                                        '00:19:17]. Under a managed care model 15 contracted health plans '
                                        'receive capitated payments and are responsible for the delivery '
                                        'of integrated health care to members [AHCCCSgov — Gi260_sG0XI @ '
                                        '00:01:22].'},
                            {'name': 'application_fee_and_waiver',
                             'type': 'text',
                             'prompt': 'Record the clinic or group application fee you owe at submission, '
                                       'when it recurs at revalidation, and whether your entity qualifies '
                                       'for a waiver because it already holds a Medicare identification '
                                       'number. Name who pays and files it.',
                             'example': 'Our enrollment specialist files and our controller pays the '
                                        'federal clinic or group application fee of $79 at submission, '
                                        'paid again at the five-year revalidation and waivable when the '
                                        'entity already holds a Medicare identification number [Missouri '
                                        'Coalition for Oral Health — Yyp3otbmq6s @ 00:09:44]. We verified '
                                        'our Medicare identification number before filing to test the '
                                        'waiver.'},
                            {'name': 'turnaround_tracker',
                             'type': 'textarea',
                             'prompt': 'Build the tracker fields and follow-up cadence for pending '
                                       'applications. State the turnaround you are planning against for '
                                       'state enrollment and for plan credentialing, and the follow-up '
                                       'interval your staff uses on every pending file.',
                             'example': 'We plan against enrollment currently taking about 4 to six weeks, '
                                        'down from a queue once at about two weeks, with offices told to '
                                        'follow up after about 48 hours [Missouri Coalition for Oral '
                                        'Health — Yyp3otbmq6s @ 00:19:17], and plan-side credentialing '
                                        'running 45 to 60 business days once a complete file reaches the '
                                        'managed care organization [Missouri Coalition for Oral Health — '
                                        'Yyp3otbmq6s @ 00:29:45].'},
                            {'name': 'portal_hygiene',
                             'type': 'textarea',
                             'prompt': 'Describe your portal and identifier hygiene routine covering '
                                       'national provider identifier records, attestation, the federal '
                                       'enrollment system, and how issued identifiers are stored so '
                                       'characters are never transcribed incorrectly by staff.',
                             'example': 'We separate enrollment from credentialing and push identifier, '
                                        'attestation and federal system hygiene before a claim goes out. '
                                        'We save often so the system issues a PIN, then copy that PIN into '
                                        'Word so a zero is never read as the letter O [Missouri Coalition '
                                        'for Oral Health — Yyp3otbmq6s @ 00:12:12]. Each plan also gets '
                                        'its own credentialing profile access explicitly [MediBillMD — '
                                        'lqeRgshbrWc @ 00:00:38].'},
                            {'name': 'billable_date_gate',
                             'type': 'textarea',
                             'prompt': 'State the written rule that stops your organization from counting '
                                       "a provider's visits as billable before an effective date exists, "
                                       'including the enrollment clocks you plan against by payer type and '
                                       'who enforces the hold on scheduling.',
                             'example': 'We confirm the payer said yes and set an effective date before '
                                        "counting a provider's visits as billable, since Medicare runs 60 "
                                        'to 90 days, Medicaid 60 to 180 and commercial payers 60 to 120 '
                                        '[Netix Medical Billing — qvunNnHJFIc @ 00:01:38]. Our enrollment '
                                        'lead calls the payer every single week until it is loaded and '
                                        'logs submission date, confirmation number, status and effective '
                                        'date [Netix Medical Billing — qvunNnHJFIc @ 00:01:19].'},
                            {'name': 'visit_verification_controls',
                             'type': 'textarea',
                             'prompt': 'Document your electronic visit verification controls, including '
                                       'how no-signal paper timesheets enter the system, how entered times '
                                       'are validated against actual start and end times, and the '
                                       'autoverification performance floor you must hold.',
                             'example': 'We confirm verification data exists for every visit we intend to '
                                        'bill, including paper timesheets from no-signal areas that still '
                                        'must be entered, because you have to have data in the system in '
                                        'order to get paid [AHCCCSgov — LZWkqqNTWdI @ 00:46:12]. We also '
                                        'hold 85% minimum autoverification monthly, since dropping below '
                                        'that 85% average ends the differential [AHCCCSgov — LZWkqqNTWdI @ '
                                        '00:19:41].'},
                            {'name': 'rules_engine_configuration',
                             'type': 'textarea',
                             'prompt': 'Specify which automation rules you turn on in your claims engine, '
                                       'which failure you intentionally leave stopping the claim for human '
                                       'repair, and the auto-resolution share you treat as the benchmark '
                                       'for your scrubbing performance.',
                             'example': 'We turn on E and M code reordering and automatic diagnosis '
                                        'reordering, and let a still-missing diagnosis stop the claim for '
                                        'a manual fix [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:10:47]. Our '
                                        'benchmark is the practitioner report that the rules engine is '
                                        'generally resolving and automatically fixing around 75% of the '
                                        'claims for an organization, leaving around 25% to touch '
                                        '[Healthcare NOW Radio — yT0H5h-3Qsc @ 00:08:39].'},
                            {'name': 'ihs_eligible_writeoff',
                             'type': 'textarea',
                             'prompt': 'Build the coverage path for patients with no third-party payer, '
                                       'naming the dummy plan, the automatic adjustment behavior, the '
                                       'attachment flag that forces staff verification, and the override '
                                       'step that releases the claim through your scrubbing engine.',
                             'example': 'We build a dummy insurance called IHS eligible that automatically '
                                        'writes off and adjusts the claim, plus a rule flagging '
                                        'IHS-eligible attachments so staff verify and override the rule to '
                                        'pass it through RCX [Healthcare NOW Radio — yT0H5h-3Qsc @ '
                                        '00:06:37]. Our registration lead owns the verification queue, '
                                        'because denials came from the wrong insurance or no insurance '
                                        'being attached [Healthcare NOW Radio — yT0H5h-3Qsc @ 00:02:46].'},
                            {'name': 'cycle_time_target',
                             'type': 'textarea',
                             'prompt': 'Set your date-of-service to claim-out target and your adjudication '
                                       'benchmark, state your current measured performance against each, '
                                       'and name the daily report and the owner that keeps the backlog '
                                       'from drifting back into timely filing danger.',
                             'example': 'Our target mirrors the tribal health operator who was previously '
                                        'months behind on timely filing and now runs 30 days from the data '
                                        'service to the time the claim goes out the door [Healthcare NOW '
                                        'Radio — yT0H5h-3Qsc @ 00:09:11]. We hold adjudication against the '
                                        'benchmark for all claims to be adjudicated by the payer between '
                                        '30 to 35 days at the latest [stalwarthealthcare — LOgSniNbVC4 @ '
                                        '00:06:49].'},
                            {'name': 'payer_mix_and_denial_economics',
                             'type': 'textarea',
                             'prompt': 'Analyze your payer mix against the rework cost of denials and '
                                       'explain which lever your leadership will pull first, using the '
                                       'reimbursement ratios and per-claim rework figures practitioners '
                                       'reported rather than internal assumptions.',
                             'example': 'Commercial contracts average 254% of Medicare while Medicaid '
                                        'comes in at like 70% of Medicare, and the payer mix is much of '
                                        'much greater importance than the revenue cycle itself '
                                        '[AHealthcareZ - Healthcare Finance Explained — R34JZgVrWYU @ '
                                        '00:03:05]. We still fix denials, since rework runs about $25 to '
                                        '$117 per claim and 15% are denied by commercial insurers even '
                                        'when pre-authorized [Modern Healthcare Finance & RCM — '
                                        '_tuqdnltINg @ 00:07:19].'}],
                 'completion_gate': 'This worksheet closes when base state Medicaid enrollment is filed '
                                    'with its fee paid and logged, every pending application carries a '
                                    'submitted date, confirmation number, status and effective date with '
                                    "weekly payer calls recorded, no provider's visits are counted as "
                                    'billable without a written effective date, visit verification data '
                                    'exists for every billable visit including paper timesheets with the '
                                    '85% monthly autoverification floor monitored, the rules engine is '
                                    'configured with named automations on and a named failure left for '
                                    'human repair, the IHS eligible write-off path is tested end to end, '
                                    'and your date-of-service to claim-out time is measured against the 30 '
                                    'day target with a daily owner.'}]}
