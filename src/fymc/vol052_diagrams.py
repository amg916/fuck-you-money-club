from __future__ import annotations

VOLUME_052_SUBTITLE = 'Resilience-First Microgrids, Behind-the-Meter Gas Bridges, HEARTH Act Leasing Codes, and Direct-Pay Credit Stacks: What Tribal Energy Operators, Land-Use Organizers, and Loan-Desk Practitioners Actually Testify To'

VOLUME_052_POSITIONING_ALTERNATIVES = [{'title': 'Resilience First, Financials Later',
  'subtitle': "The tribal microgrid operator's build book: trim load, pull interval data, commission "
              'honestly, then flip ownership on a clock',
  'audience': 'Tribal utility directors, housing and facilities managers, and energy-office staff '
              'scoping solar-plus-storage at named critical facilities',
  'research_basis': 'Built on operator testimony that microgrids are bought for service quality and '
                    'resilience: elders at $500, $600 a month in the winter for electrical bill drove '
                    'the Colville push, a 500 kilowatt solar plus over a thousand kilowatt hour '
                    'storage package serves three crucial facilities, load trimming at 10% and 20% '
                    'beats oversizing storage, the tribe eventually becomes 100 owners in about six to '
                    'seven years, and commissioning must prove bulk, absorbent, float charging with a '
                    'depth-of-discharge rule written into operations.',
  'sources': ['https://www.youtube.com/watch?v=-K8WHNTrg6g&t=364s',
              'https://www.youtube.com/watch?v=2hjEYU50W6U&t=1585s',
              'https://www.youtube.com/watch?v=2hjEYU50W6U&t=3882s',
              'https://www.youtube.com/watch?v=2hjEYU50W6U&t=4456s',
              'https://www.youtube.com/watch?v=lsiQLo3g9ww&t=5985s',
              'https://www.youtube.com/watch?v=lsiQLo3g9ww&t=6263s',
              'https://www.youtube.com/watch?v=5uSOp9tvVrA&t=253s',
              'https://www.youtube.com/watch?v=6AsRfFOAnhs&t=87s'],
  'validation_status': 'Grounded strictly in Vol. 052 YouTube practitioner transcripts.'},
 {'title': 'The Wire Is The Constraint',
  'subtitle': 'Behind-the-meter power, land-use triggers, and the sovereignty screens that decide '
              'whether compute lands on trust land',
  'audience': 'Tribal council members, planning departments, land-use organizers, and development '
              'counsel evaluating AI data center and bridge-power proposals',
  'research_basis': 'Draws on practitioners who put grid interconnection at two to five to even seven '
                    'years or beyond, price a ten-mile lateral as a $15 million ask, treat air permits '
                    'as a parallel-track design input, and name bankability as the single most '
                    'critical screen. Paired with land-use testimony on pauses spanning 30 days to 36 '
                    'months, a 10 megawatt halt trigger, 1000 ft noise boundaries, and the sovereignty '
                    'screens on NDAs, the second water loop, and the Rapid City jobs comparison.',
  'sources': ['https://www.youtube.com/watch?v=W3zDXWoxRMs&t=357s',
              'https://www.youtube.com/watch?v=W3zDXWoxRMs&t=3072s',
              'https://www.youtube.com/watch?v=dmsXvhw5aBc&t=660s',
              'https://www.youtube.com/watch?v=W7snbBW_JoA&t=936s',
              'https://www.youtube.com/watch?v=by8MtKCdEd4&t=441s',
              'https://www.youtube.com/watch?v=9Gptw3B5Od4&t=159s',
              'https://www.youtube.com/watch?v=k6pCU5MJQ8s&t=101s',
              'https://www.youtube.com/watch?v=69LpmkDhLIE&t=3105s',
              'https://www.youtube.com/watch?v=iXmwsfkahl8&t=4115s'],
  'validation_status': 'Grounded strictly in Vol. 052 YouTube practitioner transcripts.'},
 {'title': 'Code, Lease, Credit, Check',
  'subtitle': 'From an approved tribal leasing code to a Treasury payment: the paperwork chain '
              'practitioners say money dies in',
  'audience': 'Tribal finance officers, Section 17 and LLC managers, leasing and realty staff, and '
              'CPAs handling elective payment and transfer filings',
  'research_basis': 'Assembled from leasing practitioners on the 25 years with two options to renew 25 '
                    'years, up to 75 years term structure, the 120 day review period starting only at '
                    'central office receipt, the 100% owned tribal land limit, and the leasehold '
                    'lending provision; then from finance desks on debt up to 80 percent of project '
                    'costs, the 30% base ITC stacking through adders, Section 6418 transfer pricing at '
                    '88 to 95 cents on the dollar, nonprofits excluded from transferability, and the '
                    'grant-plus-credit basis cap.',
  'sources': ['https://www.youtube.com/watch?v=CHI5BHyLrWI&t=213s',
              'https://www.youtube.com/watch?v=AlRIO1nuazI&t=386s',
              'https://www.youtube.com/watch?v=fRJvAJQfhZ0&t=1375s',
              'https://www.youtube.com/watch?v=fRJvAJQfhZ0&t=3068s',
              'https://www.youtube.com/watch?v=I6Ae0s_-rxs&t=397s',
              'https://www.youtube.com/watch?v=nNeAK9qPuC4&t=6s',
              'https://www.youtube.com/watch?v=LtnQ7aduCRQ&t=935s',
              'https://www.youtube.com/watch?v=ZrLwrxU4460&t=1986s',
              'https://www.youtube.com/watch?v=XzsdMq0nbc8&t=201s'],
  'validation_status': 'Grounded strictly in Vol. 052 YouTube practitioner transcripts.'}]

def build_volume_052_diagrams_data() -> list[dict]:
    return [{'diagram_id': 'diag-01-resilience-first-microgrid-build-sequence',
  'chapter_number': 1,
  'chart_type': 'process_flow',
  'title': 'Resilience-First Microgrid Build Sequence',
  'subtitle': 'From interval-data pull to flipped ownership, as described by tribal energy operators',
  'caption': 'Operators describe microgrids as a service-quality and resilience purchase first. One '
             'practitioner frames the priority order plainly: when the lights go on the buildings '
             'should stay on, and the financials get worked later [Clean Energy Group / Clean Energy '
             'States Alliance — 2hjEYU50W6U @ 00:32:32].',
  'assumptions_note': 'Sequence assumes a tribally owned critical-facility package comparable to the '
                      'installed build of 500 kilowatts of solar with over a thousand kilowatt hours '
                      'of battery storage at three crucial facilities [Clean Energy Group / Clean '
                      'Energy States Alliance — 2hjEYU50W6U @ 00:26:25]. Ownership flip timing assumes '
                      'the end goal where the tribe will eventually be 100 owners of this in about six '
                      'to seven years [Clean Energy Group / Clean Energy States Alliance — 2hjEYU50W6U '
                      '@ 01:14:16]. No step here implies a promised outcome.',
  'note': "Starting premise from the chairman's framing that micro grids are not an easy starting "
          'point for anyone [OATI — -K8WHNTrg6g @ 00:03:56], with the driver being elders at $500, '
          '$600 a month in the winter for electrical bill [OATI — -K8WHNTrg6g @ 00:06:04]. '
          'Interval-data step from [leephillipsdesign — 5uSOp9tvVrA @ 00:04:13]. Commissioning and '
          'operations gates from [U.S. Department of Energy — lsiQLo3g9ww @ 01:39:45] and [U.S. '
          'Department of Energy — lsiQLo3g9ww @ 01:44:23]. [Clean Energy Group / Clean Energy States '
          'Alliance — 2hjEYU50W6U @ 00:36:06]',
  'stages': [{'step': '01',
              'label': 'Name the service problem',
              'value': 'Step 1',
              'detail': 'Lead with bills and outages, not carbon. The Colville chairman cites elders '
                        'at $500, $600 a month in the winter for electrical bill as the organizing '
                        'driver [OATI — -K8WHNTrg6g @ 00:06:04].'},
             {'step': '02',
              'label': 'Pull a full year of interval data',
              'value': 'Step 2',
              'detail': 'Specify nothing until the load curve is in hand; 15-minute increments would '
                        'be ideal for finding where and when peak use actually occurs '
                        '[leephillipsdesign — 5uSOp9tvVrA @ 00:04:13].'},
             {'step': '03',
              'label': 'Trim load before oversizing storage',
              'value': 'Step 3',
              'detail': 'A 10% load cut is reported as a tremendous improvement and a 20% cut '
                        'approaches indefinite year-round operation [Clean Energy Group / Clean Energy '
                        'States Alliance — 2hjEYU50W6U @ 01:03:42].'},
             {'step': '04',
              'label': 'Install at named critical facilities',
              'value': 'Step 4',
              'detail': 'Scope to the buildings that must stay lit: 500 kilowatts of solar with over a '
                        'thousand kilowatt hours of battery storage at three crucial facilities [Clean '
                        'Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 00:26:25].'},
             {'step': '05',
              'label': 'Commission, then flip ownership',
              'value': 'Step 5',
              'detail': 'Verify bulk, absorbent, float charging before accepting handover [U.S. '
                        'Department of Energy — lsiQLo3g9ww @ 01:39:45], then run the tax-monetization '
                        'clock toward the tribe being 100 owners in about six to seven years [Clean '
                        'Energy Group / Clean Energy States Alliance — 2hjEYU50W6U @ 01:14:16].'}]},
 {'diagram_id': 'diag-02-hearth-leasing-code-qualification-funnel',
  'chapter_number': 6,
  'chart_type': 'funnel',
  'title': 'Trust-Land Leasing Qualification Funnel',
  'subtitle': 'Where candidate tracts and codes drop out before a tribally issued lease exists',
  'caption': 'Leasing practitioners describe a narrowing screen: the tract must be fully tribal, the '
             'code must be approved, the code must permit leasehold lending, and only then does a '
             'lease issue without a secretarial signature per deal [Bureau of Indian Affairs — '
             'fRJvAJQfhZ0 @ 00:51:08].',
  'assumptions_note': 'Stage indices are clean integers for layout only and are not survival rates. '
                      'Term structure assumed is 25 years with two options to renew 25 years, up to 75 '
                      'years [National Congress of American Indians — CHI5BHyLrWI @ 00:03:33]. Code '
                      'review clock assumed to begin only when the package is received at central '
                      'office [Bureau of Indian Affairs — AlRIO1nuazI @ 00:06:26].',
  'note': 'Eligibility screen from the rule that regulations can only apply to 100% owned tribal land '
          'and minerals are out entirely [Bureau of Indian Affairs — fRJvAJQfhZ0 @ 00:22:55]. '
          'Approval-count context from [American Land Title Association — sbAB-nYA6OU @ 00:52:50]. '
          'Issued-lease tally context from [National Congress of American Indians — CHI5BHyLrWI @ '
          '00:13:03].',
  'stages': [{'label': 'Candidate trust tracts reviewed',
              'value': 100,
              'display': '100',
              'conversion': 'Entry pool',
              'detail': 'Open review set before any ownership screen is applied; practitioners stress '
                        'reading the underlying ground lease even when insuring a sublease, because if '
                        'the lease fails the sublease also fails [American Land Title Association — '
                        'sbAB-nYA6OU @ 00:34:48].'},
             {'label': 'Fully tribally owned trust land',
              'value': 80,
              'display': '80',
              'conversion': 'Ownership screen applied',
              'detail': 'Regulations can only apply to 100% owned tribal land, and minerals are out '
                        'entirely [Bureau of Indian Affairs — fRJvAJQfhZ0 @ 00:22:55].'},
             {'label': 'Tribal leasing code submitted',
              'value': 60,
              'display': '60',
              'conversion': 'Package filed at central office',
              'detail': 'The official 120 day review period begins only when the package is received '
                        'at central office [Bureau of Indian Affairs — AlRIO1nuazI @ 00:06:26].'},
             {'label': 'Code approved and lending provision present',
              'value': 40,
              'display': '40',
              'conversion': 'Leasehold mortgage path cleared',
              'detail': 'If the lending provision is missing, the lease and mortgage run through 162 '
                        'and the Secretary signs rather than the tribal chairman [Bureau of Indian '
                        'Affairs — fRJvAJQfhZ0 @ 00:51:08].'},
             {'label': 'Lease issued by the tribe',
              'value': 20,
              'display': '20',
              'conversion': 'No per-deal secretarial signature',
              'detail': 'Term structure is 25 years with two options to renew 25 years, up to 75 '
                        'years, different from 415a at a 99-year term [National Congress of American '
                        'Indians — CHI5BHyLrWI @ 00:03:33].'}]},
 {'diagram_id': 'diag-03-behind-the-meter-capex-avoidance-waterfall',
  'chart_type': 'waterfall',
  'chapter_number': 3,
  'title': 'Behind-the-Meter Bridge Power Cost Walk',
  'subtitle': 'Avoided lateral CapEx against the schedule and permit frictions practitioners price in',
  'caption': 'Gas-bridge practitioners price the bridge against avoided capital, not against commodity '
             'gas: if that pipeline is 10 miles away, do they have it in their budget for $15 million '
             '[Not Your Story — dmsXvhw5aBc @ 00:11:00].',
  'assumptions_note': 'Bar values are expressed in millions of dollars and derive from the cited '
                      'ten-mile lateral framing at $15 million [Not Your Story — dmsXvhw5aBc @ '
                      '00:11:00]. Deduction bars are illustrative allocations of that same cited '
                      'envelope toward permitting, bankability and sales-cycle friction, not '
                      'independently quoted dollar figures. No outcome is promised.',
  'note': 'Schedule driver is grid interconnection at two to five to even seven years or beyond '
          '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57]. Air-permit sequencing warning from [Data '
          'Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:15:36]. Bankability screen of '
          'tier one EPCs, OEM-direct equipment and long-term service agreements from [Phillips Lytle '
          'LLP — W3zDXWoxRMs @ 00:51:12]. Tire-kicker drag from [Data Center Sales & Marketing '
          'Institute (DCSMI) — W7snbBW_JoA @ 00:30:24]. [Phillips Lytle LLP — W3zDXWoxRMs @ 00:28:21]',
  'bars': [{'label': 'Ten-mile lateral ask avoided',
            'value': 15,
            'display': '$15 million',
            'kind': 'total'},
           {'label': 'Air permit run in parallel',
            'value': -3,
            'display': '3 of 15',
            'kind': 'deduction'},
           {'label': 'Bankability package (tier one EPC, OEM-direct)',
            'value': -4,
            'display': '4 of 15',
            'kind': 'deduction'},
           {'label': 'Storage paired to generation',
            'value': -2,
            'display': '2 of 15',
            'kind': 'deduction'},
           {'label': 'Tire-kicker engineering drag',
            'value': -2,
            'display': '2 of 15',
            'kind': 'deduction'},
           {'label': 'Net avoided capital retained',
            'value': 4,
            'display': '4 of 15',
            'kind': 'result'}]},
 {'diagram_id': 'diag-04-storage-architecture-sizing-bands',
  'chart_type': 'horizontal_bars',
  'chapter_number': 2,
  'title': 'Storage and Islanding Architecture Sizing Bands',
  'subtitle': 'Practitioner-quoted ranges for the battery, the controller and the economics gate',
  'unit': 'practitioner-quoted range (mixed units as cited)',
  'caption': 'Architecture converges on generation, a battery, and a controller that senses grid loss '
             'and forms an island. Budget anchor is roughly $500 a kilowatt hour to work with on the '
             'whole system [GreenHome Institute — LUDtiMlNKhk @ 01:13:44].',
  'assumptions_note': 'Bands mix units deliberately and are reported only as the practitioner stated '
                      'them. The system-cost band is anchored on roughly $500 a kilowatt hour for the '
                      'whole system [GreenHome Institute — LUDtiMlNKhk @ 01:13:44]; the demand-charge '
                      "band is anchored on up to 50 60% of a customer's utility bill [GreenHome "
                      'Institute — LUDtiMlNKhk @ 00:32:23]. Minimum and maximum values are drawing '
                      'bounds for the chart, not quoted extremes except where the display text repeats '
                      'the cited figure.',
  'note': 'Depth-of-discharge band from the rule not to let the batteries get below sixty percent, '
          'typically seventy percent before kicking a generator on [U.S. Department of Energy — '
          'lsiQLo3g9ww @ 01:44:23]. Export ceiling from [U.S. Department of Energy — lsiQLo3g9ww @ '
          '01:56:06]. Islanding endurance from [GreenHome Institute — LUDtiMlNKhk @ 00:24:48]. '
          'Demand-charge threshold from [GreenHome Institute — LUDtiMlNKhk @ 00:34:47]. [Illinois '
          'Power Agency — ZrLwrxU4460 @ 00:40:34]',
  'bars': [{'label': 'Whole-system cost anchor per kilowatt hour',
            'min': 500,
            'max': 500,
            'typical': 500,
            'display': 'roughly $500 a kilowatt hour for the whole system'},
           {'label': 'Demand-charge share of a commercial bill',
            'min': 50,
            'max': 60,
            'typical': 55,
            'display': "up to 50 60% of a customer's utility bill"},
           {'label': 'Depth-of-discharge floor before genset start',
            'min': 60,
            'max': 70,
            'typical': 70,
            'display': 'not below sixty percent, typically seventy percent'},
           {'label': 'Measured islanding endurance in one week',
            'min': 116,
            'max': 168,
            'typical': 116,
            'display': '116 hours out of a potential 168'},
           {'label': 'Utility export and interconnection ceiling',
            'min': 100,
            'max': 100,
            'typical': 100,
            'display': 'export up to 100 kilowatts'}]},
 {'diagram_id': 'diag-05-sovereign-data-and-consultation-gates',
  'chart_type': 'decision_tree',
  'chapter_number': 5,
  'title': 'Sovereign Data and Consultation Gate Ladder',
  'subtitle': 'Four screens council and IT practitioners apply before a compute project advances',
  'caption': 'Practitioners describe consultation law being rewritten while compute hunts for acreage, '
             'and they insist early engagement with tribal nations is still the surest way to keep a '
             'project on schedule [Tribal Energy Resource LLC — lSZ08TKLDr8 @ 00:01:36].',
  'assumptions_note': 'Gates assume a tribally reviewed facility proposal with a vendor contract in '
                      'hand. Water screen assumes the disclosure standard where the second loop drives '
                      'consumption of 60% of water withdrawn through evaporation [Native Organizers '
                      'Alliance — 69LpmkDhLIE @ 00:51:51]. Jobs screen assumes the Rapid City '
                      'comparison where 1500 jobs were promised and only three continued post '
                      'construction [Native Organizers Alliance — 69LpmkDhLIE @ 00:33:45].',
  'note': 'NDA screen from [Native Organizers Alliance — 69LpmkDhLIE @ 00:33:05]. Vendor interrogation '
          'and written-answer standard from [Open Sovereignty Lab — iXmwsfkahl8 @ 01:08:35], with '
          'restore testing from [Open Sovereignty Lab — iXmwsfkahl8 @ 01:05:38]. Legislative-timing '
          'screen from [Tribal Energy Resource LLC — whAIeKfThLI @ 00:01:32].',
  'nodes': [{'gate': 'G1',
             'question': 'Does any instrument in front of council carry an NDA that makes elected '
                         'leaders answerable to the contract and not the community?',
             'pass_next': 'No NDA encumbrance, proceed to G2',
             'fail_action': 'Hold the vote until the instrument is unwrapped; practitioners treat the '
                            'NDA as a sovereignty problem, not a paperwork problem [Native Organizers '
                            'Alliance — 69LpmkDhLIE @ 00:33:05].'},
            {'gate': 'G2',
             'question': 'Have the closed-loop water claims been disclosed down to the second loop?',
             'pass_next': 'Both loops disclosed, proceed to G3',
             'fail_action': 'Reject closed-loop assurances until the second loop is disclosed, since '
                            'that loop drives consumption of 60% of water withdrawn through '
                            'evaporation [Native Organizers Alliance — 69LpmkDhLIE @ 00:51:51].'},
            {'gate': 'G3',
             'question': 'Does the employment claim survive comparison against delivered headcount '
                         'elsewhere?',
             'pass_next': 'Claim priced against Rapid City, proceed to G4',
             'fail_action': 'Re-price the promise against Rapid City, where 1500 jobs were promised '
                            'and only three continued post construction [Native Organizers Alliance — '
                            '69LpmkDhLIE @ 00:33:45].'},
            {'gate': 'G4',
             'question': 'Will the vendor answer the five interrogation questions on key location, '
                         'compelled use, training clauses, return format and sub-processors in '
                         'writing?',
             'pass_next': 'Written answers on file, advance the engagement',
             'fail_action': 'Treat refusal as disqualifying, because a refusal to answer in writing '
                            'tells you everything you need to know about their values [Open '
                            'Sovereignty Lab — iXmwsfkahl8 @ 01:08:35].'}]},
 {'diagram_id': 'diag-06-credit-stack-desk-architecture',
  'chart_type': 'org_architecture',
  'chapter_number': 11,
  'title': 'Credit Stack and Monetization Desk Architecture',
  'subtitle': 'Who owns the adders, the wage file, the buyer relationship and the deadline',
  'caption': 'Tax practitioners anchor the base: the ITC now is at 30% as a base level [HARC Research '
             '— LtnQ7aduCRQ @ 00:15:35], with a 10% bonus available for domestic content [HARC '
             'Research — LtnQ7aduCRQ @ 00:29:59].',
  'assumptions_note': 'Headcount and role split are an organizational illustration, not a quoted '
                      'staffing figure. Credit math assumed is the 30% base level [HARC Research — '
                      'LtnQ7aduCRQ @ 00:15:35] with the stack ceiling described as a max of 50 if you '
                      'check all the boxes and up to 70 with a Treasury allocation [GACC West — '
                      '3f71UYMUJUk @ 00:50:50].',
  'note': 'Aggregation strategy from [Illinois Power Agency — ZrLwrxU4460 @ 00:15:26]. Apprentice '
          'contracting language from [KLGatesLaw — 1h2je1S-DOw @ 00:24:09]. Transfer pricing from [US '
          'Energy Weekly — XzsdMq0nbc8 @ 00:03:21] and [GACC West — 3f71UYMUJUk @ 00:38:54]. Statutory '
          'deadline warning from [HARC Research — LtnQ7aduCRQ @ 00:16:20].',
  'center': {'role': 'Credit stack owner (tribal or tax-exempt project sponsor)',
             'headcount': '1 accountable owner plus 4 functional spokes',
             'focus': 'Hold the 30% base level and make the adders vest before the project is placed '
                      'in service, then move the whole credit package as one unit to the buyer '
                      '[Illinois Power Agency — ZrLwrxU4460 @ 00:50:01].'},
  'spokes': [{'role': 'Project structuring lead',
              'type': 'Internal, deal design',
              'kpi': 'Aggregates community-scale arrays so every sub-one-megawatt project starts at '
                     '30% rather than the 6% base that applies at one megawatt AC and above [Illinois '
                     'Power Agency — ZrLwrxU4460 @ 00:15:26].'},
             {'role': 'Labor compliance lead',
              'type': 'Internal, contract administration',
              'kpi': 'Writes the apprentice obligation into contractor and subcontractor agreements, '
                     'since four or more staff means at least one apprentice and there is no excuse '
                     'for prevailing wages [KLGatesLaw — 1h2je1S-DOw @ 00:24:09].'},
             {'role': 'Monetization counterparty desk',
              'type': 'External, transfer or elective payment',
              'kpi': 'Prices the sale against reported Section 6418 transfer levels of 88 to 95 cents '
                     'on the dollar [US Energy Weekly — XzsdMq0nbc8 @ 00:03:21], while noting '
                     'nonprofits cannot use Section 6418 at all [Illinois Power Agency — ZrLwrxU4460 @ '
                     '00:27:11].'},
             {'role': 'Grant and basis reconciler',
              'type': 'Internal, controls',
              'kpi': 'Keeps the stack legal by reducing a $300,000 investment tax credit so the grant '
                     'plus the credit do not exceed a million dollars of the project cost [Illinois '
                     'Power Agency — ZrLwrxU4460 @ 00:33:06].'}]},
 {'diagram_id': 'diag-07-siting-fight-effort-buckets',
  'chart_type': 'stacked_comparison',
  'chapter_number': 4,
  'title': 'Siting and Zoning Workload Buckets',
  'subtitle': 'Where land-use practitioners spend the pause window they win',
  'caption': 'Organizers report the pause window spread as 30 days to 36 months, with a pause defined '
             'as a temporary stop on data center approvals or permits [AI Now Institute — by8MtKCdEd4 '
             '@ 00:07:21].',
  'assumptions_note': 'Bucket values are expressed in days inside the reported moratorium spread of 30 '
                      'days to 36 months [AI Now Institute — by8MtKCdEd4 @ 00:07:21]; they are '
                      'planning allocations, not quoted schedules. Trigger design assumes a load-based '
                      'threshold comparable to 10 megawatts of power or more [Denver7 — 9Gptw3B5Od4 @ '
                      '00:02:39].',
  'total_range': '30 days to 36 months of pause window to allocate',
  'buckets': [{'label': 'Status and jurisdiction check',
               'low': 30,
               'high': 60,
               'notes': 'Confirm whether the facility already holds approval, because little can be '
                        'done about a data center that already has approval in the town [The Hum — '
                        '0lMTulnVRLA @ 00:00:29], and confirm the regulator, since the city has no say '
                        'on energy impact [Denver7 — 9Gptw3B5Od4 @ 00:01:39].'},
              {'label': 'Definition and trigger drafting',
               'low': 60,
               'high': 120,
               'notes': 'Define the use expansively rather than narrowly, because a tight label lets '
                        'the next filing walk around it [AI Now Institute — Q6VtfP8W5XA @ 00:17:27]; '
                        'Broomfield leaders used 10 megawatts of power or more as the halt threshold '
                        '[Denver7 — 9Gptw3B5Od4 @ 00:02:39].'},
              {'label': 'Standards, setbacks and noise caps',
               'low': 60,
               'high': 150,
               'notes': 'Noise level limits are listed with a 1000 ft boundary distance from '
                        'residential properties [WHAS11 — k6pCU5MJQ8s @ 00:01:41], and rezoning runs '
                        'to a solar energy district or a data center district [WHAS11 — k6pCU5MJQ8s @ '
                        '00:00:16].'},
              {'label': 'Enforcement and process hygiene',
               'low': 45,
               'high': 120,
               'notes': 'Price the penalty realistically, since practitioners warn $1,000/day fines '
                        "are useless against the world's wealthiest companies [AI Now Institute — "
                        'by8MtKCdEd4 @ 00:20:06], and document open meetings cleanly because turnabout '
                        'is fair play [AI Now Institute — by8MtKCdEd4 @ 00:56:01].'}],
  'note': '[Leo Cui, Ph.D., CFA — ckoi0RTEgcY @ 00:11:49] [AI Now Institute — by8MtKCdEd4 @ 00:46:00]'},
 {'diagram_id': 'diag-08-direct-pay-filing-roadmap',
  'chart_type': 'timeline_roadmap',
  'chapter_number': 12,
  'title': 'Residential and Filing Mechanics Roadmap',
  'subtitle': 'Four phases from eligibility screen to a processed payment record',
  'caption': 'Practitioners agree the credit math is easy and the plumbing is where money dies; the '
             'identity screen is the common failure point [Ray Kenner, CPA — xXGAeVpEyPc @ 00:05:36].',
  'assumptions_note': 'Phases use clean integer indices rather than calendar weeks. Verification lag '
                      'assumed is the reported 2 to 4 months for a freshly filed return to show up '
                      '[Ray Kenner, CPA — xXGAeVpEyPc @ 00:04:19]. Annual ceiling assumed is $1,200 '
                      'per year, 30% of materials only [The Window Experts — L9LlN49U7FI @ 00:01:51].',
  'note': 'Principal-residence screen from [NY Solar Incentives — mIMthDHWLow @ 00:00:19]. '
          'Materials-versus-labor split from [The Window Experts — L9LlN49U7FI @ 00:02:22]. '
          'Verification-year selection from [Live Free — f49Gtf2Jo4Q @ 00:02:42]. Payment '
          'classification from [Neil, CPA — W5xWR7BIg7I @ 00:02:36].',
  'weeks': [{'week': 'Phase 1',
             'title': 'Settle the residence and eligibility screen',
             'deliverable': 'Written confirmation of principal residence status before any claim work '
                            'begins, since a seasonal cottage, second home, or rental you own is the '
                            'most common reason a claim fails [NY Solar Incentives — mIMthDHWLow @ '
                            '00:00:19].',
             'gate': 'Stop if the property is not the principal residence [NY Solar Incentives — '
                     'mIMthDHWLow @ 00:00:19].'},
            {'week': 'Phase 2',
             'title': 'Break out materials from labor line by line',
             'deliverable': 'Installer invoice separating materials from labor per window, because the '
                            'credit is 30 percent of the total purchase price of the materials and '
                            'none of the labor [The Window Experts — L9LlN49U7FI @ 00:02:22].',
             'gate': 'Ceiling check against $1,200 per year, 30% of materials only [The Window Experts '
                     '— L9LlN49U7FI @ 00:01:51].'},
            {'week': 'Phase 3',
             'title': 'Assemble receipts before opening the credit screens',
             'deliverable': 'Receipts, proof of purchase, and installation dates held in one place '
                            'before opening the home energy credits screens, with details '
                            'double-checked as they are entered [Learn With Miller — dBVyldgFsYY @ '
                            '00:01:54].',
             'gate': 'Stack check across both buckets at $3,200 ($2,000 + $1,200) [The Strategic '
                     'Investor — hual4NsxpAI @ 00:02:43].'},
            {'week': 'Phase 4',
             'title': 'Clear the identity screen and apply the payment correctly',
             'deliverable': 'A processed payment under the taxpayer, verified against a return the IRS '
                            'has already processed, since it takes anywhere from 2 to 4 months for it '
                            'to show up [Ray Kenner, CPA — xXGAeVpEyPc @ 00:04:19]; select two years '
                            'prior on purpose [Live Free — f49Gtf2Jo4Q @ 00:02:42].',
             'gate': 'Select estimated tax payment and the correct tax year on the first pass, because '
                     'a misapplied payment puts you on the phone with the IRS trying to get it '
                     'straightened out [Neil, CPA — W5xWR7BIg7I @ 00:02:36].'}]}]
