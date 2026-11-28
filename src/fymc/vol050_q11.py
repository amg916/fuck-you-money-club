from __future__ import annotations

CHAPTER_11 = {'id': 'Q11',
 'chapter_id': 'Q11',
 'chapter_number': 11,
 'question_number': 11,
 'slug': 'dfars-parts-that-decide-the-deal',
 'question_prompt': 'Which defense acquisition rules decide whether my award is profitable, and what do I '
                    'have to verify before I promise a preference or price the work?',
 'kicker': 'Q11 / THE BIG MONEY PLAYBOOKS',
 'title': 'Defense Contracting Rules: The DFARS Parts That Decide the Deal',
 'subtitle': 'DFARS small business programs, verifying a socioeconomic program before promising a '
             'preference, clarifying specifications and item identification before pricing, contract '
             'types, foreign acquisition and domestic source restrictions, funding versus obligation '
             'versus payment, construction project requirements, contract administration authority and '
             'evidence, reading clauses and alternates before committing, use of government sources, the '
             'DFARS overhaul, and the economics of building a defense contracting company',
 'layout_template': 'chapter_opener',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one claim: in defense work the clause text, not the '
                      'opportunity notice, decides whether a price survives. Carol Wolf reports the DFARS '
                      'overhaul moved structure while leaving substance intact, with class deviations '
                      'implementing each revised part effective February 1st and no practitioner guide on '
                      'the DFARS side. Philip Lee breaks the domestic-content math at 65% rising to 75% in '
                      "calendar year 2029, plus DoD's 50% unreasonable-cost evaluation factor. GovSuccess "
                      'lessons push an eight-field worksheet discipline before pricing. Titan Capital '
                      'supplies the economics: 12 to 18 month clearance processing, 5 to 8 years as a '
                      'subcontractor, 8% to 12% fixed-price production margins. Kizzy Parks disagrees on '
                      'entry cost entirely. [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:12:15] '
                      '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ 00:07:50] [Titan '
                      'Capital — HgEpGDTB6O4 @ 00:04:15] [Titan Capital — HgEpGDTB6O4 @ 00:03:03]',
 'key_metrics': [{'label': 'Domestic content threshold under the Buy American analysis',
                  'metric': 'Domestic content threshold under the Buy American analysis',
                  'value': 'components must exceed 65% currently, increasing to 75% in calendar year 2029',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Philip Lee of McCarter & English states the standard for determining whether '
                             'a product is domestic, noting COTS items are not included under the Buy '
                             'American Act.',
                  'source': '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ 00:07:50]'},
                 {'label': 'DoD unreasonable-cost evaluation factor versus FAR',
                  'metric': 'DoD unreasonable-cost evaluation factor versus FAR',
                  'value': 'DoD uses 50%, FAR uses 20 or 30% depending on offeror size',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Philip Lee contrasts the evaluation factor DoD applies when deciding whether '
                             'costs are unreasonable against the civilian-side figures tied to offeror '
                             'size.',
                  'source': '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ 00:18:50]'},
                 {'label': 'Fixed-price production margin in defense manufacturing',
                  'metric': 'Fixed-price production margin in defense manufacturing',
                  'value': '8% to 12%',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Titan Capital reports margins on fixed-price production are thinner than '
                             'cost-plus but volume is predictable and cash flow is stable.',
                  'source': '[Titan Capital — HgEpGDTB6O4 @ 00:04:15]'},
                 {'label': 'Clearance processing time before defense work can begin',
                  'metric': 'Clearance processing time before defense work can begin',
                  'value': '12 to 18 months',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Titan Capital reports current processing times for the clearance step that '
                             'follows DCSA registration and facility audit.',
                  'source': '[Titan Capital — HgEpGDTB6O4 @ 00:01:02]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The agreement across every speaker working this material is blunt: the '
                              'DFARS is not a reference library you consult after award, it is the '
                              'instrument that prices the deal. Carol Wolf of Nixon Peabody, whose '
                              'practice is focused entirely on government contracts, describes a portfolio '
                              'where three versions of the same text can be live at once — legacy, interim '
                              'class deviation, and final [Public Contracting Institute (PCI) — '
                              'g1YqRPFBK18 @ 00:13:48]. She reports the class deviations implementing each '
                              'of the revised DFARS parts were effective February 1st of this year, and '
                              'that the Department adopted the overhauled FAR by class deviation as of '
                              'February 1st, 2026 [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
                              '00:12:15]. The GovSuccess lessons state the same premise from the pricing '
                              'seat: a defense construction price is only as reliable as the scope and '
                              'conditions behind it [Win Government Contracts with GovSuccess — '
                              'E4oQvrF_J_Q @ 00:00:00], and a clause list is not a compliance plan [Win '
                              'Government Contracts with GovSuccess — aWfo-lC-lfA @ 00:00:00]. The shared '
                              'baseline prerequisite is structural literacy: the DFARS structure mirrors '
                              'the FAR, FAR part 1 maps to DFARS part 201 and FAR 52 maps to DFARS 252, '
                              'with both sitting in title 48 CFR where the DFARS is chapter two [How To '
                              'Sell To & Win Federal Government Contracts — jedWdhmsvNk @ 00:19:34].',
                              'The second point of consensus is that reading one document is never enough. '
                              'Karen Harbaugh of Squire Patton Boggs instructs contractors to read the '
                              'DFARS, the FAR, and the PGI together [How To Sell To & Win Federal '
                              'Government Contracts — p5v2EU1kIPg @ 00:11:28], and the GovSuccess Part 232 '
                              'lesson repeats the pattern — read FAR Part 32, DFARS Part 232, the '
                              'authorized deviations, and the actual contract together, checking the '
                              'current attachment before relying on any paragraph number or threshold [Win '
                              'Government Contracts with GovSuccess — oPUdlPFO4gA @ 00:00:21]. Carol Wolf '
                              "sharpens this into a warning about the overhaul's 'keep, cut, and move' "
                              'design: non-statutory text relocated to the PGI is not gone, contracting '
                              'officers may still apply it, but contractors lose the regulatory text to '
                              'point to [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:22:08]. She '
                              "flags the sharper cost — unlike the FAR side, there isn't a similar "
                              'practitioner album or change explanation for the DFARS, and she calls that '
                              'a real cost requiring deliberately assigned ownership [Public Contracting '
                              'Institute (PCI) — g1YqRPFBK18 @ 00:19:52]. The Part 211 lesson phrases the '
                              'same instruction as a pricing rule: separate what the business knows from '
                              'what it expects [Win Government Contracts with GovSuccess — BaTdiLTJnZE @ '
                              '00:01:14].',
                              'Third, every speaker ties the clause to real money and real exposure rather '
                              'than paperwork. Philip Lee of McCarter & English warns that you do not want '
                              'to fail to comply with the clause because it can put you at risk for a '
                              'whole host of things, terminations and potential False Claims Act liability '
                              'as well [How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ '
                              "00:39:12]. Carol Wolf confirms the enforcement picture hasn't changed under "
                              'the overhaul, and that a renumbered, confusing clause is not going to be an '
                              'excuse for an inaccurate representation [Public Contracting Institute (PCI) '
                              '— g1YqRPFBK18 @ 00:40:32]. She points to a record-breaking 13 million '
                              'settlement earlier that month plus another 5 million dollar settlement the '
                              'prior week [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:41:24]. '
                              'On the economics side, Titan Capital frames the entry barrier the clauses '
                              'create: DCSA registration, facility audit, no foreign nationals in control '
                              'positions, and processing times currently running 12 to 18 months [Titan '
                              'Capital — HgEpGDTB6O4 @ 00:01:02]. Eric Harendine of Crowell & Moring '
                              'closes the loop — understanding the specific clauses in DFARS 252 is '
                              'essential for successful contracting and avoiding potential problems [How '
                              'To Sell To & Win Federal Government Contracts — CwoSMXUXxaQ @ 00:10:03].'],
               'table': {'caption': 'Baseline DFARS prerequisites the practitioners agree on before a '
                                    'defense price goes out the door [Public Contracting Institute (PCI) — '
                                    'g1YqRPFBK18 @ 00:12:15]',
                         'headers': ['Prerequisite',
                                     'What the Speaker Reports',
                                     'Stated Figure or Date',
                                     'Expert Source'],
                         'rows': [['Confirm which clause version your contract actually carries',
                                   'Class deviations implementing each revised DFARS part took effect, and '
                                   'the Department adopted the overhauled FAR by class deviation',
                                   'Effective February 1st; FAR adoption as of February 1st, 2026',
                                   '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:12:15]'],
                                  ['Know that renumbering does not relieve any cyber obligation',
                                   '7012 keeps the same number, is now prescribed at 240 370, is not '
                                   'substantively changed, and still requires 800-171 controls plus '
                                   'subcontractor flow down',
                                   'Same clause, new home; only the CO instruction location moved',
                                   '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:27:53]'],
                                  ['Run the domestic-content math before promising a domestic end product',
                                   'Cost of components must exceed the current percentage standard, which '
                                   'rises later in the decade; mere assembly does not count as '
                                   'manufacturing',
                                   'Exceed 65% currently, increasing to 75% in calendar year 2029',
                                   '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ '
                                   '00:07:50]'],
                                  ['Treat the clause number mapping as navigation, not substance',
                                   'The DFARS structure mirrors the FAR part for part, with both codified '
                                   'in the same title of the Code of Federal Regulations',
                                   'FAR part 1 equals DFARS part 201; FAR 52 equals DFARS 252; DFARS is '
                                   'chapter two',
                                   '[How To Sell To & Win Federal Government Contracts — jedWdhmsvNk @ '
                                   '00:19:34]'],
                                  ['Read the clause, the prescription, and the deviation together',
                                   'The prescription guides Government selection while the incorporated '
                                   'text states what the offeror or contractor actually owes, and FAR 52 '
                                   'must not be confused with DFARS 252',
                                   'Overhaul index also identifies a FAR Part fifty-two deviation',
                                   '[Win Government Contracts with GovSuccess — aWfo-lC-lfA @ 00:00:53]'],
                                  ['Price the clearance and facility runway into the business case',
                                   'Entry requires DCSA registration, facility audit, and no foreign '
                                   'nationals in control positions before clearance clears',
                                   'Processing times currently run 12 to 18 months',
                                   '[Titan Capital — HgEpGDTB6O4 @ 00:01:02]']]},
               'key_takeaways': ['Three versions of the same clause can be live across one portfolio: '
                                 'legacy, interim class deviation, and final [Public Contracting Institute '
                                 '(PCI) — g1YqRPFBK18 @ 00:13:48].',
                                 "The structure changed, but the substance largely didn't [Public "
                                 'Contracting Institute (PCI) — g1YqRPFBK18 @ 01:04:41].',
                                 'Noncompliance with a flowdown clause invites terminations and potential '
                                 'False Claims Act liability [How To Sell To & Win Federal Government '
                                 'Contracts — bjNt3sOWZQs @ 00:39:12].']},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The mechanics start with contract type, because that single selection sets '
                              'who eats the overrun. Karen Harbaugh notes contracting officers are the '
                              'ones primarily responsible for selecting and negotiating the most '
                              'appropriate contract type, and that under firm-fixed-price the contractor '
                              'bears the risk of any increased cost of performance but also benefits from '
                              'the lowest performance cost [How To Sell To & Win Federal Government '
                              'Contracts — p5v2EU1kIPg @ 00:13:49]. She gives the hard thresholds: '
                              'economic price adjustment requires a total price exceeding the simplified '
                              'acquisition threshold, currently set to increase from $250,000 to $350,000 '
                              'later that year, with performance not completed within 6 months [How To '
                              'Sell To & Win Federal Government Contracts — p5v2EU1kIPg @ 00:15:02]. '
                              'Cost-plus-fixed-fee is barred for military construction appropriations '
                              'contracts exceeding $25,000 performed in the US except Alaska [How To Sell '
                              'To & Win Federal Government Contracts — p5v2EU1kIPg @ 00:21:39]. Titan '
                              "Capital supplies the margin consequence from the owner's chair: negotiated "
                              'fee on cost-plus typically runs 5% to 15% of total contract cost with the '
                              'contractor bearing almost no cost risk [Titan Capital — HgEpGDTB6O4 @ '
                              '00:03:03], while margins on fixed price production are thinner, 8% to 12%, '
                              'but volume is predictable and cash flow is stable [Titan Capital — '
                              'HgEpGDTB6O4 @ 00:04:15].',
                              'Next comes the foreign-acquisition screen, which Philip Lee treats as the '
                              'highest-risk arithmetic in the building. He frames the Buy American Act as '
                              'a domestic preference rather than a prohibition, with COTS items excluded, '
                              'and sets the component-cost test at exceeding 65% currently and increasing '
                              'to 75% in calendar year 2029 [How To Sell To & Win Federal Government '
                              'Contracts — bjNt3sOWZQs @ 00:07:50]. The fallback matters for bidders who '
                              'cannot clear the full threshold: an award before January 1, 2030 for an end '
                              'product exceeding 55% domestic content avoids requiring a contracting '
                              'officer non-availability determination [How To Sell To & Win Federal '
                              'Government Contracts — bjNt3sOWZQs @ 00:09:00]. For iron or steel end '
                              'products, foreign iron and steel must be less than 5% of the cost of all '
                              'other components [How To Sell To & Win Federal Government Contracts — '
                              'bjNt3sOWZQs @ 00:12:51]. On evaluation, DoD uses an evaluation factor of '
                              "50% in determining whether the costs are unreasonable, against the FAR's 20 "
                              'or 30% depending on offeror size [How To Sell To & Win Federal Government '
                              'Contracts — bjNt3sOWZQs @ 00:18:50], and the Balance of Payments Program '
                              'carries an exception below the simplified acquisition threshold of 250,000 '
                              '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ '
                              '00:19:05].',
                              'The third mechanic is the clause-tracking apparatus Carol Wolf tells '
                              'contractors to stand up immediately. Build an inventory per contract '
                              'recording which version of each clause applies and the clause date, tagging '
                              'each as legacy, deviation, or mixed [Public Contracting Institute (PCI) — '
                              'g1YqRPFBK18 @ 00:47:32]; then build a crosswalk from the clause table, '
                              'treat it as a living document, and name one owner who checks the DARS page '
                              'regularly — maybe a spreadsheet [Public Contracting Institute (PCI) — '
                              'g1YqRPFBK18 @ 00:48:19]. She warns against flowing down clauses the prime '
                              "contract doesn't contain, such as 7019, since that creates obligations the "
                              "subcontractor doesn't actually owe to the government and raises sub "
                              'compliance cost that gets passed back [Public Contracting Institute (PCI) — '
                              'g1YqRPFBK18 @ 00:50:10]. Eric Harendine fills in the deadlines the tracker '
                              'must hold: cyber-incident report within 72 hours of discovery with '
                              'mandatory flowdown [How To Sell To & Win Federal Government Contracts — '
                              'CwoSMXUXxaQ @ 00:11:45], 7019 assessments valid for three years [How To '
                              'Sell To & Win Federal Government Contracts — CwoSMXUXxaQ @ 00:12:51], '
                              'public-release approval requests at least 10 business days before the '
                              'proposed date [How To Sell To & Win Federal Government Contracts — '
                              'CwoSMXUXxaQ @ 00:15:19], and business-system corrective action within 45 '
                              'days or payment withholding [How To Sell To & Win Federal Government '
                              'Contracts — CwoSMXUXxaQ @ 00:46:38].'],
               'table': {'caption': 'Street-level thresholds, deadlines, and unit economics as the '
                                    'speakers stated them [How To Sell To & Win Federal Government '
                                    'Contracts — p5v2EU1kIPg @ 00:15:02]',
                         'headers': ['Mechanic',
                                     'Trigger or Structure',
                                     'Exact Number Spoken',
                                     'Expert Source'],
                         'rows': [['Economic price adjustment eligibility on a defense buy',
                                   'Total price must exceed the simplified acquisition threshold and '
                                   'performance must not be completed within the stated window',
                                   'Currently set to increase from $250,000 to $350,000 later this year; '
                                   'not completed within 6 months',
                                   '[How To Sell To & Win Federal Government Contracts — p5v2EU1kIPg @ '
                                   '00:15:02]'],
                                  ['Incentive-contract point of departure in negotiation',
                                   'Share ratio and ceiling used as the starting posture for incentive '
                                   'structures under the pricing guidance',
                                   '100 120% ceiling and a 50-50 share ratio',
                                   '[How To Sell To & Win Federal Government Contracts — p5v2EU1kIPg @ '
                                   '00:25:09]'],
                                  ['Letter contract definitization deadline',
                                   'Undefinitized action must be definitized by whichever milestone '
                                   'arrives first after a qualifying proposal',
                                   'Earlier of 180 days after qualifying proposal or 50% of the '
                                   'not-to-exceed price',
                                   '[How To Sell To & Win Federal Government Contracts — p5v2EU1kIPg @ '
                                   '00:40:56]'],
                                  ['Iron and steel end product content screen',
                                   'Foreign iron and steel content is measured against the cost of all '
                                   'other components in the end product',
                                   'Foreign iron and steel must be less than 5% of cost of all other '
                                   'components',
                                   '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ '
                                   '00:12:51]'],
                                  ['Cyber incident and assessment clock the tracker must hold',
                                   'Safeguarding covered defense information under the cyber clause with '
                                   'mandatory subcontractor flowdown',
                                   'Cyber-incident report within 72 hours of discovery',
                                   '[How To Sell To & Win Federal Government Contracts — CwoSMXUXxaQ @ '
                                   '00:11:45]'],
                                  ['Subcontractor on-ramp before a direct award is realistic',
                                   'Past-performance gate forces new entrants to perform under a prime '
                                   'first, which the speaker calls the on-ramp',
                                   'Most companies spend 5 to 8 years on it before their first direct '
                                   'award',
                                   '[Titan Capital — HgEpGDTB6O4 @ 00:01:56]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What the practitioners actually do before they sign',
                           'body': 'These are the moves the speakers run personally rather than the ones '
                                   'they recommend in theory: verify the revision, build the evidence map, '
                                   'and never let a clause number stand in for a duty [Public Contracting '
                                   'Institute (PCI) — g1YqRPFBK18 @ 00:16:33] [Win Government Contracts '
                                   'with GovSuccess — aWfo-lC-lfA @ 00:01:51].',
                           'items': ['Check the DARS page for the current revision before relying on any '
                                     'clause text, including the slides in front of you, because next week '
                                     'could differ — the Part 240 deviation was already at revision three, '
                                     'dated September 3rd [Public Contracting Institute (PCI) — '
                                     'g1YqRPFBK18 @ 00:15:22].',
                                     'Identify the exact clause number, title, date, and alternate, '
                                     'because a citation copied from an earlier proposal can conceal a '
                                     'version difference [Win Government Contracts with GovSuccess — '
                                     'aWfo-lC-lfA @ 00:01:51].',
                                     'Build compliance around substance — the NIST 800-171 controls and '
                                     'the CMMC levels — not clause numbers, since renumbering is control '
                                     'F, find and replace [Public Contracting Institute (PCI) — '
                                     'g1YqRPFBK18 @ 00:59:01].',
                                     'Read modifications, options, and task orders carefully, because '
                                     'bilateral mods can swap legacy clauses for deviation clauses; assess '
                                     'whether the conversion is in your best interest before signing '
                                     '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:55:00].']},
               'sop_steps': [{'step': 1,
                              'title': 'Pin the governing text, not the familiar text',
                              'action': 'Pull the FAR part, the DFARS part, the authorized deviations, and '
                                        'the actual solicitation or contract and read them as one set.',
                              'detail': 'The Part 236 lesson names Class Deviation twenty twenty-six, O '
                                        'zero zero one nine as the text implementing the overhaul for '
                                        'construction and architect-engineer work, and warns against '
                                        'treating an old checklist as governing [Win Government Contracts '
                                        'with GovSuccess — E4oQvrF_J_Q @ 00:00:41]; the Part 232 lesson '
                                        'runs the identical drill against Class Deviation twenty '
                                        'twenty-six, O zero zero two two, checking the current attachment '
                                        'before relying on a paragraph number or threshold [Win Government '
                                        'Contracts with GovSuccess — oPUdlPFO4gA @ 00:00:21].'},
                             {'step': 2,
                              'title': 'Separate authority from courtesy in the postaward cast',
                              'action': 'Name the PCO, ACO, technical representatives, payment contacts, '
                                        'and specialist support, then record delegated versus retained '
                                        'responsibilities.',
                              'detail': 'A delegation has boundaries, and technical representative '
                                        'authority does not authorize changes to price, schedule, or scope '
                                        '— conflicts route through the authorized channel [Win Government '
                                        'Contracts with GovSuccess — E1c5Ttk1kg8 @ 00:01:48]; surveillance '
                                        'is not the same as acceptance, and submitting a document does not '
                                        'itself establish acceptance or entitlement to payment [Win '
                                        'Government Contracts with GovSuccess — oPUdlPFO4gA @ 00:03:43].'},
                             {'step': 3,
                              'title': 'Run the eight-field worksheet before the number leaves the '
                                       'building',
                              'action': 'Complete the eight-field preparation worksheet on the specific '
                                        'claim under review, stating the basis of the estimate and '
                                        'assigning each unresolved requirement to a named reviewer.',
                              'detail': 'Use a preparation worksheet with eight fields, taking the first '
                                        'four then the remaining four, and have a colleague outside the '
                                        'original discussion follow the record [Win Government Contracts '
                                        'with GovSuccess — BaTdiLTJnZE @ 00:03:28]; these eight fields '
                                        'create a usable handoff package when personnel, administrative '
                                        'offices, or performance conditions change [Win Government '
                                        'Contracts with GovSuccess — E1c5Ttk1kg8 @ 00:06:10].'},
                             {'step': 4,
                              'title': 'Fix the flowdowns to mirror your prime, then tell the supply base',
                              'action': 'Flow down only the clauses your prime contract contains, message '
                                        'suppliers on what remains live, and prepare for government audit '
                                        'of flow-down adequacy.',
                              'detail': "Do not flow down clauses the prime contract doesn't contain such "
                                        'as 7019, since that creates obligations your subcontractor '
                                        "doesn't actually owe to the government [Public Contracting "
                                        'Institute (PCI) — g1YqRPFBK18 @ 00:50:10]; on the '
                                        'foreign-acquisition side clause 252.225-7009 flows to '
                                        'subcontracts including commercial ones, and noncompliance risk '
                                        'runs to terminations and potential False Claims Act liability '
                                        '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs '
                                        '@ 00:38:40].'}],
               'key_takeaways': ['Contract type is the first lever: cost-plus negotiated fee typically '
                                 'runs 5% to 15% of total contract cost with the contractor bearing almost '
                                 'no cost risk [Titan Capital — HgEpGDTB6O4 @ 00:03:03].',
                                 'There are no exceptions when the procurement is purely a specialty metal '
                                 'procurement — not even qualifying countries [How To Sell To & Win '
                                 'Federal Government Contracts — bjNt3sOWZQs @ 00:35:17].',
                                 'Contract price, obligated funding, and payment are different numbers '
                                 '[Win Government Contracts with GovSuccess — oPUdlPFO4gA @ 00:00:00].']},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in defense contracting is whether you win by mastering '
                              'clause text or by ignoring it and chasing volume. Carol Wolf of Nixon '
                              'Peabody builds the entire playbook around clause archaeology: class '
                              'deviations implementing each of the revised DFARS parts were effective '
                              'February 1st of this year, and the Part 240 deviation is already at '
                              'revision three, dated September 3rd [Public Contracting Institute (PCI) — '
                              'g1YqRPFBK18 @ 00:12:15] [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
                              '00:15:22]. Dr. Kizzy Parks runs the opposite direction — her minimum viable '
                              'entry is "a cage code, a physical address, and you need to bid," and she '
                              'flatly rejects the gatekeeping advice she sees everywhere: "no, you don\'t '
                              'need a GSA schedule, anyone here" [Kizzy Parks — jKkch0SI2xo @ 00:07:45] '
                              '[Kizzy Parks — jKkch0SI2xo @ 00:13:40]. The GovSuccess instruction set sits '
                              'between them, insisting that "a clause list is not a compliance plan" and '
                              'that a citation copied from an earlier proposal can conceal a version '
                              'difference [Win Government Contracts with GovSuccess — aWfo-lC-lfA @ '
                              '00:00:00] [Win Government Contracts with GovSuccess — aWfo-lC-lfA @ '
                              '00:01:51]. Parks measures success in bids placed; Wolf measures it in '
                              'whether the clause in your prime contract matches the clause you flowed '
                              'down. Both are describing the same market from opposite ends of the risk '
                              'curve.',
                              'The second fault line is domestic-content strategy. Philip Lee of McCarter '
                              '& English teaches the Buy American Act as a preference you can engineer '
                              'around: the standard is whether the cost of the components exceeds 65% '
                              'currently, rising to 75% in calendar year 2029, and there is a fallback for '
                              'award before January 1, 2030 where an end product exceeding 55% domestic '
                              'content avoids a non-availability determination [How To Sell To & Win '
                              'Federal Government Contracts — bjNt3sOWZQs @ 00:07:50] [How To Sell To & '
                              'Win Federal Government Contracts — bjNt3sOWZQs @ 00:09:00]. But he draws a '
                              'hard line the preference crowd misses — "There are no exceptions when it\'s '
                              'when the procurement is purely specialty metal procurement" — not even '
                              'qualifying countries [How To Sell To & Win Federal Government Contracts — '
                              'bjNt3sOWZQs @ 00:35:17]. His own framing of the contrast: "while BAA is a '
                              'preference, TA\'s actual prohibition" [How To Sell To & Win Federal '
                              'Government Contracts — bjNt3sOWZQs @ 00:20:30]. Eric Harendine of Crowell & '
                              'Moring pushes the conservative read for anyone sourcing through '
                              'intermediaries: "Component parts with unknown origin sources are treated as '
                              'foreign for purposes of this clause" [How To Sell To & Win Federal '
                              'Government Contracts — CwoSMXUXxaQ @ 00:28:20]. The arbitrage is real on '
                              'commercial end items and dead on melted-metal buys.',
                              "The third disagreement is where the money actually sits. Titan Capital's "
                              'economics are brutal about the on-ramp: "Most companies spend 5 to 8 years '
                              'on it before their first direct award," clearance processing runs 12 to 18 '
                              'months, and a SCIF build costs $50,000 to $300,000 [Titan Capital — '
                              'HgEpGDTB6O4 @ 00:01:56] [Titan Capital — HgEpGDTB6O4 @ 00:01:02] [Titan '
                              'Capital — HgEpGDTB6O4 @ 00:01:19]. Parks rejects that timeline entirely for '
                              'the services and middleman lane, promising profitable contracts "45 days or '
                              'less" and a cage code in "7 days or less," with no reason you can\'t make a '
                              'minimum of $500 per contract [Kizzy Parks — jKkch0SI2xo @ 00:45:39] [Kizzy '
                              'Parks — jKkch0SI2xo @ 00:16:57]. Rick Howard offers a third door that skips '
                              'product delivery altogether — the average small business selling to the US '
                              'federal government in 2025 made $3.1 million a year, consultants '
                              'traditionally charge 10%, and he landed a 100% remote job with a $320,000 a '
                              'year starting salary [GovClose | DoD Contract Academy — rYSqr93xEkU @ '
                              '00:03:03] [GovClose | DoD Contract Academy — rYSqr93xEkU @ 00:12:50]. Three '
                              'playbooks, three capital requirements, one buyer.'],
               'table': {'caption': 'Competing DFARS entry playbooks as taught by each practitioner '
                                    '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:12:15]',
                         'headers': ['Playbook',
                                     'Core Move',
                                     'Stated Timeline or Number',
                                     'Where It Breaks',
                                     'Expert Source'],
                         'rows': [['Clause-inventory discipline',
                                   'Inventory which version of each clause plus the clause date per '
                                   'contract',
                                   'Class deviations for revised DFARS parts effective February 1st of '
                                   'this year',
                                   'No practitioner guide or change explanation exists for the DFARS side',
                                   '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:12:15]'],
                                  ['Minimum viable bidder',
                                   'Get a cage code and a physical address, then bid sources sought volume',
                                   'Respond to twenty percent sources sought, three month search window',
                                   'Skipping clause reading means pricing from assumptions you never '
                                   'verified',
                                   '[Kizzy Parks — jKkch0SI2xo @ 00:07:27]'],
                                  ['Domestic content engineering',
                                   'Price to the component cost threshold rather than avoiding foreign '
                                   'content',
                                   'Components must exceed sixty five percent now, seventy five percent in '
                                   '2029',
                                   'Purely specialty metal procurements carry no exceptions whatsoever',
                                   '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ '
                                   '00:07:50]'],
                                  ['Cleared facility build out',
                                   'Register with DCSA, pass facility audit, build and certify a SCIF',
                                   'Clearance processing runs twelve to eighteen months currently',
                                   'Capital burns before any direct award revenue arrives at all',
                                   '[Titan Capital — HgEpGDTB6O4 @ 00:01:02]'],
                                  ['Consulting and commission lane',
                                   'Sell your acquisition experience instead of delivering a product',
                                   'Hundred percent remote role at three hundred twenty thousand starting '
                                   'salary',
                                   'Government contracting is very meeting intensive, remote is rarely '
                                   'total',
                                   '[GovClose | DoD Contract Academy — rYSqr93xEkU @ 00:12:50]'],
                                  ['Contract type arbitrage',
                                   'Target IDIQ pools rather than single stand alone competitive awards',
                                   'DLA awarded eighty five companies on a ten year JETS 2.0 vehicle',
                                   'Winning the IDIQ is no assurance of any actual task order work',
                                   '[How To Sell To & Win Federal Government Contracts — p5v2EU1kIPg @ '
                                   '00:32:57]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive failure Carol Wolf catalogs is assuming a retired clause '
                              'number retired the underlying duty. DFARS 252.204-7019 is out with no '
                              'successor because the basic self-assessment duplicates CMMC level two '
                              'self-assessment, which also produces an SPRS score with annual affirmation '
                              '— and operators who read "7019 is gone" as "no assessment obligation" end '
                              'up with a missing SPRS score and an inaccurate representation [Public '
                              'Contracting Institute (PCI) — g1YqRPFBK18 @ 00:32:25] [Public Contracting '
                              'Institute (PCI) — g1YqRPFBK18 @ 01:00:16]. Her second trap runs the other '
                              'way: "you don\'t want to flow down clauses that the prime contract doesn\'t '
                              'contain such as 7019 since that can create obligations your subcontractor '
                              'doesn\'t actually owe to the government" — cost the sub passes right back '
                              'to you [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:50:10]. And '
                              'the renumbering offers no cover at all: "Enforcement picture hasn\'t '
                              'changed," with a record-breaking 13 million settlement earlier that month '
                              'plus another 5 million dollar settlement the week prior [Public Contracting '
                              'Institute (PCI) — g1YqRPFBK18 @ 00:40:32] [Public Contracting Institute '
                              '(PCI) — g1YqRPFBK18 @ 00:41:24]. Philip Lee frames the same exposure on the '
                              'foreign-acquisition side: noncompliance puts you at risk for "terminations '
                              'potential false claims act liability as well" [How To Sell To & Win Federal '
                              'Government Contracts — bjNt3sOWZQs @ 00:39:12].',
                              'Cash failures kill faster than clause failures. The GovSuccess funding '
                              'lesson opens with the discipline most new primes skip: "Contract price, '
                              'obligated funding, and payment are different numbers," and a ceiling or '
                              'unexercised option is not current funding [Win Government Contracts with '
                              'GovSuccess — oPUdlPFO4gA @ 00:00:00] [Win Government Contracts with '
                              'GovSuccess — oPUdlPFO4gA @ 00:01:02]. The trap is pricing long-lead '
                              'components off the full contract price while finance forecasts immediate '
                              'collection — "A profitable price can coexist with a working-capital '
                              'shortfall," and "Submitting a document does not itself establish acceptance '
                              'or entitlement to payment" [Win Government Contracts with GovSuccess — '
                              'oPUdlPFO4gA @ 00:03:08] [Win Government Contracts with GovSuccess — '
                              'oPUdlPFO4gA @ 00:03:43]. Eric Harendine supplies the hard stop: under '
                              'incremental funding at DFARS 232.7007 notice comes at 85% of available '
                              'funds, and "The contractor is not permitted to work beyond or in excess of '
                              'those funds" [How To Sell To & Win Federal Government Contracts — '
                              'CwoSMXUXxaQ @ 00:42:56]. Business-system findings compound it — corrective '
                              'action within 45 days or payment withholding follows [How To Sell To & Win '
                              'Federal Government Contracts — CwoSMXUXxaQ @ 00:46:38]. The administration '
                              'side echoes the same error: surveillance is not the same as acceptance [Win '
                              'Government Contracts with GovSuccess — E1c5Ttk1kg8 @ 00:03:00].',
                              'The economics check separates annuity businesses from one-shot disasters. '
                              "Titan Capital's cost-plus math reimburses allowable costs with a negotiated "
                              'fee typically 5% to 15% of total contract cost, while "Margins on fixed '
                              'price production are thinner, 8% to 12%, but volume is predictable and cash '
                              'flow is stable" [Titan Capital — HgEpGDTB6O4 @ 00:03:03] [Titan Capital — '
                              'HgEpGDTB6O4 @ 00:04:15]. The cautionary case is Boeing Starliner: a 2014 '
                              'fixed-price award of $4.2 billion with overruns above $1.5 billion absorbed '
                              'and a total loss near $1.6 billion, which is why "Fixed price contracts and '
                              "experimental technology are a combination the industry's own accountants "
                              'warn against" [Titan Capital — HgEpGDTB6O4 @ 00:06:35] [Titan Capital — '
                              'HgEpGDTB6O4 @ 00:07:27]. Parks reports the fraud end of the curve: an '
                              'SDVOSB front "fined $40 million by the government and they were doing this '
                              'for 10 years that that\'s illegal" [Kizzy Parks — jKkch0SI2xo @ 01:41:38]. '
                              'The baseline sanity check before pricing anything stays the same — "An '
                              'unclear requirement becomes an expensive assumption" [Win Government '
                              'Contracts with GovSuccess — BaTdiLTJnZE @ 00:00:00].'],
               'table': {'caption': 'Firsthand failure modes and the economics check each practitioner '
                                    'applies [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 01:00:16]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Reported Consequence',
                                     'Counter-Move Taught',
                                     'Expert Source'],
                         'rows': [['Reading a retired clause as a retired duty',
                                   'Team concludes the self assessment obligation disappeared with 7019',
                                   'Missing SPRS score and an inaccurate signed representation',
                                   'Build compliance around NIST controls and CMMC levels, not clause '
                                   'numbers',
                                   '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 01:00:16]'],
                                  ['Over flowing template clauses to subcontractors',
                                   'Purchasing flows a clause the prime contract never contained',
                                   'Creates obligations the sub does not owe, cost passed back',
                                   'Flow downs must reflect the clause in your prime contract',
                                   '[Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:50:10]'],
                                  ['Treating ceiling price as available funding',
                                   'Operations orders long lead parts off the full contract price',
                                   'A profitable price coexisting with a working capital shortfall',
                                   'Tie each funded obligation to scope and read the allotment clause',
                                   '[Win Government Contracts with GovSuccess — oPUdlPFO4gA @ 00:03:08]'],
                                  ['Working past the allotted incremental funds',
                                   'Performance continues after the funding notice trigger passes',
                                   'Contractor not permitted to work beyond or in excess of funds',
                                   'Forecast the notice trigger from the governing clause, not another '
                                   'contract',
                                   '[How To Sell To & Win Federal Government Contracts — CwoSMXUXxaQ @ '
                                   '00:42:56]'],
                                  ['Fixed price on experimental technology',
                                   'Development overruns absorbed entirely by the contractor',
                                   'Overruns above one and a half billion, total loss near one point six '
                                   'billion',
                                   'Match contract type to technical maturity before bidding the work',
                                   '[Titan Capital — HgEpGDTB6O4 @ 00:06:35]'],
                                  ['Promising a socio economic preference you never verified',
                                   'Local office, proposed sub, and hiring policy merged into one claim',
                                   'A positive business characteristic turned into a promised benefit',
                                   'Determine the actual program and contract mechanism before forecasting '
                                   'benefit',
                                   '[Win Government Contracts with GovSuccess — 1ybFTYbOmhs @ 00:02:57]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Five Checks Before You Sign the Defense Award',
                           'body': 'Carol Wolf\'s position is that a renumbered, confusing clause "is not '
                                   'going to be an excuse for an inaccurate representation," and the '
                                   'answer to which cyber clause applies is always the contract document '
                                   'itself — not the eCFR, not the most recent deviation, not your '
                                   'subcontract template [Public Contracting Institute (PCI) — g1YqRPFBK18 '
                                   '@ 00:42:00] [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
                                   '01:03:24].',
                           'items': ['Do not rely on stale deviation text downloaded in February; Part 240 '
                                     'moved to revision three, dated September 3rd [Public Contracting '
                                     'Institute (PCI) — g1YqRPFBK18 @ 00:15:22].',
                                     'Read modifications, options, and task orders before signing, because '
                                     'bilateral mods can swap legacy clauses for deviation clauses [Public '
                                     'Contracting Institute (PCI) — g1YqRPFBK18 @ 00:55:00].',
                                     'Confirm the acceptance mechanism and the person authorized to use '
                                     'it, since an invoice is not proof of acceptance [Win Government '
                                     'Contracts with GovSuccess — E1c5Ttk1kg8 @ 00:03:17].',
                                     'Check whether your buy is purely specialty metal, where "it has to '
                                     'be domestic" with no qualifying country relief [How To Sell To & Win '
                                     'Federal Government Contracts — bjNt3sOWZQs @ 00:35:32].']}}],
 'pull_quote': '"The structure changed, but the substance largely didn\'t." [Public Contracting Institute '
               '(PCI) — g1YqRPFBK18 @ 01:04:41]',
 'diagram_id': 'diag-06',
 'action_checklist': ['Build a per-contract inventory tagging each clause as legacy, deviation, or mixed, '
                      'with the clause date recorded [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
                      '00:47:32].',
                      'Assign one named owner to check the DARS page regularly and maintain the crosswalk '
                      'as a living spreadsheet [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
                      '00:48:35].',
                      'Verify the component cost percentage against the standard that components must '
                      'exceed 65% currently, rising to 75% in calendar year 2029 [How To Sell To & Win '
                      'Federal Government Contracts — bjNt3sOWZQs @ 00:07:50].',
                      'Separate obligated funding from contract price and keep each funded obligation tied '
                      'to scope before ordering long-lead material [Win Government Contracts with '
                      'GovSuccess — oPUdlPFO4gA @ 00:00:43].',
                      'Get the cage code and physical address in place and start responding to sources '
                      'sought on a three-month SAM.gov window [Kizzy Parks — jKkch0SI2xo @ 00:04:29].',
                      'Run the eight-field preparation worksheet on the requirement before pricing, and '
                      'have a reviewer outside the original discussion follow the record [Win Government '
                      'Contracts with GovSuccess — BaTdiLTJnZE @ 00:03:28].'],
 'statutory_citations': [{'title': 'Public Contracting Institute (PCI) — Inside the DFARS Overhaul What '
                                   'Defense Contractors Need to Know Now [00:12:15]',
                          'url': 'https://www.youtube.com/watch?v=g1YqRPFBK18&t=735s',
                          'relevance': 'Primary practitioner testimony on class deviations implementing '
                                       'each revised DFARS part effective February 1st.'},
                         {'title': 'How To Sell To & Win Federal Government Contracts — 2025 DFARS Part '
                                   '225, Foreign Acquisition [00:07:50]',
                          'url': 'https://www.youtube.com/watch?v=bjNt3sOWZQs&t=470s',
                          'relevance': 'Primary practitioner testimony on domestic content percentage '
                                       'thresholds and the specialty metals prohibition.'},
                         {'title': 'Titan Capital — The Economics of Owning a Defense Contracting Company '
                                   '[00:04:15]',
                          'url': 'https://www.youtube.com/watch?v=HgEpGDTB6O4&t=255s',
                          'relevance': 'Primary practitioner testimony on cost-plus fee ranges, '
                                       'fixed-price margins, and fixed-price failure cases.'},
                         {'title': 'Kizzy Parks — If I Started Government Contracting in 2026, This is '
                                   "What I'd Do [00:07:45]",
                          'url': 'https://www.youtube.com/watch?v=jKkch0SI2xo&t=465s',
                          'relevance': 'Primary practitioner testimony on minimum viable entry '
                                       'requirements and sources sought bid volume.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'g1YqRPFBK18',
                       'title': 'Inside the DFARS Overhaul What Defense Contractors Need to Know Now '
                                '20261118 190011UTC Meeting Recor',
                       'channel': 'Public Contracting Institute (PCI)',
                       'author': 'Public Contracting Institute (PCI)',
                       'text': 'These um class deviations implementing each of the revised DFARS parts '
                               'were effective February 1st of this year.',
                       'tip': 'These um class deviations implementing each of the revised DFARS parts were '
                              'effective February 1st of this year.',
                       'timestamp': 735,
                       'timestamp_seconds': 735,
                       'timestamp_label': '[00:12:15]',
                       'url': 'https://www.youtube.com/watch?v=g1YqRPFBK18&t=735s',
                       'markdown': '[00:12:15](https://www.youtube.com/watch?v=g1YqRPFBK18&t=735s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'g1YqRPFBK18',
                       'title': 'Inside the DFARS Overhaul What Defense Contractors Need to Know Now '
                                '20261118 190011UTC Meeting Recor',
                       'channel': 'Public Contracting Institute (PCI)',
                       'author': 'Public Contracting Institute (PCI)',
                       'text': "I mean you don't want to flow down clauses that the prime contract doesn't "
                               'contain such as 7019 since that can create obligations your subcontractor '
                               "doesn't actually owe to the government, right?",
                       'tip': "I mean you don't want to flow down clauses that the prime contract doesn't "
                              'contain such as 7019 since that can create obligations your subcontractor '
                              "doesn't actually owe to the government, right?",
                       'timestamp': 3010,
                       'timestamp_seconds': 3010,
                       'timestamp_label': '[00:50:10]',
                       'url': 'https://www.youtube.com/watch?v=g1YqRPFBK18&t=3010s',
                       'markdown': '[00:50:10](https://www.youtube.com/watch?v=g1YqRPFBK18&t=3010s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bjNt3sOWZQs',
                       'title': '2025  DFARS Part 225, Foreign Acquisition',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': "There are no exceptions when it's when the procurement is purely specialty "
                               'metal procurement.',
                       'tip': "There are no exceptions when it's when the procurement is purely specialty "
                              'metal procurement.',
                       'timestamp': 2117,
                       'timestamp_seconds': 2117,
                       'timestamp_label': '[00:35:17]',
                       'url': 'https://www.youtube.com/watch?v=bjNt3sOWZQs&t=2117s',
                       'markdown': '[00:35:17](https://www.youtube.com/watch?v=bjNt3sOWZQs&t=2117s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bjNt3sOWZQs',
                       'title': '2025  DFARS Part 225, Foreign Acquisition',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'The only difference is is that DoD uses an evaluation factor of 50% in '
                               'terms of determining whether the costs are unreasonable.',
                       'tip': 'The only difference is is that DoD uses an evaluation factor of 50% in '
                              'terms of determining whether the costs are unreasonable.',
                       'timestamp': 1130,
                       'timestamp_seconds': 1130,
                       'timestamp_label': '[00:18:50]',
                       'url': 'https://www.youtube.com/watch?v=bjNt3sOWZQs&t=1130s',
                       'markdown': '[00:18:50](https://www.youtube.com/watch?v=bjNt3sOWZQs&t=1130s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HgEpGDTB6O4',
                       'title': 'The Economics of Owning a Defense Contracting Company',
                       'channel': 'Titan Capital',
                       'author': 'Titan Capital',
                       'text': 'Margins on fixed price production are thinner, 8% to 12%, but volume is '
                               'predictable and cash flow is stable.',
                       'tip': 'Margins on fixed price production are thinner, 8% to 12%, but volume is '
                              'predictable and cash flow is stable.',
                       'timestamp': 255,
                       'timestamp_seconds': 255,
                       'timestamp_label': '[00:04:15]',
                       'url': 'https://www.youtube.com/watch?v=HgEpGDTB6O4&t=255s',
                       'markdown': '[00:04:15](https://www.youtube.com/watch?v=HgEpGDTB6O4&t=255s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HgEpGDTB6O4',
                       'title': 'The Economics of Owning a Defense Contracting Company',
                       'channel': 'Titan Capital',
                       'author': 'Titan Capital',
                       'text': 'Most companies spend 5 to 8 years on it before their first direct award.',
                       'tip': 'Most companies spend 5 to 8 years on it before their first direct award.',
                       'timestamp': 116,
                       'timestamp_seconds': 116,
                       'timestamp_label': '[00:01:56]',
                       'url': 'https://www.youtube.com/watch?v=HgEpGDTB6O4&t=116s',
                       'markdown': '[00:01:56](https://www.youtube.com/watch?v=HgEpGDTB6O4&t=116s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jKkch0SI2xo',
                       'title': 'If I Started Government Contracting in 2026, This is What I’d Do',
                       'channel': 'Kizzy Parks',
                       'author': 'Kizzy Parks',
                       'text': 'You need a cage code, a physical address, and you need to bid.',
                       'tip': 'You need a cage code, a physical address, and you need to bid.',
                       'timestamp': 465,
                       'timestamp_seconds': 465,
                       'timestamp_label': '[00:07:45]',
                       'url': 'https://www.youtube.com/watch?v=jKkch0SI2xo&t=465s',
                       'markdown': '[00:07:45](https://www.youtube.com/watch?v=jKkch0SI2xo&t=465s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jKkch0SI2xo',
                       'title': 'If I Started Government Contracting in 2026, This is What I’d Do',
                       'channel': 'Kizzy Parks',
                       'author': 'Kizzy Parks',
                       'text': 'I think they were fined $40 million by the government and they were doing '
                               "this for 10 years that that's illegal.",
                       'tip': 'I think they were fined $40 million by the government and they were doing '
                              "this for 10 years that that's illegal.",
                       'timestamp': 6098,
                       'timestamp_seconds': 6098,
                       'timestamp_label': '[01:41:38]',
                       'url': 'https://www.youtube.com/watch?v=jKkch0SI2xo&t=6098s',
                       'markdown': '[01:41:38](https://www.youtube.com/watch?v=jKkch0SI2xo&t=6098s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rYSqr93xEkU',
                       'title': 'Government Contracting is BEGGING for People Over 50',
                       'channel': 'GovClose | DoD Contract Academy',
                       'author': 'GovClose | DoD Contract Academy',
                       'text': 'I had a 100% remote job um and a $320,000 a year starting salary.',
                       'tip': 'I had a 100% remote job um and a $320,000 a year starting salary.',
                       'timestamp': 770,
                       'timestamp_seconds': 770,
                       'timestamp_label': '[00:12:50]',
                       'url': 'https://www.youtube.com/watch?v=rYSqr93xEkU&t=770s',
                       'markdown': '[00:12:50](https://www.youtube.com/watch?v=rYSqr93xEkU&t=770s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rYSqr93xEkU',
                       'title': 'Government Contracting is BEGGING for People Over 50',
                       'channel': 'GovClose | DoD Contract Academy',
                       'author': 'GovClose | DoD Contract Academy',
                       'text': 'So, if you can help a company add $3.1 million a year to their income, how '
                               "much do you think you're worth to that company?",
                       'tip': 'So, if you can help a company add $3.1 million a year to their income, how '
                              "much do you think you're worth to that company?",
                       'timestamp': 183,
                       'timestamp_seconds': 183,
                       'timestamp_label': '[00:03:03]',
                       'url': 'https://www.youtube.com/watch?v=rYSqr93xEkU&t=183s',
                       'markdown': '[00:03:03](https://www.youtube.com/watch?v=rYSqr93xEkU&t=183s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CwoSMXUXxaQ',
                       'title': '2025  DFARS Part 252, Clauses',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'The contractor is not permitted to work beyond or in excess of those '
                               'funds.',
                       'tip': 'The contractor is not permitted to work beyond or in excess of those funds.',
                       'timestamp': 2576,
                       'timestamp_seconds': 2576,
                       'timestamp_label': '[00:42:56]',
                       'url': 'https://www.youtube.com/watch?v=CwoSMXUXxaQ&t=2576s',
                       'markdown': '[00:42:56](https://www.youtube.com/watch?v=CwoSMXUXxaQ&t=2576s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'CwoSMXUXxaQ',
                       'title': '2025  DFARS Part 252, Clauses',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'Component parts with unknown origin sources are treated as foreign for '
                               'purposes of this clause.',
                       'tip': 'Component parts with unknown origin sources are treated as foreign for '
                              'purposes of this clause.',
                       'timestamp': 1700,
                       'timestamp_seconds': 1700,
                       'timestamp_label': '[00:28:20]',
                       'url': 'https://www.youtube.com/watch?v=CwoSMXUXxaQ&t=1700s',
                       'markdown': '[00:28:20](https://www.youtube.com/watch?v=CwoSMXUXxaQ&t=1700s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'p5v2EU1kIPg',
                       'title': '2025  DFARS Part 216, Types of Contracts',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': "So winning the Idiq is no guarantee of work, but that means that you're "
                               'now in the pool to compete.',
                       'tip': "So winning the Idiq is no guarantee of work, but that means that you're now "
                              'in the pool to compete.',
                       'timestamp': 1977,
                       'timestamp_seconds': 1977,
                       'timestamp_label': '[00:32:57]',
                       'url': 'https://www.youtube.com/watch?v=p5v2EU1kIPg&t=1977s',
                       'markdown': '[00:32:57](https://www.youtube.com/watch?v=p5v2EU1kIPg&t=1977s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'oPUdlPFO4gA',
                       'title': 'DFARS Part 232 (Simplified) | Connect Funding, Financing, and Payment',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'Contract price, obligated funding, and payment are different numbers.',
                       'tip': 'Contract price, obligated funding, and payment are different numbers.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=oPUdlPFO4gA&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=oPUdlPFO4gA&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'E1c5Ttk1kg8',
                       'title': 'DFARS Part 242 (Simplified) | Connect Contract Administration to '
                                'Authority and Evidence',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'Surveillance is not the same as acceptance.',
                       'tip': 'Surveillance is not the same as acceptance.',
                       'timestamp': 180,
                       'timestamp_seconds': 180,
                       'timestamp_label': '[00:03:00]',
                       'url': 'https://www.youtube.com/watch?v=E1c5Ttk1kg8&t=180s',
                       'markdown': '[00:03:00](https://www.youtube.com/watch?v=E1c5Ttk1kg8&t=180s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'aWfo-lC-lfA',
                       'title': 'DFARS Part 252 (Simplified) | Read the Clause Before You Make the Promise',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'A clause list is not a compliance plan.',
                       'tip': 'A clause list is not a compliance plan.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=aWfo-lC-lfA&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=aWfo-lC-lfA&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'BaTdiLTJnZE',
                       'title': 'DFARS Part 211 (Simplified) | Clarify the Requirement Before You Price '
                                'the Work',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'An unclear requirement becomes an expensive assumption.',
                       'tip': 'An unclear requirement becomes an expensive assumption.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=BaTdiLTJnZE&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=BaTdiLTJnZE&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1ybFTYbOmhs',
                       'title': 'DFARS Part 226 (Simplified) | Verify the Program Before You Promise a '
                                'Preference',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'Do not turn a positive business characteristic into a promised government '
                               'benefit.',
                       'tip': 'Do not turn a positive business characteristic into a promised government '
                              'benefit.',
                       'timestamp': 177,
                       'timestamp_seconds': 177,
                       'timestamp_label': '[00:02:57]',
                       'url': 'https://www.youtube.com/watch?v=1ybFTYbOmhs&t=177s',
                       'markdown': '[00:02:57](https://www.youtube.com/watch?v=1ybFTYbOmhs&t=177s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'E4oQvrF_J_Q',
                       'title': 'DFARS Part 236 (Simplified) | Read the Project Requirements Before You '
                                'Price the Work',
                       'channel': 'Win Government Contracts with GovSuccess',
                       'author': 'Win Government Contracts with GovSuccess',
                       'text': 'Ordering equipment or moving it to the site does not automatically '
                               'establish entitlement to a particular mobilization payment.',
                       'tip': 'Ordering equipment or moving it to the site does not automatically '
                              'establish entitlement to a particular mobilization payment.',
                       'timestamp': 219,
                       'timestamp_seconds': 219,
                       'timestamp_label': '[00:03:39]',
                       'url': 'https://www.youtube.com/watch?v=E4oQvrF_J_Q&t=219s',
                       'markdown': '[00:03:39](https://www.youtube.com/watch?v=E4oQvrF_J_Q&t=219s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jedWdhmsvNk',
                       'title': 'Government Contracting - Introduction To The Rules Of Defense Contracting '
                                '- DFARS Defense Supplement',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'This requirement um it flows down it has a mandatory flowdown to all of '
                               'your subcontractors and vendors.',
                       'tip': 'This requirement um it flows down it has a mandatory flowdown to all of '
                              'your subcontractors and vendors.',
                       'timestamp': 1984,
                       'timestamp_seconds': 1984,
                       'timestamp_label': '[00:33:04]',
                       'url': 'https://www.youtube.com/watch?v=jedWdhmsvNk&t=1984s',
                       'markdown': '[00:33:04](https://www.youtube.com/watch?v=jedWdhmsvNk&t=1984s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8cAgIrTAuPI',
                       'title': '2025  DFARS Part 219, Small Business Programs',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': '2025 DFARS Part 219, Small Business Programs.',
                       'tip': '2025 DFARS Part 219, Small Business Programs.',
                       'timestamp': 18,
                       'timestamp_seconds': 18,
                       'timestamp_label': '[00:00:18]',
                       'url': 'https://www.youtube.com/watch?v=8cAgIrTAuPI&t=18s',
                       'markdown': '[00:00:18](https://www.youtube.com/watch?v=8cAgIrTAuPI&t=18s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tSOtdiSw9mE',
                       'title': '2025  DFARS Part 251, Use of Government Sources by Contractors',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': '2025 DFARS Part 251, Use of Government Sources by Contractors.',
                       'tip': '2025 DFARS Part 251, Use of Government Sources by Contractors.',
                       'timestamp': 18,
                       'timestamp_seconds': 18,
                       'timestamp_label': '[00:00:18]',
                       'url': 'https://www.youtube.com/watch?v=tSOtdiSw9mE&t=18s',
                       'markdown': '[00:00:18](https://www.youtube.com/watch?v=tSOtdiSw9mE&t=18s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q11.'}]}
