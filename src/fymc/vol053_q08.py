from __future__ import annotations

CHAPTER_8 = {'id': 'Q8',
 'chapter_id': 'Q8',
 'chapter_number': 8,
 'question_number': 8,
 'slug': 'hrsa-audits-self-audit-discipline-entity-owned-specialty-pharmacy',
 'question_prompt': 'What does HRSA look for in a 340B audit, how do you run a self-audit, and what does '
                    'it take to stand up a compliant entity-owned or specialty pharmacy?',
 'kicker': 'Q8 / THE BIG MONEY PLAYBOOKS',
 'title': 'HRSA Audits, Self-Audit Discipline, and Compliant Entity-Owned and Specialty Pharmacy',
 'subtitle': 'Audit notification through findings and corrective action, lessons from repeated audit '
             'cycles, self-audit checklists and digital documentation, managing the audit environment, '
             'audit support services and monthly 340B coordinator support, compliance programs for health '
             'centers, entity-owned pharmacy prerequisites, building a 340B specialty pharmacy, retail and '
             'specialty pharmacy relationships, and the case for onsite specialty pharmacy',
 'layout_template': 'legal_compliance_callout',
 'reading_time_minutes': 15,
 'executive_summary': 'HRSA audits approximately 200 covered entities each fiscal year, so the operators '
                      'here run audit readiness as a standing process rather than an event. The consensus: '
                      'a stale OPAIS record is the cheapest finding to delete, written policies become the '
                      'enforcement standard wherever the statute is silent, and a self-audit alone is not '
                      'enough without an annual external independent review. The mechanics are concrete, '
                      'from a scripted welcome call and an owner-assigned data request list to a sample of '
                      "between 65 and 70 claims that compressed one prepared entity's two-day audit into "
                      "one day while an unprepared entity's one-day audit stretched to two. On the revenue "
                      'side, onsite specialty pharmacy returns average about 600 percent of a normal '
                      'retail pharmacy, and speakers split hard on review cadence and on how aggressively '
                      'to redefine patient eligibility. [Cardinal Health — mb7kV1GH2eg @ 00:00:57] '
                      '[RxTrail — r-AJBBdKCBo @ 00:36:25] [ProxsysRx — PXTk00Z5gqM @ 00:03:21]',
 'key_metrics': [{'label': 'HRSA audit volume per year',
                  'metric': 'HRSA audit volume per year',
                  'value': '200 covered entities each year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Mark Capuano opening his audit walkthrough with the cadence that drives '
                             'readiness planning at NYC Health + Hospitals',
                  'source': '[340B Health — nSd7oJvXjCg @ 00:00:41]'},
                 {'label': 'Auditor claim sample size',
                  'metric': 'Auditor claim sample size',
                  'value': 'between 65 and 70 claims',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Lindsay Martin sizing the total sample the auditor selects and then divides '
                             "across the entity's universes",
                  'source': '[RxTrail — r-AJBBdKCBo @ 00:36:25]'},
                 {'label': 'Fiscal-year audit outcome tally',
                  'metric': 'Fiscal-year audit outcome tally',
                  'value': '81 audits completed, 16 led to repayments',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Anthony Velasquez reading the posted tally: 81 completed, 52 closed '
                             'completely, 28 pending corrective action, 16 leading to repayments',
                  'source': '[PharmaForce — iiCIFBSJ96A @ 00:14:07]'},
                 {'label': 'Onsite specialty pharmacy return',
                  'metric': 'Onsite specialty pharmacy return',
                  'value': 'about 600 percent of a normal retail pharmacy',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Howard Hall giving the averaged return his team has seen for an onsite '
                             'specialty pharmacy versus a retail pharmacy on site',
                  'source': '[ProxsysRx — PXTk00Z5gqM @ 00:03:21]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Renee Gravel sets the baseline bluntly: HRSA has said it is not a matter of '
                              'if we come to your facility but when we come to your facility, and she ties '
                              'that promise to the GAO report pushing HRSA toward harder contract pharmacy '
                              'oversight [Eide Bailly — 6WIYRLFmluE @ 00:12:29]. Cardinal Health converts '
                              'the same point into a three-question diagnostic for hospital executives who '
                              'need to know whether they are at risk for repayment penalties or removal: '
                              'does the organization run a consistent self-audit process as called for by '
                              'HRSA, should it add an annual external independent audit, and how would it '
                              'fare under a live HRSA audit of approximately 200 covered entities each '
                              'fiscal year [Cardinal Health — mb7kV1GH2eg @ 00:00:57]. Steven Miller '
                              'supplies the selection math behind that number: in federal fiscal year 2015 '
                              'HRSA began auditing 200 covered entities each fiscal year, roughly 155 of '
                              'the 200 are 340B hospitals, about 60% of those 155 are DSH hospitals, the '
                              'algorithm picks 90% on sheer footprint because the more 340B drug '
                              'purchases, child sites and contract pharmacies you have the more likely you '
                              'are to be audited, and the remaining 10% are targeted audits driven by '
                              'stakeholder complaints [340B Health — 2trKPgUPpJI @ 00:07:18]. Cardinal '
                              'Health adds the organizational correction every speaker echoes: while '
                              'managed within the pharmacy, 340B is not simply a pharmacy program '
                              '[Cardinal Health — mb7kV1GH2eg @ 00:01:37].',
                              'The cheapest finding to delete is a stale database record, and the speakers '
                              'converge on it independently. Lindsay Martin and Bailey Hall call it the '
                              'most common and most simple finding: contacts and authorizing official out '
                              'of date, an in-house pharmacy shipping address never corrected, an '
                              'incomplete pharmacy termination, carve-in versus carve-out status wrong, an '
                              'entity-owned NPI listed as carving in when it is not — and they treat OPAIS '
                              "as HRSA's source of truth [RxTrail — r-AJBBdKCBo @ 00:50:38]. Anthony "
                              "Velasquez's read of the published results matches the pattern, with 62% of "
                              'findings being incorrect database records and 40% duplicate discounts, and '
                              'his stated target is getting the duplicate discount finding count down to '
                              'one or two and not 14 [PharmaForce — iiCIFBSJ96A @ 00:17:17]. The Lyons '
                              'self-audit checklist operationalizes it with an auditor tip to upload '
                              'screenshots of your OPAIS listing with annual deadline reminders, confirm '
                              'every child site and contract pharmacy is listed, review the Medicare cost '
                              'report to validate eligibility, and document the most recent HRSA '
                              'recertification [Lyons Information Systems — MxA-xa-EnYs @ 00:00:50]. Mark '
                              "Capuano's version is location discipline: he cannot stress enough how "
                              'important it is to know your locations and have them mapped appropriately, '
                              'child sites under the parent with the NPI line number, clean versus '
                              'mixed-use, re-verified annually [340B Pulse by NorthArc Health — '
                              'OnyP4cWaVHw @ 00:16:01].',
                              'Second prerequisite: the written program becomes the yardstick. Steven '
                              'Miller starts with adequate policies and procedures you actually follow, '
                              'because every audited entity submits them in advance and HRSA uses them as '
                              'the standard where the statute is silent; his worked example is a patient '
                              'qualified on outpatient billing status whose status is retrospectively '
                              'changed by coverage, which a real-time split billing feed misses and which '
                              'lands as a diversion finding for giving 340B drugs to inpatients [340B '
                              'Health — 2trKPgUPpJI @ 00:11:40]. He adds that HRSA expects hospitals to '
                              'routinely audit their own systems and data and will often ask for the '
                              'template used to do so during an on-site visit, with most doing it weekly '
                              'or monthly and none he is aware of doing it less than monthly [340B Health '
                              '— 2trKPgUPpJI @ 00:12:57]. Lindsay Martin requires both internal and '
                              'independent audits and notes HRSA sets no cadence or sample size, so '
                              'entities pick five claims per pharmacy per month or fifteen per quarter '
                              '[RxTrail — r-AJBBdKCBo @ 00:09:46]. Renee Gravel closes the loop with the '
                              'enforcement maxim and the staffing fix: that which is not documented, '
                              'according to HRSA, did not happen, so train one or two employees who '
                              'genuinely own the program [Eide Bailly — 6WIYRLFmluE @ 01:23:43].'],
               'table': {'caption': 'Baseline requirements the speakers converge on independently '
                                    '[Cardinal Health — mb7kV1GH2eg @ 00:01:37] [340B Health — 2trKPgUPpJI '
                                    '@ 00:07:18]',
                         'headers': ['Consensus Element',
                                     'What The Speakers Actually Require',
                                     'Stated Figure Or Cadence',
                                     'Expert Source'],
                         'rows': [['Audit exposure treated as a scheduled certainty',
                                   'Executives must know whether they are at risk for repayment penalties '
                                   'or removal from the program',
                                   'Approximately 200 covered entities audited each fiscal year',
                                   '[Cardinal Health — mb7kV1GH2eg @ 00:00:57]'],
                                  ['Selection weighted to footprint, not virtue',
                                   'More 340B purchases, child sites and contract pharmacies raise your '
                                   'odds of being picked',
                                   '90% by algorithm, 10% targeted; about 155 of 200 are hospitals',
                                   '[340B Health — 2trKPgUPpJI @ 00:07:18]'],
                                  ['OPAIS record accuracy is the top controllable risk',
                                   'Fix contacts, in-house shipping address, terminations, carve-in '
                                   'status, entity-owned NPI listing',
                                   "Described as HRSA's source of truth and the most simple finding",
                                   '[RxTrail — r-AJBBdKCBo @ 00:50:38]'],
                                  ['Database and duplicate discount findings dominate',
                                   'Align configurations across every TPA and double-check state Medicaid '
                                   'billing treatment',
                                   '62% incorrect database records and 40% duplicate discounts; target one '
                                   'or two, not 14',
                                   '[PharmaForce — iiCIFBSJ96A @ 00:17:17]'],
                                  ['Self-audit plus an outside independent review',
                                   'Independent review surfaces risk areas the internal team misses on its '
                                   'own program',
                                   'Annual external independent audit covering eligibility, registration '
                                   'and database review, diversion and duplicate discount tests',
                                   '[Cardinal Health — mb7kV1GH2eg @ 00:01:37]'],
                                  ['Documentation standard and owner assignment',
                                   'Written evidence for every compliance element, held by named staff '
                                   'rather than diffused',
                                   'Train one or two employees to own the program end to end',
                                   '[Eide Bailly — 6WIYRLFmluE @ 01:23:43]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The notification sequence is mechanical, and Lindsay Martin times it '
                              'precisely: two emails arrive the same day, the formal HRSA notice and then '
                              'the Bizzell contractor email naming your auditor, setting the welcome call '
                              'time, fixing the on-site dates and attaching the information request form '
                              'and data request list; her first instruction is to upload nothing yet while '
                              'you pull pharmacy, finance, IT, the TPA and outside consultants into the '
                              'room [RxTrail — r-AJBBdKCBo @ 00:17:34]. Mark Capuano uses the information '
                              'request form itself as leverage, flagging extenuating circumstances such as '
                              'major construction or staff out of the office, then seats the authorizing '
                              'official, primary contact, hospital billing, reimbursement, legal, '
                              'compliance and credentialing on the pre-site-visit call and coaches '
                              'everyone to answer timely, accurately and concisely [340B Health — '
                              'nSd7oJvXjCg @ 00:04:56]. That call runs 25 up to maybe 40 questions on '
                              'procurement, inventory model, consignment, child-site stock, wholesalers '
                              'and TPAs, the number of universes, and whether accumulation happens at '
                              'administration or dispense; answer only what is asked, and it is okay if '
                              "you don't know [RxTrail — r-AJBBdKCBo @ 00:22:28]. Anthony Velasquez "
                              'supplies the cautionary version: the HRSA email went to junk, the deadline '
                              'was missed, and it produced a threatening letter and a mess — and if you '
                              'have been audited before you have a higher likelihood of being picked again '
                              '[PharmaForce — iiCIFBSJ96A @ 00:19:28].',
                              "Then the paper moves. Lindsay Martin's data request list runs policies and "
                              'procedures, covered entity eligibility, the universes, provider lists, '
                              'purchasing accounts, contract pharmacy agreements, the newer ask for '
                              'unregistered 340B locations, Medicaid fee-for-service numbers and sample '
                              'claims, and from the welcome call until those items are due is about three '
                              'to four weeks — she has seen as little as two weeks [RxTrail — r-AJBBdKCBo '
                              '@ 00:26:56]. Renee Gravel clocks the same sequence from the hospital side: '
                              'notification usually gives you 30 days, the visit itself is one or two '
                              'people for a couple of days, you get 30 to 60 days to respond, and a '
                              'corrective action plan can run 12, 18, 24 months [Eide Bailly — 6WIYRLFmluE '
                              '@ 00:37:08]. Mark Capuano marks the real trigger: three days before the '
                              'audit you get the audit samples from the auditor, which is why the '
                              'conference space, conference line, computers and IT are already locked and '
                              'the key pharmacy areas already walked [340B Health — nSd7oJvXjCg @ '
                              '00:08:57]. Martin sizes that pull at a total of between 65 and 70 claims, '
                              'then prices preparation directly: the entity that pre-pulled everything cut '
                              'a two-day audit to one day, while an entity that did not went from a '
                              'one-day to a two-day audit [RxTrail — r-AJBBdKCBo @ 00:36:25].',
                              "On the pharmacy build itself, Howard Hall's roundtable prices the asset: "
                              'the average so far has been about 600 percent of a normal retail pharmacy '
                              'on site, with manufacturer research partnerships supplying outcomes data '
                              'for clinical trials on top [ProxsysRx — PXTk00Z5gqM @ 00:03:21]. The '
                              'sequencing is space, drug access, employees and pharmacists, clinic and '
                              'provider relationships, then accreditation against the pages and pages of '
                              'URAC and ACHC standards, which can take six months to a year — and '
                              'crucially you fill prescriptions day one without accreditation while '
                              'working your way into the PBM networks [ProxsysRx — PXTk00Z5gqM @ '
                              '00:05:31]. The glide path in front of that starts by optimizing the 340B '
                              'network, plugging the analytics tool in and squeezing the balloon of the '
                              'already existing network, then monetizing a retail pharmacy through '
                              'meds-to-beds, employee prescriptions and clinic prescriptions, driving '
                              'millions to the health system while the specialty build runs so that '
                              'revenue covers the cost of doing it [ProxsysRx — KEgZpbkJhxQ @ 00:00:39]. '
                              'The trap sits in purchasing discipline: one of the easiest ways to get '
                              'upside down is not paying attention to the 340B status of a particular '
                              'dispense, because a disproportionate share hospital is subject to the GPO '
                              'prohibition and gets hit purchasing the drug at WAC rather than on the 340B '
                              'account if it does not qualify [ProxsysRx — PXTk00Z5gqM @ 00:15:46].'],
               'table': {'caption': 'Execution detail, sampling cadence and service metrics as taught by '
                                    'the operators [RxTrail — r-AJBBdKCBo @ 00:09:46] [FQHC 340B — '
                                    'TbE-09D_Dn8 @ 00:02:03]',
                         'headers': ['Mechanic Or Lever',
                                     'Exact Execution Detail Taught',
                                     'Number, Timing Or Tool Named',
                                     'Expert Source'],
                         'rows': [['Scripted pre-audit welcome call',
                                   'Chris built a script from every question HRSA auditors have been seen '
                                   'to ask',
                                   'Pre-answer each question with the client and keep the script in front '
                                   'of them on call day',
                                   '[FQHC 340B — TbE-09D_Dn8 @ 00:02:03]'],
                                  ['Hardest data request list item',
                                   'Purchasing data, because entities do not know about all their '
                                   'purchasing accounts',
                                   'There is always at least one account whoever runs 340B does not know '
                                   'exists',
                                   '[FQHC 340B — TbE-09D_Dn8 @ 00:00:59]'],
                                  ['Internal self-audit sampling cadence',
                                   'Entities choose their own rhythm since HRSA sets no cadence or sample '
                                   'size',
                                   'Five claims per pharmacy per month, or fifteen per quarter',
                                   '[RxTrail — r-AJBBdKCBo @ 00:09:46]'],
                                  ['Checklist-driven eligibility and pharmacy testing',
                                   'Upload EMR notes tied to patient eligibility checklists and schedule '
                                   'recurring pharmacy audits',
                                   'Select 20 claims quarterly; review one claim per week per pharmacy',
                                   '[Lyons Information Systems — MxA-xa-EnYs @ 00:01:07]'],
                                  ['Specialty pharmacy accreditation service metric',
                                   'A body in the pharmacy every single hour they are open answering the '
                                   'phone',
                                   'Phone answered within 30 seconds, measured by the accrediting bodies',
                                   '[ProxsysRx — PXTk00Z5gqM @ 00:06:33]'],
                                  ['Duplicate discount reversal and forward blocking',
                                   'Monthly review of in-house and contract pharmacy analysis, statement '
                                   'of activities and provider breakdown',
                                   'Claims billed fee-for-service or to MCOs get reversed and blocked for '
                                   'the future with the TPA',
                                   '[FQHC 340B — ZwlljUlrefc @ 00:00:55]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Four Moves The Audited Operators Actually Run',
                           'body': 'These are the habits the speakers say separate a one-day audit from a '
                                   'two-day one: a rehearsed pre-audit script developed from every '
                                   'question HRSA auditors have asked [FQHC 340B — TbE-09D_Dn8 @ '
                                   '00:02:23], paired with deferral discipline on audit day [340B Pulse by '
                                   'NorthArc Health — OnyP4cWaVHw @ 00:10:27]. [340B Pulse by NorthArc '
                                   'Health — OnyP4cWaVHw @ 00:23:32]',
                           'items': ['Never answer a hard question cold: Mark Capuano says it is better to '
                                     'say let me look into this and get back to you versus giving an '
                                     'answer right on the spot, coming back after a break instead [340B '
                                     'Pulse by NorthArc Health — OnyP4cWaVHw @ 00:10:27].',
                                     'Please, please, please save your data: on a TPA switch download all '
                                     '340B claims back to program start, and keep split billing '
                                     'utilization and wholesaler purchase data centralized because an '
                                     'audit mid-transition needs data from both the prior and the new TPA '
                                     '[PharmaForce — iiCIFBSJ96A @ 00:25:25].',
                                     "Mirror the auditor's portal folder structure year-round and assign "
                                     'every data request list item a named owner so nothing is assembled '
                                     'under deadline pressure [RxTrail — r-AJBBdKCBo @ 00:28:29].',
                                     'Take notes on every suspected finding during audit day, because it '
                                     'could be 6 months, maybe even a year before you get your findings '
                                     'back and you want the root-cause work already done [FQHC 340B — '
                                     'TbE-09D_Dn8 @ 00:05:53].']},
               'sop_steps': [{'step': 1,
                              'title': 'Lock the registration record before anything else',
                              'action': 'Make the OPAIS listing match operating reality and keep proof of '
                                        'it on file',
                              'detail': 'Confirm registration is current, ensure all child sites and '
                                        'contract pharmacies are listed, review the Medicare cost report '
                                        'to validate eligibility, document the most recent HRSA '
                                        'recertification, and follow the auditor tip to upload screenshots '
                                        'of your OPAIS listing with annual deadline reminders [Lyons '
                                        'Information Systems — MxA-xa-EnYs @ 00:00:50].'},
                             {'step': 2,
                              'title': 'Map locations and universes to the cost report',
                              'action': 'Build a location crosswalk you can hand to an auditor cold',
                              'detail': 'Capuano stresses knowing your locations and having them mapped '
                                        'appropriately: child sites under the parent, the NPI line number, '
                                        'charges and expenses, clean sites separated from mixed-use, and '
                                        'the whole crosswalk re-verified annually [340B Pulse by NorthArc '
                                        'Health — OnyP4cWaVHw @ 00:16:01].'},
                             {'step': 3,
                              'title': 'Keep the data request list pre-built',
                              'action': 'Treat the DRL as a standing deliverable rather than a fire drill',
                              'detail': 'The data request list does not change that much from year to '
                                        'year, so Capuano keeps the items pre-built and ready to upload '
                                        '[340B Pulse by NorthArc Health — OnyP4cWaVHw @ 00:11:44], and '
                                        'Chris leans on experience with all of the TPAs because every '
                                        "TPA's reporting is different and needs different reports or "
                                        'combinations of reports [FQHC 340B — TbE-09D_Dn8 @ 00:01:32].'},
                             {'step': 4,
                              'title': 'Rehearse the audit before HRSA schedules it',
                              'action': 'Run dry runs with trackers, weekly meetings and clear check-ins',
                              'detail': "Capuano's prescription is to do dry runs or test runs of the "
                                        'audit ahead of time, whether using your internal processes and '
                                        'strategy or using external auditors, supported by trackers, '
                                        'weekly meetings and clear achievable goals [340B Health — '
                                        'nSd7oJvXjCg @ 00:13:37].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['Anthony Velasquez, over a decade deep in 340B, splits the post-Genesis '
                              "field into two camps. Camp one throws out HRSA's patient definition and "
                              'captures every prescription, any provider, any location; camp two waits, '
                              'because HRSA has announced no changes, active audits are still run against '
                              "the 1996 patient definition, the decision may apply only to Genesis' single "
                              'set of facts, and HRSA will most likely appeal [PharmaForce — iiCIFBSJ96A @ '
                              '00:10:32]. The ruling landed November 3, 2023, holding that the only '
                              'statutory requirement is that the person be a patient of the covered '
                              'entity, read in its plain and ordinary meaning; his own gauge of the '
                              'ambiguity is that if you ask 10 different people what the definition of a '
                              'patient is, you get 10 different answers [PharmaForce — iiCIFBSJ96A @ '
                              '00:07:34]. Barbara at Garfunkel Wild works the other end of the same '
                              'problem: the 2007 proposed change never went through, the mega-guidance is '
                              'completely dead, responsibility for the care stays with the covered entity, '
                              'and ADAP patients are eligible [Garfunkel Wild, P.C. — JI4FN3wlUdc @ '
                              '00:23:40]. Lindsay Martin lets neither camp off the hook, treating patient '
                              "definition as the top risk area precisely because HRSA's definition is "
                              'vague, then asking the only question auditors actually ask: can you prove '
                              'it? [RxTrail — r-AJBBdKCBo @ 00:06:58]',
                              'Cadence is where the group openly splits. Steven Miller says most hospitals '
                              'do this fairly often, some do it weekly, some do it monthly, and he is not '
                              'aware of any that do it less than monthly, while the outside review usually '
                              'runs once a year, which seems adequate to him [340B Health — 2trKPgUPpJI @ '
                              '00:13:37]. Renee Gravel is looser on the outside look: maybe not annually, '
                              'but at least every other year [Eide Bailly — 6WIYRLFmluE @ 01:19:12]. '
                              "Lindsay Martin's point is that HRSA publishes no required cadence and no "
                              'required sample size, so entities land wherever they land, with a lot of '
                              'them choosing five claims per pharmacy per month or fifteen per quarter, '
                              'even though both internal and independent audits are expected [RxTrail — '
                              'r-AJBBdKCBo @ 00:09:46]. The eAuditor self-audit script runs denser and '
                              'more mechanical, treating the self audit as a dress rehearsal before the '
                              'real show: select 20 claims quarterly and upload EMR notes tied to patient '
                              'eligibility checklists, review one claim per week per pharmacy for contract '
                              'pharmacy oversight, and prove separation of 340B, GPO and WAC accounts '
                              '[Lyons Information Systems — MxA-xa-EnYs @ 00:01:07]. Nobody is measuring '
                              'against the same yardstick, and each of them defends their own cadence as '
                              'the one that survives scrutiny.',
                              "ProxsysRx argues the sequence is the whole argument. Howard Hall's glide "
                              'path starts by optimizing the 340B network, plugging the analytics tool in '
                              'and squeezing the balloon of the network already there, then monetizes a '
                              'retail pharmacy through meds-to-beds, employee prescriptions and other '
                              'clinic prescriptions, driving millions to the health system while the '
                              'specialty build is underway so that revenue covers the cost of doing it '
                              '[ProxsysRx — KEgZpbkJhxQ @ 00:00:39]. Lauren and Heather reject the '
                              'wait-for-paper playbook: accreditation can take six months to a year, yet '
                              'you fill prescriptions day one while you work into PBM networks and build '
                              'against URAC and ACHC standards, including a body in the pharmacy answering '
                              'the phone within 30 seconds every single hour you are open [ProxsysRx — '
                              'PXTk00Z5gqM @ 00:05:31]. The same roundtable delivers two verdicts in one '
                              'breath: opening a specialty pharmacy is incredibly challenging, and the '
                              'financial glide path makes the burden of financing it little or no risk '
                              '[ProxsysRx — PXTk00Z5gqM @ 00:20:21]. Against the assumption that retail '
                              'and specialty sit completely siloed, either location puts you in front of a '
                              'pharmacist with the education to answer most questions, with the '
                              'disease-state clinical pharmacist pulled in for monitoring and '
                              'high-complexity meds [ProxsysRx — 03CcSJwHKpA @ 00:01:15].'],
               'table': {'caption': 'Side-by-side contested calls as argued by the named practitioners '
                                    'themselves [340B Health — 2trKPgUPpJI @ 00:14:45].',
                         'headers': ['Contested Decision',
                                     'Playbook A As Taught',
                                     'Playbook B As Taught',
                                     'Expert Source'],
                         'rows': [['How often to bring in an outside reviewer',
                                   'Self audit alone is not enough, so run an annual external independent '
                                   'audit, usually once a year',
                                   'Maybe not annually but at least every other year is defensible for a '
                                   'smaller program',
                                   '[340B Health — 2trKPgUPpJI @ 00:14:45]; [Cardinal Health — mb7kV1GH2eg '
                                   '@ 00:01:37]; [Eide Bailly — 6WIYRLFmluE @ 01:19:12]'],
                                  ['How many claims to test in a self audit',
                                   'Entities often choose five claims per pharmacy per month, or fifteen '
                                   'per quarter instead',
                                   'Select 20 claims quarterly with EMR notes, plus one claim per week per '
                                   'pharmacy',
                                   '[RxTrail — r-AJBBdKCBo @ 00:09:46]; [Lyons Information Systems — '
                                   'MxA-xa-EnYs @ 00:01:07]'],
                                  ['Who actually owns the qualification logic',
                                   'Work with the TPA to reverse bad claims and block them for the future',
                                   'You cannot just rely on the vendor, so designate internal oversight '
                                   'with random checks',
                                   '[FQHC 340B — ZwlljUlrefc @ 00:00:55]; [Garfunkel Wild, P.C. — '
                                   'JI4FN3wlUdc @ 00:45:44]'],
                                  ['What to do with the patient definition now',
                                   'Camp one discards the old definition and captures every prescription, '
                                   'any provider, any location',
                                   'Camp two waits because active audits are still run on the 1996 patient '
                                   'definition',
                                   '[PharmaForce — iiCIFBSJ96A @ 00:10:32]'],
                                  ['How to engage the independent contract pharmacy audit',
                                   'Have counsel engage the audit so it is conducted under the '
                                   'attorney-client privilege',
                                   'Jeff concedes most people in the room are simply not doing it that way',
                                   '[Garfunkel Wild, P.C. — JI4FN3wlUdc @ 00:39:00]'],
                                  ['When the specialty pharmacy starts dispensing',
                                   'Hold the opening until accreditation clears, which can take six months '
                                   'to a year',
                                   'Fill prescriptions day one while accreditation runs and PBM network '
                                   'entry proceeds in parallel',
                                   '[ProxsysRx — PXTk00Z5gqM @ 00:05:31]']]},
               'key_metrics': [{'label': 'External 340B review cadence',
                                'metric': 'External 340B review cadence',
                                'value': 'Once a year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Steven Miller's answer on how frequently a hospital should "
                                           'commission an outside, objective 340B review.',
                                'source': '[340B Health — 2trKPgUPpJI @ 00:14:45]'},
                               {'label': 'Webinar attendees never personally audited',
                                'metric': 'Webinar attendees never personally audited',
                                'value': '71%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Live poll result Lindsay Martin read out before walking the '
                                           'audit timeline.',
                                'source': '[RxTrail — r-AJBBdKCBo @ 00:03:06]'},
                               {'label': 'Onsite specialty return versus retail',
                                'metric': 'Onsite specialty return versus retail',
                                'value': 'About 600 percent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'ProxsysRx average for an onsite specialty pharmacy measured '
                                           'against a normal onsite retail pharmacy.',
                                'source': '[ProxsysRx — PXTk00Z5gqM @ 00:03:21]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ["Lindsay Martin's cliff note from the findings she has read is blunt: the "
                              'most common and most simple finding is the OPAIS record not being up to '
                              'date, which covers wrong contacts, an in-house pharmacy shipping address '
                              'that does not match, an incomplete pharmacy termination, a stale carve-in '
                              'versus carve-out status, and an entity-owned NPI wrongly listed as carving '
                              "in, all because OPAIS is HRSA's source of truth [RxTrail — r-AJBBdKCBo @ "
                              "00:50:38]. Anthony Velasquez's read of HRSA's own tally points the same "
                              'direction: 62 percent of findings were incorrect database records and 40 '
                              'percent were duplicate discounts, and his stated goal for operators is to '
                              'get that duplicate discount finding count down to one or two and not 14 '
                              '[PharmaForce — iiCIFBSJ96A @ 00:17:17]. Renee Gravel adds the contract '
                              'paperwork tail, where unsigned contract pharmacy agreement findings run 15 '
                              'to 30 in a year [Eide Bailly — 6WIYRLFmluE @ 01:00:39], plus the address '
                              'trap she warns about repeatedly, where the registered location reads 4th '
                              'Street and the pharmacy actually sits on 4th Avenue [Eide Bailly — '
                              '6WIYRLFmluE @ 01:03:02]. Database hygiene is the cheapest finding to avoid '
                              'and the one that keeps showing up.',
                              'The operational traps are small, mechanical and expensive. A pharmacist in '
                              'Oregon discovered that manual records often missed WAC purchases labeled as '
                              '340B, which is why the self-audit insists on real-time mismatch flagging '
                              'and separation of 340B, GPO and WAC accounts [Lyons Information Systems — '
                              'MxA-xa-EnYs @ 00:02:21]. On the specialty side, the easiest way to get '
                              'upside down is not paying attention to the 340B status of a particular '
                              'dispense; a disproportionate share hospital is subject to the GPO '
                              'prohibition and gets hit purchasing the drug at WAC rather than on the 340B '
                              'account when the dispense does not qualify [ProxsysRx — PXTk00Z5gqM @ '
                              "00:15:46]. Mark Capuano's failures were the same size: stale Epic logic "
                              'still appending a UD modifier or an actual acquisition cost long after the '
                              'rule changed, the kind of crack that only shows up when you walk the claim '
                              'yourself [340B Pulse by NorthArc Health — OnyP4cWaVHw @ 00:13:46]. Steven '
                              "Miller's version is the retrospective status flip, where coverage forces a "
                              "patient's outpatient status to change after the fact, the real-time split "
                              'billing feed misses it, and the entity takes a diversion finding for giving '
                              '340B drugs to inpatients against its own written policy [340B Health — '
                              '2trKPgUPpJI @ 00:12:00].',
                              "Then the economics check. Velasquez's audit-year tally: HRSA completed 81 "
                              'audits, closed 52 completely, left 28 pending corrective action and saw 16 '
                              'lead to repayments, which works out to 64 percent with no adverse findings, '
                              '35 percent pending corrective action and 20 percent pending repayment, and '
                              'he warns you want to avoid repayment because it consumes resources, time, '
                              'lawyers and boards [PharmaForce — iiCIFBSJ96A @ 00:14:07]. Renee Gravel '
                              'maps the clock: notification usually gives you 30 days, the visit is one or '
                              'two people for a couple of days, you get 30 to 60 days to respond, and a '
                              'corrective action plan can run 12, 18 or 24 months [Eide Bailly — '
                              "6WIYRLFmluE @ 00:37:08]. Lindsay Martin's observed tail is longer still, "
                              'with results landing anywhere from 2 to 6 months out and full closure '
                              'taking 6 months up to two years [RxTrail — r-AJBBdKCBo @ 00:43:27]. Mark '
                              'Capuano sets the expectation that makes the math survivable for operators: '
                              'it is very difficult to have an audit without any findings, so just '
                              'understand that it is a possibility and build the budget and the calendar '
                              'around it [340B Health — nSd7oJvXjCg @ 00:11:21].'],
               'table': {'caption': 'Failure modes named firsthand and the fixes each practitioner taught '
                                    'in response [RxTrail — r-AJBBdKCBo @ 00:36:42].',
                         'headers': ['Failure Mode',
                                     'Firsthand Consequence Reported',
                                     'Fix Taught By The Practitioner',
                                     'Expert Source'],
                         'rows': [['HRSA audit notice landed in the junk folder',
                                   'Deadline was missed, which produced a threatening letter and a mess',
                                   'Watch the authorizing official and primary contact inboxes and clear '
                                   'the auditor senders',
                                   '[PharmaForce — iiCIFBSJ96A @ 00:19:28]'],
                                  ['Purchasing accounts nobody in 340B knew existed',
                                   'There always seems to be at least one account the program owner does '
                                   'not know',
                                   'Inventory every purchasing account before the data request list ever '
                                   'arrives',
                                   '[FQHC 340B — TbE-09D_Dn8 @ 00:00:59]'],
                                  ['Records that could not be audited at all',
                                   'One hospital was fully removed from the 340B program over it',
                                   'Maintain auditable records for a period of not less than five years',
                                   '[Eide Bailly — 6WIYRLFmluE @ 00:40:16]; [Garfunkel Wild, P.C. — '
                                   'JI4FN3wlUdc @ 00:38:24]'],
                                  ['Ignoring the 340B status of a particular dispense',
                                   'Disproportionate share hospital hit purchasing the drug at WAC instead',
                                   'Confirm GPO prohibition exposure and qualification before the dispense '
                                   'posts',
                                   '[ProxsysRx — PXTk00Z5gqM @ 00:15:46]'],
                                  ['Manual records logging WAC purchases as 340B',
                                   'An Oregon pharmacist found the mismatches buried in manual '
                                   'spreadsheets',
                                   'Flag mismatches in real time and keep 340B, GPO and WAC accounts '
                                   'separate',
                                   '[Lyons Information Systems — MxA-xa-EnYs @ 00:02:21]'],
                                  ['Walking into the sample pull unprepared',
                                   'An entity that did not prepare went from a one day to a two-day audit',
                                   'Pre-pull the documentation for every selected claim before the auditor '
                                   'arrives',
                                   '[RxTrail — r-AJBBdKCBo @ 00:36:42]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Operator Gate: Prove It In The Room Or Do Not Claim It',
                           'body': "Renee Gravel's standard is the whole gate, that which is not "
                                   'documented did not happen, and compliance with the 340B program solely '
                                   'rests with you as the covered entity [Eide Bailly — 6WIYRLFmluE @ '
                                   "01:23:43]; Mark Capuano's habit is to say let me look into this and "
                                   'get back to you rather than giving an answer right on the spot [340B '
                                   'Pulse by NorthArc Health — OnyP4cWaVHw @ 00:10:27].',
                           'items': ['Confirm the patient class was outpatient wherever the patient was at '
                                     'administration or accumulation, in the EMR and in the split billing '
                                     'software [340B Pulse by NorthArc Health — OnyP4cWaVHw @ 00:23:32].',
                                     'Review the Medicaid exclusion file billing numbers every quarter if '
                                     'you use 340B drugs for Medicaid fee-for-service patients [340B '
                                     'Health — 2trKPgUPpJI @ 00:18:33].',
                                     'Before any TPA switch, download all 340B claims back to program '
                                     'start, because an audit mid-transition needs data from both '
                                     'administrators [PharmaForce — iiCIFBSJ96A @ 00:25:25].',
                                     'Run dry runs or test runs of the audit ahead of time using internal '
                                     'processes and strategy or external auditors [340B Health — '
                                     'nSd7oJvXjCg @ 00:13:37].']},
               'key_metrics': [{'label': 'Audits HRSA completed that fiscal year',
                                'metric': 'Audits HRSA completed that fiscal year',
                                'value': '81 audits completed',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Anthony Velasquez walking the published audit tally, including '
                                           '52 closed and 16 repayments.',
                                'source': '[PharmaForce — iiCIFBSJ96A @ 00:14:07]'},
                               {'label': 'Covered entities audited annually',
                                'metric': 'Covered entities audited annually',
                                'value': '200 covered entities each year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Mark Capuano's framing of HRSA audit volume before describing "
                                           'his own four audits.',
                                'source': '[340B Health — nSd7oJvXjCg @ 00:00:41]'},
                               {'label': 'Time to fully close an audit',
                                'metric': 'Time to fully close an audit',
                                'value': '6 months up to two years',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Lindsay Martin on corrective action plan approval and proof of '
                                           'implementation dragging closure out.',
                                'source': '[RxTrail — r-AJBBdKCBo @ 00:43:27]'}]}],
 'pull_quote': "It's very difficult to have an audit without any findings, so just just understand that "
               "it's a possibility [340B Health — nSd7oJvXjCg @ 00:11:21].",
 'diagram_id': 'diag-04',
 'action_checklist': ['Build and rehearse a script for the scripted pre-audit welcome call, pre-answering '
                      'every question seen from HRSA auditors so nobody is caught off guard [FQHC 340B — '
                      'TbE-09D_Dn8 @ 00:02:23].',
                      'Select 20 claims quarterly and upload EMR notes tied to patient eligibility '
                      'checklists so the testing is documented, not remembered [Lyons Information Systems '
                      '— MxA-xa-EnYs @ 00:01:07].',
                      'Review the Medicaid exclusion file every quarter and keep the billing numbers '
                      'correct if 340B drugs reach fee-for-service patients [340B Health — 2trKPgUPpJI @ '
                      '00:16:02].',
                      'Know your locations and have them mapped appropriately, with child sites tied to '
                      'the parent, the NPI line number and the cost report, re-verified annually [340B '
                      'Pulse by NorthArc Health — OnyP4cWaVHw @ 00:16:01].',
                      'Write a materiality standard into the policy, for example a breach is material if '
                      'it involves five percent or more of 340B purchases on a dollar or volume basis '
                      '[Garfunkel Wild, P.C. — JI4FN3wlUdc @ 00:12:12].',
                      'Expect the audit samples 3 days before the audit from the auditor and start tracing '
                      'each one immediately [340B Health — nSd7oJvXjCg @ 00:08:57].'],
 'statutory_citations': [{'title': '340B Pulse by NorthArc Health — 340B HRSA Audit Findings: Lessons From '
                                   '10 Audits | Mark Capuano [00:16:01]',
                          'url': 'https://www.youtube.com/watch?v=OnyP4cWaVHw&t=961s',
                          'relevance': 'Primary practitioner testimony on location mapping, child-site '
                                       'crosswalks and claim-by-claim eligibility walks across nine health '
                                       'system audits.'},
                         {'title': 'RxTrail — 340B Compliance: A Closer Look at HRSA Audits [00:50:38]',
                          'url': 'https://www.youtube.com/watch?v=r-AJBBdKCBo&t=3038s',
                          'relevance': 'Primary practitioner testimony on the most common HRSA finding, '
                                       'OPAIS accuracy as source of truth, sample pulls and closure '
                                       'timelines.'},
                         {'title': 'Eide Bailly — Recorded Webinar: 340B - Current Issues, Audit Findings '
                                   'and Strategies [01:23:43]',
                          'url': 'https://www.youtube.com/watch?v=6WIYRLFmluE&t=5023s',
                          'relevance': 'Primary practitioner testimony on documentation standards, finding '
                                       'statistics, corrective action timelines and materiality '
                                       'thresholds.'},
                         {'title': 'ProxsysRx — Roundtable: The Case For Onsite Specialty Pharmacies In '
                                   '340B Hospitals [00:15:46]',
                          'url': 'https://www.youtube.com/watch?v=PXTk00Z5gqM&t=946s',
                          'relevance': 'Primary practitioner testimony on entity-owned specialty pharmacy '
                                       'build steps, accreditation sequencing and GPO prohibition '
                                       'exposure.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'ZwlljUlrefc',
                       'title': 'Inside Our Monthly 340B Coordinator Services for Health Centers',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'If we do find any claims that were billed fee for service or MCOs, we work '
                               'with our TPA to reverse those claims as well as block them for the future.',
                       'tip': 'If we do find any claims that were billed fee for service or MCOs, we work '
                              'with our TPA to reverse those claims as well as block them for the future.',
                       'timestamp': 55,
                       'timestamp_seconds': 55,
                       'timestamp_label': '[00:00:55]',
                       'url': 'https://www.youtube.com/watch?v=ZwlljUlrefc&t=55s',
                       'markdown': '[00:00:55](https://www.youtube.com/watch?v=ZwlljUlrefc&t=55s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ZwlljUlrefc',
                       'title': 'Inside Our Monthly 340B Coordinator Services for Health Centers',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': 'Our audit process includes pulling data from each TPA that the health '
                               'center is contracted with.',
                       'tip': 'Our audit process includes pulling data from each TPA that the health '
                              'center is contracted with.',
                       'timestamp': 72,
                       'timestamp_seconds': 72,
                       'timestamp_label': '[00:01:12]',
                       'url': 'https://www.youtube.com/watch?v=ZwlljUlrefc&t=72s',
                       'markdown': '[00:01:12](https://www.youtube.com/watch?v=ZwlljUlrefc&t=72s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'JI4FN3wlUdc',
                       'title': '340B Compliance for FQHCs',
                       'channel': 'Garfunkel Wild, P.C.',
                       'author': 'Garfunkel Wild, P.C.',
                       'text': "Or that you're not maintaining auditable records for a period of not less "
                               'than five years.',
                       'tip': "Or that you're not maintaining auditable records for a period of not less "
                              'than five years.',
                       'timestamp': 2304,
                       'timestamp_seconds': 2304,
                       'timestamp_label': '[00:38:24]',
                       'url': 'https://www.youtube.com/watch?v=JI4FN3wlUdc&t=2304s',
                       'markdown': '[00:38:24](https://www.youtube.com/watch?v=JI4FN3wlUdc&t=2304s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'qMkB2jk7t3Q',
                       'title': '340Banter Episode: 4 |  340B & Entity-Owned Pharmacies: What to Know '
                                'Before You Start',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': "Today we're talking about 340B and entity-owned pharmacies, what to know "
                               'before you start.',
                       'tip': "Today we're talking about 340B and entity-owned pharmacies, what to know "
                              'before you start.',
                       'timestamp': 10,
                       'timestamp_seconds': 10,
                       'timestamp_label': '[00:00:10]',
                       'url': 'https://www.youtube.com/watch?v=qMkB2jk7t3Q&t=10s',
                       'markdown': '[00:00:10](https://www.youtube.com/watch?v=qMkB2jk7t3Q&t=10s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ptF3CAmlQEw',
                       'title': 'Building A 340B Specialty Pharmacy  - The Process & Requirements',
                       'channel': 'ProxsysRx',
                       'author': 'ProxsysRx',
                       'text': 'Building a 340B specialty pharmacy has a process and requirements that you '
                               'have to work through.',
                       'tip': 'Building a 340B specialty pharmacy has a process and requirements that you '
                              'have to work through.',
                       'timestamp': 10,
                       'timestamp_seconds': 10,
                       'timestamp_label': '[00:00:10]',
                       'url': 'https://www.youtube.com/watch?v=ptF3CAmlQEw&t=10s',
                       'markdown': '[00:00:10](https://www.youtube.com/watch?v=ptF3CAmlQEw&t=10s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'OnyP4cWaVHw',
                       'title': '340B HRSA Audit Findings: Lessons From 10 Audits | Mark Capuano',
                       'channel': '340B Pulse by NorthArc Health',
                       'author': '340B Pulse by NorthArc Health',
                       'text': "I can't stress that enough how important it is to know your locations, "
                               'have them mapped appropriately.',
                       'tip': "I can't stress that enough how important it is to know your locations, have "
                              'them mapped appropriately.',
                       'timestamp': 961,
                       'timestamp_seconds': 961,
                       'timestamp_label': '[00:16:01]',
                       'url': 'https://www.youtube.com/watch?v=OnyP4cWaVHw&t=961s',
                       'markdown': '[00:16:01](https://www.youtube.com/watch?v=OnyP4cWaVHw&t=961s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TbE-09D_Dn8',
                       'title': 'HRSA Audit Support | Preparing FQHCs for 340B Audits',
                       'channel': 'FQHC 340B',
                       'author': 'FQHC 340B',
                       'text': "That's often because entities don't know about all their purchasing "
                               "accounts, which sounds surprising, but it seems like there's always at "
                               'least one account that whoever runs 340B does not know exist.',
                       'tip': "That's often because entities don't know about all their purchasing "
                              "accounts, which sounds surprising, but it seems like there's always at "
                              'least one account that whoever runs 340B does not know exist.',
                       'timestamp': 59,
                       'timestamp_seconds': 59,
                       'timestamp_label': '[00:00:59]',
                       'url': 'https://www.youtube.com/watch?v=TbE-09D_Dn8&t=59s',
                       'markdown': '[00:00:59](https://www.youtube.com/watch?v=TbE-09D_Dn8&t=59s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'r-AJBBdKCBo',
                       'title': '340B Compliance: A Closer Look at HRSA Audits',
                       'channel': 'RxTrail',
                       'author': 'RxTrail',
                       'text': 'So, the most common and most simple is your OPAIS record not being up to '
                               'date.',
                       'tip': 'So, the most common and most simple is your OPAIS record not being up to '
                              'date.',
                       'timestamp': 3038,
                       'timestamp_seconds': 3038,
                       'timestamp_label': '[00:50:38]',
                       'url': 'https://www.youtube.com/watch?v=r-AJBBdKCBo&t=3038s',
                       'markdown': '[00:50:38](https://www.youtube.com/watch?v=r-AJBBdKCBo&t=3038s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'MxA-xa-EnYs',
                       'title': '340B HRSA Self Audit Checklist with eAuditor Audits & Inspections',
                       'channel': 'Lyons Information Systems',
                       'author': 'Lyons Information Systems',
                       'text': 'Think of a self audit as a dress rehearsal before the real show.',
                       'tip': 'Think of a self audit as a dress rehearsal before the real show.',
                       'timestamp': 1,
                       'timestamp_seconds': 1,
                       'timestamp_label': '[00:00:01]',
                       'url': 'https://www.youtube.com/watch?v=MxA-xa-EnYs&t=1s',
                       'markdown': '[00:00:01](https://www.youtube.com/watch?v=MxA-xa-EnYs&t=1s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iiCIFBSJ96A',
                       'title': '340B Webinar: HRSA Audits: Are You Ready?',
                       'channel': 'PharmaForce',
                       'author': 'PharmaForce',
                       'text': 'They completed 81 audits so far.',
                       'tip': 'They completed 81 audits so far.',
                       'timestamp': 847,
                       'timestamp_seconds': 847,
                       'timestamp_label': '[00:14:07]',
                       'url': 'https://www.youtube.com/watch?v=iiCIFBSJ96A&t=847s',
                       'markdown': '[00:14:07](https://www.youtube.com/watch?v=iiCIFBSJ96A&t=847s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '2trKPgUPpJI',
                       'title': 'Preparing for HRSA Audits',
                       'channel': '340B Health',
                       'author': '340B Health',
                       'text': 'Most hospitals do this fairly often, some do it weekly, some do it '
                               "monthly, I'm not aware of any that do it less than monthly.",
                       'tip': 'Most hospitals do this fairly often, some do it weekly, some do it monthly, '
                              "I'm not aware of any that do it less than monthly.",
                       'timestamp': 817,
                       'timestamp_seconds': 817,
                       'timestamp_label': '[00:13:37]',
                       'url': 'https://www.youtube.com/watch?v=2trKPgUPpJI&t=817s',
                       'markdown': '[00:13:37](https://www.youtube.com/watch?v=2trKPgUPpJI&t=817s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6WIYRLFmluE',
                       'title': 'Recorded Webinar: 340B - Current Issues, Audit Findings and Strategies',
                       'channel': 'Eide Bailly',
                       'author': 'Eide Bailly',
                       'text': "Having a mistake isn't fatal, it is okay, yep we found it, we fixed it.",
                       'tip': "Having a mistake isn't fatal, it is okay, yep we found it, we fixed it.",
                       'timestamp': 4453,
                       'timestamp_seconds': 4453,
                       'timestamp_label': '[01:14:13]',
                       'url': 'https://www.youtube.com/watch?v=6WIYRLFmluE&t=4453s',
                       'markdown': '[01:14:13](https://www.youtube.com/watch?v=6WIYRLFmluE&t=4453s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mb7kV1GH2eg',
                       'title': '3 key questions – Managing the audit environment of 340B',
                       'channel': 'Cardinal Health',
                       'author': 'Cardinal Health',
                       'text': 'First, does my organization run a consistent self audit process as called '
                               'for by HRSA.',
                       'tip': 'First, does my organization run a consistent self audit process as called '
                              'for by HRSA.',
                       'timestamp': 41,
                       'timestamp_seconds': 41,
                       'timestamp_label': '[00:00:41]',
                       'url': 'https://www.youtube.com/watch?v=mb7kV1GH2eg&t=41s',
                       'markdown': '[00:00:41](https://www.youtube.com/watch?v=mb7kV1GH2eg&t=41s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'nSd7oJvXjCg',
                       'title': 'How To Get Through a 340B Audit',
                       'channel': '340B Health',
                       'author': '340B Health',
                       'text': "Also 3 days before the audit you're going to get the audit samples from "
                               'the auditor.',
                       'tip': "Also 3 days before the audit you're going to get the audit samples from the "
                              'auditor.',
                       'timestamp': 537,
                       'timestamp_seconds': 537,
                       'timestamp_label': '[00:08:57]',
                       'url': 'https://www.youtube.com/watch?v=nSd7oJvXjCg&t=537s',
                       'markdown': '[00:08:57](https://www.youtube.com/watch?v=nSd7oJvXjCg&t=537s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KEgZpbkJhxQ',
                       'title': 'Integrating Specialty Pharmacy With 340B For 340B Hospitals',
                       'channel': 'ProxsysRx',
                       'author': 'ProxsysRx',
                       'text': 'We can drive while this is being built millions to the health system and '
                               'then have that cover the cost of doing it.',
                       'tip': 'We can drive while this is being built millions to the health system and '
                              'then have that cover the cost of doing it.',
                       'timestamp': 39,
                       'timestamp_seconds': 39,
                       'timestamp_label': '[00:00:39]',
                       'url': 'https://www.youtube.com/watch?v=KEgZpbkJhxQ&t=39s',
                       'markdown': '[00:00:39](https://www.youtube.com/watch?v=KEgZpbkJhxQ&t=39s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '03CcSJwHKpA',
                       'title': 'The Retail  / Specialty Pharmacy Relationship For 340B Hospitals',
                       'channel': 'ProxsysRx',
                       'author': 'ProxsysRx',
                       'text': "We can ensure that they get both, that there's no delays on either, that "
                               'each team knows what the other is doing as far as providing for that '
                               'patient.',
                       'tip': "We can ensure that they get both, that there's no delays on either, that "
                              'each team knows what the other is doing as far as providing for that '
                              'patient.',
                       'timestamp': 20,
                       'timestamp_seconds': 20,
                       'timestamp_label': '[00:00:20]',
                       'url': 'https://www.youtube.com/watch?v=03CcSJwHKpA&t=20s',
                       'markdown': '[00:00:20](https://www.youtube.com/watch?v=03CcSJwHKpA&t=20s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PXTk00Z5gqM',
                       'title': 'Roundtable: The Case For Onsite Specialty Pharmacies In 340B Hospitals',
                       'channel': 'ProxsysRx',
                       'author': 'ProxsysRx',
                       'text': 'I think that you know our average so far has been about 600 percent of a '
                               'normal retail pharmacy on site.',
                       'tip': 'I think that you know our average so far has been about 600 percent of a '
                              'normal retail pharmacy on site.',
                       'timestamp': 201,
                       'timestamp_seconds': 201,
                       'timestamp_label': '[00:03:21]',
                       'url': 'https://www.youtube.com/watch?v=PXTk00Z5gqM&t=201s',
                       'markdown': '[00:03:21](https://www.youtube.com/watch?v=PXTk00Z5gqM&t=201s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q8.'}]}
