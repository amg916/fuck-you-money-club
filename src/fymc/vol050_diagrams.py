from __future__ import annotations

VOLUME_050_SUBTITLE = 'Certify once, then work the uncompeted lane - 8(a) direct awards with no rule of two, entity-owned tribal sole source with no dollar ceiling, Buy Indian preference that never expires, the Indian Incentive Program rebate for primes, mentor-protege joint ventures that exempt a large partner from the size standard, and the self-performance, justification, and data-call discipline that keeps the award after it is signed'

VOLUME_050_POSITIONING_ALTERNATIVES = [{'title': 'The Uncompeted Lane Operator',
  'subtitle': 'Find the officers who already sole sourced, push the offer letter, and price the scope '
              'instead of the cap',
  'audience': 'Newly certified and soon-to-certify 8(a) owners who want direct awards rather than '
              'proposal volume',
  'research_basis': "Built from McDonnell's direct-award funnel and quarter-concentration read, the "
                    'practitioner cycle-time range, the service ceiling testimony, and the warnings '
                    'that sole source is a stepping stone rather than a business model.',
  'sources': ['https://www.youtube.com/watch?v=9A2ReqbZnMA&t=524s',
              'https://www.youtube.com/watch?v=RYrRamcMRjg&t=28s',
              'https://www.youtube.com/watch?v=ZeB7Ge_YfaE&t=375s',
              'https://www.youtube.com/watch?v=O5p0p3NuRL8&t=489s',
              'https://www.youtube.com/watch?v=iCS9Hah2kww&t=345s',
              'https://www.youtube.com/watch?v=GiHLYb9lCmM&t=1235s'],
  'validation_status': 'Grounded strictly in Vol. 050 YouTube practitioner transcripts.'},
 {'title': 'Tribal and Buy Indian Arbitrage Playbook',
  'subtitle': 'Entity-owned authority, non-expiring preference, and the prime rebate that makes large '
              'contractors come looking for you',
  'audience': 'Tribal enterprises, ANC and NHO subsidiaries, and non-native primes who need a '
              'defensible tribal teaming structure',
  'research_basis': "Assembled from the ANC ownership and any-value sole-source testimony, Borromeo's "
                    'speed figures, Kay Bills on Buy Indian representation and the deviation FOIA, the '
                    'Indian Incentive Program rebate floor, and the self-performance documentation '
                    'warnings.',
  'sources': ['https://www.youtube.com/watch?v=nUpwXLg8p-k&t=832s',
              'https://www.youtube.com/watch?v=nUpwXLg8p-k&t=957s',
              'https://www.youtube.com/watch?v=xQVPi7a4yU8&t=91s',
              'https://www.youtube.com/watch?v=3UKtP2saE8U&t=2805s',
              'https://www.youtube.com/watch?v=kD_9Hh1hsu8&t=1607s',
              'https://www.youtube.com/watch?v=BUP3TOkM5b8&t=439s',
              'https://www.youtube.com/watch?v=H9s64V5WP_g&t=332s'],
  'validation_status': 'Grounded strictly in Vol. 050 YouTube practitioner transcripts.'},
 {'title': 'Keep the Award: Structure, Self-Performance, and the Data Call',
  'subtitle': 'Joint venture paper, the payments-based subcontracting test, and the two separate '
              'clocks that decide whether you keep what you won',
  'audience': 'Protege firms inside approved mentor-protege joint ventures and 8(a) primes facing '
              'protests, audits, or suspension notices',
  'research_basis': 'Drawn from the mentor-protege workshare and ownership mechanics, the JV agreement '
                    'control and accounting provisions, the revised payments-based limitation on '
                    'subcontracting and ostensible subcontractor guidance, and the protest and '
                    'suspension clock testimony.',
  'sources': ['https://www.youtube.com/watch?v=TF8lzA1pPGA&t=56s',
              'https://www.youtube.com/watch?v=eVQLPsBIQTo&t=749s',
              'https://www.youtube.com/watch?v=TlNosCBtBqg&t=2135s',
              'https://www.youtube.com/watch?v=RCmQU8-IDag&t=129s',
              'https://www.youtube.com/watch?v=WCANKbX_DR4&t=527s',
              'https://www.youtube.com/watch?v=Oq_MG-l7pik&t=480s',
              'https://www.youtube.com/watch?v=VbeyAyvBxio&t=22s',
              'https://www.youtube.com/watch?v=Hpyv_WkJupU&t=196s'],
  'validation_status': 'Grounded strictly in Vol. 050 YouTube practitioner transcripts.'}]

def build_volume_050_diagrams_data() -> list[dict]:
    return [{'diagram_id': 'diag-01-eight-a-door-sequence',
  'chapter_number': 1,
  'chart_type': 'process_flow',
  'title': 'The 8(a) Door in Five Moves',
  'subtitle': 'Arithmetic before narrative, then a decision clock you cannot rush',
  'caption': 'Practitioners treat the 8(a) filing as a sequencing problem, not a paperwork problem. '
             'Read the regulation, clear the personal screens, file a clean package, answer the '
             'probing letters, then work agencies while the file sits in the pipeline.',
  'assumptions_note': 'Stage indices are editorial. The decision clock and the personal thresholds are '
                      'practitioner-stated only: SBA holds 90 days to decide once the package is '
                      'complete [How To Sell To & Win Federal Government Contracts — 4R016BQ3QNg @ '
                      '00:28:37], and net worth must sit below $250,000 to obtain and $750,000 to '
                      'maintain [How To Sell To & Win Federal Government Contracts — vXPW7lwxcv0 @ '
                      '00:10:00]. No agency processing promise is implied.',
  'note': 'Chris Shiflett tells applicants to copy out 13 CFR part 124 and read it before paying any '
          'consultant [How To Sell To & Win Federal Government Contracts — QDyP6t8NUEg @ 00:03:20]. '
          'Mike Bev reports review now takes as much as 90 days where it used to be 60 days, and '
          'probing letters arrive in that window where the way you respond is very very important [How '
          'To Sell To & Win Federal Government Contracts — xrYcRJuv3vY @ 00:25:49].',
  'stages': [{'step': '01',
              'label': 'Read the regulation first',
              'value': 'Step 1',
              'detail': 'Copy out 13 CFR part 124 and read it before paying any consultant, since the '
                        'entire program is a creature of regulation [How To Sell To & Win Federal '
                        'Government Contracts — QDyP6t8NUEg @ 00:03:20].'},
             {'step': '02',
              'label': 'Clear the personal screens',
              'value': 'Step 2',
              'detail': 'Net worth below $250,000 to obtain and $750,000 to maintain, plus income and '
                        'total-asset ceilings; exceeding any single threshold means SBA finds access '
                        'to credit and capital [How To Sell To & Win Federal Government Contracts — '
                        'vXPW7lwxcv0 @ 00:10:00].'},
             {'step': '03',
              'label': 'File with zero shortcut language',
              'value': 'Step 3',
              'detail': 'Jennifer Shafts reports there is a lot of fraud in the certification process '
                        'and reviewers are hunting for it [How To Sell To & Win Federal Government '
                        'Contracts — sv55PpAI8zU @ 00:12:44].'},
             {'step': '04',
              'label': 'Answer the probing letters',
              'value': 'Step 4',
              'detail': 'Review now takes as much as 90 days where it used to be 60 days, and the way '
                        'you respond is very very important [How To Sell To & Win Federal Government '
                        'Contracts — xrYcRJuv3vY @ 00:25:49].'},
             {'step': '05',
              'label': 'Work buyers while the file is pending',
              'value': 'Step 5',
              'detail': 'Work agencies that buy your services and knock on doors while the file is in '
                        'the pipeline, aiming the effort at the next fiscal year [How To Sell To & Win '
                        'Federal Government Contracts — xrYcRJuv3vY @ 00:07:29].'}]},
 {'diagram_id': 'diag-02-mentor-protege-funnel',
  'chapter_number': 6,
  'chart_type': 'funnel',
  'title': 'Mentor-Protege Funnel: From Shortlist to Approved Affiliation Exception',
  'subtitle': 'Screen with data, date before you marry, then wait out the turnaround',
  'caption': 'The funnel narrows on selection discipline, not on application volume. Operators screen '
             'candidates with subscription data, interview mentors like a hire, subcontract together '
             'first, and only then file for the exception to affiliation.',
  'assumptions_note': 'Stage values are clean integer indices for layout only and carry no percent or '
                      'dollar meaning. The one quantified gate is the stated turnaround: about a '
                      '105-day turnaround on processing completed applications [The GovCon Video Blog '
                      'and GovCon Webinars — RR4nrnBF-q4 @ 00:10:18].',
  'note': "Morrison Foerster's margin math explains mentor appetite: 49% of the work as a "
          'subcontractor versus 60% of the work in a mentor-protege arrangement [Morrison Foerster — '
          'TF8lzA1pPGA @ 00:00:56]. Amadeo warns a pending application is not approval, so bidding '
          'while waiting means the team is going to be out of luck on the affiliation exception [How '
          'To Sell To & Win Federal Government Contracts — dD0BicUsXt8 @ 00:08:15].',
  'stages': [{'label': 'Data-screened mentor longlist',
              'value': 100,
              'display': '100',
              'conversion': 'Entry pool',
              'detail': 'Walker used easygov ops at about $3,500 a year, comparing it to GovWin at '
                        '$8,000 a year, to surface top 8(a) performers in their final 8(a) year [GPI '
                        'Legacy — _FPA0GkeeVw @ 00:53:12].'},
             {'label': 'Right-sized for decision-maker access',
              'value': 80,
              'display': '80',
              'conversion': 'Size filter',
              'detail': 'Too large means no access to decision makers while too small is no help; '
                        'Walker chose a roughly $300 million firm that was about 75% through its 8(a) '
                        'term [GPI Legacy — _FPA0GkeeVw @ 00:32:23].'},
             {'label': 'Interviewed like a hire',
              'value': 60,
              'display': '60',
              'conversion': 'Fit filter',
              'detail': 'Not every large firm makes a good mentor, so interview them like a hire '
                        '[GovContract Insights — ByjwMqILvxI @ 00:01:36].'},
             {'label': 'Dated via subcontracts first',
              'value': 40,
              'display': '40',
              'conversion': 'Trial filter',
              'detail': 'If a mentor-protege agreement is like marriage, you want to try dating first '
                        '[NSBGCA — vpsYjia_SLc @ 00:27:46].'},
             {'label': 'Approved exception to affiliation',
              'value': 20,
              'display': '20',
              'conversion': 'Approved',
              'detail': 'Budget the full window before your target bid date; practitioners quote about '
                        'a 105-day turnaround on completed applications [The GovCon Video Blog and '
                        'GovCon Webinars — RR4nrnBF-q4 @ 00:10:18].'}]},
 {'diagram_id': 'diag-03-justification-ceiling-waterfall',
  'chapter_number': 3,
  'chart_type': 'waterfall',
  'title': 'Scope Waterfall Inside the Service Sole-Source Ceiling',
  'subtitle': 'The cap is a limit on the award, not a budget for the scope',
  'caption': 'Operators who read the ceiling as a budget mis-scope the requirement. The ladder runs '
             "from the entire-life-of-contract service ceiling down through the officer's own "
             'certification authority and the self-performance floor that survives audit.',
  'assumptions_note': 'Bars are expressed in millions of dollars and are illustrative sequencing of '
                      'practitioner-stated ceilings, not a forecast of any single award. Service '
                      'ceiling: four million dollars or less for the entire life of the contract '
                      '[TargetGov — iCS9Hah2kww @ 00:05:45]. Officer certification level: not '
                      'exceeding $900,000 [Contracting with Chris — mQu3DQ9cpRM @ 00:03:30].',
  'note': 'Gloria Larkin states the entire contract value must be four million dollars or less, '
          'whether a one-year or multi-year award [TargetGov — iCS9Hah2kww @ 00:05:45]. Marvin Heymann '
          'warns 99 percent of the time everything is going to be done through full and open '
          'competition so one percent of the time things are done through sole source procurements '
          '[Marvin Heymann — _ERwqQDu6lY @ 00:08:54]. [GovContract Insights — ByjwMqILvxI @ 00:01:36]',
  'bars': [{'label': 'Service sole-source ceiling, entire life of contract',
            'value': 4.0,
            'display': 'four million dollars or less',
            'kind': 'total'},
           {'label': 'Officer certification approval level',
            'value': -0.9,
            'display': 'not exceeding $900,000',
            'kind': 'deduction'},
           {'label': 'Price language stripped from the exclusivity argument',
            'value': -0.5,
            'display': 'price out of the file',
            'kind': 'deduction'},
           {'label': 'Best-capability and only-qualified-source language deleted',
            'value': -0.4,
            'display': 'competitive-only findings removed',
            'kind': 'deduction'},
           {'label': 'Market research documented without cherry-picking',
            'value': -0.3,
            'display': 'research section documented',
            'kind': 'deduction'},
           {'label': 'Defensible scope left inside the ceiling',
            'value': 1.9,
            'display': 'scope priced to the work',
            'kind': 'result'}]},
 {'diagram_id': 'diag-04-direct-award-cycle-bars',
  'chapter_number': 2,
  'chart_type': 'horizontal_bars',
  'title': 'Direct-Award Cycle Time and Concentration Ranges',
  'subtitle': 'What practitioners actually clock from first contact to signature',
  'caption': 'Direct-award hunters plan against ranges, not averages. Cycle time, fourth-quarter '
             'concentration, and follow-up cadence are the three variables operators can control or '
             'anticipate.',
  'assumptions_note': 'Bars mix month counts and practitioner-stated percentage shares and are plotted '
                      'on indexed scales for comparison only. Cycle time: around three months on '
                      'average, four to six weeks on the short side, five to six months on the longer '
                      'side [NSBGCA — O5p0p3NuRL8 @ 00:08:09]. Quarter concentration: right around 49 '
                      '50 percent of the dollars and 67 percent of the contracts [Neil McDonnell — '
                      'RYrRamcMRjg @ 00:00:28].',
  'unit': 'Practitioner-stated months, shares, and counts',
  'note': 'Neil McDonnell sizes the pool at 8.6 billion in FY22 8(a) sole source obligations [Neil '
          'McDonnell — 9A2ReqbZnMA @ 00:08:44], and his client closed about a four million dollar '
          'direct award in roughly two and a half months working details with one officer [Neil '
          'McDonnell — ZeB7Ge_YfaE @ 00:06:15]. [NCAIED — BUP3TOkM5b8 @ 00:13:38]',
  'bars': [{'label': 'Full direct-award cycle, practitioner range in months',
            'min': 1,
            'max': 6,
            'typical': 3,
            'display': 'around three months on average, four to six weeks on the short side, five to '
                       'six months on the longer side [NSBGCA — O5p0p3NuRL8 @ 00:08:09]'},
           {'label': 'Single-officer close observed by McDonnell, in months',
            'min': 2,
            'max': 3,
            'typical': 3,
            'display': 'roughly two and a half months start to finish [Neil McDonnell — ZeB7Ge_YfaE @ '
                       '00:06:15]'},
           {'label': 'Fourth-quarter share of dollars direct awarded',
            'min': 49,
            'max': 50,
            'typical': 49,
            'display': 'right around 49 50 percent of the dollars [Neil McDonnell — RYrRamcMRjg @ '
                       '00:00:28]'},
           {'label': 'Fourth-quarter share of direct-award contracts',
            'min': 67,
            'max': 67,
            'typical': 67,
            'display': '67 percent of the contracts [Neil McDonnell — RYrRamcMRjg @ 00:00:28]'},
           {'label': 'FY23 sole-source contract count indexed in hundreds',
            'min': 55,
            'max': 56,
            'typical': 55,
            'display': '5,528 sole-source contracts [Neil McDonnell — x4s1P2aCtLA @ 00:01:08]'}]},
 {'diagram_id': 'diag-05-buy-indian-decision-gates',
  'chapter_number': 5,
  'chart_type': 'decision_tree',
  'title': 'Buy Indian Preference Gates Before You Accept Full and Open',
  'subtitle': 'Representation, deviation paper, rebate eligibility, then partner pipeline',
  'caption': 'The Buy Indian lane turns on documentation. Confirm the enterprise representation, '
             'demand the deviation memo, verify the rebate clause before pitching it, and screen the '
             "teaming partner's pipeline before signing anything.",
  'assumptions_note': 'Gates are an editorial reading of practitioner testimony and are not legal '
                      'advice. Ownership test: requiring only 51% Indian ownership and 51% of '
                      'earnings, with no timeline and no dollar limits on the procurement [Four Winds '
                      'Diversified Project — kD_9Hh1hsu8 @ 00:26:47]. Rebate floor: at least five '
                      'hundred thousand dollars on that subcontract [NCAIED — BUP3TOkM5b8 @ 00:07:19].',
  'note': 'Kay Bills states there is no timeline, you never expire your eligibility like other '
          "set-asides, and there's no dollar limits on the procurement [Four Winds Diversified Project "
          '— kD_9Hh1hsu8 @ 00:26:47]. She also filed a FOIA and found the deviation document does not '
          'exist yet [Four Winds Diversified Project — kD_9Hh1hsu8 @ 00:38:12].',
  'nodes': [{'gate': 'G1',
             'question': 'Does the enterprise clear the representation test of 51% Indian ownership '
                         'and 51% of earnings?',
             'pass_next': 'Proceed to G2 and treat eligibility as non-expiring with no dollar limits '
                          'on the procurement [Four Winds Diversified Project — kD_9Hh1hsu8 @ '
                          '00:26:47].',
             'fail_action': "Stop. A partner cannot lend you an identity you don't possess [Verdict "
                            'Pursuit Intelligence — JLALxC8Q2IA @ 00:00:55].'},
            {'gate': 'G2',
             'question': 'Is the deviation from Buy Indian actually documented for this solicitation?',
             'pass_next': 'Accept the posted path and move to G3 on rebate and teaming structure.',
             'fail_action': 'File the FOIA on the missing deviation memo rather than funding a '
                            "protest, since if they don't go Buy Indian they have to tell us why, and "
                            "it's free to do [Four Winds Diversified Project — kD_9Hh1hsu8 @ "
                            '01:13:46].'},
            {'gate': 'G3',
             'question': 'Is the subcontract at least five hundred thousand dollars with the rebate '
                         'clause in the contract?',
             'pass_next': 'Pitch the prime on five percent back in a rebate, noting the rebate goes to '
                          'the prime and not the sub [NCAIED — BUP3TOkM5b8 @ 00:07:19].',
             'fail_action': 'Verify DFARS 252.226-7001 is in the contract before pitching the rebate '
                            '[NCAIED — BUP3TOkM5b8 @ 00:11:02].'},
            {'gate': 'G4',
             'question': 'Does the teaming partner bring a real pipeline rather than an open hand?',
             'pass_next': 'Bring a specific opportunity and value proposition instead of a status '
                          'pitch [Eric Coffie — qH5zM9-djdM @ 00:27:57].',
             'fail_action': 'Walk away. LeJeune reports firms taking a 100 phone calls a month from '
                            'people with their hand out, no opportunities, no clients and no business '
                            'development strategy [Michael LeJeune — VUfq3PcGJug @ 00:09:34].'}]},
 {'diagram_id': 'diag-06-dfars-clause-desk-architecture',
  'chapter_number': 11,
  'chart_type': 'org_architecture',
  'title': 'The Clause Desk: Who Reads DFARS Before You Price',
  'subtitle': 'Clause text, not the opportunity notice, decides whether a price survives',
  'caption': 'Defense work needs a named owner for clause currency, domestic-content math, acceptance '
             'evidence, and compliance substance. Four spokes around one clause desk keep version '
             'differences from eating the margin.',
  'assumptions_note': 'Headcount and spoke roles are an editorial structure, not a staffing benchmark. '
                      'Quantified anchors are practitioner-stated only: components must exceed 65% '
                      'currently, increasing to 75% in calendar year 2029 [How To Sell To & Win '
                      'Federal Government Contracts — bjNt3sOWZQs @ 00:07:50], and margins on fixed '
                      'price production are thinner, 8% to 12% [Titan Capital — HgEpGDTB6O4 @ '
                      '00:04:15].',
  'note': 'Carol Wolf reports the class deviations implementing each of the revised DFARS parts were '
          'effective February 1st of this year [Public Contracting Institute (PCI) — g1YqRPFBK18 @ '
          '00:12:15], and that the Part 240 deviation was already at revision three, dated September '
          '3rd [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:15:22].',
  'center': {'role': 'Clause desk owner',
             'headcount': '1 named reader',
             'focus': 'Identify the exact clause number, title, date, and alternate, because a '
                      'citation copied from an earlier proposal can conceal a version difference [Win '
                      'Government Contracts with GovSuccess — aWfo-lC-lfA @ 00:01:51].'},
  'spokes': [{'role': 'Deviation currency watcher',
              'type': 'Clause research',
              'kpi': 'Zero reliance on stale deviation text; Part 240 moved to revision three, dated '
                     'September 3rd [Public Contracting Institute (PCI) — g1YqRPFBK18 @ 00:15:22].'},
             {'role': 'Domestic-content analyst',
              'type': 'Pricing input',
              'kpi': 'Components must exceed 65% currently, increasing to 75% in calendar year 2029 '
                     '[How To Sell To & Win Federal Government Contracts — bjNt3sOWZQs @ 00:07:50].'},
             {'role': 'Acceptance evidence keeper',
              'type': 'Contract administration',
              'kpi': 'Confirm the acceptance mechanism and the person authorized to use it, since an '
                     'invoice is not proof of acceptance [Win Government Contracts with GovSuccess — '
                     'E1c5Ttk1kg8 @ 00:03:17].'},
             {'role': 'Compliance substance lead',
              'type': 'Security and controls',
              'kpi': 'Build compliance around the NIST 800-171 controls and the CMMC levels, not '
                     'clause numbers, since renumbering is control F, find and replace [Public '
                     'Contracting Institute (PCI) — g1YqRPFBK18 @ 00:59:01].'}]},
 {'diagram_id': 'diag-07-tribal-entity-advantage-stack',
  'chapter_number': 4,
  'chart_type': 'stacked_comparison',
  'title': 'Entity-Owned Advantage Stack Versus the Individual 8(a) Ceiling',
  'subtitle': 'Where the tribal and ANC track separates from the individually owned track',
  'caption': 'Four buckets explain the concentration practitioners describe: the sole-source ceiling '
             'the normal firm lives under, the any-value authority for tribes, the speed advantage, '
             'and the prime-side rebate that makes large contractors hunt tribal subs.',
  'assumptions_note': 'Bucket lows and highs are plotted on mixed practitioner-stated scales (dollars '
                      'in millions, percentage shares, and day counts) and are comparative only. '
                      'Normal firm limits: $4 million for products and services and $6.5 million for '
                      'manufacturing [Mark Ryan — xQVPi7a4yU8 @ 00:01:31]. Tribal authority: agencies '
                      'can make a sole-source award of any value to a tribe [How To Sell To & Win '
                      'Federal Government Contracts — nUpwXLg8p-k @ 00:13:52].',
  'total_range': 'From $4 million for products and services up to a sole-source award of any value to '
                 'a tribe',
  'note': 'Mark Amadeo cites a 2012 GAO study showing tribally owned firms were 6.2% of 8(a) companies '
          'in 2010 yet were allocated nearly a third of all 8(a) federal spending [How To Sell To & '
          'Win Federal Government Contracts — nUpwXLg8p-k @ 00:05:33]. Nicole Borromeo reports almost '
          '75% reduction in procurement time with awards in as short as 30 to 60 days [Commonwealth '
          'North — 3UKtP2saE8U @ 00:46:45].',
  'buckets': [{'label': 'Normal 8(a) firm sole-source ceiling, dollars in millions',
               'low': 4.0,
               'high': 6.5,
               'notes': 'For a normal ADA firm, these limits are $4 million for products and services '
                        'and $6.5 million for manufacturing [Mark Ryan — xQVPi7a4yU8 @ 00:01:31].'},
              {'label': 'Tribal entity sole-source authority',
               'low': 6.5,
               'high': 100.0,
               'notes': "That's not the case for awards to tribal a days, agencies can make a "
                        'sole-source award of any value to a tribe [How To Sell To & Win Federal '
                        'Government Contracts — nUpwXLg8p-k @ 00:13:52].'},
              {'label': 'Award speed advantage, day count',
               'low': 30,
               'high': 60,
               'notes': 'Almost 75% reduction in procurement time, with awards in as short as 30 to 60 '
                        'days [Commonwealth North — 3UKtP2saE8U @ 00:46:45].'},
              {'label': 'Prime-side rebate incentive, percentage points',
               'low': 5,
               'high': 5,
               'notes': 'The prime contractor can get a five percent rebate back from DoD when they '
                        'subcontract to tribally owned businesses [How To Sell To & Win Federal '
                        'Government Contracts — nUpwXLg8p-k @ 00:15:57].'}]},
 {'diagram_id': 'diag-08-naics-capability-roadmap',
  'chapter_number': 12,
  'chart_type': 'timeline_roadmap',
  'title': 'NAICS and Capability Statement Roadmap',
  'subtitle': 'Code discovery, profile accuracy, one-page build, then verified delivery',
  'caption': 'Four phases move an operator from guessing codes to handing a buyer a document that '
             'survives a six-second read and lands a meeting.',
  'assumptions_note': 'Phase labels are editorial sequencing, not a schedule commitment. Quantified '
                      'anchors are practitioner-stated only: 62 percent of the time they got it right '
                      'across under a thousand SAM opportunities [How To Sell To & Win Federal '
                      'Government Contracts — rFjYOgT_cqk @ 00:12:08], about a day or two for these '
                      'changes to take effect [GovKidMethod — Nc2Ph2sY9cA @ 00:04:37], and six seconds '
                      "to capture people's attention [Neil McDonnell — DG853JfwnCs @ 00:13:38].",
  'note': "FedAccess sets the controlling rule: it doesn't matter what you think your Nate's code is, "
          "what matters is what the Contracting officer lists for the Nate's code, and you can't bid "
          "on it if you can't find it [FedAccess — Ddf4SiaNHTc @ 00:00:00] [FedAccess — Ddf4SiaNHTc @ "
          '00:00:44].',
  'weeks': [{'week': 'Phase 1',
             'title': 'Map the code family the buyer actually uses',
             'deliverable': 'Download the Census Bureau NAICS file and map your adjacent, wholesale, '
                            'manufacturing and retail equivalents instead of trusting one code [How To '
                            'Sell To & Win Federal Government Contracts — rFjYOgT_cqk @ 00:38:17].',
             'gate': 'Accept that buyers miscode: 62 percent of the time they got it right across '
                     'under a thousand SAM opportunities [How To Sell To & Win Federal Government '
                     'Contracts — rFjYOgT_cqk @ 00:12:08].'},
            {'week': 'Phase 2',
             'title': 'Update the registration profile cleanly',
             'deliverable': 'Walk the Goods and Services screen, add the secondary code, and complete '
                            'the remaining screens, because otherwise this will not actually get '
                            'updated into your profile [GovKidMethod — iv3whzEl7R8 @ 00:04:22].',
             'gate': 'Confirm the primary NAICS in the box below the list is untouched before you '
                     'delete any secondary code [GovKidMethod — iv3whzEl7R8 @ 00:04:06]; expect about '
                     'a day or two for these changes to take effect [GovKidMethod — Nc2Ph2sY9cA @ '
                     '00:04:37].'},
            {'week': 'Phase 3',
             'title': 'Build the one-page statement for a short read',
             'deliverable': 'A header that lands identity immediately inside the stated six seconds to '
                            "capture people's attention [Neil McDonnell — DG853JfwnCs @ 00:13:38], "
                            'with five NAICS codes rather than 25 [Neil McDonnell — DG853JfwnCs @ '
                            '00:12:40].',
             'gate': "Delete any claim a buyer cannot verify, because if they can't verify the "
                     "information you don't want to put it here [Sylvia Glanton — iJ1C24HE5Rg @ "
                     '00:30:01].'},
            {'week': 'Phase 4',
             'title': 'Deliver with searchable metadata and a receipt',
             'deliverable': 'Stuff File then Properties with keywords so your capability statement '
                            'will come up before your competitors [Neil McDonnell — DG853JfwnCs @ '
                            '00:29:42], sent with a read receipt the recipient clicks to confirm '
                            '[Maryland APEX Accelerator — o6ElzfKrsjY @ 01:33:15].',
             'gate': 'Check that the purchase-card answer on your sheet matches your SAM profile, '
                     'since some say yes on the statement but no in SAM [Maryland APEX Accelerator — '
                     'o6ElzfKrsjY @ 01:52:51].'}]}]
