from __future__ import annotations

CHAPTER_4 = {'id': 'Q4',
 'chapter_id': 'Q4',
 'chapter_number': 4,
 'question_number': 4,
 'slug': 'on-the-bench-electrical-safety-testing-and-troubleshooting',
 'question_prompt': 'How do biomed technicians test, troubleshoot, and verify used equipment before it '
                    'goes back into service?',
 'kicker': 'Q4 / THE BIG MONEY PLAYBOOKS',
 'title': 'On the Bench: Electrical Safety Testing and Troubleshooting',
 'subtitle': 'Fluke ESA620 and ESA700 analyzers, Safe-T Sim, SA 2600 and NFPA 99 testing, verifying '
             'analyzers, defibrillator safety checks, FT10 output verification, power troubleshooting, '
             'calibration basics, mains voltage and leakage tests, and biomed technician training and '
             'daily work',
 'layout_template': 'comparison_matrix',
 'reading_time_minutes': 15,
 'executive_summary': 'Bench practitioners converge on one rule: prove the analyzer and the leads before '
                      'trusting any reading, then run a fixed sequence of mains voltage, protective earth, '
                      'earth leakage, enclosure leakage and applied-part leakage. Better Biomed Channel '
                      'verifies meters against a 1 ohm stud and a 100 microamp stud, while Coryn Janish '
                      "and the SA 2600 walk-through zero leads before every ground test. Josh Herzka's R "
                      'Series defib passed at 129 microamps earth leakage against a 500 microamp limit and '
                      "6.5 microamps single-fault applied-part leakage against 50. Fluke's Jamie Spragus "
                      'pitches 1QA automation that simulated a full safety test in under two minutes. On '
                      'troubleshooting, Better Biomed Channel insists fuse swaps are band-aid fixes, and '
                      'practitioners split between automated standards-driven sequences and following each '
                      "manufacturer's own protocol.",
 'key_metrics': [{'label': 'Defibrillator earth leakage reading',
                  'metric': 'Defibrillator earth leakage reading',
                  'value': '129 microamps measured against a limit of under 500 microamps',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Josh Herzka of ReNew Biomedical measuring an R Series defibrillator under '
                             'normal conditions on the analyzer',
                  'source': 'Better Biomed Channel ([Z56Xw5_JbNs @ 00:06:06])'},
                 {'label': 'Insulation resistance fail threshold',
                  'metric': 'Insulation resistance fail threshold',
                  'value': 'Below 2 megohms fails; 1.5 megohms fails; OL over the 100 megohm range is good',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Fluke ESA620 insulation test run at 250 V or 500 V DC on the device under '
                             'test',
                  'source': 'AbishkarTECH ([rqUE2pFiqUI @ 00:06:20])'},
                 {'label': 'Analyzer current calibration drift',
                  'metric': 'Analyzer current calibration drift',
                  'value': 'Off by 0.5 of a microamp on the 100 microamp stud',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Leakage mode, enclosure or chassis selected, lead connected to the 100 '
                             'microamp verification stud',
                  'source': 'Better Biomed Channel ([HBf8beE8tGc @ 00:01:39])'},
                 {'label': 'Automated full safety test time',
                  'metric': 'Automated full safety test time',
                  'value': 'Full electrical safety simulated in under two minutes',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jamie Spragus demonstrating the Fluke ESA700 series with 1QA onboard '
                             'automation',
                  'source': 'TechNation TV ([x772T1-4M-Q @ 00:37:50])'}],
 'sections': [{'heading': 'The Practitioner Consensus',
               'paragraphs': ['The first thing every bench operator agrees on is that the analyzer and its '
                              'leads get proven before the device under test gets judged. Better Biomed '
                              'Channel clips the ground lead onto the 1 ohm stud on the side of a BC '
                              'meter, selects earth resistance, and expects the number to settle near 1 '
                              'ohm; a high reading means rotating the clamp to break surface oxidation, '
                              "because if the lead is defective the other measurements 'aren't going to "
                              "matter whatsoever' [HBf8beE8tGc @ 00:00:49]. AbishkarTECH zeroes the leads "
                              'on a Fluke ESA620 before protective earth, calling it the offset, and still '
                              'read 0.062 against an expected figure of roughly 0.03 on a unit with a '
                              'ground fault and a loose connection [rqUE2pFiqUI @ 00:02:03]. The SA 2600 '
                              'walk-through zeroes leads for the same reason, since the leads carry '
                              'inherent resistance, then clips to the grounding lug [6JXtlTgXvKo @ '
                              '00:01:40]. Coryn Janish runs ground resistance only after the lead is '
                              'zeroed, repeating it with the machine off and on in both normal and reverse '
                              'polarity [kAjv16M8WpI @ 00:00:53]. Lead integrity is the gate in front of '
                              'every other number on the bench, whichever brand of analyzer is in hand.',
                              'Practitioners also agree on the order of attack. Coryn Janish opens with '
                              'the mains voltage test and records the value, then ground resistance, then '
                              'earth leakage in normal polarity with the machine on, then chassis leakage '
                              'with the ground open and closed [kAjv16M8WpI @ 00:00:29]. Biomedical '
                              'Engineers TV frames the same ladder against IEC 60601, AAMI and NFPA 99: '
                              'protective earth applies to Class I equipment only and should not normally '
                              'exceed 0.2 ohms, earth leakage runs in normal polarity and normal '
                              'condition, enclosure leakage runs in both polarities and applies to Class 1 '
                              'and Class 2, and patient leakage on CF parts is measured per applied part '
                              '[ko-zuQ3-hHY @ 00:03:49]. Biomed Plus loads the Safe-T Sim in NFPA 99 2012 '
                              'applied-parts mode and the first test up is ground resistance, with a '
                              'pop-up telling the tech when to apply power for the next round [8Heo1FlDlts '
                              '@ 00:00:52]. Josh Herzka of ReNew Biomedical runs a defibrillator through '
                              'the same staircase, from cord resistance to earth leakage, enclosure with '
                              'open earth, applied parts and mains on applied parts [Z56Xw5_JbNs @ '
                              '00:06:06]. Whether the analyzer is a Fluke, a BC or a Safe-T Sim, the '
                              'sequence holds: ground first, leakage second, patient connections last.',
                              'The third point of agreement is that the device class dictates how hard the '
                              'bench pushes. Biomedical Engineers TV ranks Type B as the least stringent, '
                              'Type BF as less stringent than CF, and Type CF, built for direct conductive '
                              'contact with the heart, as the most stringent; Type B applied parts may be '
                              'connected to earth while BF and CF parts float and must be separated from '
                              "earth, and the channel's closing advice is that every manufacturer has "
                              'their own protocols [wgffreMAiWI @ 00:01:44]. ATHEENAPANDIAN BIOMEDICAL '
                              'INDUSTRY explains the stakes from the clinical side: doctors trust the '
                              'display, and a miscalibrated device can push patients into unnecessary ICU '
                              'admissions [-ZSbkKuzbMc @ 00:08:18]. MedDeviceEngineerX works straight from '
                              'the Valab FT10 service manual and closes every run with serial numbers, '
                              'signatures, calibration references and a dated label [bLqvmql3QHs @ '
                              "00:05:01]. The Army's maintenance doctrine, filmed by PublicResourceOrg, "
                              'puts electrical safety due dates into the same maintenance control system '
                              'that tracks money spent and preventive maintenance across inventories of up '
                              'to 20,000 items [ricZLyY1F1M @ 00:14:01]. Across hospital, field and '
                              'military shops, the baseline prerequisite is identical: know the '
                              "classification, follow the maker's procedure, and leave a paper trail on "
                              'every unit.'],
               'table': {'caption': 'Baseline bench rules multiple practitioners agree on before signing '
                                    'off a device',
                         'headers': ['Consensus Point',
                                     'What The Practitioner Does',
                                     'Why It Matters On The Bench',
                                     'Expert Source'],
                         'rows': [['Verify the analyzer against known reference studs first',
                                   'Clip to the 1 ohm stud, select earth resistance, expect near 1 ohm',
                                   "A defective lead means other measurements aren't going to matter "
                                   'whatsoever',
                                   'Better Biomed Channel ([HBf8beE8tGc @ 00:00:32])'],
                                  ['Zero the test leads before every protective earth test',
                                   'Null the lead resistance first so the offset is removed from readings',
                                   'Read 0.062 against an expected roughly 0.03 on a faulted unit',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:02:03])'],
                                  ['Run mains voltage before any ground or leakage test',
                                   'Record the mains value, then ground resistance off and on, both '
                                   'polarities',
                                   'Sets the supply baseline before chassis leakage with ground open and '
                                   'closed',
                                   'Coryn Janish ([kAjv16M8WpI @ 00:00:29])'],
                                  ['Protective earth testing applies to Class I equipment only',
                                   'Run the protective earth resistance test on Class I equipment and '
                                   'record it',
                                   'The reading should not normally exceed 0.2 ohms on that test',
                                   'Biomedical Engineers TV ([ko-zuQ3-hHY @ 00:03:49])'],
                                  ['Applied-part type dictates how strict the leakage limits get',
                                   'Classify applied parts as Type B, BF or CF before testing begins',
                                   'CF covers direct conductive contact with the heart and is most '
                                   'stringent',
                                   'Biomedical Engineers TV ([wgffreMAiWI @ 00:02:04])'],
                                  ['Use a medical grade power cord marked with the green dot',
                                   'Check for the green dot and a snug IEC connector fit first',
                                   'Medical grade cord is the starting condition before the NFPA 99 '
                                   'sequence runs',
                                   'Better Biomed Channel ([6JXtlTgXvKo @ 00:00:45])'],
                                  ['Document every result and label the unit with a date',
                                   'Record serial numbers, signatures, calibration references and apply a '
                                   'dated label',
                                   'Ties each unit to calibrated test equipment and a traceable signed '
                                   'record',
                                   'MedDeviceEngineerX  | Isiah ([bLqvmql3QHs @ 00:05:01])']]}},
              {'heading': 'Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['Meter verification is a two-stud drill. Better Biomed Channel selects '
                              'leakage mode, picks enclosure or chassis, and connects to the 100 microamp '
                              'stud to check current calibration; their unit came back off by 0.5 of a '
                              'microamp [HBf8beE8tGc @ 00:01:39]. For any analyzer without studs, the same '
                              'channel connects to the ground port, sometimes using a fastener, selects '
                              'earth resistance, expects a super low reading, zeroes the leads until an '
                              'asterisk confirms, and looks for a low and steady measurement [HBf8beE8tGc '
                              '@ 00:02:16]. On the Fluke ESA620, AbishkarTECH reads the mains triangle '
                              'first: live-to-neutral at 225 was correct, but live-to-earth read 53 where '
                              'it should match, and neutral-to-earth read 32 where it should be less than '
                              'five, which flagged a no-ground fault before any device testing '
                              '[rqUE2pFiqUI @ 00:00:44]. Insulation resistance runs at 250 V or 500 V DC; '
                              '250 volts every machine can pass, 500 V tests tolerance to fluctuation, OL '
                              'means over the 100 megohm range and is good, below 2 megohms is a fail, and '
                              'a 1.5 megohm reading fails. Before hitting unfamiliar equipment with 500 V, '
                              "the advice is to check the manual or call the manufacturer's engineer, and "
                              'keep hands off while the indicator is red [rqUE2pFiqUI @ 00:06:20].',
                              "Josh Herzka's defibrillator run on an R Series delivers a full set of bench "
                              'numbers. Paddle-well terminals measured 2 ohms on a multimeter, and Herzka '
                              "says they usually don't go past 0.5; the analyzer sat on a grounded circuit "
                              'set to the IEC and ES60601-1 standard, with an alligator lead on the '
                              'grounding lug, a hospital-grade green dot cord in the DUT port, and a '
                              'OneStep cable into the ECG and MFC ports on RA, LA and LL [Z56Xw5_JbNs @ '
                              '00:01:39]. Cord resistance read 0.15 against a sub-500 milliohm limit, '
                              'earth leakage hit 129 microamps against 500, and enclosure leakage with '
                              'open earth read 129.8 [Z56Xw5_JbNs @ 00:06:06]. Applied parts in normal '
                              "condition read '02' microamps against a 10 microamp limit, and Herzka's "
                              'rule is that anything below one microamp is an immediate pass; open earth '
                              'read 6.5 against a 50 microamp single-fault limit, and mains on applied '
                              'parts read 15.2 normal and 15.6 reversed against 50, because the A/D board '
                              'has to filter that excess current [Z56Xw5_JbNs @ 00:07:41]. Better Biomed '
                              "Channel's SA 2600 run adds a 30 second timer so heaters and motors come up "
                              'before current is read, landing at 0.25 A, then measures leakage with the '
                              'device on and off [6JXtlTgXvKo @ 00:03:29].',
                              'When a unit fails or arrives dead, Better Biomed Channel maps the power '
                              'path that covers 90 plus percent of medical equipment: AC in, fuses in the '
                              'IEC input module or a panel holder, an EMI filter that may be a silver box, '
                              'a mains switch that cuts both line and neutral, then a DC supply feeding a '
                              '5 to 3 VDC control rail and a 12 to 24 V operating rail for motors and '
                              'heaters [7JgSRU2VyXE @ 00:05:07]. The no-power drill runs outlet and cord '
                              'first, because hospitals often pop circuit breakers, then EMI filter access '
                              'points, DC supply input, supply outputs against the label, battery '
                              'depletion, including some devices that run 100 percent off the battery, and '
                              'fuses last [7JgSRU2VyXE @ 00:05:45]. ATHEENAPANDIAN BIOMEDICAL INDUSTRY '
                              'runs a parallel order for electronics: SMPS, then processor, then display, '
                              "then sensor [-ZSbkKuzbMc @ 00:27:02]. On throughput, Fluke's Jamie Spragus "
                              'says the ESA700 series has about a two-hour battery and a roughly 30-second '
                              'boot, 75 foot leads for imaging suites, sticker printing, an open API into '
                              'the CMMS, and 1QA plans at 5 procedures on Basic or unlimited on Complete, '
                              'and claims a full electrical safety simulated in under two minutes '
                              '[x772T1-4M-Q @ 00:37:50].'],
               'table': {'caption': 'Exact readings, settings and pass rules reported on the bench',
                         'headers': ['Test Or Step',
                                     'Reading Or Setting Reported',
                                     'Limit Or Pass Rule',
                                     'Expert Source'],
                         'rows': [['Analyzer current calibration on the 100 microamp stud',
                                   'Leakage mode, enclosure or chassis, came back off by 0.5 microamp',
                                   'Confirms current calibration before any device under test is judged',
                                   'Better Biomed Channel ([HBf8beE8tGc @ 00:01:39])'],
                                  ['Mains voltage check on the Fluke ESA620 analyzer',
                                   'Live-to-neutral 225, live-to-earth 53, neutral-to-earth 32 on faulted '
                                   'supply',
                                   'Live-to-earth should match live-to-neutral; neutral-to-earth stays '
                                   'under five',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:00:44])'],
                                  ['Insulation resistance run at 250 V or 500 V DC',
                                   'OL means over the 100 megohm range, which counts as good',
                                   'Below 2 megohms is a fail, and 1.5 megohms fails outright',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:06:20])'],
                                  ['Defibrillator cord resistance and earth leakage on R Series',
                                   'Cord read 0.15 and earth leakage read 129 microamps normal condition',
                                   'Cord under 500 milliohms and earth leakage under 500 microamps passes',
                                   'Better Biomed Channel ([Z56Xw5_JbNs @ 00:06:06])'],
                                  ['Defibrillator applied parts under single fault open earth',
                                   'Measured 6.5 microamps; normal condition reading came in at 02 '
                                   'microamps',
                                   '50 microamp single-fault limit; below one microamp is an immediate '
                                   'pass',
                                   'Better Biomed Channel ([Z56Xw5_JbNs @ 00:07:57])'],
                                  ['Electrosurgical FT10 RF output and grounding verification checks',
                                   'RF output checked at 30, 100 and 300 W set points',
                                   'Stay within 10 percent of set point; ground under 0.2 ohms',
                                   'MedDeviceEngineerX  | Isiah ([bLqvmql3QHs @ 00:03:35])'],
                                  ['SA 2600 warm-up timer before reading the current draw',
                                   'Timer set to 30 seconds, current draw read 0.25 A',
                                   'Gives heating elements and motors time to start before measurement',
                                   'Better Biomed Channel ([6JXtlTgXvKo @ 00:03:29])']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Small bench habits that keep readings honest',
                           'body': 'Field-tested moves the practitioners use to avoid chasing false fails '
                                   'and to move units through the bench faster.',
                           'items': ['If earth resistance on the 1 ohm stud reads high, rotate the clamp '
                                     'to break oxidation; all metals oxidize at the surface layer and the '
                                     'reading should stabilize close to 1 ohm [Better Biomed Channel — '
                                     'HBf8beE8tGc @ 00:00:49].',
                                     'Flex the power cord at both ends while the ground resistance reading '
                                     'is live on the SA 2600 [Better Biomed Channel — 6JXtlTgXvKo @ '
                                     '00:02:32].',
                                     'Any USB or wireless barcode scanner works with the ESA700; Spragus '
                                     'uses a Netum C750 and says to number your scanners if you own '
                                     'several units [TechNation TV — x772T1-4M-Q @ 00:39:28].',
                                     "Cross-check current draw against the manufacturer's rating; the "
                                     'ESA620 read 0.2 A at idle and may read higher under load '
                                     '[AbishkarTECH — rqUE2pFiqUI @ 00:04:56].']},
               'sop_steps': [{'step': 1,
                              'title': 'Prove the analyzer and leads',
                              'action': 'Connect to the 1 ohm stud on earth resistance, then the 100 '
                                        'microamp stud on enclosure leakage.',
                              'detail': 'Earth resistance should stabilize near 1 ohm and current should '
                                        'land on the 100 microamp reference; on meters without studs, use '
                                        'the ground port, zero the leads until the asterisk confirms, and '
                                        'expect a low and steady reading [Better Biomed Channel — '
                                        'HBf8beE8tGc @ 00:00:32].'},
                             {'step': 2,
                              'title': 'Prep the cord and connections',
                              'action': 'Confirm the green dot medical grade cord and snug IEC fit, then '
                                        'clip the alligator lead to the grounding lug.',
                              'detail': 'Herzka runs the analyzer on a grounded circuit, alligator lead on '
                                        'the grounding lug, hospital-grade green dot cord into the DUT '
                                        'port [Better Biomed Channel — Z56Xw5_JbNs @ 00:03:39].'},
                             {'step': 3,
                              'title': 'Run ground and leakage in sequence',
                              'action': 'Mains voltage, ground resistance off and on in both polarities, '
                                        'earth leakage, then chassis leakage with ground open and closed.',
                              'detail': 'Coryn Janish zeroes the lead, repeats ground resistance with the '
                                        'machine off and on in normal and reverse polarity, then moves to '
                                        'earth and chassis leakage [Coryn Janish — kAjv16M8WpI @ '
                                        '00:00:53].'},
                             {'step': 4,
                              'title': 'Test applied parts, then record and label',
                              'action': 'Run applied parts normal, open earth and mains on applied parts '
                                        'in both polarities, then document and label.',
                              'detail': 'Mains on applied parts read 15.2 normal against a 50 microamp '
                                        'limit [Better Biomed Channel — Z56Xw5_JbNs @ 00:08:46]; close '
                                        'with serial numbers, signatures, calibration references and a '
                                        'dated label [MedDeviceEngineerX  | Isiah — bLqvmql3QHs @ '
                                        '00:05:01].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split on the bench is how hard to stress the insulation. '
                              'AbishkarTECH runs insulation resistance on the Fluke ESA620 at a chosen 250 '
                              'V or 500 V DC. The argument is that 250 V is the voltage every machine can '
                              'pass, while 500 V tests how the unit tolerates fluctuation. On that bench, '
                              'OL above the 100 megohm range is good, and anything below 2 megohms fails, '
                              'including a 1.5 megohm reading [rqUE2pFiqUI @ 00:06:20]. Biomedical '
                              'Engineers TV pulls back on high-voltage stress and classes dielectric work '
                              'as type tests, not routine tests [ko-zuQ3-hHY @ 00:04:31]. Ground limits '
                              'also drift by speaker. Biomedical Engineers TV says protective earth '
                              'applies to Class I only and should not normally exceed 0.2 ohms '
                              '[ko-zuQ3-hHY @ 00:03:49]. Isiah holds the FT10 electrosurgical generator to '
                              'under 0.2 ohms [bLqvmql3QHs @ 00:04:41]. Josh Herzka of ReNew Biomedical '
                              'grades the defibrillator cord against a looser 500 milliohm ceiling and '
                              'logs 0.15 [Z56Xw5_JbNs @ 00:05:11]. AbishkarTECH expected roughly 0.03 and '
                              'flagged 0.062 as a problem tied to a loose connection [rqUE2pFiqUI @ '
                              '00:02:03]. The number a unit fails against depends on which standard and '
                              'which manufacturer procedure is loaded. Biomedical Engineers TV states the '
                              'rule directly: every manufacturer has their own protocols.',
                              'Speed versus hand control is the second fork. Jamie Spragus of Fluke '
                              'pitches the ESA715 with 1QA onboard automation, a roughly 30-second boot '
                              'and about two hours of battery, then simulates a full electrical safety in '
                              'under two minutes [x772T1-4M-Q @ 00:37:50]. The lineup splits by standard. '
                              'The 710 runs NFPA 99 with 1QA, the 712 runs 62353 and 60601 without it, and '
                              'the 715 covers all. Spragus pitches the line against a poll where 36% named '
                              'workload as their biggest challenge [x772T1-4M-Q @ 00:10:06]. James of Proc '
                              'Technologies runs the Safe-T Sim in auto mode under NFPA 99 2012 '
                              'applied-parts mode. A pop-up signals when to apply power, a green LED marks '
                              'a pass, and a failure stops the run with a red alarm [8Heo1FlDlts @ '
                              '00:01:20]. Coryn Janish teaches the manual sequence instead and records '
                              'each value by hand: mains voltage, then zeroed ground resistance with the '
                              'device off and on in normal and reverse polarity, then earth leakage, then '
                              'chassis leakage with ground open and closed [kAjv16M8WpI @ 00:00:53]. '
                              'Better Biomed Channel splits the difference on the SA 2600. The run goes '
                              'Fixed, then NFPA 99 generic, with a 30-second timer so heaters and motors '
                              'start before the 0.25 A current read [6JXtlTgXvKo @ 00:03:29].',
                              'Repair depth and credentials split the field too. Dave The Biomed is a '
                              'diagnostic imaging engineer whose x-ray detectors cost probably as much as '
                              'a new car. That work is rarely component-level and is more so assemblies, '
                              'with exceptions [0O9pt3qlw7E @ 00:02:45]. ATHEENAPANDIAN BIOMEDICAL '
                              'INDUSTRY teaches deeper board-level troubleshooting in a fixed order: SMPS, '
                              'then processor, then display, then sensor. Electronic parts get checked '
                              "before mechanical ones [-ZSbkKuzbMc @ 00:27:02]. Better Biomed Channel's "
                              'no-power workflow runs outlet and cord, EMI filter, DC supply input and '
                              'outputs against the label, and battery depletion, and it leaves fuses last '
                              '[7JgSRU2VyXE @ 00:05:45]. On credentials, the TechNation TV hosts split '
                              'openly. Dave Scott argues the CABT should be a minimum requirement and a '
                              'pre-employment screen. Brian Wilson counters that certification is up to '
                              'the individual, yet still predicts licensing and points to states that '
                              'already require radiology licenses [B0yNPMYGzqM @ 00:56:23]. The CABT is an '
                              'online-proctored exam that costs $200 for AAMI members and $250 for '
                              'non-members. It has 100 questions with a pass mark of 75, closed book, '
                              'simple calculator only. The certification is valid five years and is not '
                              'renewable, so holders must retest to keep it [B0yNPMYGzqM @ 00:19:38].'],
               'table': {'caption': 'Bench Playbook Splits: Who Runs It Which Way',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Insulation resistance test voltage selection',
                                   'Run 250 V DC by default because every machine can pass it',
                                   'Apply 500 V DC for fluctuation tolerance only after checking the '
                                   'manual or manufacturer engineer',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:06:20])'],
                                  ['High-voltage dielectric strength on the bench',
                                   'Treat dielectric strength as a type test, not a routine bench test',
                                   'Keep routine work to protective earth, earth, enclosure and patient '
                                   'leakage checks',
                                   'Biomedical Engineers TV ([ko-zuQ3-hHY @ 00:04:31])'],
                                  ['Ground resistance pass limit applied to the unit',
                                   'Hold protective earth under 0.2 ohms on Class I gear and FT10 '
                                   'generators',
                                   'Grade the defib cord against a 500 milliohm ceiling with a logged 0.15 '
                                   'reading',
                                   'MedDeviceEngineerX  | Isiah ([bLqvmql3QHs @ 00:04:41]); Better Biomed '
                                   'Channel ([Z56Xw5_JbNs @ 00:05:11])'],
                                  ['Automated versus manual electrical safety execution',
                                   'ESA715 with 1QA automation simulated a full electrical safety in under '
                                   'two minutes',
                                   'Manual sequence of mains, zeroed ground, earth leakage, then chassis '
                                   'leakage open and closed',
                                   'TechNation TV ([x772T1-4M-Q @ 00:37:50]); Coryn Janish ([kAjv16M8WpI @ '
                                   '00:00:53])'],
                                  ['How deep the repair goes on failed units',
                                   'Swap assemblies, because component-level work is rare apart from '
                                   'occasional exceptions',
                                   'Troubleshoot boards in order of SMPS, processor, display, then sensor',
                                   'Dave The Biomed ([0O9pt3qlw7E @ 00:02:45]); ATHEENAPANDIAN BIOMEDICAL '
                                   'INDUSTRY ([-ZSbkKuzbMc @ 00:27:02])'],
                                  ['Entry certification as a hiring requirement',
                                   'Dave Scott makes CABT a minimum requirement and a pre-employment '
                                   'screen',
                                   'Brian Wilson leaves certification up to the individual but predicts '
                                   'licensing is coming',
                                   'TechNation TV ([B0yNPMYGzqM @ 00:56:23])'],
                                  ['ECG and rhythm simulation during safety runs',
                                   'Use ESA620 ECG simulation on 10 to 12 leads as a reference, not 100%',
                                   'ESA700 offers no tachycardia or bradycardia simulation, so move to '
                                   'ProSim for that',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:05:19]); TechNation TV ([x772T1-4M-Q @ '
                                   '00:39:28])']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The first trap is trusting the analyzer before proving it. Better Biomed '
                              'Channel warns that if the lead is defective, every other measurement '
                              "doesn't matter whatsoever. The check is to clip to the 1 ohm stud, select "
                              'earth resistance, and expect a reading that stabilizes near 1 ohm. All '
                              'metals oxidize at the surface layer, so a high reading means rotating the '
                              'clamp to break through [HBf8beE8tGc @ 00:00:49]. The current side gets '
                              'verified on the 100 microamp stud in enclosure leakage mode, where the '
                              'result came in off by 0.5 of a microamp [HBf8beE8tGc @ 00:01:39]. '
                              'AbishkarTECH shows what a bad supply looks like on screen: a no-ground '
                              'fault. Live-to-neutral read a correct 225, but live-to-earth read 53 when '
                              'it should have matched, and neutral-to-earth read 32 against an expected '
                              'figure under five [rqUE2pFiqUI @ 00:00:44]. That same ground fault and a '
                              'loose connection pushed protective earth to 0.062 against roughly 0.03, '
                              'even after the leads were zeroed [rqUE2pFiqUI @ 00:02:03]. Better Biomed '
                              'Channel zeros leads on the SA 2600 because leads carry inherent resistance, '
                              'then flexes the cord at both ends during the ground read [6JXtlTgXvKo @ '
                              '00:01:40]. Skipping lead and supply verification puts every downstream pass '
                              'or fail in doubt.',
                              'Power faults burn the most bench time when the tech grabs the obvious fix. '
                              "Better Biomed Channel's beginner troubleshooting run says it bluntly: a "
                              'band-aid fix always comes back, and that includes replacing fuses, because '
                              'a replaced fuse will pop again [7JgSRU2VyXE @ 00:08:14]. The same speaker '
                              'guarantees that a device that pops a fuse has bigger problems, which is why '
                              'fuses sit last in the no-power workflow [7JgSRU2VyXE @ 00:07:52]. The '
                              'cheaper misses come first. Hospitals often pop circuit breakers, so outlet '
                              'and cord get checked before the case comes open. On devices that run 100% '
                              'off the battery, a fully depleted battery can pass for a dead supply '
                              '[7JgSRU2VyXE @ 00:07:17]. Current draw also shifts under load. AbishkarTECH '
                              'read 0.2 A at idle and warns the draw may read higher under load, so '
                              "consumption is cross-checked against the manufacturer's rating [rqUE2pFiqUI "
                              '@ 00:04:56]. Better Biomed Channel sets a 30-second timer on the SA 2600 to '
                              'give heating elements and motors time to come up before the current read '
                              '[6JXtlTgXvKo @ 00:02:52]. Battery operation is its own trap. Jamie Spragus '
                              "notes that most safety tests can't run on battery, even though the ESA700 "
                              'analyzer itself runs about two hours on one [x772T1-4M-Q @ 00:39:28].',
                              'Out-of-tolerance readings carry clinical and money stakes. ATHEENAPANDIAN '
                              'BIOMEDICAL INDUSTRY warns that miscalibration causes serious harm because '
                              'doctors trust the display, which can lead to unnecessary ICU admissions '
                              '[-ZSbkKuzbMc @ 00:08:18]. The rule is that no approximation is given when '
                              'calibrating a device [-ZSbkKuzbMc @ 00:30:52]. An oxygen concentrator in '
                              'the same demo dropped to 41% under poor ventilation, well below the 73% '
                              'red-alarm line. The yellow threshold was stated as 85% in one pass and 82% '
                              "in another [-ZSbkKuzbMc @ 01:25:02]. Isiah's FT10 procedure is unforgiving. "
                              'Persistent alarms at boot halt testing, and RF output at 30, 100 and 300 W '
                              'must stay within 10% of the set point. If a reading falls outside '
                              'tolerance, recalibration or service intervention is required [bLqvmql3QHs @ '
                              "00:05:42]. Tooling has its own ceilings. Spragus's 1QA Basic plan allows "
                              'only 5 procedures while Complete is unlimited, and every procedure carries '
                              'a single standard [x772T1-4M-Q @ 00:34:15]. The credential path has a fee '
                              'trap too. On the online-proctored CABT, leaving the area means termination '
                              'and forfeited fees, and most other violations get one warning before '
                              'termination [B0yNPMYGzqM @ 00:14:35].'],
               'table': {'caption': 'Bench Failure Modes Reported Firsthand',
                         'headers': ['Failure Mode',
                                     'What Went Wrong',
                                     'Field Fix Reported',
                                     'Expert Source'],
                         'rows': [['Defective or oxidized analyzer test lead',
                                   'A bad lead makes every other measurement worthless whatsoever',
                                   'Verify on the 1 ohm stud and rotate the clamp to break oxidation',
                                   'Better Biomed Channel ([HBf8beE8tGc @ 00:00:49])'],
                                  ['No-ground supply fault at the outlet',
                                   'Live-to-earth read 53 and neutral-to-earth read 32 instead of under '
                                   'five',
                                   'Treat it as a ground fault before trusting any protective earth '
                                   'reading',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:00:44])'],
                                  ['Fuse swap used as the whole repair',
                                   'The replaced fuse pops again because the device has bigger problems',
                                   'Check fuses last, after cord, EMI filter, DC supply and battery',
                                   'Better Biomed Channel ([7JgSRU2VyXE @ 00:08:14])'],
                                  ['Insulation over-stress on unfamiliar equipment',
                                   '500 V DC applied to equipment of unknown tolerance on the bench',
                                   'Check the manual or manufacturer engineer and never touch while the '
                                   'indicator is red',
                                   'AbishkarTECH ([rqUE2pFiqUI @ 00:06:20])'],
                                  ['Mains on applied parts test hazard',
                                   'Mains voltage on applied parts leaves a live shock hazard during '
                                   'testing',
                                   'Run with great care; the ReNew defib read 15.2 and 15.6 microamps '
                                   'against a 50 limit',
                                   'Biomedical Engineers TV ([ko-zuQ3-hHY @ 00:07:00]); Better Biomed '
                                   'Channel ([Z56Xw5_JbNs @ 00:08:46])'],
                                  ['Patient leakage data overload on the bench',
                                   'Measuring every combination yields an exceedingly large amount of '
                                   'questionable data',
                                   'Measure CF patient leakage per applied part as the test specifies',
                                   'Biomedical Engineers TV ([ko-zuQ3-hHY @ 00:06:38])'],
                                  ['Persistent boot alarms on the FT10 generator',
                                   'Diagnostics fail to complete and alarms persist before output checks',
                                   'Halt testing; out-of-tolerance readings require recalibration or '
                                   'service intervention',
                                   'MedDeviceEngineerX  | Isiah ([bLqvmql3QHs @ 00:02:52])']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Bench Gate Before Any Unit Ships',
                           'body': 'Clear every trap below before a unit gets its dated sticker and goes '
                                   'back out the door.',
                           'items': ['Prove the analyzer first: the 1 ohm stud must settle near 1 ohm, and '
                                     'the 100 microamp stud must land within about 0.5 microamp [Better '
                                     'Biomed Channel — HBf8beE8tGc @ 00:00:32].',
                                     'Read mains before anything else: a no-ground fault showed '
                                     'live-to-earth at 53 and neutral-to-earth at 32 against an expected '
                                     'figure under five [AbishkarTECH — rqUE2pFiqUI @ 00:00:44].',
                                     'Never close a no-power ticket on a fuse swap alone, because a '
                                     'band-aid fix always comes back [Better Biomed Channel — 7JgSRU2VyXE '
                                     '@ 00:08:14].',
                                     'Out-of-tolerance readings or persistent boot alarms stop the job '
                                     'until recalibration or service intervention [MedDeviceEngineerX  | '
                                     'Isiah — bLqvmql3QHs @ 00:05:42].']}}],
 'pull_quote': '"A band-aid fix always comes back and that includes replacing fuses." — Better Biomed '
               'Channel (7JgSRU2VyXE @ 00:08:14).',
 'diagram_id': 'diag-07',
 'action_checklist': ['Verify the analyzer and leads on the 1 ohm and 100 microamp studs before testing '
                      'any device under test [Better Biomed Channel — HBf8beE8tGc @ 00:00:32].',
                      'Confirm a hospital-grade cord with the green dot and a snug IEC fit, then zero the '
                      'leads and clip to the grounding lug [Better Biomed Channel — 6JXtlTgXvKo @ '
                      '00:00:45].',
                      'Flex the cord at both ends during ground resistance, and set a 30-second timer so '
                      'heaters and motors start before the current read [Better Biomed Channel — '
                      '6JXtlTgXvKo @ 00:02:32].',
                      'Run earth leakage, open-earth enclosure, applied-part, and MAP normal and reverse '
                      'tests, logging each against its limit, for example 129 microamps against 500 '
                      '[Better Biomed Channel — Z56Xw5_JbNs @ 00:06:06].',
                      'Work no-power complaints in order: outlet and cord, EMI filter, DC supply, battery '
                      'depletion, and fuses last [Better Biomed Channel — 7JgSRU2VyXE @ 00:05:45].',
                      'Record serial numbers, signatures, and calibration references, and apply a dated '
                      'label before release [MedDeviceEngineerX  | Isiah — bLqvmql3QHs @ 00:05:01].'],
 'statutory_citations': [{'title': 'Better Biomed Channel — Defibrillator Electrical Safety Testing '
                                   'Featuring ReNew Biomedical [00:06:06]',
                          'url': 'https://www.youtube.com/watch?v=Z56Xw5_JbNs&t=366s',
                          'relevance': 'Primary practitioner testimony on defibrillator leakage readings '
                                       'against limits, including earth, enclosure, applied parts, and '
                                       'MAP.'},
                         {'title': 'Better Biomed Channel — Beginners Troubleshooting Medical Device Power '
                                   '[00:08:14]',
                          'url': 'https://www.youtube.com/watch?v=7JgSRU2VyXE&t=494s',
                          'relevance': 'Primary practitioner testimony on the no-power workflow and why '
                                       'fuse replacement is a band-aid fix.'},
                         {'title': 'AbishkarTECH — ESA Training: How to Use a Fluke Electrical Safety '
                                   'Analyzer | ESA620 | Biomedical [00:06:20]',
                          'url': 'https://www.youtube.com/watch?v=rqUE2pFiqUI&t=380s',
                          'relevance': 'Primary practitioner testimony on insulation resistance at 250 V '
                                       'versus 500 V and the 2 megohm fail line.'},
                         {'title': 'TechNation TV — ESA700 Series Electrical Safety Analyzers [00:37:50]',
                          'url': 'https://www.youtube.com/watch?v=x772T1-4M-Q&t=2270s',
                          'relevance': 'Primary practitioner testimony on automated electrical safety '
                                       'throughput, model standards, and 1QA plan limits.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'ricZLyY1F1M',
                       'title': 'BIOMEDICAL EQUIPMENT MAINTENANCE - TRAINING AND OPERATIONS',
                       'channel': 'PublicResourceOrg',
                       'author': 'PublicResourceOrg',
                       'text': "But effective emergency repair procedures don't just happen.",
                       'tip': "But effective emergency repair procedures don't just happen.",
                       'timestamp': 841,
                       'timestamp_seconds': 841,
                       'timestamp_label': '[00:14:01]',
                       'url': 'https://www.youtube.com/watch?v=ricZLyY1F1M&t=841s',
                       'markdown': '[00:14:01](https://www.youtube.com/watch?v=ricZLyY1F1M&t=841s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'edE21TMq6iY',
                       'title': 'Medical Equipment Training | Biomedical Equipment Technology',
                       'channel': 'Centura College',
                       'author': 'Centura College',
                       'text': 'Friends are working overtime on ventilators.',
                       'tip': 'Friends are working overtime on ventilators.',
                       'timestamp': 119,
                       'timestamp_seconds': 119,
                       'timestamp_label': '[00:01:59]',
                       'url': 'https://www.youtube.com/watch?v=edE21TMq6iY&t=119s',
                       'markdown': '[00:01:59](https://www.youtube.com/watch?v=edE21TMq6iY&t=119s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'HBf8beE8tGc',
                       'title': 'Verify ANY Electrical Safety Analyzer',
                       'channel': 'Better Biomed Channel',
                       'author': 'Better Biomed Channel',
                       'text': 'All metals will oxidize at surface layer, and it should stabilize close to '
                               '1 ohm.',
                       'tip': 'All metals will oxidize at surface layer, and it should stabilize close to '
                              '1 ohm.',
                       'timestamp': 49,
                       'timestamp_seconds': 49,
                       'timestamp_label': '[00:00:49]',
                       'url': 'https://www.youtube.com/watch?v=HBf8beE8tGc&t=49s',
                       'markdown': '[00:00:49](https://www.youtube.com/watch?v=HBf8beE8tGc&t=49s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rqUE2pFiqUI',
                       'title': 'ESA Training: How to Use a Fluke Electrical Safety Analyzer | ESA620 | '
                                'Biomedical',
                       'channel': 'AbishkarTECH',
                       'author': 'AbishkarTECH',
                       'text': '250 volts every machine can pass.',
                       'tip': '250 volts every machine can pass.',
                       'timestamp': 380,
                       'timestamp_seconds': 380,
                       'timestamp_label': '[00:06:20]',
                       'url': 'https://www.youtube.com/watch?v=rqUE2pFiqUI&t=380s',
                       'markdown': '[00:06:20](https://www.youtube.com/watch?v=rqUE2pFiqUI&t=380s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '0O9pt3qlw7E',
                       'title': 'Biomed Technician | Day in the life',
                       'channel': 'Dave The Biomed',
                       'author': 'Dave The Biomed',
                       'text': "It's more so assemblies.",
                       'tip': "It's more so assemblies.",
                       'timestamp': 165,
                       'timestamp_seconds': 165,
                       'timestamp_label': '[00:02:45]',
                       'url': 'https://www.youtube.com/watch?v=0O9pt3qlw7E&t=165s',
                       'markdown': '[00:02:45](https://www.youtube.com/watch?v=0O9pt3qlw7E&t=165s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'B0yNPMYGzqM',
                       'title': 'Introduction to AAMI’s Certified Associate Biomedical Technician CABT '
                                'Certification',
                       'channel': 'TechNation TV',
                       'author': 'TechNation TV',
                       'text': 'CABT should be a minimum requirement and works as a pre-employment screen.',
                       'tip': 'CABT should be a minimum requirement and works as a pre-employment screen.',
                       'timestamp': 3383,
                       'timestamp_seconds': 3383,
                       'timestamp_label': '[00:56:23]',
                       'url': 'https://www.youtube.com/watch?v=B0yNPMYGzqM&t=3383s',
                       'markdown': '[00:56:23](https://www.youtube.com/watch?v=B0yNPMYGzqM&t=3383s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'x772T1-4M-Q',
                       'title': 'ESA700 Series Electrical Safety Analyzers',
                       'channel': 'TechNation TV',
                       'author': 'TechNation TV',
                       'text': 'And we just simulated a full electrical safety in under two minutes.',
                       'tip': 'And we just simulated a full electrical safety in under two minutes.',
                       'timestamp': 2270,
                       'timestamp_seconds': 2270,
                       'timestamp_label': '[00:37:50]',
                       'url': 'https://www.youtube.com/watch?v=x772T1-4M-Q&t=2270s',
                       'markdown': '[00:37:50](https://www.youtube.com/watch?v=x772T1-4M-Q&t=2270s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'x772T1-4M-Q',
                       'title': 'ESA700 Series Electrical Safety Analyzers',
                       'channel': 'TechNation TV',
                       'author': 'TechNation TV',
                       'text': 'The ESA700 can be used unplugged on battery for at least two hours.',
                       'tip': 'The ESA700 can be used unplugged on battery for at least two hours.',
                       'timestamp': 2412,
                       'timestamp_seconds': 2412,
                       'timestamp_label': '[00:40:12]',
                       'url': 'https://www.youtube.com/watch?v=x772T1-4M-Q&t=2412s',
                       'markdown': '[00:40:12](https://www.youtube.com/watch?v=x772T1-4M-Q&t=2412s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Z56Xw5_JbNs',
                       'title': 'Defibrillator Electrical Safety Testing Featuring ReNew Biomedical',
                       'channel': 'Better Biomed Channel',
                       'author': 'Better Biomed Channel',
                       'text': "Typically, if I can see it below one micro amp, I know it's an immediate "
                               'pass.',
                       'tip': "Typically, if I can see it below one micro amp, I know it's an immediate "
                              'pass.',
                       'timestamp': 461,
                       'timestamp_seconds': 461,
                       'timestamp_label': '[00:07:41]',
                       'url': 'https://www.youtube.com/watch?v=Z56Xw5_JbNs&t=461s',
                       'markdown': '[00:07:41](https://www.youtube.com/watch?v=Z56Xw5_JbNs&t=461s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7JgSRU2VyXE',
                       'title': 'Beginners Troubleshooting Medical Device Power',
                       'channel': 'Better Biomed Channel',
                       'author': 'Better Biomed Channel',
                       'text': 'A band-aid fix always comes back and that includes replacing fuses.',
                       'tip': 'A band-aid fix always comes back and that includes replacing fuses.',
                       'timestamp': 494,
                       'timestamp_seconds': 494,
                       'timestamp_label': '[00:08:14]',
                       'url': 'https://www.youtube.com/watch?v=7JgSRU2VyXE&t=494s',
                       'markdown': '[00:08:14](https://www.youtube.com/watch?v=7JgSRU2VyXE&t=494s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7JgSRU2VyXE',
                       'title': 'Beginners Troubleshooting Medical Device Power',
                       'channel': 'Better Biomed Channel',
                       'author': 'Better Biomed Channel',
                       'text': "If a device pops a fuse I guarantee it's got bigger problems.",
                       'tip': "If a device pops a fuse I guarantee it's got bigger problems.",
                       'timestamp': 472,
                       'timestamp_seconds': 472,
                       'timestamp_label': '[00:07:52]',
                       'url': 'https://www.youtube.com/watch?v=7JgSRU2VyXE&t=472s',
                       'markdown': '[00:07:52](https://www.youtube.com/watch?v=7JgSRU2VyXE&t=472s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'wgffreMAiWI',
                       'title': "Electrical Safety of Medical Equipment's | Part 3 | Biomedical Engineers "
                                'TV',
                       'channel': 'Biomedical Engineers TV',
                       'author': 'Biomedical Engineers TV',
                       'text': 'Every manufacturer has their own protocols.',
                       'tip': 'Every manufacturer has their own protocols.',
                       'timestamp': 166,
                       'timestamp_seconds': 166,
                       'timestamp_label': '[00:02:46]',
                       'url': 'https://www.youtube.com/watch?v=wgffreMAiWI&t=166s',
                       'markdown': '[00:02:46](https://www.youtube.com/watch?v=wgffreMAiWI&t=166s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'bLqvmql3QHs',
                       'title': 'FT10 Functional Tests | Safety Checks and Output Verification (Part 6)',
                       'channel': 'MedDeviceEngineerX  | Isiah',
                       'author': 'MedDeviceEngineerX  | Isiah',
                       'text': 'If a reading falls outside tolerance, recalibration or service '
                               'intervention is required.',
                       'tip': 'If a reading falls outside tolerance, recalibration or service intervention '
                              'is required.',
                       'timestamp': 342,
                       'timestamp_seconds': 342,
                       'timestamp_label': '[00:05:42]',
                       'url': 'https://www.youtube.com/watch?v=bLqvmql3QHs&t=342s',
                       'markdown': '[00:05:42](https://www.youtube.com/watch?v=bLqvmql3QHs&t=342s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-ZSbkKuzbMc',
                       'title': 'Testing and Calibration of Biomedical Equipment - Basics #calibrations '
                                '#troubleshooting',
                       'channel': 'ATHEENAPANDIAN BIOMEDICAL INDUSTRY',
                       'author': 'ATHEENAPANDIAN BIOMEDICAL INDUSTRY',
                       'text': 'But we are not giving any approximation for calibrating the device.',
                       'tip': 'But we are not giving any approximation for calibrating the device.',
                       'timestamp': 1852,
                       'timestamp_seconds': 1852,
                       'timestamp_label': '[00:30:52]',
                       'url': 'https://www.youtube.com/watch?v=-ZSbkKuzbMc&t=1852s',
                       'markdown': '[00:30:52](https://www.youtube.com/watch?v=-ZSbkKuzbMc&t=1852s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '8Heo1FlDlts',
                       'title': 'Biomed Plus - Safe-T Sim Electrical Safety Analyzer',
                       'channel': 'Biomed Plus',
                       'author': 'Biomed Plus',
                       'text': 'First test up will be the ground resistance test.',
                       'tip': 'First test up will be the ground resistance test.',
                       'timestamp': 52,
                       'timestamp_seconds': 52,
                       'timestamp_label': '[00:00:52]',
                       'url': 'https://www.youtube.com/watch?v=8Heo1FlDlts&t=52s',
                       'markdown': '[00:00:52](https://www.youtube.com/watch?v=8Heo1FlDlts&t=52s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ko-zuQ3-hHY',
                       'title': "Electrical Safety Of Medical Equipment's | Biomedical Engineers TV |",
                       'channel': 'Biomedical Engineers TV',
                       'author': 'Biomedical Engineers TV',
                       'text': 'A shock hazard still exists therefore great care should be taken if the '
                               'test is carried out.',
                       'tip': 'A shock hazard still exists therefore great care should be taken if the '
                              'test is carried out.',
                       'timestamp': 420,
                       'timestamp_seconds': 420,
                       'timestamp_label': '[00:07:00]',
                       'url': 'https://www.youtube.com/watch?v=ko-zuQ3-hHY&t=420s',
                       'markdown': '[00:07:00](https://www.youtube.com/watch?v=ko-zuQ3-hHY&t=420s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kAjv16M8WpI',
                       'title': 'BMET Intro to Electrical Safety by Coryn Janish',
                       'channel': 'Coryn Janish',
                       'author': 'Coryn Janish',
                       'text': "Now I'm going to repeat the steps with the machine turned on.",
                       'tip': "Now I'm going to repeat the steps with the machine turned on.",
                       'timestamp': 85,
                       'timestamp_seconds': 85,
                       'timestamp_label': '[00:01:25]',
                       'url': 'https://www.youtube.com/watch?v=kAjv16M8WpI&t=85s',
                       'markdown': '[00:01:25](https://www.youtube.com/watch?v=kAjv16M8WpI&t=85s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '6JXtlTgXvKo',
                       'title': 'NFPA99 Electrical Safety with SA 2600',
                       'channel': 'Better Biomed Channel',
                       'author': 'Better Biomed Channel',
                       'text': 'So, that gives me time for those heating elements.',
                       'tip': 'So, that gives me time for those heating elements.',
                       'timestamp': 187,
                       'timestamp_seconds': 187,
                       'timestamp_label': '[00:03:07]',
                       'url': 'https://www.youtube.com/watch?v=6JXtlTgXvKo&t=187s',
                       'markdown': '[00:03:07](https://www.youtube.com/watch?v=6JXtlTgXvKo&t=187s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q4.'}]}
