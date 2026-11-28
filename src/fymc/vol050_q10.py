from __future__ import annotations

CHAPTER_10 = {'id': 'Q10',
 'chapter_id': 'Q10',
 'chapter_number': 10,
 'question_number': 10,
 'slug': 'protests-audits-suspensions-when-the-award-gets-challenged',
 'question_prompt': 'What happens when a sole source award or my 8(a) status gets challenged, audited, or '
                    'suspended, and how do protests and oversight actually play out?',
 'kicker': 'Q10 / THE BIG MONEY PLAYBOOKS',
 'title': 'Protests, Audits, and Suspensions: When the Award Gets Challenged',
 'subtitle': "How a bid protest works and what GAO's merit sustain rate really means, agency-level and "
             'state-level challenges, telling a protest apart from a contract dispute, GAO decisions on '
             'protested sole source awards, proposed 8(a) rule changes and eligibility revisions, mass '
             '8(a) suspensions and pass-through fraud audits, payment error findings at SBA, and handling '
             'privacy, FOIA, and government data in AI systems',
 'layout_template': 'expert_commentary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one point: a challenged award and a challenged '
                      'certification are two separate clocks, and operators lose both by waiting. KTHQ '
                      'frames the three forums and the 10-day GAO window, while GovCon: The Prime Ledger '
                      "argues the headline 14% sustain rate from 380 merits decisions is 'not the odds' "
                      'because the effectiveness rate was 52%. GovSuccess warns that an objection to award '
                      'and a disagreement under an existing contract are different problems, and that a '
                      'protest does not authorize stopping work. On the certification side, Squared '
                      'Compass tracks more than 1,000 suspensions and 45 days to appeal, GovCon '
                      'Intelligence counts 792 still suspended after 498 reinstatements, and Diamond '
                      'Hunter Enterprises reports 4,300 firms ordered to produce three years of records. '
                      'Disagreement is sharp over whether suspension signals fraud or filing failure. '
                      '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:22] [Squared Compass — Hpyv_WkJupU '
                      '@ 00:03:16] [GovCon Intelligence — 9EFJRCxxHK0 @ 00:01:24]',
 'key_metrics': [{'label': 'GAO effectiveness rate, FY2025',
                  'metric': 'GAO effectiveness rate, FY2025',
                  'value': '52%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'The share of protesters who got some form of relief, either from a sustain '
                             'or because the agency took corrective action instead of defending the award.',
                  'source': '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:22]'},
                 {'label': 'GAO merits decisions reaching a sustain, FY2025',
                  'metric': 'GAO merits decisions reaching a sustain, FY2025',
                  'value': '53 sustained of 380 merits decisions',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Breakdown behind the 14% headline: GAO received 1,688 cases, 1,617 were '
                             'protests, only 380 reached a merits decision.',
                  'source': '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:22]'},
                 {'label': '8(a) firms suspended for the data call',
                  'metric': '8(a) firms suspended for the data call',
                  'value': 'More than 1,000 firms, about 23% of the active program',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'January 22nd, 2026 enforcement wave against firms deemed non-compliant with '
                             'the program-wide data request, with 45 days to appeal.',
                  'source': '[Squared Compass — Hpyv_WkJupU @ 00:03:16]'},
                 {'label': 'Self-performance floor on an 8(a) service contract',
                  'metric': 'Self-performance floor on an 8(a) service contract',
                  'value': '50% with own employees; $500,000 on a $1 million contract',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Limitations-on-subcontracting arithmetic the speaker applies to services '
                             'work under FAR 52.219-14, with up to 49% subcontracted.',
                  'source': '[Diamond Hunter Enterprises — FU0ETCliPas @ 00:07:54]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every speaker who touches protests starts from the same gate: standing and '
                              'forum. KTHQ defines a bid protest as a company formally challenging how the '
                              'government is buying something, alleging a solicitation, evaluation, or '
                              'award broke the rules, and warns flatly that not just anyone can file — the '
                              'protester must be an interested party, an actual or would-be offeror whose '
                              'direct economic interest is affected [KTHQ — w0UiMdExzNU @ 00:00:00]. From '
                              'there KTHQ lays out three forums: the agency itself, the Government '
                              'Accountability Office, and the Court of Federal Claims, with an agency '
                              'protest routed to the contracting officer or to a reviewer above the CO '
                              'where the agency offers one [KTHQ — w0UiMdExzNU @ 00:00:14]. GovSuccess '
                              'reinforces that the forum choice is substantive, not cosmetic, teaching '
                              'that agency protest, GAO, and the Court of Federal Claims have distinct '
                              'jurisdiction and that you should not assume that filing in one place '
                              'preserves every deadline or remedy in another [Win Government Contracts '
                              'with GovSuccess — 2nm-xn45crc @ 00:01:37]. Robert Foo works the same logic '
                              'at state and municipal level, naming the process competitive bidding and '
                              'anchoring the challenge in standards requiring that the process be open and '
                              'transparent, that the government be fair and unbiased, and that it treat '
                              "all bids on a level playing field [Fojo Dell'Orfano, PLLC — ktOqT6fZPhY @ "
                              '00:00:27].',
                              'The second point of agreement is that the clock beats the argument. KTHQ '
                              'puts hard numbers on it: agencies aim to answer an agency-level protest '
                              'within 35 days, GAO must decide within 100 days and agencies almost always '
                              'follow its recommendations, while the Court of Federal Claims costs more '
                              'and has no set deadline but issues binding decisions [KTHQ — w0UiMdExzNU @ '
                              '00:00:30]. Solicitation defects must be protested before proposals are due, '
                              'and most other GAO protests are due within 10 days of when the company knew '
                              'or should have known [KTHQ — w0UiMdExzNU @ 00:00:44]. The Prime Ledger '
                              'stacks the award-phase sequence on top: a losing offeror can ask for a '
                              'debriefing within 3 days of the award notice, and if GAO notifies the '
                              'agency within 10 days of award or 5 days after a required debriefing, work '
                              'generally must stop while GAO decides [GovCon: The Prime Ledger — '
                              'VbeyAyvBxio @ 00:00:38]. GovSuccess is the dissenting voice on how '
                              'operators manage that window, warning against a single universal countdown '
                              'copied from a slide and noting that waiting for an internal leadership '
                              'meeting can consume time that the legal process does not give back [Win '
                              'Government Contracts with GovSuccess — 2nm-xn45crc @ 00:02:32].',
                              'Third, the speakers agree that the real odds are better than the headline '
                              'and that relief usually arrives as corrective action rather than a win. '
                              'KTHQ concedes GAO usually denies on the merits, but says agencies often fix '
                              'problems on their own first, so protesters get some kind of relief about '
                              'half the time [KTHQ — w0UiMdExzNU @ 00:01:12]. The Prime Ledger makes the '
                              'same case quantitatively, calling 14% real but not the odds and pointing to '
                              'the effectiveness rate of 52% measured across sustains plus agency '
                              'corrective actions [GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:55]. ASI '
                              "Education's RFO episode shows the mechanic live in the Vidarity OCI matter "
                              'where the agency actually took corrective action, and notes that corrective '
                              "action can still require reimbursement of the protester's costs [ASI "
                              'Education — bP14z--7CxE @ 00:39:49]. Foo describes the same outcome shape '
                              'in the administrative route, where the agency reviews the process and '
                              'determines whether to rebid the contract or void the award [Fojo '
                              "Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:01:30]."],
               'key_metrics': [],
               'table': {'caption': 'Forum, clock, and relief mechanics as taught by the speakers [KTHQ — '
                                    'w0UiMdExzNU @ 00:00:30]',
                         'headers': ['Forum or Action',
                                     'Stated Clock',
                                     'Stated Outcome or Relief',
                                     'Expert Source'],
                         'rows': [['Agency-level protest filed with the CO or a reviewer above the CO',
                                   'Agencies aim to answer within 35 days',
                                   'Quickest and cheapest route to a corrected process',
                                   '[KTHQ — w0UiMdExzNU @ 00:00:30]'],
                                  ['Government Accountability Office protest where most protests go',
                                   'Must decide within 100 days of filing',
                                   'Agencies almost always follow its recommendations',
                                   '[KTHQ — w0UiMdExzNU @ 00:00:30]'],
                                  ['Court of Federal Claims action, described as a real lawsuit',
                                   'No set deadline for a decision',
                                   'Costs more, but its decisions are binding',
                                   '[KTHQ — w0UiMdExzNU @ 00:00:44]'],
                                  ['Debriefing request by the losing offeror after award notice',
                                   'Within 3 days of the award notice',
                                   'Opens the window that triggers the automatic stay',
                                   '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:38]'],
                                  ['GAO notice to agency to stop performance of the award',
                                   'Within 10 days of award or 5 days after required debriefing',
                                   'Work generally must stop while GAO decides the case',
                                   '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:38]'],
                                  ['State or municipal records request before challenging a bid',
                                   'Filed as the statutory procedure for all bidding records',
                                   "Yields other bidders' proposals, communications, scoring records",
                                   "[Fojo Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:00:58]"]]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["Foo's two-option workflow is the cleanest street mechanic for a "
                              'records-first challenge: you have two options and you should pursue both. '
                              'Step one is invoking the statutory records procedure — in New Hampshire the '
                              'Right to Know law, at the federal level the Freedom of Information Act — '
                              'asking for all proposals submitted by other bidders, all communications '
                              'concerning the process, and all scoring records, because that information '
                              'is what determines whether the process was in fact unfair [Fojo '
                              "Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:00:58]. Step two is the challenge "
                              "itself, either an administrative procedure or a lawsuit; Foo's tactical "
                              'point is that the battle is won or lost at the very beginning when you '
                              'request a preliminary injunction stopping performance of the contract, '
                              'after which the agency will likely rebid and you get a second bite at the '
                              "apple [Fojo Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:01:48]. GovSuccess adds "
                              'the records discipline that makes any of it provable: log solicitation '
                              'dates, amendments, award notice, debriefing request, communications, and '
                              'receipt of decisions with exact documents and timestamps [Win Government '
                              'Contracts with GovSuccess — 2nm-xn45crc @ 00:01:55]. On the FOIA side, '
                              "GovSuccess warns that a competitive proposal in the government's possession "
                              'is not disclosed under FOIA, with an exception for parts incorporated into '
                              'the resulting contract [Win Government Contracts with GovSuccess — '
                              'g8mULNLar6c @ 00:03:37].',
                              "ASI Education's protest of the week is the sharpest worked example of how "
                              'evidence beats narrative. Casey & Company protested the award to Brun '
                              'Services on NPS leaf removal in Rock Creek Park, an RFQ issued under Part '
                              '12 with a single evaluation factor of price [ASI Education — 2VXnP0YGxMk @ '
                              '00:36:08]. The record showed Casey sent its quotation to the email address '
                              'specified in the solicitation on July 23rd at 8:59 a.m., six days before '
                              'the July 29th closing, with an Outlook delivery confirmation in hand [ASI '
                              'Education — 2VXnP0YGxMk @ 00:38:15]. By the closing date the contracting '
                              'officer had received 15 quotations in the email box including Brun who won, '
                              "but not Casey's, which the government spam filter had flagged as a high "
                              'confidence phish alongside 16 other prior emails [ASI Education — '
                              "2VXnP0YGxMk @ 00:39:12]. The CO declined to consider Casey's quotation on "
                              'the ground that the onus is on the contractor to ensure all communications '
                              'are properly evaluated, and the protest went nowhere even though one quote '
                              'arriving 27 minutes late was accepted [ASI Education — 2VXnP0YGxMk @ '
                              '00:40:29]. The award was $43,000 for the first year plus options on a park '
                              'of roughly 1,000 acres, and the mitigation taught is simply to email the CO '
                              'to confirm receipt [ASI Education — 2VXnP0YGxMk @ 00:52:21]. [ASI Education '
                              '— 2VXnP0YGxMk @ 00:43:25]',
                              'On the certification side the mechanics are documentary, not adversarial. '
                              'Squared Compass reports the SBA order requiring every active 8(a) '
                              'participant to submit detailed financial records covering the last three '
                              'years — general ledgers, bank statements, payroll records, employee lists, '
                              'vendor and subcontractor information, contracts, and supporting '
                              "documentation — and stresses this isn't a spot check [Squared Compass — "
                              '5oA79d8kaIQ @ 00:01:04]. Diamond Hunter Enterprises puts the enforcement '
                              'arithmetic behind it: 4,300 businesses had until January 19th to submit '
                              'financial records or face removal from the program, and the '
                              'limitations-on-subcontracting floor means that if you win a $1 million '
                              'service contract, at least $500,000 of that work must be done by people on '
                              'your payroll with up to 49% subcontracted [Diamond Hunter Enterprises — '
                              'FU0ETCliPas @ 00:07:54]. GovCon Intelligence supplies the monitoring '
                              'routine that actually protects an award: SBA pushes status changes on '
                              "Fridays and does not necessarily alert the firm that they're now "
                              'unsuspended, so check the certification search site every day [GovCon '
                              'Intelligence — 9EFJRCxxHK0 @ 00:02:20]. Squared Compass closes the loop '
                              'with the 45-day appeal window firms get on a suspension [Squared Compass — '
                              'Hpyv_WkJupU @ 00:03:16].'],
               'table': {'caption': 'Execution numbers the speakers put on protest and audit response [ASI '
                                    'Education — 2VXnP0YGxMk @ 00:39:12]',
                         'headers': ['Mechanic',
                                     'Stated Number or Document Set',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [["Quotes actually landing in the CO's email box by closing",
                                   "15 quotations received, Casey's filtered out as phish",
                                   'CO declined to consider the quote despite delivery receipt',
                                   '[ASI Education — 2VXnP0YGxMk @ 00:39:12]'],
                                  ['Value of the award that triggered the leaf-removal protest',
                                   '$43,000 for the first year plus option years',
                                   'Shows small awards still consume a full protest cycle',
                                   '[ASI Education — 2VXnP0YGxMk @ 00:52:21]'],
                                  ['SBA program-wide data request to active 8(a) firms',
                                   'About 4,300 firms, three fiscal years of records',
                                   'Bank statements, ledgers, payroll, employee lists, contracts',
                                   '[Squared Compass — Hpyv_WkJupU @ 00:02:21]'],
                                  ['Self-performance floor on an 8(a) services award',
                                   '$500,000 of a $1 million contract on your own payroll',
                                   'Subcontract up to 49% while doing the majority of work',
                                   '[Diamond Hunter Enterprises — FU0ETCliPas @ 00:07:54]'],
                                  ['Reinstatement traffic after the suspension waves',
                                   '498 reinstated, 97 moved to previously certified',
                                   '792 firms remain suspended, dipping just under 800',
                                   '[GovCon Intelligence — 9EFJRCxxHK0 @ 00:01:24]'],
                                  ['Economic disadvantage thresholds applied in ACC International',
                                   '$400,000 income, $850,000 net worth, $6.5 million assets',
                                   'Three objective criteria firms must comply with on review',
                                   '[GovCon Intelligence — 9EFJRCxxHK0 @ 00:10:22]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the practitioners actually do in the first 72 hours',
                           'body': 'The speakers convert the protest and audit clock into a handful of '
                                   'mechanical moves: confirm receipt, request the debriefing, classify '
                                   'the document, and watch the certification database yourself [GovCon: '
                                   'The Prime Ledger — VbeyAyvBxio @ 00:00:38] [ASI Education — '
                                   '2VXnP0YGxMk @ 00:43:25].',
                           'items': ['Email the contracting officer to confirm receipt of every quotation '
                                     "— ASI Education's hosts name this as the single mitigation that "
                                     "would have saved Casey's bid after the spam filter held it alongside "
                                     '16 other prior emails [ASI Education — 2VXnP0YGxMk @ 00:43:25]. [ASI '
                                     'Education — 2VXnP0YGxMk @ 00:43:42]',
                                     'Ask for the debriefing inside 3 days of the award notice, because '
                                     'that request is what sets up the 5-day post-debriefing trigger for '
                                     'the automatic stay [GovCon: The Prime Ledger — VbeyAyvBxio @ '
                                     '00:00:38].',
                                     'Classify the paper before you escalate: an objection to an award and '
                                     'a disagreement under an existing contract are different problems, '
                                     'and the title on a document does not settle its legal character [Win '
                                     'Government Contracts with GovSuccess — 2nm-xn45crc @ 00:01:18].',
                                     'Check search.scertifications.sba.gov every day rather than waiting '
                                     'on mail, since SBA pushes status changes on Fridays and does not '
                                     "necessarily alert the firm that they're now unsuspended [GovCon "
                                     'Intelligence — 9EFJRCxxHK0 @ 00:02:20].']},
               'sop_steps': [{'step': 1,
                              'title': 'Establish standing and pick the forum',
                              'action': 'Confirm you are an actual or would-be offeror with direct '
                                        'economic interest, then choose agency, GAO, or Court of Federal '
                                        'Claims.',
                              'detail': 'KTHQ warns that not just anyone can file and that the protester '
                                        'must be an interested party, naming the three forums as the '
                                        'agency itself, the Government Accountability Office, and the '
                                        'Court of Federal Claims [KTHQ — w0UiMdExzNU @ 00:00:14].'},
                             {'step': 2,
                              'title': 'Pull the record before you argue',
                              'action': 'Invoke the applicable records procedure for all proposals, all '
                                        'communications concerning the process, and all scoring records.',
                              'detail': 'Robert Foo runs this in New Hampshire under the Right to Know law '
                                        'and at the federal level under the Freedom of Information Act, '
                                        'because that information is what tells you whether the process '
                                        "was in fact unfair [Fojo Dell'Orfano, PLLC — ktOqT6fZPhY @ "
                                        '00:00:58].'},
                             {'step': 3,
                              'title': 'File inside the window that stops the work',
                              'action': 'Protest solicitation defects before proposals are due and other '
                                        'grounds within 10 days of when you knew or should have known.',
                              'detail': 'KTHQ states that filing fast enough after award can stop the work '
                                        'while the protest is decided, and that GAO must decide within 100 '
                                        'days [KTHQ — w0UiMdExzNU @ 00:00:44].'},
                             {'step': 4,
                              'title': 'Keep performing and keep the records audit-ready',
                              'action': 'Do not treat the dispute as permission to stop, and pre-build the '
                                        'three-year document set a program audit will demand.',
                              'detail': 'GovSuccess warns not to assume that a protest automatically '
                                        'authorizes the contractor to stop work [Win Government Contracts '
                                        'with GovSuccess — 2nm-xn45crc @ 00:03:07], while Squared Compass '
                                        'describes the SBA order requiring every active 8(a) participant '
                                        'to submit detailed financial records covering the last three '
                                        'years [Squared Compass — 5oA79d8kaIQ @ 00:01:04].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The first fault line is whether published GAO odds justify filing at all. '
                              'KTHQ frames the merits outcome bluntly — GAO "usually denies it," but '
                              '"agencies often fix problems on their own first, so protesters get some '
                              'kind of relief about half the time" [KTHQ — w0UiMdExzNU @ 00:01:12]. '
                              'GovCon: The Prime Ledger attacks the headline from the other side: 14% "is '
                              'the share of federal bid protests GAO sustained in fiscal 2025, counting '
                              'only those decided on the merits," against 1,688 cases received of which '
                              '1,617 were protests [GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:00], '
                              'then insists the operative figure is the effectiveness rate, "how often a '
                              'protester got some form of relief, either from a sustain or because the '
                              'agency took corrective action instead of defending" [GovCon: The Prime '
                              'Ledger — VbeyAyvBxio @ 00:00:22]. Same closing instruction, different '
                              'starting number: "Read the whole report, not just the headline number" '
                              "[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:01:11]. KTHQ's own "
                              'prescription is procedural rather than statistical — "be an interested '
                              'party, pick your forum, watch the clock, and remember, a protest is a check '
                              'on the process, not a verdict" [KTHQ — w0UiMdExzNU @ 00:01:41]. Operators '
                              'reading only the sustain column and operators reading the relief column '
                              'reach opposite filing decisions on identical facts.',
                              'Forum choice splits three ways. KTHQ ranks the agency route first on speed '
                              'and cost — "it\'s the quickest and cheapest route, and agencies aim to '
                              'answer within 35 days" — against GAO, which "has to decide within 100 days, '
                              'and agencies almost always follow its recommendations" [KTHQ — w0UiMdExzNU '
                              '@ 00:00:30], with the Court of Federal Claims as the heavy option: "it '
                              'costs more and has no set deadline, but its decisions are binding" [KTHQ — '
                              'w0UiMdExzNU @ 00:00:44]. Robert Foo runs a different sequence entirely for '
                              'state and municipal work, telling bidders "you have two options and you '
                              'should pursue both" — records first, challenge second [Fojo Dell\'Orfano, '
                              'PLLC — ktOqT6fZPhY @ 00:00:27] — and he relocates the decisive moment out '
                              'of trial: "the battle is one or lost in a lawsuit at the very beginning '
                              'when you can request a preliminary injunction which is where the court '
                              'stops performance of the contract" [Fojo Dell\'Orfano, PLLC — ktOqT6fZPhY @ '
                              '00:01:48]. GovSuccess refuses to rank forums at all, warning that agency '
                              'protest, GAO, and the Court of Federal Claims carry distinct jurisdiction: '
                              '"do not assume that filing in one place preserves every deadline or remedy '
                              'in another" [Win Government Contracts with GovSuccess — 2nm-xn45crc @ '
                              '00:01:37].',
                              "The sharpest disagreement is over how to read SBA's 8(a) crackdown. Squared "
                              'Compass treats the suspension wave as evidence of a structural problem: '
                              '"more than 1,000 firms were suspended after being deemed non-compliant with '
                              'this data request" [Squared Compass — Hpyv_WkJupU @ 00:02:57], while '
                              'repeating the hedge "I\'m going say it again. Not every suspended company '
                              'committed fraud" [Squared Compass — Hpyv_WkJupU @ 00:03:53]. GovCon '
                              "Intelligence's Sam Lee reads the same dataset as churn rather than collapse "
                              '— 498 reinstated and 97 moved to previously certified, so "over a third of '
                              'the firms that have been suspended at some point in 2026 are now back in '
                              'the program" [GovCon Intelligence — 9EFJRCxxHK0 @ 00:03:34] — and he calls '
                              'the "hiding something" framing disingenuous, noting 628 firms moved to '
                              'termination for non-reply and "I don\'t think that\'s 628 cases" [GovCon '
                              'Intelligence — 9EFJRCxxHK0 @ 00:05:41]. On the proposed eligibility '
                              "rewrite, GCP's Trevor argues the new standard is less demanding, while Anna "
                              'counters on nexus: "but my read is there actually almost is no nexus" [GCP '
                              '— bfLkQjr2-BA @ 00:30:42].'],
               'table': {'caption': 'Competing protest and audit-response playbooks as taught by each '
                                    'practitioner [KTHQ — w0UiMdExzNU @ 00:00:30]',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Headline protest odds',
                                   'Merits denials dominate but relief lands about half the time',
                                   'Treat 14% merits sustain as real but not the odds',
                                   '[KTHQ — w0UiMdExzNU @ 00:01:12]'],
                                  ['Which GAO number to quote internally',
                                   'Count only the 53 sustains out of 380 merits decisions',
                                   'Quote the effectiveness rate covering sustains plus corrective action',
                                   '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:22]'],
                                  ['Forum selection for speed',
                                   'Agency protest is quickest and cheapest, answered within 35 days',
                                   'GAO must decide within 100 days and agencies follow recommendations',
                                   '[KTHQ — w0UiMdExzNU @ 00:00:30]'],
                                  ['State and municipal award challenges',
                                   'Pull every record first under right-to-know or Freedom of Information '
                                   'Act',
                                   'Move straight for the preliminary injunction halting contract '
                                   'performance',
                                   "[Fojo Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:01:48]"],
                                  ['Reading the 8(a) suspension wave',
                                   'Nearly a quarter sidelined signals a program integrity problem',
                                   'Over a third of 2026 suspended firms are already back in the program',
                                   '[GovCon Intelligence — 9EFJRCxxHK0 @ 00:03:34]'],
                                  ['Proposed social disadvantage standard',
                                   'Lower burden means administrative efficiency for applicants',
                                   'Nexus is so thin the evidence sufficiency question stays unresolved',
                                   '[GCP — bfLkQjr2-BA @ 00:30:42]']]},
               'key_metrics': [{'label': 'GAO cases received in fiscal 2025',
                                'metric': 'GAO cases received in fiscal 2025',
                                'value': '1,688 cases, 1,617 of them protests',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Base denominator the channel uses to argue the sustain '
                                           'headline understates relief.',
                                'source': '[GovCon: The Prime Ledger — VbeyAyvBxio @ 00:00:00]'},
                               {'label': 'Agency-level protest response target',
                                'metric': 'Agency-level protest response target',
                                'value': '35 days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Why the agency forum is pitched as the quickest and cheapest '
                                           'route.',
                                'source': '[KTHQ — w0UiMdExzNU @ 00:00:30]'},
                               {'label': '8(a) firms reinstated after suspension',
                                'metric': '8(a) firms reinstated after suspension',
                                'value': '498 reinstated, 97 previously certified',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Counter-read to the collapse narrative circulating about the '
                                           'data call.',
                                'source': '[GovCon Intelligence — 9EFJRCxxHK0 @ 00:01:01]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The Casey & Company protest is the cleanest recorded failure mode: a quote '
                              'that never reached the evaluator. Ben and Will walk it through — Casey '
                              '"sent its quotation to the email address specified in the solicitation on '
                              'July 23rd 859 a.m." [ASI Education — 2VXnP0YGxMk @ 00:38:15], yet "by the '
                              "solicitation's closing date of July 29th, the contracting officer received "
                              '15 quotations in the email box to include uh Brun who won" [ASI Education — '
                              '2VXnP0YGxMk @ 00:39:12]. The agency\'s position was unsentimental: "the '
                              "contracting officer declined to consider Casey's quotation, stating that "
                              'the onus is on the contractor to ensure all communications are properly '
                              'evaluated" [ASI Education — 2VXnP0YGxMk @ 00:40:29]. The clause that '
                              'governs is unforgiving on its face — "any proposal modification or revision '
                              'that is received at the designated government office after the exact time '
                              'is late and will not be considered" [ASI Education — 2VXnP0YGxMk @ '
                              '00:01:00]. The economics check is brutal relative to the litigation effort: '
                              'the award itself was "$43,000 for the first year" [ASI Education — '
                              '2VXnP0YGxMk @ 00:52:21], which is the real reason operators should price a '
                              'protest against contract value the way Foo does before committing [Fojo '
                              "Dell'Orfano, PLLC — ktOqT6fZPhY @ 00:02:07].",
                              'The second trap is procedural mislabeling. GovSuccess separates objections '
                              'to award from disagreements under an existing contract — "an objection to '
                              'an award and a disagreement under an existing contract are different '
                              'problems" [Win Government Contracts with GovSuccess — 2nm-xn45crc @ '
                              '00:00:00] — and kills the two most common operator shortcuts: "a complaint '
                              'email is not automatically a valid claim" and "the title on a document does '
                              'not settle its legal character" [Win Government Contracts with GovSuccess — '
                              '2nm-xn45crc @ 00:01:18]. Emotional grounds fail on arrival: "disappointment '
                              'with the outcome does not, by itself, establish a valid protest ground" '
                              '[Win Government Contracts with GovSuccess — 2nm-xn45crc @ 00:00:57]. Two '
                              'operational warnings follow — "waiting for an internal leadership meeting '
                              'can consume time that the legal process does not give back" [Win Government '
                              'Contracts with GovSuccess — 2nm-xn45crc @ 00:02:32] and "do not assume that '
                              'a protest automatically authorizes the contractor to stop work" [Win '
                              'Government Contracts with GovSuccess — 2nm-xn45crc @ 00:03:07]. On the '
                              'records side, Robert Foo\'s sequence pulls "all proposals submitted by '
                              'other biders all Communications concerning the process and all scoring '
                              'records" [Fojo Dell\'Orfano, PLLC — ktOqT6fZPhY @ 00:00:58].',
                              'The audit traps run harder than the protest traps. Diamond Hunter '
                              'Enterprises reports a Minnesota firm that "didn\'t perform any of the '
                              'actual work awarded themselves" and a California tribal 8(a) firm suspended '
                              'over pass-through allegations [Diamond Hunter Enterprises — FU0ETCliPas @ '
                              '00:05:50], then gives the arithmetic that kills guru advice: "that means if '
                              'you win a $1 million service contract, at least 500,000 worth of that work '
                              'must be done by people on your payroll" and "you can subcontract up to 49% '
                              'but you are doing the majority of the work" [Diamond Hunter Enterprises — '
                              'FU0ETCliPas @ 00:07:54], with special trade construction requiring "at '
                              'least 25% with your own employees" [Diamond Hunter Enterprises — '
                              'FU0ETCliPas @ 00:08:15]. Squared Compass adds that paperwork failure alone '
                              'bites: the order hit "every active 8A participant to submit detailed '
                              'financial records covering the last three years" [Squared Compass — '
                              '5oA79d8kaIQ @ 00:01:04], and consequences include "termination from the ADA '
                              'program, contract suspensions, referrals for other investigations" because '
                              '"in this environment, disorganization is treated the same as risk" [Squared '
                              'Compass — 5oA79d8kaIQ @ 00:02:14].'],
               'table': {'caption': 'Firsthand failure modes and the economics check each practitioner '
                                    'applied [ASI Education — 2VXnP0YGxMk @ 00:40:29]',
                         'headers': ['Failure Mode',
                                     'What Went Wrong',
                                     'Operator Correction',
                                     'Expert Source'],
                         'rows': [['Quote filtered before evaluation',
                                   'Sent six days early yet absent from the 15 quotations received',
                                   'Email the contracting officer directly to confirm receipt of the quote',
                                   '[ASI Education — 2VXnP0YGxMk @ 00:39:12]'],
                                  ['Protest economics upside down',
                                   'First-year award value was only $43,000 plus options',
                                   'Weigh contract value to the business before investing in the fight',
                                   '[ASI Education — 2VXnP0YGxMk @ 00:52:21]'],
                                  ['Mislabeled grievance document',
                                   'A complaint email was treated as if it were a claim',
                                   'Identify relief sought, events, terms, and submission route first',
                                   '[Win Government Contracts with GovSuccess — 2nm-xn45crc @ 00:01:18]'],
                                  ['Unauthorized work stoppage',
                                   'Assumed a pending protest released performance obligations',
                                   'Confirm actual stop-work, suspension, or continued-performance '
                                   'direction',
                                   '[Win Government Contracts with GovSuccess — 2nm-xn45crc @ 00:03:07]'],
                                  ['Pass-through self-performance breach',
                                   'Firm subcontracted the work instead of performing it itself',
                                   'Keep at least 500,000 of a $1 million services award on payroll',
                                   '[Diamond Hunter Enterprises — FU0ETCliPas @ 00:07:54]'],
                                  ['Records disorganization during the data call',
                                   'Incomplete or missing submissions triggered immediate consequences',
                                   'Records organized, systems aligned, nothing assumed before the '
                                   'deadline',
                                   '[Squared Compass — 5oA79d8kaIQ @ 00:03:32]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Gate Every Challenge and Every Data Call Before You Spend a Dollar',
                           'body': 'Nothing moves until the paperwork character, the forum, the clock, and '
                                   'the self-performance math are each verified on the record, because "an '
                                   'objection to an award and a disagreement under an existing contract '
                                   'are different problems" [Win Government Contracts with GovSuccess — '
                                   "2nm-xn45crc @ 00:00:00] and because the contracting officer's stated "
                                   'position was that "the onus is on the contractor to ensure all '
                                   'communications are properly evaluated" [ASI Education — 2VXnP0YGxMk @ '
                                   '00:40:29].',
                           'items': ['Confirm standing before drafting anything, since "not just anyone '
                                     'can file" and the protester must be an interested party with direct '
                                     'economic interest [KTHQ — w0UiMdExzNU @ 00:00:14].',
                                     'Do not let internal scheduling eat the clock, because "waiting for '
                                     'an internal leadership meeting can consume time that the legal '
                                     'process does not give back" [Win Government Contracts with '
                                     'GovSuccess — 2nm-xn45crc @ 00:02:32].',
                                     'Prove the self-performance split on every services award: "you can '
                                     'subcontract up to 49% but you are doing the majority of the work" '
                                     '[Diamond Hunter Enterprises — FU0ETCliPas @ 00:07:54].',
                                     'Treat the data call as existential even with clean hands, since '
                                     'missing it triggers "termination from the ADA program, contract '
                                     'suspensions, referrals for other investigations" [Squared Compass — '
                                     '5oA79d8kaIQ @ 00:01:55].']},
               'key_metrics': [{'label': 'Quotations the contracting officer actually received',
                                'metric': 'Quotations the contracting officer actually received',
                                'value': '15 quotations by the July 29th closing date',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Casey's timely-sent quote was not among them, and the protest "
                                           'failed.',
                                'source': '[ASI Education — 2VXnP0YGxMk @ 00:39:12]'},
                               {'label': 'Self-performance floor on a services award',
                                'metric': 'Self-performance floor on a services award',
                                'value': '500,000 of a $1 million contract on payroll',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The arithmetic used to debunk middleman pass-through coaching.',
                                'source': '[Diamond Hunter Enterprises — FU0ETCliPas @ 00:07:54]'},
                               {'label': 'Records window demanded of every active 8(a) firm',
                                'metric': 'Records window demanded of every active 8(a) firm',
                                'value': 'the last three years',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Universal scope, not a sample, covering ledgers, bank '
                                           'statements, and payroll.',
                                'source': '[Squared Compass — 5oA79d8kaIQ @ 00:01:04]'},
                               {'label': 'SBA overpayment recovery performance since FY2020',
                                'metric': 'SBA overpayment recovery performance since FY2020',
                                'value': 'less than 8% of overpayments identified for recovery',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Why prevention beats clawback once an error is already out the '
                                           'door.',
                                'source': '[U.S. Government Accountability Office (GAO) — lOFUaO5GRaU @ '
                                          '00:04:59]'}]}],
 'pull_quote': 'So, 14% is real, but it is not the odds. [GovCon: The Prime Ledger — VbeyAyvBxio @ '
               '00:00:55]',
 'diagram_id': 'diag-02',
 'action_checklist': ['Request a debriefing immediately after the award notice, since "a losing offerer '
                      'can ask for a debriefing within 3 days of the award notice" [GovCon: The Prime '
                      'Ledger — VbeyAyvBxio @ 00:00:38].',
                      'Raise solicitation defects before the due date, because "problems in the '
                      'solicitation have to be protested before proposals are due" [KTHQ — w0UiMdExzNU @ '
                      '00:00:44].',
                      'Pull the full record set first — "all proposals submitted by other biders all '
                      'Communications concerning the process and all scoring records" [Fojo Dell\'Orfano, '
                      'PLLC — ktOqT6fZPhY @ 00:00:58].',
                      'Build a timestamped file of solicitation dates, amendments, award notice, '
                      'debriefing request, and communications rather than relying on a copied countdown '
                      '[Win Government Contracts with GovSuccess — 2nm-xn45crc @ 00:01:55].',
                      'Disclose conflicts the moment they surface, since "subp part 9.5 is OCIs, '
                      'organizational conflicts of interest in their contractor has the obligation to '
                      'immediately disclose" [ASI Education — bP14z--7CxE @ 00:41:24].',
                      'Check your certification status daily, because "SBA does not necessarily alert the '
                      'firm that they\'re now unsuspended" [GovCon Intelligence — 9EFJRCxxHK0 @ '
                      '00:02:20].'],
 'statutory_citations': [{'title': 'KTHQ — Bid Protests: How to Challenge a Government Award | Government '
                                   'Contracting Basics [00:00:30]',
                          'url': 'https://www.youtube.com/watch?v=w0UiMdExzNU&t=30s',
                          'relevance': 'Primary practitioner testimony on forum selection, the 35-day '
                                       "agency route, and GAO's 100-day decision clock."},
                         {'title': "GovCon: The Prime Ledger — GAO's 14% sustain rate in FY2025 is not the "
                                   'whole story [00:00:22]',
                          'url': 'https://www.youtube.com/watch?v=VbeyAyvBxio&t=22s',
                          'relevance': 'Primary practitioner testimony on reading sustain rate against '
                                       'effectiveness rate before filing.'},
                         {'title': 'Diamond Hunter Enterprises — 8(a) Program Fraud: Government '
                                   'Contracting Pass-Through Audit [00:07:54]',
                          'url': 'https://www.youtube.com/watch?v=FU0ETCliPas&t=474s',
                          'relevance': 'Primary practitioner testimony on limitations-on-subcontracting '
                                       'math and pass-through enforcement outcomes.'},
                         {'title': 'Squared Compass — The SBA Is Auditing Every 8(a) Contractor And You '
                                   'May Be Next [00:01:04]',
                          'url': 'https://www.youtube.com/watch?v=5oA79d8kaIQ&t=64s',
                          'relevance': 'Primary practitioner testimony on the universal three-year records '
                                       'demand and its consequences.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'w0UiMdExzNU',
                       'title': 'Bid Protests: How to Challenge a Government Award | Government '
                                'Contracting Basics',
                       'channel': 'KTHQ',
                       'author': 'KTHQ',
                       'text': "It's the quickest and cheapest route, and agencies aim to answer within 35 "
                               'days.',
                       'tip': 'It has to decide within 100 days, and agencies almost always follow its '
                              'recommendations.',
                       'timestamp': 30,
                       'timestamp_seconds': 30,
                       'timestamp_label': '[00:00:30]',
                       'url': 'https://www.youtube.com/watch?v=w0UiMdExzNU&t=30s',
                       'markdown': '[00:00:30](https://www.youtube.com/watch?v=w0UiMdExzNU&t=30s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'w0UiMdExzNU',
                       'title': 'Bid Protests: How to Challenge a Government Award | Government '
                                'Contracting Basics',
                       'channel': 'KTHQ',
                       'author': 'KTHQ',
                       'text': 'But agencies often fix problems on their own first, so protesters get some '
                               'kind of relief about half the time.',
                       'tip': 'But agencies often fix problems on their own first, so protesters get some '
                              'kind of relief about half the time.',
                       'timestamp': 72,
                       'timestamp_seconds': 72,
                       'timestamp_label': '[00:01:12]',
                       'url': 'https://www.youtube.com/watch?v=w0UiMdExzNU&t=72s',
                       'markdown': '[00:01:12](https://www.youtube.com/watch?v=w0UiMdExzNU&t=72s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VbeyAyvBxio',
                       'title': "GAO's 14% sustain rate in FY2025 is not the whole story",
                       'channel': 'GovCon: The Prime Ledger',
                       'author': 'GovCon: The Prime Ledger',
                       'text': 'That is how often a protester got some form of relief, either from a '
                               'sustain or because the agency took corrective action instead of defending.',
                       'tip': 'That is how often a protester got some form of relief, either from a '
                              'sustain or because the agency took corrective action instead of defending.',
                       'timestamp': 22,
                       'timestamp_seconds': 22,
                       'timestamp_label': '[00:00:22]',
                       'url': 'https://www.youtube.com/watch?v=VbeyAyvBxio&t=22s',
                       'markdown': '[00:00:22](https://www.youtube.com/watch?v=VbeyAyvBxio&t=22s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'VbeyAyvBxio',
                       'title': "GAO's 14% sustain rate in FY2025 is not the whole story",
                       'channel': 'GovCon: The Prime Ledger',
                       'author': 'GovCon: The Prime Ledger',
                       'text': 'A losing offerer can ask for a debriefing within 3 days of the award '
                               'notice.',
                       'tip': 'A losing offerer can ask for a debriefing within 3 days of the award '
                              'notice.',
                       'timestamp': 38,
                       'timestamp_seconds': 38,
                       'timestamp_label': '[00:00:38]',
                       'url': 'https://www.youtube.com/watch?v=VbeyAyvBxio&t=38s',
                       'markdown': '[00:00:38](https://www.youtube.com/watch?v=VbeyAyvBxio&t=38s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2VXnP0YGxMk',
                       'title': 'Government Spam Filter Sparks GAO Protest! Plus DOW New OT Rules & Army '
                                'Acquisition Reform: Ep 8',
                       'channel': 'ASI Education',
                       'author': 'ASI Education',
                       'text': "And then, so the contracting officer declined to consider Casey's "
                               'quotation, stating that the onus is on the contractor to ensure all '
                               'communications are properly evaluated.',
                       'tip': "And then, so the contracting officer declined to consider Casey's "
                              'quotation, stating that the onus is on the contractor to ensure all '
                              'communications are properly evaluated.',
                       'timestamp': 2429,
                       'timestamp_seconds': 2429,
                       'timestamp_label': '[00:40:29]',
                       'url': 'https://www.youtube.com/watch?v=2VXnP0YGxMk&t=2429s',
                       'markdown': '[00:40:29](https://www.youtube.com/watch?v=2VXnP0YGxMk&t=2429s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2VXnP0YGxMk',
                       'title': 'Government Spam Filter Sparks GAO Protest! Plus DOW New OT Rules & Army '
                                'Acquisition Reform: Ep 8',
                       'channel': 'ASI Education',
                       'author': 'ASI Education',
                       'text': "By the solicitation's closing date of July 29th, the contracting officer "
                               'received 15 quotations in the email box to include uh Brun who won.',
                       'tip': 'And so the record shows that Casey sent its quotation to the email address '
                              'specified in the solicitation on July 23rd 859 a.m.',
                       'timestamp': 2352,
                       'timestamp_seconds': 2352,
                       'timestamp_label': '[00:39:12]',
                       'url': 'https://www.youtube.com/watch?v=2VXnP0YGxMk&t=2352s',
                       'markdown': '[00:39:12](https://www.youtube.com/watch?v=2VXnP0YGxMk&t=2352s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ktOqT6fZPhY',
                       'title': 'How to Protest Government Contract Awards',
                       'channel': "Fojo Dell'Orfano, PLLC",
                       'author': "Fojo Dell'Orfano, PLLC",
                       'text': 'The battle is one or lost in a lawsuit at the very beginning when you can '
                               'request a preliminary injunction which is where the court stops '
                               'performance of the contract.',
                       'tip': 'If you can succeed in convincing the court to grant that request the agency '
                              "will likely rebid the contract and then you'll have a second bite at the "
                              'Apple.',
                       'timestamp': 108,
                       'timestamp_seconds': 108,
                       'timestamp_label': '[00:01:48]',
                       'url': 'https://www.youtube.com/watch?v=ktOqT6fZPhY&t=108s',
                       'markdown': '[00:01:48](https://www.youtube.com/watch?v=ktOqT6fZPhY&t=108s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ktOqT6fZPhY',
                       'title': 'How to Protest Government Contract Awards',
                       'channel': "Fojo Dell'Orfano, PLLC",
                       'author': "Fojo Dell'Orfano, PLLC",
                       'text': 'These include all proposals submitted by other biders all Communications '
                               'concerning the process and all scoring records.',
                       'tip': 'These include all proposals submitted by other biders all Communications '
                              'concerning the process and all scoring records.',
                       'timestamp': 58,
                       'timestamp_seconds': 58,
                       'timestamp_label': '[00:00:58]',
                       'url': 'https://www.youtube.com/watch?v=ktOqT6fZPhY&t=58s',
                       'markdown': '[00:00:58](https://www.youtube.com/watch?v=ktOqT6fZPhY&t=58s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bP14z--7CxE',
                       'title': 'RFO Lawsuit, FAR Part 16, 8(a) Changes & the “Ms. X” GAO Protest: The FAR '
                                'is Lava Episode 2',
                       'channel': 'ASI Education',
                       'author': 'ASI Education',
                       'text': 'So subp part 9.5 is OCIs, organizational conflicts of interest in their '
                               'contractor has the obligation to immediately disclose.',
                       'tip': 'So subp part 9.5 is OCIs, organizational conflicts of interest in their '
                              'contractor has the obligation to immediately disclose.',
                       'timestamp': 2484,
                       'timestamp_seconds': 2484,
                       'timestamp_label': '[00:41:24]',
                       'url': 'https://www.youtube.com/watch?v=bP14z--7CxE&t=2484s',
                       'markdown': '[00:41:24](https://www.youtube.com/watch?v=bP14z--7CxE&t=2484s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bP14z--7CxE',
                       'title': 'RFO Lawsuit, FAR Part 16, 8(a) Changes & the “Ms. X” GAO Protest: The FAR '
                                'is Lava Episode 2',
                       'channel': 'ASI Education',
                       'author': 'ASI Education',
                       'text': 'They actually took corrective action.',
                       'tip': 'They actually took corrective action.',
                       'timestamp': 2389,
                       'timestamp_seconds': 2389,
                       'timestamp_label': '[00:39:49]',
                       'url': 'https://www.youtube.com/watch?v=bP14z--7CxE&t=2389s',
                       'markdown': '[00:39:49](https://www.youtube.com/watch?v=bP14z--7CxE&t=2389s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2nm-xn45crc',
                       'title': 'DFARS Part 233 (Simplified) | Identify the Process Before You Escalate',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'Do not assume that a protest automatically authorizes the contractor to '
                               'stop work.',
                       'tip': 'Do not assume that a protest automatically authorizes the contractor to '
                              'stop work.',
                       'timestamp': 207,
                       'timestamp_seconds': 207,
                       'timestamp_label': '[00:03:27]',
                       'url': 'https://www.youtube.com/watch?v=2nm-xn45crc&t=207s',
                       'markdown': '[00:03:27](https://www.youtube.com/watch?v=2nm-xn45crc&t=207s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2nm-xn45crc',
                       'title': 'DFARS Part 233 (Simplified) | Identify the Process Before You Escalate',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'A complaint email is not automatically a valid claim.',
                       'tip': 'The title on a document does not settle its legal character.',
                       'timestamp': 78,
                       'timestamp_seconds': 78,
                       'timestamp_label': '[00:01:18]',
                       'url': 'https://www.youtube.com/watch?v=2nm-xn45crc&t=78s',
                       'markdown': '[00:01:18](https://www.youtube.com/watch?v=2nm-xn45crc&t=78s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'lOFUaO5GRaU',
                       'title': 'The Small Business Administration: How Much Money is Lost to Payment '
                                'Errors?',
                       'channel': 'U.S. Government Accountability Office (GAO)',
                       'author': 'U.S. Government Accountability Office (GAO)',
                       'text': 'So, since fiscal year 2020, SBA has recovered less than 8% of the '
                               "overpayments that it's identified for recovery.",
                       'tip': 'So, since fiscal year 2020, SBA has recovered less than 8% of the '
                              "overpayments that it's identified for recovery.",
                       'timestamp': 299,
                       'timestamp_seconds': 299,
                       'timestamp_label': '[00:04:59]',
                       'url': 'https://www.youtube.com/watch?v=lOFUaO5GRaU&t=299s',
                       'markdown': '[00:04:59](https://www.youtube.com/watch?v=lOFUaO5GRaU&t=299s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g8mULNLar6c',
                       'title': 'FAR Part 24 (Simplified) | Protect Personal Information and Handle FOIA '
                                'Carefully',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': "A competitive proposal in the government's possession is not disclosed "
                               'under FOIA.',
                       'tip': 'Do not read that as automatic public release.',
                       'timestamp': 217,
                       'timestamp_seconds': 217,
                       'timestamp_label': '[00:03:37]',
                       'url': 'https://www.youtube.com/watch?v=g8mULNLar6c&t=217s',
                       'markdown': '[00:03:37](https://www.youtube.com/watch?v=g8mULNLar6c&t=217s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Rhbxufv-hMs',
                       'title': "GSA's New AI Rule Just Changed What Every Federal Contractor Can Do With "
                                'Your Data',
                       'channel': 'Namauu Technological & Industrial (NTI)',
                       'author': 'Namauu Technological & Industrial (NTI)',
                       'text': 'Contractors get 120 days to disclose how a model actually uses agency '
                               'data.',
                       'tip': 'Every access has to generate an audit log.',
                       'timestamp': 19,
                       'timestamp_seconds': 19,
                       'timestamp_label': '[00:00:19]',
                       'url': 'https://www.youtube.com/watch?v=Rhbxufv-hMs&t=19s',
                       'markdown': '[00:00:19](https://www.youtube.com/watch?v=Rhbxufv-hMs&t=19s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FU0ETCliPas',
                       'title': '8(a) Program Fraud: Government Contracting Pass-Through Audit | Donald '
                                'Trump Administration',
                       'channel': 'Diamond Hunter Enterprises',
                       'author': 'Diamond Hunter Enterprises',
                       'text': 'That means if you win a $1 million service contract, at least 500,000 '
                               'worth of that work must be done by people on your payroll.',
                       'tip': 'You can subcontract up to 49% but you are doing the majority of the work.',
                       'timestamp': 474,
                       'timestamp_seconds': 474,
                       'timestamp_label': '[00:07:54]',
                       'url': 'https://www.youtube.com/watch?v=FU0ETCliPas&t=474s',
                       'markdown': '[00:07:54](https://www.youtube.com/watch?v=FU0ETCliPas&t=474s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bfLkQjr2-BA',
                       'title': "SBA's Proposed 8(a) Rule Changes Explained | What Every Federal "
                                'Contractor Needs to Know',
                       'channel': 'GCP',
                       'author': 'GCP',
                       'text': 'I think most people are aware SBA has not approved a single ADA '
                               'application since August of 2025.',
                       'tip': 'I think most people are aware SBA has not approved a single ADA application '
                              'since August of 2025.',
                       'timestamp': 774,
                       'timestamp_seconds': 774,
                       'timestamp_label': '[00:12:54]',
                       'url': 'https://www.youtube.com/watch?v=bfLkQjr2-BA&t=774s',
                       'markdown': '[00:12:54](https://www.youtube.com/watch?v=bfLkQjr2-BA&t=774s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Hpyv_WkJupU',
                       'title': 'Government Contractors Should Be Worried About These New SBA Rules',
                       'channel': 'Squared Compass',
                       'author': 'Squared Compass',
                       'text': 'More than 1,000 firms were suspended after being deemed non-compliant with '
                               'this data request.',
                       'tip': 'More than 1,000 firms were suspended after being deemed non-compliant with '
                              'this data request.',
                       'timestamp': 177,
                       'timestamp_seconds': 177,
                       'timestamp_label': '[00:02:57]',
                       'url': 'https://www.youtube.com/watch?v=Hpyv_WkJupU&t=177s',
                       'markdown': '[00:02:57](https://www.youtube.com/watch?v=Hpyv_WkJupU&t=177s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OaiaBTxNXds',
                       'title': "SBA's 8(a) eligibility changes, the DoW Small Business Bill of Rights, "
                                "SBA's Reorg, and more",
                       'channel': 'GovCon Intelligence',
                       'author': 'GovCon Intelligence',
                       'text': 'The citizen must establish that the discrimination, bias, or favoritism '
                               'conferred material harm on the citizen.',
                       'tip': 'The citizen must establish that the discrimination, bias, or favoritism '
                              'conferred material harm on the citizen.',
                       'timestamp': 409,
                       'timestamp_seconds': 409,
                       'timestamp_label': '[00:06:49]',
                       'url': 'https://www.youtube.com/watch?v=OaiaBTxNXds&t=409s',
                       'markdown': '[00:06:49](https://www.youtube.com/watch?v=OaiaBTxNXds&t=409s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9EFJRCxxHK0',
                       'title': 'Update on 8(a) suspensions, new cases on disadvantage, and policy '
                                'predictions',
                       'channel': 'GovCon Intelligence',
                       'author': 'GovCon Intelligence',
                       'text': "SBA does not necessarily alert the firm that they're now unsuspended.",
                       'tip': "SBA does not necessarily alert the firm that they're now unsuspended.",
                       'timestamp': 140,
                       'timestamp_seconds': 140,
                       'timestamp_label': '[00:02:20]',
                       'url': 'https://www.youtube.com/watch?v=9EFJRCxxHK0&t=140s',
                       'markdown': '[00:02:20](https://www.youtube.com/watch?v=9EFJRCxxHK0&t=140s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5oA79d8kaIQ',
                       'title': 'The SBA Is Auditing Every 8(a) Contractor And You May Be Next',
                       'channel': 'Squared Compass',
                       'author': 'Squared Compass',
                       'text': 'The SBA issued an order requiring every active 8A participant to submit '
                               'detailed financial records covering the last three years.',
                       'tip': 'The SBA issued an order requiring every active 8A participant to submit '
                              'detailed financial records covering the last three years.',
                       'timestamp': 64,
                       'timestamp_seconds': 64,
                       'timestamp_label': '[00:01:04]',
                       'url': 'https://www.youtube.com/watch?v=5oA79d8kaIQ&t=64s',
                       'markdown': '[00:01:04](https://www.youtube.com/watch?v=5oA79d8kaIQ&t=64s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eK31Jki66AA',
                       'title': 'The Federal Acquisition Regulation (FAR) in 2026: Government Contracting '
                                'For Beginners',
                       'channel': 'Diamond Hunter Enterprises',
                       'author': 'Diamond Hunter Enterprises',
                       'text': 'By ignoring the far could lead to contract misunderstandings or even '
                               'compliance violations mastering it sets you up for a success.',
                       'tip': "It is the Bible for contractors the far is non-negotiable it's your "
                              'reference for everything from bidding on contracts to managing performance '
                              'and resolving disputes.',
                       'timestamp': 181,
                       'timestamp_seconds': 181,
                       'timestamp_label': '[00:03:01]',
                       'url': 'https://www.youtube.com/watch?v=eK31Jki66AA&t=181s',
                       'markdown': '[00:03:01](https://www.youtube.com/watch?v=eK31Jki66AA&t=181s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'}]}
