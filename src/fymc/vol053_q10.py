from __future__ import annotations

CHAPTER_10 = {'id': 'Q10',
 'chapter_id': 'Q10',
 'chapter_number': 10,
 'question_number': 10,
 'slug': 'urban-indian-tribal-behavioral-health-billing-coverage-care-coordination',
 'question_prompt': 'How do Urban Indian Organizations build and fund behavioral health, maternal health, '
                    'and navigation services, and how do peer support and SUD services get billed and '
                    'documented?',
 'kicker': 'Q10 / THE BIG MONEY PLAYBOOKS',
 'title': 'Billing, Coverage, and Care Coordination for Urban Indian and Tribal Behavioral Health Programs',
 'subtitle': 'Medicaid and Medicare basics, peer support and behavioral health encounter billing, '
             'telehealth reimbursement, rehab cost and free treatment options, 42 CFR Part 2 privacy, RPMS '
             'behavioral health EHR training, motivational interviewing, HIV navigation, maternal health '
             'and cancer care partnerships, and community grant pre-application guidance',
 'layout_template': 'expert_commentary',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one street truth: behavioral health money for tribal and '
                      'urban Indian programs is won or lost in the plumbing — which state plan authority '
                      'the service sits under, which guide governs the date span billed, and whether the '
                      'service appears on the annual funding agreement with CMS before anyone claims the '
                      'encounter rate. Mike Longnecker reports peer support has been billable for Indian '
                      'health care providers for roughly 10 years at $15 per 15 minutes, or $60 per hour, '
                      'with managed care plans billed the same way as ProviderOne [Washington State Health '
                      'Care Authority — 3Hb9jyCOd38 @ 00:03:25]. Eliza Tharp separates SERI from billing '
                      'guides and warns peers are not a provider type in 6D [Washington State Health Care '
                      'Authority — ag78Wjq3rCg @ 00:12:07]. Jolie Crowder reports IHS per capita '
                      "expenditure near $2,800 against Medicare's roughly $11,000 [NCUIH — Bc7U2BqNOUE @ "
                      '00:09:28]. Disagreements run hot on data lockdown, grant versus reimbursement '
                      'funding, and Medigap stacking. [Washington State Health Care Authority — '
                      '3Hb9jyCOd38 @ 00:02:12]',
 'key_metrics': [{'label': 'Tribal peer support encounter rate',
                  'metric': 'Tribal peer support encounter rate',
                  'value': '$15 per 15 minutes / $60 per hour',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Mike Longnecker states the peer support rate on the tribal fee schedule and '
                             'converts it aloud to an hourly figure for Indian health care providers '
                             'billing Washington Medicaid.',
                  'source': '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:03:25]'},
                 {'label': 'Peer provider appearances across SERI service types',
                  'metric': 'Peer provider appearances across SERI service types',
                  'value': 'approximately 75 times',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Eliza Tharp counts how often certified and credentialed peer provider types '
                             'are listed as allowable across SERI service types, far beyond peer support '
                             'alone.',
                  'source': '[Washington State Health Care Authority — ag78Wjq3rCg @ 00:18:27]'},
                 {'label': 'IHS versus Medicare per capita health expenditure',
                  'metric': 'IHS versus Medicare per capita health expenditure',
                  'value': 'around $2,800 per year versus about $11,000',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jolie Crowder reads the per capita health care expenditure slide contrasting '
                             'IHS spending against Medicare spending to argue for third-party revenue '
                             'capture.',
                  'source': '[NCUIH — Bc7U2BqNOUE @ 00:09:28]'},
                 {'label': 'Behavioral health report inventory inside RPMS',
                  'metric': 'Behavioral health report inventory inside RPMS',
                  'value': 'about 70 reports',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Wendy Wisdom describes the size of the Behavioral Health reporting menu '
                             'available only in roll-and-scroll, none of it in the GUI.',
                  'source': '[USET Channel — 5ShyzKkqrmU @ 00:21:22]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The first point of agreement across these operators is that the authority a '
                              'behavioral health service sits under determines everything downstream — the '
                              'rate, the payer, the allowed staff, and whether the claim survives. Eliza '
                              "Tharp frames the Washington state plan as HCA's contract with the federal "
                              'government, required under section 1902 of the Social Security Act, without '
                              'which the state is ineligible for federal funding [Washington State Health '
                              'Care Authority — ag78Wjq3rCg @ 00:01:55]. She then splits the universe '
                              'cleanly: 13D is rehabilitative services covering SUD, problem gambling, and '
                              'mental health delivered inside a behavioral health agency, while 6D is '
                              'other practitioner services for DOH-credentialed practitioners, and peers '
                              'focus on 13D [Washington State Health Care Authority — ag78Wjq3rCg @ '
                              '00:03:54]. Tharp and Ivon Keller repeat the same architecture in the longer '
                              'guide session, with rehabilitative services landing at attachment 3, '
                              'section 13D and other practitioner at 6D, and both categories labeled '
                              'optional rather than mandatory [Washington State Health Care Authority — '
                              "Fbo01LdFOUM @ 00:05:04]. Mike Longnecker's tribal version of the same logic "
                              'is blunter: before you claim the all-inclusive rate on peer support, '
                              'dental, or chiropractic, confirm the service is on the annual funding '
                              'agreement with CMS, or "we might get in trouble later on" [Washington State '
                              'Health Care Authority — 3Hb9jyCOd38 @ 00:01:12].',
                              'Second consensus: the encounter rate and the third-party revenue it unlocks '
                              'are the financial engine, not grants. Longnecker reports peer support has '
                              'been billable for Indian health care providers "probably about 10 years" '
                              'and qualifies for the all-inclusive rate, also called the IHS encounter '
                              'rate [Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:00:16]. He '
                              'strips friction out of the workflow — bill direct to ProviderOne if the '
                              'client is not in Apple Health managed care, bill the plan if enrolled, and '
                              '"we don\'t have to bill differently" [Washington State Health Care '
                              'Authority — 3Hb9jyCOd38 @ 00:00:53]. Jolie Crowder supplies the revenue '
                              'math behind that posture, reporting that 19 to 65 percent of ITU operating '
                              'budgets come from Medicare revenue [NCUIH — Bc7U2BqNOUE @ 00:09:49], '
                              'against IHS per capita expenditures of around $2,800 per year versus about '
                              '$11,000 for Medicare [NCUIH — Bc7U2BqNOUE @ 00:09:28]. Dr. Tyler Freeman '
                              'makes the identical argument from the clinical build side at Oklahoma City '
                              'Indian Clinic: salaries were not grant funded positions, they were '
                              '"directly tied to sort of reimbursement rates and the productivity" of the '
                              "women's health clinic [NCUIH — FToGL4EyElI @ 00:42:27].",
                              'Third, every practitioner here treats credential-to-code matching and '
                              'documented service capture as the baseline prerequisite. Tharp states '
                              'providers must be independently licensed or certified with the Department '
                              'of Health to deliver behavioral health Medicaid services, with the Indian '
                              'Health Care Improvement Act exemption noted separately [Washington State '
                              'Health Care Authority — Fbo01LdFOUM @ 00:25:34], and that a SERI encounter '
                              'must report the highest allowable credential of the agency staff who '
                              'actually provided the service [Washington State Health Care Authority — '
                              'Fbo01LdFOUM @ 00:26:44]. Longnecker shows the tribal quirk: taxonomy is '
                              'mental health part two or chemical dependency, and the servicing NPI for '
                              'the peer support provider is left blank on claims even though that provider '
                              'is onboarded in ProviderOne [Washington State Health Care Authority — '
                              '3Hb9jyCOd38 @ 00:03:07]. Wendy Wisdom closes the loop on capture: narrative '
                              'notes earn no credit, so hard-code the CPT or education code, because '
                              '"there\'s no way for us to search through the note to see if you did it" '
                              '[USET Channel — 5ShyzKkqrmU @ 01:30:43]. Desiree Cochran Norfolk adds the '
                              'confidentiality floor every SUD program operates on — federal law has '
                              'protected SUD treatment confidentiality for over 50 years [The Soap Box — '
                              '7gP6QmSj6Io @ 00:00:01].'],
               'table': {'caption': 'Baseline authority, rate and credential prerequisites as stated by '
                                    'the practitioners [Washington State Health Care Authority — '
                                    'ag78Wjq3rCg @ 00:03:54]',
                         'headers': ['Element',
                                     'What the practitioner states',
                                     'Operator consequence',
                                     'Expert Source'],
                         'rows': [['State plan authority 13D',
                                   'Rehabilitative services covering SUD, problem gambling and mental '
                                   'health inside a behavioral health agency',
                                   'Peer and agency-based behavioral health services route here, not to '
                                   'the practitioner category',
                                   '[Washington State Health Care Authority — ag78Wjq3rCg @ 00:03:54]'],
                                  ['State plan authority 6D',
                                   'Other practitioner services for practitioners credentialed by the '
                                   'Department of Health',
                                   'Independent practitioners and clinics bill here; peer is not a listed '
                                   'provider type',
                                   '[Washington State Health Care Authority — ag78Wjq3rCg @ 00:12:07]'],
                                  ['Tribal peer support rate',
                                   'It is $15 per 15 minutes, which the speaker converts aloud to $60 per '
                                   'hour',
                                   'Gives tribal programs a concrete unit price for staffing peer time '
                                   'against encounter claims',
                                   '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:03:25]'],
                                  ['Funding agreement confirmation',
                                   'Confirm peer support, dental or chiropractic is on the annual funding '
                                   'agreement with CMS first',
                                   'Claiming an encounter rate on an unlisted service invites trouble '
                                   'later on',
                                   '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:01:12]'],
                                  ['Credential reporting on encounters',
                                   'Report the highest allowable credential of the agency staff who '
                                   'actually provided the service',
                                   'Encounter data and audit defense both hinge on the actual rendering '
                                   'staff credential',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:26:44]'],
                                  ['Medicare revenue dependence',
                                   'Between 19 and 65 percent of ITU operating budgets come from Medicare '
                                   'revenue',
                                   'Third-party enrollment work is core program finance, not back-office '
                                   'administrative overhead',
                                   '[NCUIH — Bc7U2BqNOUE @ 00:09:49]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The mechanics start with picking the right document for the right date '
                              'span. Tharp and Keller describe a mental health billing guide with four '
                              'sections where part one maps to 6D for outpatient and inpatient psychiatric '
                              'professional services and part two maps to 13D for licensed behavioral '
                              'health agencies serving Apple Health clients without a managed care plan '
                              '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:19:12]. Their '
                              'hardest operational instruction is temporal: if you are doing billing for '
                              'January of 2025, go to the billing guide for January 2025 for that date '
                              'span [Washington State Health Care Authority — Fbo01LdFOUM @ 00:20:22]. '
                              'Cadence is contractual — HCA must give a 90-day notice to MCOs and BHASOs, '
                              'publishing April 1 with changes expected July 1, plus October and January '
                              'editions [Washington State Health Care Authority — Fbo01LdFOUM @ 00:14:30]. '
                              'Tharp separately dates the SERI rhythm as April for a July 1 implementation '
                              'and October for a January implementation, with the same 90-day notice to '
                              'partners [Washington State Health Care Authority — ag78Wjq3rCg @ 00:09:14]. '
                              'Longnecker notes tribal operators work from two guides, mental health and '
                              'chemical dependency, the latter rebranded SUD "about eight years ago" '
                              '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:02:12].',
                              'Inside the codes, the modifiers and limits are where claims die. Tharp and '
                              'Keller specify that 90791 for FQHCs is one per calendar year per client for '
                              'clients over age five, with a limitation extension available and separate '
                              'instructions under age five [Washington State Health Care Authority — '
                              'Fbo01LdFOUM @ 00:41:01], and that under EPSDT all medically necessary '
                              'services are covered under age 21 while ages six to 20 needing more than '
                              'one intake require a limitation extension that is not automatic [Washington '
                              'State Health Care Authority — Fbo01LdFOUM @ 00:41:43]. They also rule that '
                              '90837 is not for bachelor-level clinicians, calling it federally dictated, '
                              "while H codes allow below master's [Washington State Health Care Authority "
                              '— Fbo01LdFOUM @ 00:45:24]. On the peer side, Tharp sets the sequencing '
                              'rule: H0038 peer support is allowable only after the intake evaluation or '
                              'assessment, while care coordination and community integration may precede '
                              'intake [Washington State Health Care Authority — ag78Wjq3rCg @ 00:16:57], '
                              'and the peer taxonomy is 175T00000X with the DBHR credentialed peer type '
                              'sunsetting closer to December 2026 [Washington State Health Care Authority '
                              '— ag78Wjq3rCg @ 00:23:55]. Longnecker adds that SERI is used for qualifying '
                              'behaviors, not codes: "we will never use it for billing or coding" '
                              '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:04:44].',
                              'The data layer is where operators prove volume and recover lost revenue. '
                              'Wendy Wisdom runs behavioral health reporting in RPMS namespace amh, '
                              'version 4.0, patch 10, with patch 11 expected before the end of the year '
                              'carrying DSM-5 TR codes [USET Channel — 5ShyzKkqrmU @ 00:03:47]. Her top '
                              'recommendation is the unsigned notes report, run at least monthly if not '
                              'quarterly and before any staff departure or closeout [USET Channel — '
                              '5ShyzKkqrmU @ 00:37:40], and she warns that the ACT workload report '
                              'captures every record type, so filtering to outpatient ambulatory, code 42, '
                              'for billable services means "your numbers will probably be a little lower" '
                              '[USET Channel — 5ShyzKkqrmU @ 00:41:54]. On the clinical revenue side, Lisa '
                              'Walling reports mammograms increased 40 percent since she started in 2023 '
                              'and CT low-dose lung screenings rose over 11 times, with a year-to-date '
                              'combined 2,560 exams [NCUIH — RCcebp9lS74 @ 00:14:36]. Kathleen Gray '
                              'reports the clinic averages 15 new cancer diagnoses every month [NCUIH — '
                              'RCcebp9lS74 @ 00:08:32], with an in-house oncologist compressing work that '
                              '"would have normally taken up to a month" into the same week [NCUIH — '
                              'RCcebp9lS74 @ 00:21:11].'],
               'table': {'caption': 'Codes, modifiers, limits and tooling exactly as named by the '
                                    'practitioners [Washington State Health Care Authority — ag78Wjq3rCg @ '
                                    '00:16:57]',
                         'headers': ['Mechanic',
                                     'Exact specification stated',
                                     'Where it bites',
                                     'Expert Source'],
                         'rows': [['H0038 peer support sequencing',
                                   'Peer support allowed only after intake evaluation or assessment is '
                                   'completed',
                                   'Care coordination and community integration may be delivered before '
                                   'the intake happens',
                                   '[Washington State Health Care Authority — ag78Wjq3rCg @ 00:16:57]'],
                                  ['Peer taxonomy and sunset',
                                   'Taxonomy 175T00000X, with the DBHR credentialed peer type sunsetting '
                                   'closer to December 2026',
                                   'Enrollment records and crosswalks must be refreshed before the '
                                   'credential type retires',
                                   '[Washington State Health Care Authority — ag78Wjq3rCg @ 00:23:55]'],
                                  ['Intake frequency limit',
                                   'Clients over age five get one 90791 per calendar year per client at '
                                   'FQHCs',
                                   'Second intakes need a limitation extension rather than a resubmitted '
                                   'clean claim',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:41:01]'],
                                  ['TG complexity modifier',
                                   'TG denotes complex high level of care and is required on most part-two '
                                   'codes; WISE is TG then U8',
                                   'The same encounter reported in SERI does not carry the TG modifier at '
                                   'all',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:49:04]'],
                                  ['Local versus national taxonomy',
                                   'Taxonomies ending in L are local to Washington and not accepted by '
                                   'clearinghouses',
                                   'Enroll with both the local and nearest national code, such as 101Y '
                                   'generic counselor',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 01:01:07]'],
                                  ['Workload report filtering',
                                   'ACT report captures all record types; filter to outpatient ambulatory, '
                                   'code 42 for billables',
                                   'Unfiltered workload numbers overstate billable activity and collapse '
                                   'under review',
                                   '[USET Channel — 5ShyzKkqrmU @ 00:41:54]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator shortcuts the speakers actually use',
                           'body': 'These are the undocumented moves: confirm the service sits on the '
                                   'annual funding agreement with CMS before claiming the all-inclusive '
                                   'rate [Washington State Health Care Authority — 3Hb9jyCOd38 @ '
                                   '00:01:12], then bill managed care plans exactly as you bill '
                                   'ProviderOne because "we don\'t have to bill differently" [Washington '
                                   'State Health Care Authority — 3Hb9jyCOd38 @ 00:00:53], and use the '
                                   'summary-of-changes page at the end of each full guide version instead '
                                   'of rereading the document [Washington State Health Care Authority — '
                                   'Fbo01LdFOUM @ 00:16:09].',
                           'items': ['Flip the SERI provider crosswalk first: the tool is outlined '
                                     'starting on page 136 with the actual crosswalk on 137 [Washington '
                                     'State Health Care Authority — ag78Wjq3rCg @ 00:19:57].',
                                     'Run the key holder report once a year to strip security keys from '
                                     'people who no longer need them; it takes less than a minute [USET '
                                     'Channel — 5ShyzKkqrmU @ 01:35:56].',
                                     'Capture opportunistic screenings while the patient is already in the '
                                     'building — a hand x-ray visit gets checked for mammogram status and '
                                     'low-dose CT criteria, then providers are chased for orders [NCUIH — '
                                     'RCcebp9lS74 @ 00:13:55].',
                                     'Fund ancillary expansion with outside dollars, not clinical hires: '
                                     'the American Cancer Society funded the in-house mammogram machine '
                                     'that replaced a university mammogram bus [NCUIH — FToGL4EyElI @ '
                                     '00:40:32].']},
               'sop_steps': [{'step': 1,
                              'title': 'Lock the authority and the funding agreement',
                              'action': 'Place each behavioral health service under 13D or 6D, then verify '
                                        'it appears on the annual funding agreement before any '
                                        'encounter-rate claim.',
                              'detail': '13D covers SUD, problem gambling and mental health inside a '
                                        'behavioral health agency while 6D covers DOH-credentialed '
                                        'practitioners [Washington State Health Care Authority — '
                                        'ag78Wjq3rCg @ 00:03:54], and peer support, dental or chiropractic '
                                        'must be confirmed on the annual funding agreement with CMS or "we '
                                        'might get in trouble later on" [Washington State Health Care '
                                        'Authority — 3Hb9jyCOd38 @ 00:01:12].'},
                             {'step': 2,
                              'title': 'Pull the guide matching the service date span',
                              'action': 'Select the mental health part two or SUD billing guide version '
                                        'that governs the exact month being billed, and read its change '
                                        'table first.',
                              'detail': 'If you are doing billing for January of 2025, go to the billing '
                                        'guide for January 2025 for that date span [Washington State '
                                        'Health Care Authority — Fbo01LdFOUM @ 00:20:22], and work from '
                                        'the summary-of-changes page at the end of each full version '
                                        'rather than the whole guide [Washington State Health Care '
                                        'Authority — Fbo01LdFOUM @ 00:16:09].'},
                             {'step': 3,
                              'title': 'Enroll the staff, set the taxonomy, sequence the codes',
                              'action': 'Enroll all servicing providers under the employing agency, '
                                        'register both local and national taxonomies, and gate peer '
                                        'support behind the intake.',
                              'detail': 'For mental health part two and SUD all servicing providers are '
                                        'enrolled under the employing BHA with the agency as billing '
                                        'provider [Washington State Health Care Authority — Fbo01LdFOUM @ '
                                        '00:27:23]; taxonomies ending in L are local to Washington and '
                                        'rejected by clearinghouses, so also enroll the nearest national '
                                        'code such as 101Y [Washington State Health Care Authority — '
                                        'Fbo01LdFOUM @ 01:01:07]; H0038 peer support is allowable only '
                                        'after the intake evaluation or assessment [Washington State '
                                        'Health Care Authority — ag78Wjq3rCg @ 00:16:57].'},
                             {'step': 4,
                              'title': 'Close the documentation and revenue loop monthly',
                              'action': 'Run unsigned notes and filtered workload reports on a monthly '
                                        'cadence, hard-code the service codes, and export the National '
                                        'behavioral health file.',
                              'detail': 'Run the unsigned notes report at least monthly if not quarterly '
                                        'and before any staff departure or closeout [USET Channel — '
                                        '5ShyzKkqrmU @ 00:37:40]; filter the ACT workload report to '
                                        'outpatient ambulatory, code 42 for billable services [USET '
                                        'Channel — 5ShyzKkqrmU @ 00:41:54]; and hard-code the CPT or '
                                        'education code because a narrative note earns no credit [USET '
                                        'Channel — 5ShyzKkqrmU @ 01:30:43].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this material is whether behavioral health revenue '
                              'should be chased through encounter-rate billing or through grant stacking, '
                              'and the operators land in different places. Mike Longnecker treats peer '
                              'support as a straight claims play: it has been billable for Indian health '
                              'care providers "probably about 10 years," it qualifies for the '
                              'all-inclusive rate, and his team bills managed care exactly the way they '
                              'bill ProviderOne — "We don\'t have to bill differently" [Washington State '
                              'Health Care Authority — 3Hb9jyCOd38 @ 00:00:53], with a fee-for-service '
                              'fallback he states flatly as "It is $15 per 15 minutes" and "That sounds '
                              'like $60 per hour" [Washington State Health Care Authority — 3Hb9jyCOd38 @ '
                              '00:03:25]. Dr. Tyler Freeman at Oklahoma City Indian Clinic pushes the same '
                              'reimbursement-first logic harder, reporting that clinical salaries "were '
                              'Grant funded positions that was all directly tied to sort of reimbursement '
                              'rates and the productivity of our Women Health Clinic in general" [NCUIH — '
                              'FToGL4EyElI @ 00:42:27]. Julia Waitert runs the opposite playbook at Urban '
                              'Indian Health Institute, where awards go "up to $67,836" for Sage [Urban '
                              'Indian Health Institute — ImncU20Qw6I @ 00:07:21] and "up to $10,000" for '
                              'Sweetgrass [Urban Indian Health Institute — ImncU20Qw6I @ 00:11:05] — but '
                              'explicitly cannot touch the clinical side at all.',
                              'That grant lane carries its own hard wall, and it is the reason the two '
                              'playbooks cannot substitute for each other. Waitert states the restriction '
                              'twice across cycles: "recipients may not use funds for research, for '
                              'clinical care, and can also not use funds to purchase furniture, equipment, '
                              'or clinic or patient supplies" [Urban Indian Health Institute — ImncU20Qw6I '
                              '@ 00:14:25], repeated in the prior round as "recipients may not use funds '
                              'for research, for clinical care, nor to purchase furniture, equipment, or '
                              'clinic and patient supplies" [Urban Indian Health Institute — yJp90r6q5-8 @ '
                              '00:17:32]. The award sizing also moved — the earlier Sage ceiling was "up '
                              'to $61,670" [Urban Indian Health Institute — yJp90r6q5-8 @ 00:06:47] '
                              'against the later $67,836 [Urban Indian Health Institute — ImncU20Qw6I @ '
                              '00:07:21], and the earlier cycle permitted something the newer briefing '
                              'does not emphasize: "you can backdate funding to September 30th, 2025 and '
                              'then use that funding to pay for things that uh may have already occurred" '
                              "[Urban Indian Health Institute — yJp90r6q5-8 @ 00:40:08]. Freeman's "
                              'counter-position is that grants should never carry the care line — he '
                              'routes grant money to ancillary capacity instead, while flat-rate '
                              'SoonerCare Medicaid and Blue Cross Blue Shield fund the clinicians [NCUIH — '
                              'FToGL4EyElI @ 00:42:27].',
                              'The third live disagreement is about who should actually deliver the '
                              'service and under what credential. Freeman argues a family physician beats '
                              'an OBGYN hire for a UIO because of volume, newborn retention and financial '
                              'sustainability, and he built it anyway knowing the cost — "as a solo '
                              'provider at the beginning of a new practice I was essentially on call by '
                              'myself for two years" [NCUIH — FToGL4EyElI @ 00:17:18], which only eased '
                              'once a second physician arrived and "we still at this point are 12 days on '
                              'two days off so every other weekend we\'re off" [NCUIH — FToGL4EyElI @ '
                              '00:19:28]. Eliza Tharp draws the credential line from the state plan side '
                              'instead, insisting "providers must be independently licensed or certified '
                              'with the Department of Health to provide behavioral health Medicaid '
                              'services" [Washington State Health Care Authority — Fbo01LdFOUM @ 00:25:34] '
                              'and that peers are allowable only inside 13D agencies: "the peer provider '
                              'type is not a part of six is not a provider type listed in 6D" [Washington '
                              'State Health Care Authority — ag78Wjq3rCg @ 00:12:07]. The Urban Indian '
                              'Health Institute speaker takes a third route entirely, grounding method '
                              'rather than credential, and concedes up front that "these are just my '
                              "opinions like i said it's not really evidence-based there aren't going to "
                              'be a whole lot of references" [Urban Indian Health Institute — cKMZnm8NO1E '
                              '@ 00:01:10].'],
               'key_metrics': [{'label': 'Tribal peer support fee-for-service rate',
                                'metric': 'Tribal peer support fee-for-service rate',
                                'value': '$15 per 15 minutes',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Longnecker states the peer support rate and converts it aloud '
                                           'to an hourly figure in the same breath.',
                                'source': '[Washington State Health Care Authority — 3Hb9jyCOd38 @ '
                                          '00:03:25]'},
                               {'label': 'Sage community grant ceiling',
                                'metric': 'Sage community grant ceiling',
                                'value': 'up to $67,836',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Waitert flags the increased Sage ceiling for larger, new or '
                                           'continuing chronic disease prevention projects.',
                                'source': '[Urban Indian Health Institute — ImncU20Qw6I @ 00:07:21]'},
                               {'label': 'Sweetgrass pilot award ceiling',
                                'metric': 'Sweetgrass pilot award ceiling',
                                'value': 'up to $10,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The smaller award is sized for pilots or a single uncompleted '
                                           'component rather than a full program.',
                                'source': '[Urban Indian Health Institute — ImncU20Qw6I @ 00:11:05]'},
                               {'label': 'Peer provider appearances inside SERI',
                                'metric': 'Peer provider appearances inside SERI',
                                'value': 'approximately 75 times',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Tharp corrects the assumption that peers are limited to peer '
                                           'support alone by counting their appearances.',
                                'source': '[Washington State Health Care Authority — ag78Wjq3rCg @ '
                                          '00:18:27]'}],
               'table': {'caption': 'Competing revenue and staffing playbooks as taught by the speakers '
                                    '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:03:25]',
                         'headers': ['Playbook',
                                     'Mechanism Taught',
                                     'Stated Number or Constraint',
                                     'Expert Source'],
                         'rows': [['Encounter-rate peer support claims',
                                   'Bill managed care the same way you bill ProviderOne, no separate '
                                   'workflow',
                                   'Rate stated as $15 per 15 minutes, called out as $60 per hour',
                                   '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:03:25]'],
                                  ['Reimbursement-funded clinical growth',
                                   "Tie new clinician salaries to productivity of the women's health "
                                   'clinic itself',
                                   'Clinical growth funded by reimbursement rates rather than grant '
                                   'positions',
                                   '[NCUIH — FToGL4EyElI @ 00:42:27]'],
                                  ['Large community grant (Sage)',
                                   'Fund cultural and chronic disease prevention programming, never '
                                   'clinical care',
                                   'Award ceiling of up to $67,836 for larger or continuing projects',
                                   '[Urban Indian Health Institute — ImncU20Qw6I @ 00:07:21]'],
                                  ['Small pilot grant (Sweetgrass)',
                                   'Fund a single uncompleted component or a brand new small pilot effort',
                                   'Grantees receive awards of up to $10,000 per the program manager',
                                   '[Urban Indian Health Institute — ImncU20Qw6I @ 00:11:05]'],
                                  ['Prior-cycle grant with backdating',
                                   'Reimburse costs already incurred by backdating the award start date',
                                   'Backdate funding to September 30th, 2025 to pay for prior activity',
                                   '[Urban Indian Health Institute — yJp90r6q5-8 @ 00:40:08]'],
                                  ['Credential-gated state plan billing',
                                   'Report the highest allowable credential of the staff who actually '
                                   'delivered it',
                                   'Providers must be independently licensed or certified with Department '
                                   'of Health',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:25:34]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The failure modes start with coverage assumptions nobody verified. Ray '
                              "Walker's hardest warning is that tribal coverage does not protect the "
                              'enrollment clock: "if a person has access to indian health services funds '
                              'to pay for their health care they can use that they can make that choice '
                              'but if they later on decide they want to take out medicare part b they will '
                              'pay that penalty" [NCUIH — Bc7U2BqNOUE @ 00:49:58], and he quantifies the '
                              'bite — "that penalty is 10 of the monthly medicare part b premium for every '
                              '12-month period they were eligible but not enrolled" and it is permanent, '
                              '"not just a one-time penalty" [NCUIH — Bc7U2BqNOUE @ 00:30:20]. He stacks a '
                              'second trap on top: observation status silently disqualifies skilled '
                              'nursing, because "to qualify for skilled nursing care they also have to '
                              'have been in the hospital for three consecutive days and this is an '
                              'important distinction because observation days do not count" [NCUIH — '
                              'Bc7U2BqNOUE @ 00:37:16]. The intake-side mirror of this is the TPRC New '
                              'Mexico operator\'s finding that "The biggest mistake people make is '
                              'assuming the answer is no and never asking" [TPRC New Mexico — 8TdfYN9htBo '
                              '@ 00:04:31].',
                              'The second cluster is billing-guide drift and encounter mechanics. Eliza '
                              'Tharp warns operators to match the guide to the service date — "if you\'re '
                              'doing billing for January of 2025, you want to go to that billing guide for '
                              'January, 2025" [Washington State Health Care Authority — Fbo01LdFOUM @ '
                              '00:20:22] — and flags the contractual lag that creates the drift, since '
                              '"HCA is required to provide a 90-day notice to MCOs\'s and BHASOs who then '
                              'are to notify the providers" [Washington State Health Care Authority — '
                              'Fbo01LdFOUM @ 00:14:30]. Limitation traps bite next: intake coding for '
                              '"clients over age five are one per calendar year per year" [Washington '
                              'State Health Care Authority — Fbo01LdFOUM @ 00:41:43], and she volunteers '
                              'the credential mismatch most agencies miss — "90837 specifically is not for '
                              'bachelor level clinicians" [Washington State Health Care Authority — '
                              "Fbo01LdFOUM @ 00:45:24]. Longnecker's parallel caution is the funding "
                              'agreement itself: confirm the service sits on the annual agreement with CMS '
                              'before claiming the encounter rate, or "we might get in trouble later on," '
                              'while noting Washington Medicaid has no co-occurring category because "in '
                              'Washington Medicaid, it\'s siloed" [Washington State Health Care Authority '
                              '— 3Hb9jyCOd38 @ 00:02:48].',
                              'The third cluster is documentation, access control and privacy economics. '
                              "Wendy Wisdom's RPMS reports return nothing when permissions are wrong, and "
                              'her blunt rule on account build is "this person up exactly with the same '
                              'Keys as Wendy wisdom and then they assign all the keys whether they need '
                              'them or not and so they call it cloning and that\'s not recommended" [USET '
                              'Channel — 5ShyzKkqrmU @ 01:37:06]. She also kills the narrative-note habit '
                              'outright: "if you just write it in your notes that you did it you\'re not '
                              "going to get it credit because we can't there's no way for us to search "
                              'through the note to see if you did it" [USET Channel — 5ShyzKkqrmU @ '
                              '01:30:43], and warns against entering a record in edit mode just to read it '
                              '[USET Channel — 5ShyzKkqrmU @ 00:13:27]. Desiree Cochran Norfolk prices the '
                              'privacy failure mode: willful neglect left uncorrected runs "$50,000 per '
                              'violation" with an annual maximum of "$1.5 million," and "this is extremely '
                              'important that we are not violating hippo laws because you could go out of '
                              'business" [The Soap Box — 7gP6QmSj6Io @ 00:23:05]. Kathleen Gray reports '
                              'the clinical-equity version: patients assume no charge and "have arrived '
                              'with bills" when assistance does not cover everything [NCUIH — RCcebp9lS74 '
                              '@ 00:37:11].'],
               'key_metrics': [{'label': 'Medicare Part B late enrollment penalty',
                                'metric': 'Medicare Part B late enrollment penalty',
                                'value': '10% per 12-month period, permanent',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Walker stresses the surcharge is tacked onto the monthly '
                                           'premium from then on, not a one-time charge.',
                                'source': '[NCUIH — Bc7U2BqNOUE @ 00:30:20]'},
                               {'label': 'Willful neglect uncorrected privacy penalty',
                                'metric': 'Willful neglect uncorrected privacy penalty',
                                'value': '$50,000 per violation, $1.5 million annual max',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Norfolk ties the top penalty tier directly to the risk of '
                                           'going out of business.',
                                'source': '[The Soap Box — 7gP6QmSj6Io @ 00:23:05]'},
                               {'label': 'Inpatient days required before skilled nursing',
                                'metric': 'Inpatient days required before skilled nursing',
                                'value': 'three consecutive days',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Walker emphasizes observation days do not count toward meeting '
                                           'the nursing facility criteria.',
                                'source': '[NCUIH — Bc7U2BqNOUE @ 00:37:16]'}],
               'table': {'caption': 'Firsthand traps, the mechanism behind each, and the practitioner who '
                                    'reported it [NCUIH — Bc7U2BqNOUE @ 00:30:20]',
                         'headers': ['Failure Mode',
                                     'Mechanism Reported',
                                     'Stated Consequence',
                                     'Expert Source'],
                         'rows': [['Relying on IHS funds instead of enrolling',
                                   'Indian Health Service access does not stop the Part B eligibility '
                                   'clock',
                                   'Permanent 10% surcharge for every 12-month period not enrolled',
                                   '[NCUIH — Bc7U2BqNOUE @ 00:30:20]'],
                                  ['Observation status before nursing placement',
                                   'Observation days are not counted as inpatient days by the program',
                                   'Patient fails the three consecutive day criterion entirely',
                                   '[NCUIH — Bc7U2BqNOUE @ 00:37:16]'],
                                  ['Billing from the wrong dated guide',
                                   'Guides republish quarterly, so the date span drives which version '
                                   'applies',
                                   'Claims built on a January 2026 guide for January 2025 service',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:20:22]'],
                                  ['Intake code used more than annually',
                                   'Intake for clients over age five is limited per calendar year per '
                                   'client',
                                   'Only one per calendar year per year without a limitation extension',
                                   '[Washington State Health Care Authority — Fbo01LdFOUM @ 00:41:43]'],
                                  ['Cloning security keys for new hires',
                                   'New accounts copied from an existing power user rather than job duties',
                                   'Staff hold every key whether they need them or not',
                                   '[USET Channel — 5ShyzKkqrmU @ 01:37:06]'],
                                  ['Narrative-only documentation of screening',
                                   'Reports cannot parse free text, so the activity is invisible to the '
                                   'logic',
                                   'No credit at all because there is no way to search the note',
                                   '[USET Channel — 5ShyzKkqrmU @ 01:30:43]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Pre-Claim Gate Built From Reported Losses',
                           'body': 'Before a single behavioral health encounter leaves the building, run '
                                   'the checks the speakers learned the hard way: confirm the service sits '
                                   'on the annual funding agreement before claiming the encounter rate, '
                                   'because Longnecker warns otherwise "we might get in trouble later on" '
                                   '[Washington State Health Care Authority — 3Hb9jyCOd38 @ 00:01:12], and '
                                   'confirm the credential actually reported matches the staff who '
                                   'delivered it [Washington State Health Care Authority — Fbo01LdFOUM @ '
                                   '00:26:44].',
                           'items': ['Match the billing guide version to the service date span, never the '
                                     'current publication: "if you\'re doing billing for January of 2025, '
                                     'you want to go to that billing guide for January, 2025" [Washington '
                                     'State Health Care Authority — Fbo01LdFOUM @ 00:20:22].',
                                     'Verify the encounter reports the highest allowable credential of the '
                                     'agency staff who actually provided the service, since that is the '
                                     'stated SERI requirement [Washington State Health Care Authority — '
                                     'Fbo01LdFOUM @ 00:26:44].',
                                     'Audit who holds each security key rather than copying an existing '
                                     'account, because cloning assigns "all the keys whether they need '
                                     'them or not and so they call it cloning and that\'s not recommended" '
                                     '[USET Channel — 5ShyzKkqrmU @ 01:37:06].',
                                     'Hard-code the screening or intervention rather than narrating it, '
                                     'because "if you just write it in your notes that you did it you\'re '
                                     'not going to get it credit" [USET Channel — 5ShyzKkqrmU @ '
                                     '01:30:43].']}}],
 'pull_quote': '"there is no benefit whatsoever to a beneficiary having both a medigap policy and a '
               'medicare advantage plan they don\'t coordinate they don\'t work together." [NCUIH — '
               'Bc7U2BqNOUE @ 00:54:35]',
 'diagram_id': 'diag-02',
 'action_checklist': ['Bill peer support to the managed care plan when the client is enrolled and direct '
                      'to ProviderOne when they are not, using the same claim build either way [Washington '
                      'State Health Care Authority — 3Hb9jyCOd38 @ 00:00:53].',
                      'Confirm peer providers sit inside a licensed behavioral health agency before '
                      'billing, since "the peer provider type is not a part of six is not a provider type '
                      'listed in 6D" [Washington State Health Care Authority — ag78Wjq3rCg @ 00:12:07].',
                      'Run the unsigned notes report at least monthly if not quarterly and again before '
                      'any staff departure or closeout [USET Channel — 5ShyzKkqrmU @ 00:37:40].',
                      'Walk Medicaid enrollment, state-funded programs, sliding scale fees and '
                      'grant-funded services for every uninsured intake instead of quoting sticker prices '
                      '[TPRC New Mexico — 8TdfYN9htBo @ 00:03:03].',
                      'Ask every facility directly whether it accepts Medicaid and which services are '
                      'covered, because "many facilities limit the number of Medicaid patients they accept '
                      'due to lower reimbursement rates" [Recovered On Purpose — 1nzy8SUPO1I @ 00:01:26].',
                      'Apply the most restrictive rule when releasing substance use records: "first we '
                      'comply with state law and then Hippa and then part two because part two is '
                      'typically the most restrictive" [The Soap Box — 7gP6QmSj6Io @ 00:14:15].'],
 'statutory_citations': [{'title': 'Washington State Health Care Authority — Tribal Peer Support Billing '
                                   'Overview [00:03:25]',
                          'url': 'https://www.youtube.com/watch?v=3Hb9jyCOd38&t=205s',
                          'relevance': 'Primary practitioner testimony on the tribal peer support '
                                       'encounter rate and the stated $15 per 15 minutes fee-for-service '
                                       'figure.'},
                         {'title': 'Washington State Health Care Authority — Peer Providers: Billing and '
                                   'Encountering Medicaid Services [00:18:27]',
                          'url': 'https://www.youtube.com/watch?v=ag78Wjq3rCg&t=1107s',
                          'relevance': 'Primary practitioner testimony on where peer provider types appear '
                                       'across SERI and which state plan category permits them.'},
                         {'title': 'NCUIH — Medicare Basics: 101 for Urban Indian Populations [00:30:20]',
                          'url': 'https://www.youtube.com/watch?v=Bc7U2BqNOUE&t=1820s',
                          'relevance': 'Primary practitioner testimony on the permanent Part B late '
                                       'enrollment penalty facing urban Indian beneficiaries.'},
                         {'title': 'The Soap Box — 42 CFR Part 2 Lesson 1 - Fundamentals of 42 CFR Part 2 '
                                   'and SUD [00:14:15]',
                          'url': 'https://www.youtube.com/watch?v=7gP6QmSj6Io&t=855s',
                          'relevance': 'Primary practitioner testimony on the ordering of state law, HIPAA '
                                       'and part two for substance use disorder record disclosure.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': '3Hb9jyCOd38',
                       'title': 'Tribal Peer Support Billing Overview',
                       'channel': 'Washington State Health Care Authority',
                       'author': 'Washington State Health Care Authority',
                       'text': 'It is $15 per 15 minutes.',
                       'tip': 'That sounds like $60 per hour.',
                       'timestamp': 205,
                       'timestamp_seconds': 205,
                       'timestamp_label': '[00:03:25]',
                       'url': 'https://www.youtube.com/watch?v=3Hb9jyCOd38&t=205s',
                       'markdown': '[00:03:25](https://www.youtube.com/watch?v=3Hb9jyCOd38&t=205s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3Hb9jyCOd38',
                       'title': 'Tribal Peer Support Billing Overview',
                       'channel': 'Washington State Health Care Authority',
                       'author': 'Washington State Health Care Authority',
                       'text': 'And the nice part is is we will build the managed care plans just like we '
                               'build provider one.',
                       'tip': "We don't have to bill differently.",
                       'timestamp': 53,
                       'timestamp_seconds': 53,
                       'timestamp_label': '[00:00:53]',
                       'url': 'https://www.youtube.com/watch?v=3Hb9jyCOd38&t=53s',
                       'markdown': '[00:00:53](https://www.youtube.com/watch?v=3Hb9jyCOd38&t=53s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8TdfYN9htBo',
                       'title': 'How Much Does Rehab Cost in New Mexico? Insurance, Medicaid & Free '
                                'Treatment Options',
                       'channel': 'TPRC New Mexico',
                       'author': 'TPRC New Mexico',
                       'text': 'The biggest mistake people make is assuming the answer is no and never '
                               'asking.',
                       'tip': 'The biggest mistake people make is assuming the answer is no and never '
                              'asking.',
                       'timestamp': 271,
                       'timestamp_seconds': 271,
                       'timestamp_label': '[00:04:31]',
                       'url': 'https://www.youtube.com/watch?v=8TdfYN9htBo&t=271s',
                       'markdown': '[00:04:31](https://www.youtube.com/watch?v=8TdfYN9htBo&t=271s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '1nzy8SUPO1I',
                       'title': 'Guide To Finding Medicaid Addiction Treatment & Drug Rehabs',
                       'channel': 'Recovered On Purpose',
                       'author': 'Recovered On Purpose',
                       'text': 'many facilities limit the number of Medicaid patients they accept due to '
                               'lower reimbursement rates.',
                       'tip': 'many facilities limit the number of Medicaid patients they accept due to '
                              'lower reimbursement rates.',
                       'timestamp': 86,
                       'timestamp_seconds': 86,
                       'timestamp_label': '[00:01:26]',
                       'url': 'https://www.youtube.com/watch?v=1nzy8SUPO1I&t=86s',
                       'markdown': '[00:01:26](https://www.youtube.com/watch?v=1nzy8SUPO1I&t=86s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'm_vE0E8sIU4',
                       'title': 'Telehealth Visits Now Reimbursable By Medicare, Medicaid And Most Private '
                                'Insurance',
                       'channel': 'CBS New York',
                       'author': 'CBS New York',
                       'text': 'TELEHEALTH DOCTORS VISITS ARE REIMBURSABLE BY MEDICARE, MEDICAID AND '
                               'PRIVATE INSURANCE.',
                       'tip': "DURING THE PANDEMIC AND A DIVISIVE POLITICAL CLIMATE IT'S GREATER.",
                       'timestamp': 28,
                       'timestamp_seconds': 28,
                       'timestamp_label': '[00:00:28]',
                       'url': 'https://www.youtube.com/watch?v=m_vE0E8sIU4&t=28s',
                       'markdown': '[00:00:28](https://www.youtube.com/watch?v=m_vE0E8sIU4&t=28s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jMR8LvaWFtc',
                       'title': 'Clinic to Community: Implementing HIV Navigation Services in Urban Indian '
                                'Organizations',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'an hns Navigator is not the permanent solution.',
                       'tip': 'they are very much a temporary solution.',
                       'timestamp': 533,
                       'timestamp_seconds': 533,
                       'timestamp_label': '[00:08:53]',
                       'url': 'https://www.youtube.com/watch?v=jMR8LvaWFtc&t=533s',
                       'markdown': '[00:08:53](https://www.youtube.com/watch?v=jMR8LvaWFtc&t=533s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YB12-fIu7gc',
                       'title': '2026 HCR Award Winner Nebraska Urban Indian Health Coalition (NUIHC)',
                       'channel': 'National Education Association',
                       'author': 'National Education Association',
                       'text': "We don't turn anybody away.",
                       'tip': "We don't turn anybody away.",
                       'timestamp': 31,
                       'timestamp_seconds': 31,
                       'timestamp_label': '[00:00:31]',
                       'url': 'https://www.youtube.com/watch?v=YB12-fIu7gc&t=31s',
                       'markdown': '[00:00:31](https://www.youtube.com/watch?v=YB12-fIu7gc&t=31s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FToGL4EyElI',
                       'title': 'Expanding Maternal Health Services at Urban Indian Organizations',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'salaries were Grant funded positions that was all directly tied to sort of '
                               'reimbursement rates and the productivity of our Women Health Clinic in '
                               'general.',
                       'tip': 'salaries were Grant funded positions that was all directly tied to sort of '
                              'reimbursement rates and the productivity of our Women Health Clinic in '
                              'general.',
                       'timestamp': 2547,
                       'timestamp_seconds': 2547,
                       'timestamp_label': '[00:42:27]',
                       'url': 'https://www.youtube.com/watch?v=FToGL4EyElI&t=2547s',
                       'markdown': '[00:42:27](https://www.youtube.com/watch?v=FToGL4EyElI&t=2547s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'FToGL4EyElI',
                       'title': 'Expanding Maternal Health Services at Urban Indian Organizations',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'it also meant as a solo provider at the beginning of a new practice I was '
                               'essentially on call by myself for two years.',
                       'tip': 'it also meant as a solo provider at the beginning of a new practice I was '
                              'essentially on call by myself for two years.',
                       'timestamp': 1038,
                       'timestamp_seconds': 1038,
                       'timestamp_label': '[00:17:18]',
                       'url': 'https://www.youtube.com/watch?v=FToGL4EyElI&t=1038s',
                       'markdown': '[00:17:18](https://www.youtube.com/watch?v=FToGL4EyElI&t=1038s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ImncU20Qw6I',
                       'title': '2026-2027 Sage & Sweetgrass pre application webinar',
                       'channel': 'Urban Indian Health Institute',
                       'author': 'Urban Indian Health Institute',
                       'text': 'And with the SAGE grant, you can apply for funding of up to $67,836.',
                       'tip': 'And with the SAGE grant, you can apply for funding of up to $67,836.',
                       'timestamp': 441,
                       'timestamp_seconds': 441,
                       'timestamp_label': '[00:07:21]',
                       'url': 'https://www.youtube.com/watch?v=ImncU20Qw6I&t=441s',
                       'markdown': '[00:07:21](https://www.youtube.com/watch?v=ImncU20Qw6I&t=441s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ImncU20Qw6I',
                       'title': '2026-2027 Sage & Sweetgrass pre application webinar',
                       'channel': 'Urban Indian Health Institute',
                       'author': 'Urban Indian Health Institute',
                       'text': 'so recipients may not use funds for research, for clinical care, and can '
                               'also not use funds to purchase furniture, equipment, or clinic or patient '
                               'supplies.',
                       'tip': 'so recipients may not use funds for research, for clinical care, and can '
                              'also not use funds to purchase furniture, equipment, or clinic or patient '
                              'supplies.',
                       'timestamp': 865,
                       'timestamp_seconds': 865,
                       'timestamp_label': '[00:14:25]',
                       'url': 'https://www.youtube.com/watch?v=ImncU20Qw6I&t=865s',
                       'markdown': '[00:14:25](https://www.youtube.com/watch?v=ImncU20Qw6I&t=865s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cKMZnm8NO1E',
                       'title': 'Why Motivational Interviewing for Urban Indian Health Organizations?',
                       'channel': 'Urban Indian Health Institute',
                       'author': 'Urban Indian Health Institute',
                       'text': "these are just my opinions like i said it's not really evidence-based "
                               "there aren't going to be a whole lot of references.",
                       'tip': "these are just my opinions like i said it's not really evidence-based there "
                              "aren't going to be a whole lot of references.",
                       'timestamp': 70,
                       'timestamp_seconds': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=cKMZnm8NO1E&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=cKMZnm8NO1E&t=70s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yJp90r6q5-8',
                       'title': '2025-2026 Sage & Sweetgrass Pre-Application Webinar',
                       'channel': 'Urban Indian Health Institute',
                       'author': 'Urban Indian Health Institute',
                       'text': 'you can backdate funding to September 30th, 2025 and then use that funding '
                               'to pay for things that uh may have already occurred.',
                       'tip': 'you can backdate funding to September 30th, 2025 and then use that funding '
                              'to pay for things that uh may have already occurred.',
                       'timestamp': 2408,
                       'timestamp_seconds': 2408,
                       'timestamp_label': '[00:40:08]',
                       'url': 'https://www.youtube.com/watch?v=yJp90r6q5-8&t=2408s',
                       'markdown': '[00:40:08](https://www.youtube.com/watch?v=yJp90r6q5-8&t=2408s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yJp90r6q5-8',
                       'title': '2025-2026 Sage & Sweetgrass Pre-Application Webinar',
                       'channel': 'Urban Indian Health Institute',
                       'author': 'Urban Indian Health Institute',
                       'text': 'and then with the Sage grant um you can um apply for funding up to '
                               '$61,670.',
                       'tip': 'and then with the Sage grant um you can um apply for funding up to $61,670.',
                       'timestamp': 407,
                       'timestamp_seconds': 407,
                       'timestamp_label': '[00:06:47]',
                       'url': 'https://www.youtube.com/watch?v=yJp90r6q5-8&t=407s',
                       'markdown': '[00:06:47](https://www.youtube.com/watch?v=yJp90r6q5-8&t=407s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Bc7U2BqNOUE',
                       'title': 'Medicare Basics: 101 for Urban Indian Populations',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'that penalty is 10 of the monthly medicare part b premium for every '
                               '12-month period they were eligible but not enrolled and that 10 percent '
                               'gets tacked on to their monthly part b premium and they will pay that from '
                               "now on it's not just a one-time penalty.",
                       'tip': 'that penalty is 10 of the monthly medicare part b premium for every '
                              '12-month period they were eligible but not enrolled and that 10 percent '
                              'gets tacked on to their monthly part b premium and they will pay that from '
                              "now on it's not just a one-time penalty.",
                       'timestamp': 1820,
                       'timestamp_seconds': 1820,
                       'timestamp_label': '[00:30:20]',
                       'url': 'https://www.youtube.com/watch?v=Bc7U2BqNOUE&t=1820s',
                       'markdown': '[00:30:20](https://www.youtube.com/watch?v=Bc7U2BqNOUE&t=1820s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Bc7U2BqNOUE',
                       'title': 'Medicare Basics: 101 for Urban Indian Populations',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'to qualify for skilled nursing care they also have to have been in the '
                               'hospital for three consecutive days and this is an important distinction '
                               'because observation days do not count toward meeting the nursing facility '
                               'criteria.',
                       'tip': 'to qualify for skilled nursing care they also have to have been in the '
                              'hospital for three consecutive days and this is an important distinction '
                              'because observation days do not count toward meeting the nursing facility '
                              'criteria.',
                       'timestamp': 2236,
                       'timestamp_seconds': 2236,
                       'timestamp_label': '[00:37:16]',
                       'url': 'https://www.youtube.com/watch?v=Bc7U2BqNOUE&t=2236s',
                       'markdown': '[00:37:16](https://www.youtube.com/watch?v=Bc7U2BqNOUE&t=2236s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'RCcebp9lS74',
                       'title': 'Policy and Partnership Strategies: Cancer Care',
                       'channel': 'NCUIH',
                       'author': 'NCUIH',
                       'text': 'We see in our clinic on average 15 new cancer diagnosis every month.',
                       'tip': 'We see in our clinic on average 15 new cancer diagnosis every month.',
                       'timestamp': 512,
                       'timestamp_seconds': 512,
                       'timestamp_label': '[00:08:32]',
                       'url': 'https://www.youtube.com/watch?v=RCcebp9lS74&t=512s',
                       'markdown': '[00:08:32](https://www.youtube.com/watch?v=RCcebp9lS74&t=512s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Fbo01LdFOUM',
                       'title': 'Applicability of various HCA billing & encounter guides for behavioral '
                                'health services, Jan 13, 26',
                       'channel': 'Washington State Health Care Authority',
                       'author': 'Washington State Health Care Authority',
                       'text': 'Um important note, providers must be independently licensed or certified '
                               'with the Department of Health to provide behavioral health Medicaid '
                               'services.',
                       'tip': 'Um important note, providers must be independently licensed or certified '
                              'with the Department of Health to provide behavioral health Medicaid '
                              'services.',
                       'timestamp': 1534,
                       'timestamp_seconds': 1534,
                       'timestamp_label': '[00:25:34]',
                       'url': 'https://www.youtube.com/watch?v=Fbo01LdFOUM&t=1534s',
                       'markdown': '[00:25:34](https://www.youtube.com/watch?v=Fbo01LdFOUM&t=1534s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5ShyzKkqrmU',
                       'title': 'USET RPMS BH EHR Training on August 2, 2022',
                       'channel': 'USET Channel',
                       'author': 'USET Channel',
                       'text': "if you just write it in your notes that you did it you're not going to get "
                               "it credit because we can't there's no way for us to search through the "
                               'note to see if you did it.',
                       'tip': "if you just write it in your notes that you did it you're not going to get "
                              "it credit because we can't there's no way for us to search through the note "
                              'to see if you did it.',
                       'timestamp': 5443,
                       'timestamp_seconds': 5443,
                       'timestamp_label': '[01:30:43]',
                       'url': 'https://www.youtube.com/watch?v=5ShyzKkqrmU&t=5443s',
                       'markdown': '[01:30:43](https://www.youtube.com/watch?v=5ShyzKkqrmU&t=5443s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ag78Wjq3rCg',
                       'title': 'Peer Providers: Billing and Encountering Medicaid Services',
                       'channel': 'Washington State Health Care Authority',
                       'author': 'Washington State Health Care Authority',
                       'text': 'Certified and credentialed peer provider types um again show up '
                               'approximately 75 times in Siri on various types of services.',
                       'tip': 'Certified and credentialed peer provider types um again show up '
                              'approximately 75 times in Siri on various types of services.',
                       'timestamp': 1107,
                       'timestamp_seconds': 1107,
                       'timestamp_label': '[00:18:27]',
                       'url': 'https://www.youtube.com/watch?v=ag78Wjq3rCg&t=1107s',
                       'markdown': '[00:18:27](https://www.youtube.com/watch?v=ag78Wjq3rCg&t=1107s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7gP6QmSj6Io',
                       'title': '42 CFR Part 2 Lesson 1 - Fundamentals of 42 CFR Part 2 and SUD',
                       'channel': 'The Soap Box',
                       'author': 'The Soap Box',
                       'text': 'so we can kind of see on this chart that first we comply with state law '
                               'and then Hippa and then part two because part two is typically the most '
                               'restrictive.',
                       'tip': 'so we can kind of see on this chart that first we comply with state law and '
                              'then Hippa and then part two because part two is typically the most '
                              'restrictive.',
                       'timestamp': 855,
                       'timestamp_seconds': 855,
                       'timestamp_label': '[00:14:15]',
                       'url': 'https://www.youtube.com/watch?v=7gP6QmSj6Io&t=855s',
                       'markdown': '[00:14:15](https://www.youtube.com/watch?v=7gP6QmSj6Io&t=855s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q10.'}]}
