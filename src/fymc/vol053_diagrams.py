from __future__ import annotations

VOLUME_053_SUBTITLE = 'Assume the 638 agreement with real technical assistance, price the 105(l) lease at fair market rental value, defend contract support costs on third-party collections, bill the encounter rate inside the four walls, and run 340B contract pharmacy, the rebate model, audit discipline, payer enrollment and the revenue cycle as one machine.'

VOLUME_053_POSITIONING_ALTERNATIVES = [{'title': 'The 638 Assumption Operator',
  'subtitle': 'Sequence the compact takeover, staff the lease team, and defend support costs on the '
              'collections your own scope of work demands you bill',
  'audience': 'Tribal health directors, compact negotiators and finance officers preparing to assume '
              'an Indian Health Service facility or expand an existing funding agreement',
  'research_basis': 'Congressional testimony from agency leadership and tribal operators on tribally '
                    'managed budget share, lease administration capacity, records migration failure '
                    'and upfront technical assistance, paired with lease pricing guidance favoring '
                    'fair market rental value and with argument-record testimony on support costs '
                    'attaching to third-party collections.',
  'sources': ['https://www.youtube.com/watch?v=TdLkJeBHgWQ&t=1793s',
              'https://www.youtube.com/watch?v=6KchbI64ZWo&t=1438s',
              'https://www.youtube.com/watch?v=hQ1QR88yrug&t=1563s'],
  'validation_status': 'Grounded strictly in Vol. 053 YouTube practitioner transcripts.'},
 {'title': 'The Encounter Rate And Full Federal Match Playbook',
  'subtitle': 'Build visit capture around the all-inclusive rate, survive the four walls transition, '
              'and bill behavioral health inside the right authority',
  'audience': 'Tribal and urban Indian clinic administrators, business office coordinators and '
              'behavioral health program managers who live on encounter-based payment',
  'research_basis': 'Consultation walkthroughs of the four walls grace period and the proposed clinic '
                    'exception, the published outpatient all-inclusive rate for excluded facilities, '
                    'health center forecasting rules for expected collections, and state agency '
                    'training on tribal peer support rates and billing guide version control.',
  'sources': ['https://www.youtube.com/watch?v=EjzYK_GEi4Y&t=356s',
              'https://www.youtube.com/watch?v=aLM9LiXELZ0&t=302s',
              'https://www.youtube.com/watch?v=bUlzCuAay_Q&t=2019s',
              'https://www.youtube.com/watch?v=3Hb9jyCOd38&t=205s'],
  'validation_status': 'Grounded strictly in Vol. 053 YouTube practitioner transcripts.'},
 {'title': 'The 340B Pharmacy Services Build',
  'subtitle': 'Qualify the entity, capture the specialty script, govern the administrator feeds, and '
              'stay audit-ready through the rebate shift',
  'audience': 'Covered entity pharmacy directors, 340B coordinators and management services operators '
              'standing up entity-owned, contract and specialty pharmacy programs',
  'research_basis': 'Market testimony on contract pharmacy growth and chain and benefit manager '
                    'concentration, counsel tallies of manufacturer restriction policies, practitioner '
                    'dissection of the rebate notice and its compliance cost projection, audit '
                    'walkthroughs covering sample size and portal readiness, and consultant workflows '
                    'for referral and specialty capture.',
  'sources': ['https://www.youtube.com/watch?v=7BwgT5h9ZtY&t=112s',
              'https://www.youtube.com/watch?v=cMByKtR5h5g&t=1254s',
              'https://www.youtube.com/watch?v=kGjQsQtwaho&t=660s',
              'https://www.youtube.com/watch?v=r-AJBBdKCBo&t=2185s',
              'https://www.youtube.com/watch?v=nbOdgNrQKwk&t=1033s'],
  'validation_status': 'Grounded strictly in Vol. 053 YouTube practitioner transcripts.'}]

def build_volume_053_diagrams_data() -> list[dict]:
    return [{'diagram_id': 'diag-01-638-assumption-sequence',
  'chapter_number': 1,
  'chart_type': 'process_flow',
  'title': 'The 638 Assumption Sequence',
  'subtitle': 'How practitioners order the work before a compact or funding agreement is signed',
  'caption': 'Operators who have taken over an Indian Health Service facility describe the same '
             'ordering of work, and they default to the fair market rental value approach on 105(l) '
             'because it is easier and quicker to calculate and needs no direct cost documentation '
             '[FSA Advisory Group - 6KchbI64ZWo @ 00:23:58].',
  'assumptions_note': 'Assumes the approving queue is not a schedule, since there were several hundred '
                      'proposals in queue and one approving officer [FSA Advisory Group - 6KchbI64ZWo '
                      '@ 00:35:34], and that no cost already inside the compact is restated in the '
                      'lease, because the analyst reviews the indirect cost pool to catch double '
                      'dipping [FSA Advisory Group - 6KchbI64ZWo @ 00:26:03].',
  'note': 'Tribal management is already the majority posture, with 62% of the IHS budget tribally '
          'managed [House Committee on Natural Resources GOP - TdLkJeBHgWQ @ 00:29:53]. Records '
          'migration is budgeted as its own project because the systems crippled pharmacy operations, '
          'third party billing and referrals [House Committee on Natural Resources GOP - TdLkJeBHgWQ @ '
          '01:19:46], and the internal team pairs budget and finance, facilities, the tribal '
          'leadership executive office and the tribal council office behind one strong point of '
          'contact [FSA Advisory Group - 6KchbI64ZWo @ 00:29:25].',
  'stages': [{'step': '01',
              'label': 'Stand up the internal 105(l) team',
              'value': 'Step 1',
              'detail': 'Budget and finance, facilities, the tribal leadership executive office and '
                        'the tribal council office organized behind one strong point of contact [FSA '
                        'Advisory Group - 6KchbI64ZWo @ 00:29:25].'},
             {'step': '02',
              'label': 'Secure upfront technical assistance',
              'value': 'Step 2',
              'detail': 'A staff detail, planning funds, a couple of grants, proper staff and '
                        'consultants, and site visits to best-practice tribes before signing [House '
                        'Committee on Natural Resources GOP - TdLkJeBHgWQ @ 01:51:53].'},
             {'step': '03',
              'label': 'Test the area office for capacity and willingness',
              'value': 'Step 3',
              'detail': 'The first tribe to assume a hospital in the Great Plains area found the area '
                        'lacked both capacity and willingness [House Committee on Natural Resources '
                        'GOP - TdLkJeBHgWQ @ 01:45:48].'},
             {'step': '04',
              'label': 'Price the lease at fair market rental value',
              'value': 'Step 4',
              'detail': 'Easier and quicker to calculate, no direct cost documentation required, and '
                        'it leverages an appraiser relationship the tribe already has [FSA Advisory '
                        'Group - 6KchbI64ZWo @ 00:23:58].'},
             {'step': '05',
              'label': 'Run records migration as a funded project',
              'value': 'Step 5',
              'detail': 'Systems that could not reliably communicate crippled pharmacy operations, '
                        'third party billing and referrals after assumption [House Committee on '
                        'Natural Resources GOP - TdLkJeBHgWQ @ 01:19:46].'}]},
 {'diagram_id': 'diag-02-contract-pharmacy-capture-funnel',
  'chapter_number': 6,
  'chart_type': 'funnel',
  'title': 'Contract Pharmacy Claim Capture Funnel',
  'subtitle': 'Where covered entity scripts fall out before a rebate or spread is ever earned',
  'caption': 'Contract pharmacy is the contested center of the program, with 39 drug manufacturers '
             'having implemented some form of a policy restricting access to 340B pricing for their '
             'drug products [Frier Levitt - cMByKtR5h5g @ 00:20:54].',
  'assumptions_note': 'Assumes the accumulator is sorted for negatives and excessive positives, since '
                      'excessive positives signal a multiplier issue or missing catalog price [FQHC '
                      '340B - iMrmDuifdoI @ 00:11:12], and that the historical encounter file matches '
                      'real visit volume, because a clinic doing 12,000 visits a year whose file holds '
                      '5,000 visits has missing data [PharmaForce - CCXk0dR-xw8 @ 00:13:20].',
  'note': 'Location counts grew from 1,300 to 33,000 [Drug Channels - 7BwgT5h9ZtY @ 00:01:52], with '
          'the three largest chains plus the three largest PBMs holding 75% of covered entity '
          'relationships [Drug Channels - 7BwgT5h9ZtY @ 00:03:27]. One covered entity was losing '
          '$300,000 in 340B revenue a month from restriction policies [PharmaForce - cNJRe0TFT4U @ '
          '00:11:33], which is why submission data is turned on before ordering [PharmaForce - '
          'cNJRe0TFT4U @ 00:25:42] and provider files carry termination dates and the true provider '
          'start date [PharmaForce - CCXk0dR-xw8 @ 00:10:57]. The 340B identifier on the submission '
          'has to match the wholesaler purchasing account, because the dispenses have to match where '
          'the purchases are [FQHC 340B - Q4W-o4uWOCA @ 00:03:53].',
  'stages': [{'label': 'Dispenses matched to purchases',
              'value': 100,
              'display': 'Stage 01',
              'conversion': 'Entry population',
              'detail': 'The 340B identifier on the submission matches the wholesaler purchasing '
                        'account because the dispenses have to match where the purchases are [FQHC '
                        '340B - Q4W-o4uWOCA @ 00:03:53].'},
             {'label': 'Provider file current',
              'value': 80,
              'display': 'Stage 02',
              'conversion': 'Advances from Stage 01',
              'detail': 'Provider files carry loaded termination dates and the true provider start '
                        'date, because residents sit in three or four programs managed by different '
                        'people [PharmaForce - CCXk0dR-xw8 @ 00:10:57].'},
             {'label': 'Non-capture reviewed',
              'value': 60,
              'display': 'Stage 03',
              'conversion': 'Advances from Stage 02',
              'detail': 'Administrator feeds are watched for processing versus rejecting versus '
                        'duplicating, so a flood of line items with few processed raises an alarm '
                        '[FQHC 340B - iMrmDuifdoI @ 00:17:03].'},
             {'label': 'Submission clean before ordering',
              'value': 40,
              'display': 'Stage 04',
              'conversion': 'Advances from Stage 03',
              'detail': 'Data is submitted during implementation before ordering is turned on, so '
                        'usage backlog exists and no red flag fires [PharmaForce - cNJRe0TFT4U @ '
                        '00:25:42].'},
             {'label': 'Restriction exposure priced',
              'value': 20,
              'display': 'Stage 05',
              'conversion': 'Advances from Stage 04',
              'detail': 'Manufacturer restriction policies are counted and tracked against the revenue '
                        'actually at stake [Frier Levitt - cMByKtR5h5g @ 00:20:54].'}]},
 {'diagram_id': 'diag-03-four-walls-encounter-waterfall',
  'chapter_number': 3,
  'chart_type': 'waterfall',
  'title': 'Four Walls Waterfall On The Encounter Rate',
  'subtitle': 'What peels off the all-inclusive rate before the encounter is retained',
  'caption': 'For calendar year 2024, the outpatient all-inclusive rate, or AIR, is $667 in the lower '
             '48 states and $961 for Alaska [CMSHHSgov - aLM9LiXELZ0 @ 00:05:02].',
  'assumptions_note': 'Assumes the grace period posture practitioners were handed, where the grace '
                      'period is currently scheduled to end on February 11, 2025 [CMSHHSgov - '
                      'EjzYK_GEi4Y @ 00:05:56], and that the beneficiary test holds, since the '
                      'beneficiary would have to be AI/AN [CMSHHSgov - EjzYK_GEi4Y @ 00:28:10].',
  'note': 'Deduction bars track the disqualifiers practitioners were taught. Services delivered in a '
          'school office were unbillable while a van or motor home counted as inside the four walls '
          '[Innovations Institute TA Network - dEjv4fSwGgc @ 00:31:02]. Overlapping time-based codes '
          'invite never-ending double billing when another staff member bills the same clinical time '
          'separately [CMSHHSgov - vSD_CrOnzjs @ 00:44:27]. Qualification is determined by IHS or '
          'tribal 638 facilities, so not any outside provider is able to provide and get reimbursed '
          '[CMSHHSgov - 3KtzX7izRhU @ 00:58:11].',
  'bars': [{'label': 'Outpatient all-inclusive rate, lower 48',
            'value': 667,
            'display': '$667',
            'kind': 'total'},
           {'label': 'School office setting removed',
            'value': -40,
            'display': 'Setting excluded',
            'kind': 'deduction'},
           {'label': 'Overlapping time-based code removed',
            'value': -40,
            'display': 'Double billing removed',
            'kind': 'deduction'},
           {'label': 'Outside provider not an IHS or tribal 638 facility',
            'value': -40,
            'display': 'Not qualified',
            'kind': 'deduction'},
           {'label': 'Beneficiary not AI/AN',
            'value': -40,
            'display': 'Match unavailable',
            'kind': 'deduction'},
           {'label': 'Encounter retained',
            'value': 507,
            'display': 'Retained encounter',
            'kind': 'result'}]},
 {'diagram_id': 'diag-04-contract-support-cost-exposure-bars',
  'chapter_number': 2,
  'chart_type': 'horizontal_bars',
  'title': 'Contract Support Cost Exposure As Argued',
  'subtitle': 'The ranges counsel on both sides put on the record',
  'unit': 'Figures exactly as stated by counsel in the argument record',
  'caption': 'Counsel quoted the scope of work back at the agency, where the agency demanded on page '
             '101 that the tribe maintain an efficient billing system to maximize third-party revenues '
             '[SCOTUS Cases - Supreme Court cases - ipVg6Z_w3Ao @ 01:06:43].',
  'assumptions_note': "Assumes the operator knows its own claim number before argument, because 'We do "
                      "not have a number' is the answer that invites the other side's figures [The "
                      'High Court Report - RRmfO6f9q9M @ 01:20:17], and that the reserve carries the '
                      'lookback, since the forward-looking estimate excludes retrospective judgments '
                      'carrying a six-year statute of limitations [Daniel Meeks - BqrvYRRu3Cs @ '
                      '01:24:49].',
  'note': 'Government counsel framed about 1 billion per year CSC against 8 billion per year total '
          'funding [Supreme Court of the United States - hQ1QR88yrug @ 00:26:03] and put nationwide '
          'exposure at about $800 million to $2 billion per year [Daniel Meeks - BqrvYRRu3Cs @ '
          '00:11:02]. Tribal counsel answered with concrete figures, sizing the EMS-side claim at $1 '
          'million a year for three years [The High Court Report - RRmfO6f9q9M @ 01:14:17], noting the '
          "average around the United States is 25%, client's rate was 17% [Supreme Court of the United "
          'States - hQ1QR88yrug @ 01:17:29], and documenting a non-beneficiary share of less than 3% '
          'of the total number of users [Supreme Court of the United States - hQ1QR88yrug @ 00:40:10].',
  'bars': [{'label': 'Nationwide exposure estimate',
            'min': 800,
            'max': 2000,
            'typical': 2000,
            'display': 'about $800 million to $2 billion per year'},
           {'label': 'Baseline obligation against total funding',
            'min': 1,
            'max': 8,
            'typical': 1,
            'display': 'about 1 billion per year CSC against 8 billion per year total funding'},
           {'label': 'Single entity EMS-side claim',
            'min': 1,
            'max': 3,
            'typical': 1,
            'display': '$1 million a year for three years'},
           {'label': 'Indirect cost rate benchmark',
            'min': 17,
            'max': 25,
            'typical': 25,
            'display': "average around the United States is 25%, client's rate was 17%"},
           {'label': 'Non-beneficiary share of users',
            'min': 0,
            'max': 3,
            'typical': 3,
            'display': 'less than 3% of the total number of users'}]},
 {'diagram_id': 'diag-05-covered-entity-eligibility-gates',
  'chapter_number': 5,
  'chart_type': 'decision_tree',
  'title': 'Covered Entity Eligibility Gates Before Claiming A Script',
  'subtitle': 'The four checks practitioners run before a fill is claimed',
  'caption': "It is the covered entity's responsibility, not the pharmacy's responsibility, to make "
             'sure everything is set up properly [Burrows Consulting (part of VMG Health) - '
             'nbOdgNrQKwk @ 00:11:03].',
  'assumptions_note': 'Assumes the economics were priced before the build, since about 95% of the time '
                      'it makes financial sense for a critical access hospital and whoever claims the '
                      'script first is the one that reaps that shared savings [Burrows Consulting '
                      '(part of VMG Health) - nbOdgNrQKwk @ 00:23:06], and that the authorizing '
                      'official and the primary contact sit with two different people so '
                      "recertification never stalls inside one person's inbox [NCSD - HcTdu0YsCp8 @ "
                      '00:11:39].',
  'note': 'Gate one is the three-prong patient definition, requiring a medical record relationship '
          'with the entity, a provider employed or under contract with the entity, and a service '
          'consistent with the grant scope [NCSD - HcTdu0YsCp8 @ 00:13:20]. A wholesaler account '
          'address mismatch prices the order wrong before a single script moves [Burrows Consulting '
          '(part of VMG Health) - nbOdgNrQKwk @ 00:09:16]. Generally vaccines are not permitted within '
          'the program [NCSD - HcTdu0YsCp8 @ 00:34:39], and converting freestanding clinics into '
          'provider-based departments qualifies both clinic-administered medications and prescriptions '
          'written there [Visante - FJhzTC8HEoQ @ 00:00:21].',
  'nodes': [{'gate': 'G1',
             'question': 'Does the fill clear all three prongs, a medical record relationship with the '
                         'entity, a provider employed or under contract, and a service consistent with '
                         'the grant scope?',
             'pass_next': 'G2',
             'fail_action': 'Leave the fill on the non-340B account rather than claiming it [NCSD - '
                            'HcTdu0YsCp8 @ 00:13:20].'},
            {'gate': 'G2',
             'question': 'Does the wholesaler account address match the database exactly?',
             'pass_next': 'G3',
             'fail_action': 'Correct the record before ordering, because a mismatch prices the order '
                            'wrong [Burrows Consulting (part of VMG Health) - nbOdgNrQKwk @ '
                            '00:09:16].'},
            {'gate': 'G3',
             'question': 'Is this a dispensing location your patients actually use?',
             'pass_next': 'G4',
             'fail_action': 'Stop registering pharmacies your patients do not use and own the setup '
                            'yourself [Burrows Consulting (part of VMG Health) - nbOdgNrQKwk @ '
                            '00:11:03].'},
            {'gate': 'G4',
             'question': 'Is the product outside the vaccine exclusion and written in a provider-based '
                         'department?',
             'pass_next': "Claim the fill and bill the payer at the entity's normal rate.",
             'fail_action': 'Keep vaccines out of the purchasing account entirely [NCSD - HcTdu0YsCp8 '
                            '@ 00:34:39] and convert the freestanding clinic first [Visante - '
                            'FJhzTC8HEoQ @ 00:00:21].'}]},
 {'diagram_id': 'diag-06-enrollment-credentialing-org',
  'chapter_number': 11,
  'chart_type': 'org_architecture',
  'title': 'Enrollment And Credentialing Architecture',
  'subtitle': 'One owner for the base state plan, then the managed care contracts',
  'caption': 'More than 104,000 health care providers are registered with access [AHCCCSgov - '
             'Gi260_sG0XI @ 00:01:02], and under the managed care model 15 contracted health plans '
             'receive capitated payments [AHCCCSgov - Gi260_sG0XI @ 00:01:22].',
  'assumptions_note': 'Assumes submitting a request is not approval [AHCCCSgov - OPaWYoWNA5w @ '
                      '00:21:11], that each plan is granted its own credentialing profile access '
                      'explicitly because access given to other payers does not carry over [MediBillMD '
                      '- lqeRgshbrWc @ 00:00:38], and that the clinic or group application fee of $79 '
                      'is budgeted at submission [Missouri Coalition for Oral Health - Yyp3otbmq6s @ '
                      '00:09:44].',
  'note': 'The state queue currently takes about 4 to six weeks with offices told to follow up after '
          'about 48 hours [Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:19:17], while '
          'plan-side credentialing runs 45 to 60 business days once a complete file reaches the '
          'organization [Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:29:45]. Visit '
          'verification carries an 85% minimum autoverification standard [AHCCCSgov - LZWkqqNTWdI @ '
          '00:18:08], and any subcontracts that are more than $30,000 do need to be included in '
          'downstream reporting [AHCCCSgov - OPaWYoWNA5w @ 00:35:29]. Save often so the system issues '
          'a credential code, then copy it into a document so a zero is never read as the letter O '
          '[Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:12:12].',
  'center': {'role': 'Enrollment and credentialing lead',
             'headcount': 'One named owner',
             'focus': 'Enroll with the base state plan first as the foundation, then chase the managed '
                      'care contracts [Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:19:17].'},
  'spokes': [{'role': 'State enrollment analyst',
              'type': 'In-house',
              'kpi': 'Follow up after about 48 hours and log the credential code the system issues on '
                     'save [Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:12:12].'},
             {'role': 'Managed care credentialing specialist',
              'type': 'In-house',
              'kpi': 'Plan credentialing cleared in 45 to 60 business days once a complete file '
                     'arrives [Missouri Coalition for Oral Health - Yyp3otbmq6s @ 00:29:45].'},
             {'role': 'Visit verification steward',
              'type': 'Shared service',
              'kpi': '85% minimum autoverification held as a monthly average [AHCCCSgov - LZWkqqNTWdI '
                     '@ 00:18:08].'},
             {'role': 'Subrecipient reporting monitor',
              'type': 'Contracted',
              'kpi': 'Any subcontracts that are more than $30,000 included in downstream reporting '
                     '[AHCCCSgov - OPaWYoWNA5w @ 00:35:29].'}]},
 {'diagram_id': 'diag-07-payer-rule-stack-comparison',
  'chapter_number': 4,
  'chart_type': 'stacked_comparison',
  'title': 'The Payer Rule Stack The Operator Lives With',
  'subtitle': 'Rate floors, eligibility windows, decision clocks and enrollment base',
  'total_range': '239 dollars a day against between 600 and 800 per day',
  'caption': 'Practitioners open with the rate gap, since medicaid only pays 239 dollars a day '
             'regardless of condition [Honest Healthcare - HfjMGN21B5s @ 00:01:09].',
  'assumptions_note': 'Assumes eligibility is verified as active on the date of service at every '
                      'visit, because eligibility can change month to month and verification is never '
                      'a one-time event [Health Weave RCM LLC - ucD70GHiufk @ 00:02:12].',
  'note': 'Retroactive coverage compresses to 1 month beginning January 2027, down from up to 3 months '
          '[Garfunkel Wild, P.C. - 5WbbPl2USok @ 00:09:57]. Authorization runs on seven calendar days '
          'standard, 72 hours expedited [WEDI: Workgroup for Electronic Data Interchange - D093nShjQGY '
          '@ 00:17:13], and the claims population is 86 million Medicaid plus 7 million CHIP, 93 '
          'million total, about 42 million children [N3C - dVCl8UAWpnY @ 00:04:36].',
  'buckets': [{'label': 'Skilled per-diem floor',
               'low': 239,
               'high': 800,
               'notes': 'medicaid only pays 239 dollars a day regardless of condition, against '
                        'Medicare paying between 600 and 800 per day depending on condition [Honest '
                        'Healthcare - HfjMGN21B5s @ 00:01:09].'},
              {'label': 'Retroactive eligibility window',
               'low': 1,
               'high': 3,
               'notes': '1 month beginning January 2027, down from up to 3 months, with most other '
                        'populations dropping to 2 months [Garfunkel Wild, P.C. - 5WbbPl2USok @ '
                        '00:09:57].'},
              {'label': 'Authorization decision clock',
               'low': 3,
               'high': 7,
               'notes': 'seven calendar days standard, 72 hours expedited, counted in calendar days '
                        'and hours, not business days [WEDI: Workgroup for Electronic Data Interchange '
                        '- D093nShjQGY @ 00:17:13].'},
              {'label': 'Enrollment base being billed',
               'low': 7,
               'high': 93,
               'notes': '86 million Medicaid plus 7 million CHIP, 93 million total, about 42 million '
                        'children [N3C - dVCl8UAWpnY @ 00:04:36].'}]},
 {'diagram_id': 'diag-08-revenue-cycle-buildout-roadmap',
  'chapter_number': 12,
  'chart_type': 'timeline_roadmap',
  'title': 'Revenue Cycle Buildout Roadmap',
  'subtitle': 'From coverage attachment at the front desk to a priced denial',
  'caption': 'The payer mix is much of much greater importance than the revenue cycle itself '
             '[AHealthcareZ - Healthcare Finance Explained - R34JZgVrWYU @ 00:08:01].',
  'assumptions_note': 'Assumes an adjudication benchmark of 30 to 35 days at the latest '
                      '[stalwarthealthcare - LOgSniNbVC4 @ 00:06:49], and that automation is switched '
                      'on selectively, with code reordering and automatic diagnosis reordering enabled '
                      'while a still-missing diagnosis stops the claim for a manual fix [Healthcare '
                      'NOW Radio - yT0H5h-3Qsc @ 00:10:47].',
  'note': 'Denials came from the wrong insurance or no insurance being attached when insurance should '
          'have been attached [Healthcare NOW Radio - yT0H5h-3Qsc @ 00:02:46], which is why a dummy '
          'plan that automatically writes off and adjusts the claim is built [Healthcare NOW Radio - '
          'yT0H5h-3Qsc @ 00:06:37]. The rules engine is generally resolving and automatically fixing '
          'around 75% of the claims for an organization [Healthcare NOW Radio - yT0H5h-3Qsc @ '
          '00:08:39], and the tribal health build now runs 30 days from the data service to the time '
          'the claim goes out the door [Healthcare NOW Radio - yT0H5h-3Qsc @ 00:09:11]. Enrollment is '
          'chased every single week with submission date, confirmation number, status and effective '
          'date logged [Netix Medical Billing - qvunNnHJFIc @ 00:01:19].',
  'weeks': [{'week': 'Phase 1',
             'title': 'Attach the right coverage at registration',
             'deliverable': 'Correct insurance attached to every encounter, plus a dummy plan that '
                            'automatically writes off and adjusts the claim and a rule flagging '
                            'eligible attachments [Healthcare NOW Radio - yT0H5h-3Qsc @ 00:06:37].',
             'gate': 'No encounter clears the front desk with the wrong insurance or no insurance '
                     'attached [Healthcare NOW Radio - yT0H5h-3Qsc @ 00:02:46].'},
            {'week': 'Phase 2',
             'title': 'Confirm the payer said yes',
             'deliverable': 'An enrollment log carrying submission date, confirmation number, status '
                            'and effective date, worked every single week [Netix Medical Billing - '
                            'qvunNnHJFIc @ 00:01:19].',
             'gate': 'No provider visits counted as billable before an effective date, since Medicare '
                     'runs 60 to 90 days, Medicaid 60 to 180 and commercial payers 60 to 120 [Netix '
                     'Medical Billing - qvunNnHJFIc @ 00:01:38].'},
            {'week': 'Phase 3',
             'title': 'Switch on the rules engine selectively',
             'deliverable': 'Code reordering and automatic diagnosis reordering enabled, with a '
                            'still-missing diagnosis stopping the claim for a manual fix [Healthcare '
                            'NOW Radio - yT0H5h-3Qsc @ 00:10:47].',
             'gate': 'The engine resolves around 75% of the claims, with around 25% left to touch '
                     '[Healthcare NOW Radio - yT0H5h-3Qsc @ 00:08:39].'},
            {'week': 'Phase 4',
             'title': 'Compress the filing clock and price the denial',
             'deliverable': '30 days from the data service to the time the claim goes out the door '
                            '[Healthcare NOW Radio - yT0H5h-3Qsc @ 00:09:11].',
             'gate': 'Rework held against about $25 to $117 per claim before anything is written off '
                     '[Modern Healthcare Finance & RCM - _tuqdnltINg @ 00:07:19].'}]}]
