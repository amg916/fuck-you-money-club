from __future__ import annotations

CHAPTER_9 = {'id': 'Q9',
 'chapter_id': 'Q9',
 'chapter_number': 9,
 'question_number': 9,
 'slug': 'limitations-on-subcontracting-and-the-ostensible-subcontractor-trap',
 'question_prompt': 'How much of the work do I have to perform myself, and what makes the SBA treat my '
                    'subcontractor or partner as if it controls my company?',
 'kicker': 'Q9 / THE BIG MONEY PLAYBOOKS',
 'title': 'Limitations on Subcontracting and the Ostensible Subcontractor Trap',
 'subtitle': 'Revised limitation on subcontracting and similarly situated entities, how much work the '
             'subcontractor can do, the updated ostensible subcontractor rule, affiliation through control '
             'and minority ownership, subcontracting plan compliance for large and small contractors, dos '
             "and don'ts for teaming agreements on 8(a) contracts, prime versus subcontractor economics "
             'and spending goals, the checklist primes use to pick subs, and matching NAICS codes to size '
             'standards',
 'layout_template': 'tool_resource_directory',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one hard gate: whoever signs the contract must keep a '
                      'measured share of the money in-house. Eric Poppe and John Ford trace the shift from '
                      'a cost-based 50 percent test to a payments-based test where the prime must incur no '
                      'less than 50% of contract payments received, with general construction capped at '
                      'paying out 85% to non-similarly-situated firms. Eric Coffie and Adam Lasky put '
                      'construction at 15% self-performance and services at 50%, and Coffie walks a live '
                      '$16,000 award to a $2,400 self-performance floor. Mark Ryan maps the May 2023 '
                      'ostensible subcontractor factors; John Williams and Kimi Murakami call it the most '
                      'popular size-protest ground and kill the 51/49 shortcut. Disagreement runs on '
                      'whether 1099s, payroll swaps, and teaming language survive scrutiny. [Cherry '
                      'Bekaert — WCANKbX_DR4 @ 00:08:47] [Eric Coffie — LStLfIM3y1c @ 00:06:06] [Mark Ryan '
                      '— Oq_MG-l7pik @ 00:08:00] [PilieroMazza PLLC — X9hMDtn6_no @ 00:56:28] [Eric Coffie '
                      '— LStLfIM3y1c @ 00:26:55]',
 'key_metrics': [{'label': 'Prime self-performance floor on payments',
                  'metric': 'Prime self-performance floor on payments',
                  'value': 'no less than 50% of contract payments received',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'John Ford describing what Congress provided in the revised limitation on '
                             'subcontracting, shifting the test from cost incurred to payments received '
                             'from the government.',
                  'source': '[Cherry Bekaert — WCANKbX_DR4 @ 00:08:47]'},
                 {'label': 'General construction payout ceiling to non-similarly-situated subs',
                  'metric': 'General construction payout ceiling to non-similarly-situated subs',
                  'value': '85% of the amount paid by the government',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'John Ford reading the general construction set-aside rule SBA wrote after '
                             'the NDAA left construction percentages to the agency.',
                  'source': '[Cherry Bekaert — WCANKbX_DR4 @ 00:12:17]'},
                 {'label': 'Self-performance dollars on a live $16,000 construction award',
                  'metric': 'Self-performance dollars on a live $16,000 construction award',
                  'value': '$2,400 (15% for the prime)',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Eric Coffie walking Marie's NAICS 236220 sole-source award on screen and "
                             'converting the 15% general construction requirement into the dollars she '
                             'must keep.',
                  'source': '[Eric Coffie — LStLfIM3y1c @ 00:06:06]'},
                 {'label': 'Sub work share guidance under the updated ostensible subcontractor rule',
                  'metric': 'Sub work share guidance under the updated ostensible subcontractor rule',
                  'value': 'less than 40%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Mark Ryan listing SBA's half-dozen guidance items, including that the prime "
                             "should possess the same or more experience and the sub's work should stay "
                             'below that share.',
                  'source': '[Mark Ryan — Oq_MG-l7pik @ 00:08:00]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every speaker who touches a set-aside award starts from the same structural '
                              'fact: the government signs with exactly one company, and that company owns '
                              'the outcome no matter how the work is parceled out. FedAccess states flatly '
                              'that the government signs a contract with one prime contractor for every '
                              'contract award [FedAccess — tNbHlX9n0sE @ 00:03:03], and GovCon with Humam '
                              'sharpens it — the contract is between the government and the prime, and '
                              'there is no contract between the government and the subcontractor [GovCon '
                              'with Humam — bspoeuE9Of0 @ 00:01:20]. Still Flowing Journey reports this '
                              'from the operator seat: the government pays her company, she pays the '
                              'janitorial company, and she remains responsible to the government for '
                              'making sure the service gets delivered according to the contract [Still '
                              'Flowing Journey — sBSiWe9-6J0 @ 00:01:34]. Roger Abbott closes the loop on '
                              'risk allocation — if the subcontractor screws up, the prime contractor is '
                              'ultimately on the hook as far as the government is concerned [How To Sell '
                              'To & Win Federal Government Contracts — Rw68JYAx9Oc @ 00:54:12]. That '
                              'single-signature architecture is why the limitations on subcontracting '
                              'exist at all: without a floor on self-performance, the set-aside '
                              'designation would attach to a company that is functionally a billing '
                              'conduit.',
                              'The second point of agreement is that the floor is a measured percentage, '
                              'not a vibe, and that the measurement basis moved. Eric Poppe describes the '
                              'prior regime where the contractor must perform at least 50 percent of the '
                              'cost or services of the contract [Cherry Bekaert — WCANKbX_DR4 @ 00:04:20], '
                              'noting construction is different — the 50% rule actually drops to 15% '
                              '[Cherry Bekaert — WCANKbX_DR4 @ 00:06:17]. John Ford then explains the '
                              'congressional rewrite: prime contractors must incur no less than 50% of the '
                              'contract payments that they received from the government [Cherry Bekaert — '
                              'WCANKbX_DR4 @ 00:08:47], with general construction expressed as a ceiling — '
                              'the contractor will not pay more than 85% of the amount paid by the '
                              'government to firms that are not similarly situated [Cherry Bekaert — '
                              'WCANKbX_DR4 @ 00:12:17]. Adam Lasky gives the same numbers from memory with '
                              'candid uncertainty on the construction split, saying services set-asides '
                              'cap subcontracting at more than 50% of total value to a non-similarly '
                              'situated entity, and in construction it is 35 15 or maybe 25 15 [Eric '
                              'Coffie — E4gNE_0JT-M @ 00:20:21]. Eric Coffie teaches the operator version: '
                              'general construction 15% of work, special trade 25% [Eric Coffie — '
                              'LStLfIM3y1c @ 00:07:06].',
                              'Third, the consensus baseline prerequisite is that the percentage is '
                              'meaningless until you know the NAICS code and whether your partner is '
                              'similarly situated. FedAccess builds the dependency explicitly: size '
                              'standards are based on NAICS codes, and the size standard defines the '
                              'largest size a business can be to remain classified as a small business '
                              '[FedAccess — VdhX9Lte2lk @ 00:02:24], with office administrative services '
                              'at a $12.5 million standard [FedAccess — VdhX9Lte2lk @ 00:04:07]. Coffie '
                              'makes NAICS the first move on a live award, reading 236220 off the '
                              'signature box to route to the general construction number [Eric Coffie — '
                              'LStLfIM3y1c @ 00:07:06]. Ford adds the trap most primes miss — the size of '
                              'the subcontractor will be determined by the NAICS code assigned by the '
                              'prime to the subcontract [Cherry Bekaert — WCANKbX_DR4 @ 00:13:54]. And the '
                              'only escape hatch is matched status: Coffie states the sole exemption is '
                              'similarly situated entities, 8(a) needs 8(a), HUBZone needs HUBZone [Eric '
                              'Coffie — LStLfIM3y1c @ 00:07:06], which Abbott restates as at least 50% of '
                              'the work done by similarly situated subcontractors [How To Sell To & Win '
                              'Federal Government Contracts — Rw68JYAx9Oc @ 00:24:40].'],
               'table': {'caption': 'Self-performance floors and measurement bases as stated by the '
                                    'practitioners [Cherry Bekaert — WCANKbX_DR4 @ 00:08:47]',
                         'headers': ['Work Type / Scenario',
                                     'Stated Threshold',
                                     'Measurement Basis',
                                     'Operator Note',
                                     'Expert Source'],
                         'rows': [['Services set-aside, prior cost regime',
                                   'Contractor performs at least 50 percent',
                                   'Cost of services under the contract',
                                   'Easy to track on cost-type awards, difficult on fixed-price work',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:04:20]'],
                                  ['Construction set-aside, prior cost regime',
                                   'The 50% rule actually drops to 15%',
                                   'Cost of personnel performing the work',
                                   'Different number than services, so misreading the code sinks you',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:06:17]'],
                                  ['Revised statutory floor across set-asides',
                                   'No less than 50% of contract payments received',
                                   'Payments received from the government',
                                   'Similarly situated small subs do not count as subcontracted away',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:08:47]'],
                                  ['General construction set-aside ceiling',
                                   'Will not pay more than 85% to non-similarly-situated firms',
                                   'Amount paid by the government to the prime',
                                   'Expressed as a payout cap rather than a self-performance floor',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:12:17]'],
                                  ['Services versus construction as taught to operators',
                                   'General construction 15 percent, special trade 25 percent',
                                   'Share of work the prime itself must do',
                                   'Route off the NAICS subsector before pricing any sub',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:07:06]'],
                                  ['Attorney recollection of the splits',
                                   'Services more than 50% barred; construction 35 15 or maybe 25 15',
                                   'Total value subcontracted to a non-similarly-situated entity',
                                   'Even counsel hedges on construction, so verify per solicitation',
                                   '[Eric Coffie — E4gNE_0JT-M @ 00:20:21]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Coffie runs the mechanic live rather than abstractly. Marie holds two '
                              'sole-source awards, one at $22,000 and one at $16,000, and the question on '
                              'the table is how much work the actual prime contractor has to do [Eric '
                              'Coffie — LStLfIM3y1c @ 00:02:34]. He pulls the NAICS off the award page '
                              'near the signature box, lands on general construction, and converts: '
                              "fifteen percent for the prime, so that's twenty four hundred [Eric Coffie — "
                              'LStLfIM3y1c @ 00:06:06]. On the larger award the test flips to a payout '
                              "ceiling — he can't pay out more than 19,000, and that's how it's determined "
                              '[Eric Coffie — LStLfIM3y1c @ 00:12:30] — with the failure condition stated '
                              'as evidence: if you show that you wrote up nineteen thousand dollars to '
                              "subcontractors, more than that, then you didn't perform fifteen percent of "
                              'the work [Eric Coffie — LStLfIM3y1c @ 00:16:59]. FedAccess confirms the '
                              'same construction ceiling language, that the prime cannot pay more than 85 '
                              'percent of the amount paid by the government, excluding the cost of '
                              'materials, to subcontractors that are not similarly situated [FedAccess — '
                              'tNbHlX9n0sE @ 00:32:49], which is exactly the lever Coffie exploits next.',
                              'The restructuring tactic is to move dollars, not labor. Coffie rewrites the '
                              'subcontract to pull directly purchased materials and equipment into the '
                              "prime's scope — dumpster rental, floor stripper equipment, drywall and "
                              'studs — shifting money to his side of the ledger so the self-performance '
                              'share rises without renegotiating the crew [Eric Coffie — LStLfIM3y1c @ '
                              '00:12:30]. For a services award where hitting 50% is harder, his workaround '
                              'is payroll placement: hire employees from that landscaping company onto '
                              'your payroll using a payroll company [Eric Coffie — LStLfIM3y1c @ '
                              '00:26:55], split as twelve guys on the job, six on our payroll and six on '
                              'your payroll [Eric Coffie — LStLfIM3y1c @ 00:29:08]. He is blunt that the '
                              'shortcut everyone reaches for first is closed — you cannot pay someone as '
                              'an independent contractor and count them as an employee [Eric Coffie — '
                              'LStLfIM3y1c @ 00:26:55]. Ford independently rules the same way: work by an '
                              'independent contractor will be considered a subcontract [Cherry Bekaert — '
                              'WCANKbX_DR4 @ 00:20:05], and FedAccess repeats it — 1099s are '
                              'subcontractors, not employees [FedAccess — tNbHlX9n0sE @ 00:32:49].',
                              'On the ostensible subcontractor side, Mark Ryan supplies the May 2023 '
                              'operating checklist. The rule means the prime and sub will be treated as '
                              'one and the same in certain situations [Mark Ryan — Oq_MG-l7pik @ '
                              "00:01:41], and the carve-out he flags first is that a general contractor's "
                              'principal purpose is to supervise and oversee the construction, to manage '
                              'the contract, to manage the subs [Mark Ryan — Oq_MG-l7pik @ 00:03:52]. His '
                              'guidance items are operational: the prime should possess the same or more '
                              "experience in that area as the sub, and the sub's work should stay less "
                              'than 40% [Mark Ryan — Oq_MG-l7pik @ 00:08:00]; the prime contractor should '
                              'not refer to the prime-sub relationship as a team [Mark Ryan — Oq_MG-l7pik '
                              "@ 00:08:22]; and when hiring personnel from the incumbent contractor, don't "
                              'do it in mass, do it individually [Mark Ryan — Oq_MG-l7pik @ 00:09:06]. '
                              'Murakami and Williams add the paper discipline — SBA will ask you to fill '
                              'out an SBA form 355 disclosing any other relationship, prior work, or '
                              'assistance on the bid [PilieroMazza PLLC — g4j2WIasAQA @ 00:29:05] — and '
                              "demolish the lazy fix: simply saying we're going to do 51%, they're going "
                              'to do 49% is not enough [PilieroMazza PLLC — g4j2WIasAQA @ 00:26:00].'],
               'table': {'caption': 'Execution levers, tools, and figures the speakers actually used on '
                                    'live awards [Eric Coffie — LStLfIM3y1c @ 00:12:30]',
                         'headers': ['Lever / Tool',
                                     'Exact Mechanic',
                                     'Figure or Trigger Spoken',
                                     'Why It Moves the Needle',
                                     'Expert Source'],
                         'rows': [['Payout ceiling arithmetic on a live award',
                                   'Convert the construction percentage into a hard dollar cap on sub '
                                   'payments',
                                   "He just can't pay out more than 19,000",
                                   'Gives the prime a single number to police in accounts payable',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:12:30]'],
                                  ['Self-performance dollar floor',
                                   'Apply the general construction share to the award value before pricing '
                                   'subs',
                                   "Fifteen percent for the prime, so that's twenty four hundred",
                                   'Sets the minimum scope the prime must carve out for itself',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:06:06]'],
                                  ['Materials and equipment rescope',
                                   'Strip dumpster rental, floor stripper equipment, drywall and studs '
                                   'into prime scope',
                                   'Restructure the sub agreement to move the money to his side',
                                   'Raises the prime share without changing who swings the hammer',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:12:30]'],
                                  ['Payroll placement on services work',
                                   "Hire the sub's crew onto the prime payroll through a payroll company",
                                   'Twelve guys, six on our payroll and six on your payroll',
                                   'Converts subcontracted labor into prime employee labor',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:29:08]'],
                                  ['NAICS and size standard lookup',
                                   'Search the code, then pull the SBA table for the matching standard',
                                   'Office administrative services has a size standard of $12.5 million',
                                   'Determines which percentage and which similarly situated test applies',
                                   '[FedAccess — VdhX9Lte2lk @ 00:04:07]'],
                                  ['Ostensible subcontractor paper hygiene',
                                   'Prime letterhead, prime-led proposal, no team language, individual '
                                   'incumbent hires',
                                   'Sub work should be less than 40%',
                                   'Removes the undue reliance indicators SBA scores first',
                                   '[Mark Ryan — Oq_MG-l7pik @ 00:08:00]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Lock the Percentage Before You Price the Sub',
                           'body': 'The speakers treat the limitation on subcontracting as a pricing '
                                   'input, not a post-award reporting chore — Coffie computes the '
                                   'self-performance dollars off the award value before the subcontract is '
                                   'drafted [Eric Coffie — LStLfIM3y1c @ 00:06:06], and FedAccess insists '
                                   'on locking subs before submission [FedAccess — tNbHlX9n0sE @ '
                                   '00:20:31].',
                           'items': ['Find your subcontractors before you submit the proposal so pricing '
                                     'and resumes are already in hand [FedAccess — tNbHlX9n0sE @ '
                                     '00:20:31].',
                                     'Assign the NAICS code to each subcontract deliberately, because the '
                                     'size of the subcontractor is determined by the code the prime '
                                     'assigns [Cherry Bekaert — WCANKbX_DR4 @ 00:13:54].',
                                     'Negotiate downstream payment timing explicitly — one example is '
                                     'paying the sub within 15 days of receipt of payment from the '
                                     'government [FedAccess — tNbHlX9n0sE @ 00:22:03].',
                                     'Put the essential terms on paper in the teaming agreement — the '
                                     'price, the requirements, the work share and the delivery schedule — '
                                     'because a promise to negotiate in good faith is agreeing to agree '
                                     '[PilieroMazza PLLC — X9hMDtn6_no @ 00:31:35].']},
               'sop_steps': [{'step': 1,
                              'title': 'Pull the NAICS off the award and route to the right percentage',
                              'action': 'Read the code from the award document, then map it to general '
                                        'construction, special trade, services, or supplies before '
                                        'touching the subcontract.',
                              'detail': 'Coffie reads the code near the signature box, lands on general '
                                        'construction, and applies the number — general construction they '
                                        'must do 15 of work, construction by special trade contract is 25 '
                                        'of the work [Eric Coffie — LStLfIM3y1c @ 00:07:06].'},
                             {'step': 2,
                              'title': 'Convert the percentage into a dollar ceiling on sub payments',
                              'action': 'Translate the share into the maximum you may pay out, and manage '
                                        'that single number through accounts payable for the compliance '
                                        'period.',
                              'detail': "On the larger of Marie's two awards Coffie states the operator "
                                        "version directly — he just can't pay out more than 19,000, and "
                                        "that's how it's determined [Eric Coffie — LStLfIM3y1c @ "
                                        '00:12:30], with the measurement running on payments received from '
                                        'the government [Cherry Bekaert — WCANKbX_DR4 @ 00:08:47].'},
                             {'step': 3,
                              'title': 'Rescope materials, equipment, and labor to raise your own share',
                              'action': 'Move directly purchased materials and equipment into prime scope '
                                        'and place part of the crew on prime payroll rather than counting '
                                        '1099s.',
                              'detail': 'Coffie strips dumpster rental, floor stripper equipment, drywall '
                                        'and studs out of the sub agreement and shifts the money to his '
                                        'side [Eric Coffie — LStLfIM3y1c @ 00:12:30], then splits a '
                                        'twelve-man crew six on our payroll and six on your payroll [Eric '
                                        'Coffie — LStLfIM3y1c @ 00:29:08]; independent contractor work is '
                                        'treated as a subcontract [Cherry Bekaert — WCANKbX_DR4 @ '
                                        '00:20:05].'},
                             {'step': 4,
                              'title': 'Scrub the relationship for ostensible subcontractor indicators',
                              'action': 'Lead the proposal yourself, keep the teaming agreement on your '
                                        'letterhead, avoid team language, and hire incumbent staff one by '
                                        'one.',
                              'detail': "Ryan's checklist sets the prime as the party with the same or "
                                        "more experience and the sub's work at less than 40% [Mark Ryan — "
                                        'Oq_MG-l7pik @ 00:08:00], bars calling it a team [Mark Ryan — '
                                        'Oq_MG-l7pik @ 00:08:22], and tells you not to hire incumbent '
                                        'personnel in mass [Mark Ryan — Oq_MG-l7pik @ 00:09:06]; a 51/49 '
                                        'recital will not save you [PilieroMazza PLLC — g4j2WIasAQA @ '
                                        '00:26:00].'}]},
              {'heading': 'Section 3: Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is over whether a prime can win by managing rather than '
                              'doing. Mark Ryan reads the May 2023 clarification as permission: "a general '
                              'cont contractor is the you know their primary and vital requirement or '
                              'their principal purpose is to supervise and oversee the construction to '
                              'manage the contract to manage the subs" [Mark Ryan — Oq_MG-l7pik @ '
                              '00:03:52], and he states SBA does not expect the GC to perform a majority '
                              'of the construction itself. But he immediately closes the loophole: '
                              'limitations on subcontracting still bite, so doing 15% painting while a sub '
                              'performs the supervision and oversight fails the 15% test [Mark Ryan — '
                              'Oq_MG-l7pik @ 00:04:09]. Adam Lasky frames the same pressure point from the '
                              'affiliation side, teaching that program management is the primary and vital '
                              'work and that services set-asides cap you at "you can\'t subcontract out '
                              'more than 50% of the total value to a non-similarly situated entity" while '
                              '"In construction, I think it\'s 35 15 or maybe it\'s 25 15" [Eric Coffie — '
                              'E4gNE_0JT-M @ 00:20:21]. John Williams takes the harder line on paper '
                              'structure, warning that a bare split fails: "Um and if if you just simply '
                              'say, well, we\'re going to do 51%, they\'re going to do 49%" that is not '
                              'enough to survive the most popular size-protest ground [PilieroMazza PLLC — '
                              'g4j2WIasAQA @ 00:26:00].',
                              'Practitioners also disagree on what the compliance denominator even is. '
                              'Eric Poppe teaches the legacy cost test, where "the contractor must perform '
                              'at least 50 percent of the cost or services of the contract" and "now this '
                              "is different if it's a construction contract the 50% rule actually drops "
                              '15%" [Cherry Bekaert — WCANKbX_DR4 @ 00:04:20] [Cherry Bekaert — '
                              'WCANKbX_DR4 @ 00:06:17]. John Ford argues the payments-based rewrite is the '
                              'superior test, since Congress required primes to "incur no less than 50% of '
                              'the contract payments that they received from the government" [Cherry '
                              'Bekaert — WCANKbX_DR4 @ 00:08:47], and for general construction "the '
                              'contractor will not pay more than 85% of the amount paid by the government '
                              'to firms that are not similarly situated" [Cherry Bekaert — WCANKbX_DR4 @ '
                              '00:12:17]. Eric Coffie works the same math contract-by-contract instead of '
                              'theoretically: on a $16,000 award under 236220 he computes "fifteen percent '
                              'for the prime so that\'s twenty four hundred" [Eric Coffie — LStLfIM3y1c @ '
                              '00:06:06], and on the larger one he says the prime "just can\'t pay out '
                              'more than 19 000 and that\'s how it\'s determined right" [Eric Coffie — '
                              "LStLfIM3y1c @ 00:12:30]. Tony Franco's version is the clause-level summary, "
                              '"50% for services and supply contracts and 85% for General construction" '
                              '[PilieroMazza PLLC — X9hMDtn6_no @ 00:56:28].',
                              'The third disagreement is strategic: prime first or sub first. Curt Wilson, '
                              'after 11 years as a contracting officer and specialist for DOD, says "My '
                              'personal opinion is I say start out as a prime, at least get registered in '
                              'SAM as a prime" [Curt Wilson — UKxpKQVFu_k @ 00:02:08] [Curt Wilson — '
                              'UKxpKQVFu_k @ 00:07:05], yet concedes the disadvantage runs both ways: "A '
                              'disadvantage of being a sub is you\'re not in the game all the way" [Curt '
                              'Wilson — UKxpKQVFu_k @ 00:05:25]. Kristina Wynne argues the opposite '
                              'sequencing, defining the sub as a small business typically 0 to 5 years old '
                              'and the prime as one "usually an established business that has been around '
                              'for at least seven to eight years" [Kristina M. Wynne — 048UPtzKCfI @ '
                              '00:04:45], and she attacks the economics of the goals regime directly: '
                              '"it\'s 100 of the contract and you\'re only putting spending goals on 25 of '
                              'that contract well 75 percent of that contract still went to that prime '
                              'contractor" [Kristina M. Wynne — 048UPtzKCfI @ 00:08:06]. Humam splits it '
                              'by appetite rather than age, noting "The control level is high for the '
                              'prime contractor and it\'s low to moderate on for the subcontractor" '
                              '[GovCon with Humam — bspoeuE9Of0 @ 00:04:25], and Still Flowing Journey '
                              "reports simply building the bid off a sourced janitorial provider's pricing "
                              'to become prime [Still Flowing Journey — sBSiWe9-6J0 @ 00:00:53].'],
               'table': {'caption': 'Competing playbooks on self-performance, test basis, and '
                                    'prime-versus-sub sequencing as taught by named practitioners [Mark '
                                    'Ryan — Oq_MG-l7pik @ 00:04:09] [Cherry Bekaert — WCANKbX_DR4 @ '
                                    '00:08:47].',
                         'headers': ['Contested Question', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Can a prime win by managing work only',
                                   'GC principal purpose is to supervise and oversee the construction and '
                                   'manage subs',
                                   'Doing 15% painting while sub supervises still fails the 15% test',
                                   '[Mark Ryan — Oq_MG-l7pik @ 00:03:52]'],
                                  ['What basis measures the subcontracting limit',
                                   'Contractor must perform at least 50 percent of the cost or services',
                                   'Prime must incur no less than 50% of contract payments received',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:04:20]'],
                                  ['Is a stated work split enough paper protection',
                                   'Teaming agreement must assign discrete functions and primary vital '
                                   'work',
                                   'Saying prime does 51% and sub does 49% is simply not enough',
                                   '[PilieroMazza PLLC — g4j2WIasAQA @ 00:26:00]'],
                                  ['Should a newcomer start as prime or sub',
                                   'Start out as a prime, at least get registered in SAM as a prime',
                                   'Subcontractor is a small business typically zero to five years old',
                                   '[Curt Wilson — UKxpKQVFu_k @ 00:02:08]'],
                                  ['How is construction self-performance expressed',
                                   'General construction 15 percent, specialty trade contract 25 percent '
                                   'of work',
                                   'Construction is 35 15 or maybe it is 25 15 per the attorney',
                                   '[Eric Coffie — LStLfIM3y1c @ 00:07:06]'],
                                  ['Do set-aside spending goals favor small firms',
                                   'Primes get points for using certified subcontractors on line items',
                                   'Goals on 25 percent means 75 percent still went to the prime',
                                   '[Kristina M. Wynne — 048UPtzKCfI @ 00:08:06]']]},
               'key_metrics': [{'label': 'Services set-aside subcontracting ceiling to '
                                         'non-similarly-situated firms',
                                'metric': 'Services set-aside subcontracting ceiling to '
                                          'non-similarly-situated firms',
                                'value': '50%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Lasky states a services small business set-aside bars '
                                           'subcontracting more than 50% of total value to a non-similarly '
                                           'situated entity.',
                                'source': '[Eric Coffie — E4gNE_0JT-M @ 00:20:21]'},
                               {'label': 'General construction payment cap to non-similarly-situated firms',
                                'metric': 'General construction payment cap to non-similarly-situated '
                                          'firms',
                                'value': '85%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Ford reads the revised rule: the contractor will not pay more '
                                           'than 85% of the amount paid by the government to firms that '
                                           'are not similarly situated.',
                                'source': '[Cherry Bekaert — WCANKbX_DR4 @ 00:12:17]'},
                               {'label': 'Prime self-performance dollars on a 236220 award of $16,000',
                                'metric': 'Prime self-performance dollars on a 236220 award of $16,000',
                                'value': '$2,400',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Coffie computes fifteen percent for the prime live on Marie's "
                                           'general construction sole-source award.',
                                'source': '[Eric Coffie — LStLfIM3y1c @ 00:06:06]'}]},
              {'heading': 'Section 4: Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The traps practitioners actually hit start with reliance, not paperwork. '
                              'Williams warns to expect a protest the moment your sub is the incumbent, '
                              'and that SBA will demand tax returns, financial statements and "an SBA form '
                              '355 where you disclose any other relationship, prior work, assistance on '
                              'the bid, etc." [PilieroMazza PLLC — g4j2WIasAQA @ 00:29:05]. He also kills '
                              'the common belief that the incumbent-personnel executive order shields a '
                              'wholesale transfer: "while giving a first right of refusal to certain '
                              "incumbent personnel is required, you're not required to hire management "
                              'personnel" [PilieroMazza PLLC — g4j2WIasAQA @ 00:34:17]. Mark Ryan\'s '
                              'fourth unusual-reliance factor is the one that catches new 8(a) firms — '
                              '"the prime contractor lacks the relevant experience and has to rely on the '
                              'subcontractor\'s experience to win the contract" [Mark Ryan — Oq_MG-l7pik @ '
                              '00:06:15] — and his fix list includes keeping the teaming agreement on the '
                              'prime\'s letterhead, that "the prime should possess the same or more '
                              'experience in that area as the sub" [Mark Ryan — Oq_MG-l7pik @ 00:08:00], '
                              'and the blunt vocabulary rule: "finally the prime contractor should not '
                              "refer to the prime sub relationship as a team shouldn't be using that "
                              'term" [Mark Ryan — Oq_MG-l7pik @ 00:08:22]. Lasky adds the enforcement '
                              'asymmetry — you can run years without getting caught, but penalties are '
                              'dramatic [Eric Coffie — E4gNE_0JT-M @ 00:07:32].',
                              'Affiliation failures are structural and often invisible until protest. '
                              'Stephen Koepfer reports the GCR appeal where "office of hearing appeals '
                              'confirmed that where a company has no owner of fifty percent or more a '
                              'minority or maybe presume to control that company for purposes of '
                              'determining affiliation even with an ownership level one in this case '
                              'barely exceeding four percent" [Koprince McCall Pottroff LLC — bTPnTwpEzzQ '
                              '@ 00:00:38], and the rebuttal door is narrow: "oh ha wrote that the only '
                              'way to rebut the presumption of control is by showing in some other party '
                              'controls and coming" [Koprince McCall Pottroff LLC — bTPnTwpEzzQ @ '
                              '00:03:55]. Williams sets the economic-dependence line at "about 70% or more '
                              'as a matter of law is economic dependence" and flags that JV partners "can '
                              'also be deemed affiliated for all purposes if the JV is awarded more than '
                              'three contracts in a two-year period" [PilieroMazza PLLC — g4j2WIasAQA @ '
                              "00:14:27] [PilieroMazza PLLC — g4j2WIasAQA @ 00:16:21]. Lasky's recurring "
                              'construction error is the same one: forming a new entity for federal work '
                              'does not separate your size, and "The affiliation most basic concept is '
                              'where one uh where a one party or a third party has the has control or '
                              'ability to control two different en- entities" [Eric Coffie — E4gNE_0JT-M @ '
                              '00:07:32].',
                              'The cash and counting traps are where deals die quietly. Roger Abbott '
                              'prices the prime path on a $2 million services task order at "about $80,000 '
                              'a month," paid in 70 to 80 days, so "the upfront cost for the prime '
                              'contract is about 14% of the of the value of the $2 million contract" [How '
                              'To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc @ 00:13:59] '
                              '[How To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc @ '
                              '00:17:47], and he reminds operators that "If the subcontractor screws up, '
                              'the prime contractor is ultimately on the hook as far as the government is '
                              'concerned" [How To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc '
                              '@ 00:54:12]. Still Flowing Journey confirms that lived reality: "And yes, '
                              'I\'ve already had to fire a subcontractor" [Still Flowing Journey — '
                              'sBSiWe9-6J0 @ 00:02:14]. Ford\'s counting trap is the 1099 — "work by an '
                              'independent contractor will be considered a subcontract" [Cherry Bekaert — '
                              'WCANKbX_DR4 @ 00:20:05] — and FedAccess warns markups get "cut the markup '
                              'down to zero in order to win the contract" [FedAccess — tNbHlX9n0sE @ '
                              '00:27:12].'],
               'table': {'caption': 'Firsthand failure modes, who reported them, and the countermeasure '
                                    'the speaker actually taught [Mark Ryan — Oq_MG-l7pik @ 00:09:06] [How '
                                    'To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc @ '
                                    '00:17:47].',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Countermeasure Taught',
                                     'Expert Source'],
                         'rows': [['Hiring the incumbent workforce all at once',
                                   'Wholesale workforce and management transfer signals unusual reliance',
                                   'Hire personnel from the incumbent individually, not in mass',
                                   '[Mark Ryan — Oq_MG-l7pik @ 00:09:06]'],
                                  ['Minority owner deemed to control the concern',
                                   'No owner holds fifty percent or more among roughly twenty owners',
                                   'Rebut only by showing some other party actually controls',
                                   '[Koprince McCall Pottroff LLC — bTPnTwpEzzQ @ 00:03:55]'],
                                  ['Treating 1099 labor as self-performed headcount',
                                   'Work by an independent contractor is considered a subcontract',
                                   "Put the sub's workers on your payroll through a payroll company",
                                   '[Eric Coffie — LStLfIM3y1c @ 00:26:55]'],
                                  ['Underfunding the prime cash position',
                                   'Upfront cost runs about 14% of the two million dollar contract value',
                                   'Fund two to two and a half months of payroll plus sub cushion',
                                   '[How To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc @ '
                                   '00:17:47]'],
                                  ['Assuming the sub carries the blame',
                                   'Prime stays on the hook with the government for sub errors',
                                   'Stay responsible for delivery and be ready to fire the sub',
                                   '[Still Flowing Journey — sBSiWe9-6J0 @ 00:01:34]'],
                                  ['Misreading sub size under the wrong code',
                                   'Size of the subcontractor set by the code the prime assigns',
                                   'Verify hubzone status in SBA Dynamic Small Business Search',
                                   '[Cherry Bekaert — WCANKbX_DR4 @ 00:13:54]']]},
               'key_metrics': [{'label': 'Economic dependence threshold treated as affiliation as a matter '
                                         'of law',
                                'metric': 'Economic dependence threshold treated as affiliation as a '
                                          'matter of law',
                                'value': '70% or more',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Williams gives the SBA economic dependence line applied on the '
                                           'subcontractor side.',
                                'source': '[PilieroMazza PLLC — g4j2WIasAQA @ 00:14:27]'},
                               {'label': 'Prime upfront capital as share of a $2 million services task '
                                         'order',
                                'metric': 'Prime upfront capital as share of a $2 million services task '
                                          'order',
                                'value': 'about 14%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Abbott totals the prime's front-end funding requirement "
                                           'against the overall contract value.',
                                'source': '[How To Sell To & Win Federal Government Contracts — '
                                          'Rw68JYAx9Oc @ 00:17:47]'},
                               {'label': 'Minority ownership level held sufficient to presume control',
                                'metric': 'Minority ownership level held sufficient to presume control',
                                'value': 'barely exceeding four percent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Koepfer reports OHA affirming control by an owner at that '
                                           'level where nobody held fifty percent or more.',
                                'source': '[Koprince McCall Pottroff LLC — bTPnTwpEzzQ @ 00:00:38]'},
                               {'label': 'Sub work share ceiling advised to avoid ostensible subcontractor '
                                         'findings',
                                'metric': 'Sub work share ceiling advised to avoid ostensible '
                                          'subcontractor findings',
                                'value': 'less than 40%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Mark Ryan's guidance list caps the subcontractor's portion and "
                                           'bars calling the relationship a team.',
                                'source': '[Mark Ryan — Oq_MG-l7pik @ 00:08:22]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Four Before You Sign the Teaming Paper',
                           'body': 'Every gate here comes from a pitfall a named practitioner reported: '
                                   "reliance on the sub's experience to win [Mark Ryan — Oq_MG-l7pik @ "
                                   '00:06:15], control nobody intended to give away [Koprince McCall '
                                   'Pottroff LLC — bTPnTwpEzzQ @ 00:00:38], miscounted 1099 labor [Cherry '
                                   'Bekaert — WCANKbX_DR4 @ 00:20:05], and an underfunded prime position '
                                   '[How To Sell To & Win Federal Government Contracts — Rw68JYAx9Oc @ '
                                   '00:17:47].',
                           'items': ['Prove you hold the same or more experience than the sub in that work '
                                     "area, and never put the relationship on the sub's letterhead or call "
                                     'it a team [Mark Ryan — Oq_MG-l7pik @ 00:08:00].',
                                     'Map ownership before bidding: with no holder at fifty percent or '
                                     'more, a minority owner can be presumed to control, and the only '
                                     'rebuttal is showing some other party controls [Koprince McCall '
                                     'Pottroff LLC — bTPnTwpEzzQ @ 00:03:55].',
                                     'Reclassify any 1099 help, because work by an independent contractor '
                                     'will be considered a subcontract and counts against your '
                                     'self-performance [Cherry Bekaert — WCANKbX_DR4 @ 00:20:05].',
                                     'Confirm you can fund roughly 14% of contract value upfront on a $2 '
                                     'million services task order before priming it [How To Sell To & Win '
                                     'Federal Government Contracts — Rw68JYAx9Oc @ 00:17:47].']}}],
 'pull_quote': 'Basically what the rule is saying is that the prime and sub will be treated as one and the '
               'same in certain situations [Mark Ryan — Oq_MG-l7pik @ 00:01:41].',
 'diagram_id': 'diag-05',
 'action_checklist': ["Pull the NAICS off the award page near the signature box and compute the prime's "
                      'required self-performance before drafting the subcontract [Eric Coffie — '
                      'LStLfIM3y1c @ 00:06:06].',
                      "Re-cut the sub's scope so directly purchased materials and equipment sit on the "
                      "prime's side of the ledger and the payout stays under the threshold [Eric Coffie — "
                      'LStLfIM3y1c @ 00:12:30].',
                      'Route similarly situated work to subs that hold the same status, since an 8(a) '
                      'award needs 8(a) subs and a small set-aside needs small subs [Mark Ryan — '
                      'Oq_MG-l7pik @ 00:02:23].',
                      'Lock the essential terms in writing now, because the price, requirements, work '
                      'share and delivery schedule are what make the teaming agreement enforceable '
                      '[PilieroMazza PLLC — X9hMDtn6_no @ 00:31:35].',
                      'Line up subcontractors before the proposal goes in so pricing and resumes are real '
                      'and the markup is not pared to zero later [FedAccess — tNbHlX9n0sE @ 00:20:31].',
                      "Verify each sub's socioeconomic status directly in SBA's Dynamic Small Business "
                      'Search rather than trusting a self-certification email [PilieroMazza PLLC — '
                      'CcvE5DbW3k0 @ 00:53:31].'],
 'statutory_citations': [{'title': 'Mark Ryan — SBA updates the Ostensible Subcontractor Rule May 2023 '
                                   '[00:01:41]',
                          'url': 'https://www.youtube.com/watch?v=Oq_MG-l7pik&t=101s',
                          'relevance': 'Primary practitioner testimony on prime and sub being treated as '
                                       'one and the same, primary and vital requirements, and the four '
                                       'unusual-reliance factors.'},
                         {'title': 'Cherry Bekaert — Webinar: Revised Limitation on Subcontracting '
                                   '[00:08:47]',
                          'url': 'https://www.youtube.com/watch?v=WCANKbX_DR4&t=527s',
                          'relevance': 'Primary practitioner testimony on the shift from a cost-based 50 '
                                       'percent test to a payments-based limitation and the 85 percent '
                                       'general construction cap.'},
                         {'title': 'PilieroMazza PLLC — PilieroMazza Webinar: Understanding the SBAs '
                                   'Affiliation Rules [00:26:00]',
                          'url': 'https://www.youtube.com/watch?v=g4j2WIasAQA&t=1560s',
                          'relevance': 'Primary practitioner testimony on ostensible subcontractor as the '
                                       'most popular size-protest ground and why a 51/49 split is '
                                       'insufficient.'},
                         {'title': 'Eric Coffie — How much of the work should the subcontractor be doing? '
                                   '[00:12:30]',
                          'url': 'https://www.youtube.com/watch?v=LStLfIM3y1c&t=750s',
                          'relevance': 'Primary practitioner testimony on live computation of prime '
                                       'self-performance thresholds and restructuring subcontract line '
                                       'items.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Oq_MG-l7pik',
                       'title': 'SBA updates the Ostensible Subcontractor Rule May 2023',
                       'channel': 'Mark Ryan',
                       'author': 'Mark Ryan',
                       'text': 'Basically what the rule is saying is that the prime and sub will be '
                               'treated as one and the same in certain situations.',
                       'tip': 'Basically what the rule is saying is that the prime and sub will be treated '
                              'as one and the same in certain situations.',
                       'timestamp': 101,
                       'timestamp_seconds': 101,
                       'timestamp_label': '[00:01:41]',
                       'url': 'https://www.youtube.com/watch?v=Oq_MG-l7pik&t=101s',
                       'markdown': '[00:01:41](https://www.youtube.com/watch?v=Oq_MG-l7pik&t=101s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Oq_MG-l7pik',
                       'title': 'SBA updates the Ostensible Subcontractor Rule May 2023',
                       'channel': 'Mark Ryan',
                       'author': 'Mark Ryan',
                       'text': 'The prime should possess the same or more experience in that area as the '
                               'sub.',
                       'tip': 'The prime should possess the same or more experience in that area as the '
                              'sub.',
                       'timestamp': 480,
                       'timestamp_seconds': 480,
                       'timestamp_label': '[00:08:00]',
                       'url': 'https://www.youtube.com/watch?v=Oq_MG-l7pik&t=480s',
                       'markdown': '[00:08:00](https://www.youtube.com/watch?v=Oq_MG-l7pik&t=480s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WCANKbX_DR4',
                       'title': 'Webinar: Revised Limitation on Subcontracting',
                       'channel': 'Cherry Bekaert',
                       'author': 'Cherry Bekaert',
                       'text': 'What Congress provided was that the revised limitation on subcontracting '
                               'would require prime contractors to incur no less than 50% of the contract '
                               'payments that they received from the government.',
                       'tip': 'What Congress provided was that the revised limitation on subcontracting '
                              'would require prime contractors to incur no less than 50% of the contract '
                              'payments that they received from the government.',
                       'timestamp': 527,
                       'timestamp_seconds': 527,
                       'timestamp_label': '[00:08:47]',
                       'url': 'https://www.youtube.com/watch?v=WCANKbX_DR4&t=527s',
                       'markdown': '[00:08:47](https://www.youtube.com/watch?v=WCANKbX_DR4&t=527s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'WCANKbX_DR4',
                       'title': 'Webinar: Revised Limitation on Subcontracting',
                       'channel': 'Cherry Bekaert',
                       'author': 'Cherry Bekaert',
                       'text': 'Work by an independent contractor will be considered a subcontract.',
                       'tip': 'Work by an independent contractor will be considered a subcontract.',
                       'timestamp': 1205,
                       'timestamp_seconds': 1205,
                       'timestamp_label': '[00:20:05]',
                       'url': 'https://www.youtube.com/watch?v=WCANKbX_DR4&t=1205s',
                       'markdown': '[00:20:05](https://www.youtube.com/watch?v=WCANKbX_DR4&t=1205s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g4j2WIasAQA',
                       'title': 'PilieroMazza Webinar: Understanding the SBAs Affiliation Rules',
                       'channel': 'PilieroMazza PLLC',
                       'author': 'PilieroMazza PLLC',
                       'text': 'About 70% or more as a matter of law is economic dependence.',
                       'tip': 'About 70% or more as a matter of law is economic dependence.',
                       'timestamp': 867,
                       'timestamp_seconds': 867,
                       'timestamp_label': '[00:14:27]',
                       'url': 'https://www.youtube.com/watch?v=g4j2WIasAQA&t=867s',
                       'markdown': '[00:14:27](https://www.youtube.com/watch?v=g4j2WIasAQA&t=867s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g4j2WIasAQA',
                       'title': 'PilieroMazza Webinar: Understanding the SBAs Affiliation Rules',
                       'channel': 'PilieroMazza PLLC',
                       'author': 'PilieroMazza PLLC',
                       'text': "They're going to ask you to fill out an SBA form 355 where you disclose "
                               'any other relationship, prior work, assistance on the bid, etc.',
                       'tip': "They're going to ask you to fill out an SBA form 355 where you disclose any "
                              'other relationship, prior work, assistance on the bid, etc.',
                       'timestamp': 1745,
                       'timestamp_seconds': 1745,
                       'timestamp_label': '[00:29:05]',
                       'url': 'https://www.youtube.com/watch?v=g4j2WIasAQA&t=1745s',
                       'markdown': '[00:29:05](https://www.youtube.com/watch?v=g4j2WIasAQA&t=1745s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LStLfIM3y1c',
                       'title': 'How much of the work should the subcontractor be doing?',
                       'channel': 'Eric Coffie',
                       'author': 'Eric Coffie',
                       'text': "Fifteen percent for the prime so that's twenty four hundred.",
                       'tip': "Fifteen percent for the prime so that's twenty four hundred.",
                       'timestamp': 366,
                       'timestamp_seconds': 366,
                       'timestamp_label': '[00:06:06]',
                       'url': 'https://www.youtube.com/watch?v=LStLfIM3y1c&t=366s',
                       'markdown': '[00:06:06](https://www.youtube.com/watch?v=LStLfIM3y1c&t=366s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LStLfIM3y1c',
                       'title': 'How much of the work should the subcontractor be doing?',
                       'channel': 'Eric Coffie',
                       'author': 'Eric Coffie',
                       'text': 'One of the things that I would encourage people is to essentially hire '
                               'employees from that landscaping company on to your payroll using a payroll '
                               'company.',
                       'tip': 'One of the things that I would encourage people is to essentially hire '
                              'employees from that landscaping company on to your payroll using a payroll '
                              'company.',
                       'timestamp': 1615,
                       'timestamp_seconds': 1615,
                       'timestamp_label': '[00:26:55]',
                       'url': 'https://www.youtube.com/watch?v=LStLfIM3y1c&t=1615s',
                       'markdown': '[00:26:55](https://www.youtube.com/watch?v=LStLfIM3y1c&t=1615s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'E4gNE_0JT-M',
                       'title': 'Partnering & Teaming for Small Business Success | Government Contracting',
                       'channel': 'Eric Coffie',
                       'author': 'Eric Coffie',
                       'text': "If it's small business set-aside if this is services contract, you can't "
                               'subcontract out more than 50% of the total value to a non-similarly '
                               'situated entity.',
                       'tip': "If it's small business set-aside if this is services contract, you can't "
                              'subcontract out more than 50% of the total value to a non-similarly '
                              'situated entity.',
                       'timestamp': 1221,
                       'timestamp_seconds': 1221,
                       'timestamp_label': '[00:20:21]',
                       'url': 'https://www.youtube.com/watch?v=E4gNE_0JT-M&t=1221s',
                       'markdown': '[00:20:21](https://www.youtube.com/watch?v=E4gNE_0JT-M&t=1221s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bTPnTwpEzzQ',
                       'title': 'SBA Affiliation Rules: 4.16% Owner "Controlled" Company',
                       'channel': 'Koprince McCall Pottroff LLC',
                       'author': 'Koprince McCall Pottroff LLC',
                       'text': 'Office of hearing appeals confirmed that where a company has no owner of '
                               'fifty percent or more a minority or maybe presume to control that company '
                               'for purposes of determining affiliation even with an ownership level one '
                               'in this case barely exceeding four percent.',
                       'tip': 'Office of hearing appeals confirmed that where a company has no owner of '
                              'fifty percent or more a minority or maybe presume to control that company '
                              'for purposes of determining affiliation even with an ownership level one in '
                              'this case barely exceeding four percent.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=bTPnTwpEzzQ&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=bTPnTwpEzzQ&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'X9hMDtn6_no',
                       'title': "Do's and Don’ts for Teaming Agreements & Subcontracts for 8(a) Contracts",
                       'channel': 'PilieroMazza PLLC',
                       'author': 'PilieroMazza PLLC',
                       'text': 'And here are the essential terms you want the price the requirements the '
                               'work share and the delivery schedule.',
                       'tip': 'And here are the essential terms you want the price the requirements the '
                              'work share and the delivery schedule.',
                       'timestamp': 1895,
                       'timestamp_seconds': 1895,
                       'timestamp_label': '[00:31:35]',
                       'url': 'https://www.youtube.com/watch?v=X9hMDtn6_no&t=1895s',
                       'markdown': '[00:31:35](https://www.youtube.com/watch?v=X9hMDtn6_no&t=1895s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CcvE5DbW3k0',
                       'title': 'Subcontracting Plan Compliance: What Large and Small Contractors Need to '
                                'Know',
                       'channel': 'PilieroMazza PLLC',
                       'author': 'PilieroMazza PLLC',
                       'text': "You need to go and verify hubzone status in the SBA's Dynamic small "
                               'business search website.',
                       'tip': "You need to go and verify hubzone status in the SBA's Dynamic small "
                              'business search website.',
                       'timestamp': 3225,
                       'timestamp_seconds': 3225,
                       'timestamp_label': '[00:53:45]',
                       'url': 'https://www.youtube.com/watch?v=CcvE5DbW3k0&t=3225s',
                       'markdown': '[00:53:45](https://www.youtube.com/watch?v=CcvE5DbW3k0&t=3225s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tNbHlX9n0sE',
                       'title': 'Subcontracting for Government Contracts: A Complete Walkthrough',
                       'channel': 'FedAccess',
                       'author': 'FedAccess',
                       'text': "I've even heard of cases where companies cut the markup down to zero in "
                               'order to win the contract.',
                       'tip': "I've even heard of cases where companies cut the markup down to zero in "
                              'order to win the contract.',
                       'timestamp': 1632,
                       'timestamp_seconds': 1632,
                       'timestamp_label': '[00:27:12]',
                       'url': 'https://www.youtube.com/watch?v=tNbHlX9n0sE&t=1632s',
                       'markdown': '[00:27:12](https://www.youtube.com/watch?v=tNbHlX9n0sE&t=1632s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VdhX9Lte2lk',
                       'title': 'Master NAICS & Size Standards: Boost Your Contract Wins',
                       'channel': 'FedAccess',
                       'author': 'FedAccess',
                       'text': 'The size standard defines the largest size a business can be to remain '
                               'classified as a small business.',
                       'tip': 'The size standard defines the largest size a business can be to remain '
                              'classified as a small business.',
                       'timestamp': 144,
                       'timestamp_seconds': 144,
                       'timestamp_label': '[00:02:24]',
                       'url': 'https://www.youtube.com/watch?v=VdhX9Lte2lk&t=144s',
                       'markdown': '[00:02:24](https://www.youtube.com/watch?v=VdhX9Lte2lk&t=144s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Rw68JYAx9Oc',
                       'title': '*SPONSORED CONTENT* Subcontracting & Teaming Part 2: Prime vs. Sub - The '
                                'Financial Trade Offs',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'The upfront cost for the prime contract is about 14% of the value of the '
                               '$2 million contract.',
                       'tip': 'The upfront cost for the prime contract is about 14% of the value of the $2 '
                              'million contract.',
                       'timestamp': 1067,
                       'timestamp_seconds': 1067,
                       'timestamp_label': '[00:17:47]',
                       'url': 'https://www.youtube.com/watch?v=Rw68JYAx9Oc&t=1067s',
                       'markdown': '[00:17:47](https://www.youtube.com/watch?v=Rw68JYAx9Oc&t=1067s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'sBSiWe9-6J0',
                       'title': 'Government Contracting: Prime vs. Subcontractor',
                       'channel': 'Still Flowing Journey',
                       'author': 'Still Flowing Journey',
                       'text': "And yes, I've already had to fire a subcontractor, and I'll talk about "
                               'that in another video.',
                       'tip': "And yes, I've already had to fire a subcontractor, and I'll talk about that "
                              'in another video.',
                       'timestamp': 134,
                       'timestamp_seconds': 134,
                       'timestamp_label': '[00:02:14]',
                       'url': 'https://www.youtube.com/watch?v=sBSiWe9-6J0&t=134s',
                       'markdown': '[00:02:14](https://www.youtube.com/watch?v=sBSiWe9-6J0&t=134s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bspoeuE9Of0',
                       'title': 'Prime vs Subcontractor in Government Contracting (What You Need To Know)',
                       'channel': 'GovCon with Humam',
                       'author': 'GovCon with Humam',
                       'text': "The control level is high for the prime contractor and it's low to "
                               'moderate for the subcontractor.',
                       'tip': "The control level is high for the prime contractor and it's low to moderate "
                              'for the subcontractor.',
                       'timestamp': 265,
                       'timestamp_seconds': 265,
                       'timestamp_label': '[00:04:25]',
                       'url': 'https://www.youtube.com/watch?v=bspoeuE9Of0&t=265s',
                       'markdown': '[00:04:25](https://www.youtube.com/watch?v=bspoeuE9Of0&t=265s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OY6ghpDtCB8',
                       'title': 'The Real Checklist Prime Contractors Use to Pick Subcontractors',
                       'channel': 'Squared Compass',
                       'author': 'Squared Compass',
                       'text': 'They want to fill gaps, not overlap.',
                       'tip': 'They want to fill gaps, not overlap.',
                       'timestamp': 137,
                       'timestamp_seconds': 137,
                       'timestamp_label': '[00:02:17]',
                       'url': 'https://www.youtube.com/watch?v=OY6ghpDtCB8&t=137s',
                       'markdown': '[00:02:17](https://www.youtube.com/watch?v=OY6ghpDtCB8&t=137s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'UKxpKQVFu_k',
                       'title': 'Prime or Subcontractor? The Smartest Way to Start in Government '
                                'Contracting',
                       'channel': 'Curt Wilson',
                       'author': 'Curt Wilson',
                       'text': 'My personal opinion is I say start out as a prime, at least get registered '
                               'in SAM as a prime.',
                       'tip': 'My personal opinion is I say start out as a prime, at least get registered '
                              'in SAM as a prime.',
                       'timestamp': 128,
                       'timestamp_seconds': 128,
                       'timestamp_label': '[00:02:08]',
                       'url': 'https://www.youtube.com/watch?v=UKxpKQVFu_k&t=128s',
                       'markdown': '[00:02:08](https://www.youtube.com/watch?v=UKxpKQVFu_k&t=128s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '048UPtzKCfI',
                       'title': 'Prime Contractor vs Subcontractor | What are Spending Goals & Set Asides '
                                'in Government Contracting?',
                       'channel': 'Kristina M. Wynne',
                       'author': 'Kristina M. Wynne',
                       'text': "It's 100 of the contract and you're only putting spending goals on 25 of "
                               'that contract well 75 percent of that contract still went to that prime '
                               'contractor.',
                       'tip': "It's 100 of the contract and you're only putting spending goals on 25 of "
                              'that contract well 75 percent of that contract still went to that prime '
                              'contractor.',
                       'timestamp': 486,
                       'timestamp_seconds': 486,
                       'timestamp_label': '[00:08:06]',
                       'url': 'https://www.youtube.com/watch?v=048UPtzKCfI&t=486s',
                       'markdown': '[00:08:06](https://www.youtube.com/watch?v=048UPtzKCfI&t=486s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'}]}
