from __future__ import annotations

CHAPTER_7 = {'id': 'Q7',
 'chapter_id': 'Q7',
 'chapter_number': 7,
 'question_number': 7,
 'slug': 'running-the-zone-merchandise-status-customs-compliance-systems-3pl-partners',
 'question_prompt': 'Once a zone is activated, how do you actually operate it day to day across '
                    'merchandise status, customs paperwork, inventory control, and outside logistics '
                    'partners?',
 'kicker': 'Q7 / THE BIG MONEY PLAYBOOKS',
 'title': 'Running the Zone: Merchandise Status, Customs Compliance, Systems, and 3PL Partners',
 'subtitle': 'Privileged, non-privileged, domestic and zone-restricted status elections, bonded warehouse '
             'versus FTZ tradeoffs, admissions and withdrawal filings and CBP entry workflow, drawback, '
             'quotas, antidumping and countervailing duties and penalty exposure, inventory control and '
             'recordkeeping systems including SAP GTS, annual reconciliation and audits, and operator and '
             'port case studies from Seattle, McAllen, Delaware Zone 99 and cross-border Windsor-Essex',
 'layout_template': 'thirty_day_roadmap',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners running activated zones agree the duty number matters less than the '
                      "mechanics of how you pay it: Eric Edwards calls the traditional customs duty 'on "
                      "average about 3%' while Curtis Spencer reports the floor is now 20% and tariff pain "
                      "'went up 10x,' making merchandise status, inventory control systems and weekly "
                      'entry the whole game. Kimberly Coyne and Delaware FTZ #99 both anchor MPF savings '
                      'on a $575-class per-shipment cap collapsing to 52 payments a year. Adam Hill '
                      'counters the MPF pitch directly, showing a client whose claimed $400,000 savings '
                      'collapsed to $5,000. Stuart Spigerman and Tom Cook route small shippers through 3PL '
                      'zones instead of self-activation, while Rebecca Williams warns privileged foreign '
                      'status has removed the inverted tariff benefit for most manufacturers. [Art of '
                      'Procurement — 7Xeo68yTNCU @ 00:06:02] [SupplyChainBrain — skBo_70cY3I @ 00:06:38] '
                      '[Scarbrough Global — 5ezApXvRLq4 @ 00:21:26] [Delaware Division of Small Business — '
                      'tOISJzBhyZ8 @ 00:03:29]',
 'key_metrics': [{'label': 'MPF maximum per shipment under weekly entry',
                  'metric': 'MPF maximum per shipment under weekly entry',
                  'value': '$575.35 as of October 1, paid only 52 times a year',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Kimberly Coyne, licensed customs broker and former retail zone '
                             'administrator, pricing the weekly entry benefit against a maxed-out '
                             'per-entry fee',
                  'source': '[SupplyChainBrain — skBo_70cY3I @ 00:06:38]'},
                 {'label': 'MPF pitch that collapsed in diligence',
                  'metric': 'MPF pitch that collapsed in diligence',
                  'value': '$400,000 claimed savings became $5,000 because the client spent only about '
                           '$30,000 a year in MPF',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Adam Hill walking through a real client where the 1,000-entry times $485 max '
                             'pitch did not match actual import spend',
                  'source': '[Scarbrough Global — 5ezApXvRLq4 @ 00:21:26]'},
                 {'label': 'Tariff floor and multiple on FTZ value',
                  'metric': 'Tariff floor and multiple on FTZ value',
                  'value': 'Floor at 20% and tariff pain up 10x',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Curtis Spencer, 40 years in zones, contrasting the 2.5% average of the 1960s '
                             "through 2000s against today's floor",
                  'source': '[Art of Procurement — 7Xeo68yTNCU @ 00:06:02] [Art of Procurement — '
                            '7Xeo68yTNCU @ 00:12:33]'},
                 {'label': 'MPF-only zone case with no other benefits',
                  'metric': 'MPF-only zone case with no other benefits',
                  'value': 'Saved $300,000 a year without any additional benefits',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Courtney Styers describing a client paying so much merchandise processing '
                             'fee that weekly entry alone carried the project',
                  'source': '[Boulder Chamber — YvJeSV-XnFU @ 00:27:02]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator in this group starts from the same physical premise: the '
                              'zone is a fenced, mapped, camera-covered piece of your own warehouse that '
                              'customs treats as sitting outside US commerce. Kimberly Coyne frames it as '
                              "'an island of land that it's physically within the boundaries of the US but "
                              "it is not considered part of the Commerce of the US' [SupplyChainBrain — "
                              'skBo_70cY3I @ 00:03:44], and the Helly Hansen zone team translates that '
                              'abstraction into a painted red line on the warehouse floor telling '
                              'employees which racks can hold FTZ product and which cannot [Port of '
                              'Seattle — Pvl-jyTPC6E @ 00:01:02]. The FTZ Board staff reinforce that the '
                              'island metaphor stops at duty and tax: zones are inside the United States '
                              'and every other federal, state and local law applies, there is no retail '
                              'trade, and you cannot live in one [SiliconValleyUSEAC — q7d0u1UJaH4 @ '
                              '00:06:25]. Rebecca Williams states the same restriction from the marketing '
                              "side, noting retail sale is the only activity law forbids while 'nearly "
                              "every wholesale business activity can be accommodated' [OnScent Marketing — "
                              'oW3tleAh4g0 @ 00:00:51]. The consensus operating posture follows: you are '
                              'running a bonded island inside your own four walls, under permanent customs '
                              'supervision and subject to spot checks.',
                              'The second point of agreement is that merchandise status, not geography, '
                              'drives the money. Nadeem Virk teaches the four statuses as a decision made '
                              'before transfer, warning that the wrong status means you cannot act on the '
                              'goods or you overpay, and that privileged status freezes a 1% rate even if '
                              'the rate jumps to 25% [Nadeem Virk — vFPCcn8XKII @ 00:02:01]. Adam Hill '
                              'gives the offensive version of the same move: lock 5% ahead of a coming '
                              '200% antidumping rate [Scarbrough Global — 5ezApXvRLq4 @ 00:15:37]. '
                              'Kimberly Coyne pairs the two statuses inside one bill of materials, '
                              'privileging a headlight that sits at 0% duty while leaving tires in '
                              'non-privileged foreign status so they pick up the finished car rate '
                              '[SupplyChainBrain — skBo_70cY3I @ 00:21:11]. Virk also flags the status '
                              'that is mandatory rather than optional, telling candidates that if you plan '
                              'to do drawback your items need zone restricted status [Nadeem Virk — '
                              'vFPCcn8XKII @ 00:05:14]. Nobody in this group treats status as paperwork; '
                              'it is the pricing lever, set at admission, and irreversible in the '
                              'direction that matters.',
                              'Third, everyone converges on the same prerequisite stack before a single '
                              'pallet lands: a written procedures manual, an inventory control and '
                              'recordkeeping system customs will test, a security review, background '
                              'investigations on key employees, and a posted bond [SiliconValleyUSEAC — '
                              'q7d0u1UJaH4 @ 00:32:09]. Nick Gibbons and Tom Cook reduce the evaluation to '
                              'three pillars, compliance, product accountability and security, and are '
                              'blunt that accountability down to product code, SKU and lot level cannot be '
                              "manual, because 'a sheet of paper and a pen will not work' when customs "
                              'arrives with a container number and then walks the floor to count pallets '
                              '[International Warehouse Logistics Association — iiX9lgK74_I @ 00:34:44]. '
                              'Curtis Spencer reduces the whole recordkeeping obligation to one formula '
                              'customs actually wants: beginning balance plus receipts minus shipments '
                              'equals ending balance, plus or minus adjustments [Art of Procurement — '
                              "7Xeo68yTNCU @ 00:16:42]. Helly Hansen's team adds the recurring cost "
                              'reality: upfront costs are the burden, but year to year you are paying for '
                              'FTZ software and an administrator managing transactions [Port of Seattle — '
                              'Pvl-jyTPC6E @ 00:04:50].'],
               'table': {'caption': 'Baseline zone prerequisites and how practitioners actually implement '
                                    'them [SiliconValleyUSEAC — q7d0u1UJaH4 @ 00:32:09]',
                         'headers': ['Prerequisite',
                                     'What the Speaker Requires',
                                     'Reported Implementation Detail',
                                     'Expert Source'],
                         'rows': [['Procedures manual reviewed by customs',
                                   'Written manual covering inventory control, recordkeeping and all zone '
                                   'activities',
                                   'A consultant walks the operator through developing the manual customs '
                                   'ultimately reviews',
                                   '[Port of Seattle — Pvl-jyTPC6E @ 00:05:40]'],
                                  ['Physical boundary and blueprint',
                                   'Blueprint approved by the FTZ board showing measurements and building '
                                   'openings',
                                   'Include parking lots, because cargo moved to an unzoned parking lot '
                                   'trailer has left the zone',
                                   '[Scarbrough Global — 5ezApXvRLq4 @ 00:05:45]'],
                                  ['Inventory control and recordkeeping system',
                                   'System must balance daily against the ERP or WMS or a missed '
                                   'transaction becomes exposure',
                                   'A missed transaction is treated as a live compliance risk, not a '
                                   'clerical cleanup item',
                                   '[SupplyChainBrain — skBo_70cY3I @ 00:42:18]'],
                                  ['Security build and activation walkthrough',
                                   'CBP requires fencing, cameras and alarms plus a security walkthrough '
                                   'at activation',
                                   'Doors stay closed when not in use and cameras cover every door to '
                                   'eliminate leakage',
                                   '[Tri-Link FTZ — ixeCwd7aTnQ @ 00:10:32]'],
                                  ['Personnel background screening',
                                   'No felony convictions for people operating within the FTZ, bonded or '
                                   'CFS areas',
                                   'Buffalo client general manager with a DWI felony 22 years earlier '
                                   'received an exemption',
                                   '[International Warehouse Logistics Association — iiX9lgK74_I @ '
                                   '00:44:40]'],
                                  ['Merchandise status decision before transfer',
                                   'Pick privileged, non-privileged, domestic or zone restricted before '
                                   'goods move in',
                                   'Privileged keeps a 1% rate even after the rate jumps to 25% on '
                                   'withdrawal',
                                   '[Nadeem Virk — vFPCcn8XKII @ 00:02:01]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The filing chain is identical across operators. Kimberly Coyne walks it end '
                              'to end: goods move inbound on a permit to transfer or inbound 7512, '
                              'admission happens on the e214 with no duties, taxes or fees collected, the '
                              'merchandise can stay indefinitely with no time limit, then a 3461 release '
                              'is filed before goods leave and a 7501 entry summary closes the week '
                              '[SupplyChainBrain — skBo_70cY3I @ 00:05:09]. Aaron Scha maps the same chain '
                              'into SAP GTS, noting the PTT can be filed approximately up to five days '
                              'before estimated arrival and that direct delivery collapses the paperwork '
                              "so 'we really only need to file one admission document' with a daily "
                              'admission consolidating the prior 24 hours [Krypt Inc - SAP Consulting '
                              'Services — LvUtcZpixB0 @ 00:27:21]. Adam Hill quantifies why operators '
                              'chase direct delivery at all: cutting in-bonds directly into your zone '
                              "'saves two to three days alone' versus waiting on customs [Scarbrough "
                              'Global — 5ezApXvRLq4 @ 00:18:03]. Nadeem Virk fills in the transfer matrix '
                              'candidates are tested on, with a CF6043 delivery ticket for same port and '
                              'same operator and a 7512 plus 214 once the operator or the port changes '
                              '[Nadeem Virk — vFPCcn8XKII @ 00:06:01]. [Krypt Inc - SAP Consulting '
                              'Services — LvUtcZpixB0 @ 00:44:34]',
                              'The MPF arithmetic is where practitioners show their work and where they '
                              'disagree about honesty. Delaware FTZ #99 runs the clean version: as of '
                              'October 2022 the fee can be as high as $575 for each shipment, so ten '
                              'shipments a week is $5,750 per week and $299,000 over a year, against a '
                              'single weekly $575 totaling $29,900, a stated saving of $269,100 every year '
                              '[Delaware Division of Small Business — tOISJzBhyZ8 @ 00:03:29]. Aaron Scha '
                              'runs the same model at scale, 2,000 annual entries at the $485 max '
                              'equalling $970,000, reduced to 52 entries [Krypt Inc - SAP Consulting '
                              'Services — LvUtcZpixB0 @ 00:09:51]. Adam Hill then detonates the pitch, '
                              "telling the room 'most of you never hit the 485 dollar max in the first "
                              "place' and describing a client whose real MPF spend was roughly $30,000 a "
                              "year, turning a $400,000 story into $5,000 and 'not worth it' [Scarbrough "
                              'Global — 5ezApXvRLq4 @ 00:21:26]. The LTL Podcast hosts price the same '
                              'benefit at their own scale, with MPF running from $32 to about $634 per '
                              'entry and roughly twenty monthly entries consolidated to a $634 weekly cap '
                              '[The LTL Podcast — -RY5tXg0-Mg @ 00:10:31].',
                              'Beyond MPF, the operators monetize deferral, scrap and the inverted rate. '
                              'Sal Torres and Eric Lopez explain importers normally pay duty about three '
                              'to four days before port release, while the zone pushes payment to '
                              'warehouse ship-out for an additional seven to ten days, with one '
                              'project-cargo client deferring four to five months [The LTL Podcast — '
                              '-RY5tXg0-Mg @ 00:12:40]. Kimberly Coyne prices the inverted play in hard '
                              'dollars: a car at 2.5%, tires at 4% and batteries at 3.5% means a non-zone '
                              'manufacturer building 10,000 cars pays $48,000 on tires and $14,000 on '
                              'batteries, and her zone-to-zone variant brings that $48,000 supplier duty '
                              'down to $30,000 at the car rate [SupplyChainBrain — skBo_70cY3I @ '
                              '00:18:29]. Curtis Spencer sets the go or no-go threshold with a $20 million '
                              'tariff exposure returning $4.5 million in savings against $400,000 of '
                              'operating cost, a 10 to 1 that replaces the 2 to 1 or 3 to 1 that used to '
                              'make a good case [Art of Procurement — 7Xeo68yTNCU @ 00:11:31]. Rebecca '
                              'Williams adds the scrap angle, noting many companies carry a 2% or 3% scrap '
                              'waste factor that stacked tariffs now make worth destroying to no '
                              'commercial value [OnScent Marketing — oW3tleAh4g0 @ 00:06:54].'],
               'table': {'caption': 'Street-level zone economics, tools and thresholds as priced by the '
                                    'operators [Art of Procurement — 7Xeo68yTNCU @ 00:11:31]',
                         'headers': ['Mechanic or Tool',
                                     'Stated Number',
                                     'How the Speaker Uses It',
                                     'Expert Source'],
                         'rows': [['Operating ROI threshold for proceeding',
                                   '$4.5 million savings against $400,000 operating cost, a 10 to 1 ratio',
                                   'Screens a $20 million tariff exposure before any onboarding work '
                                   'begins',
                                   '[Art of Procurement — 7Xeo68yTNCU @ 00:11:31]'],
                                  ['Minimum savings worth the administrative burden',
                                   'Upwards of fifty to seventy five thousand dollars in potential savings',
                                   'Below that line the dedicated administrator and software load is not '
                                   'justified',
                                   '[Scarbrough Global — 5ezApXvRLq4 @ 00:31:41]'],
                                  ['Attorney-led basic zone setup cost',
                                   'Low six figures, one hundred to one hundred and fifty thousand dollars',
                                   'Third party service providers quoted as cheaper than attorneys for the '
                                   'same scope',
                                   '[Scarbrough Global — 5ezApXvRLq4 @ 00:31:08]'],
                                  ['Small shipper routed through a 3PL zone',
                                   'About $100 per month storage on one pallet versus $3,000 customs duty',
                                   'Avoids self-activation entirely for low-volume importers holding '
                                   'single pallets',
                                   '[Scarbrough Global — 5ezApXvRLq4 @ 00:32:52]'],
                                  ['Grantee annual operating fee plus bond',
                                   'Pretty nominal, like ten thousand dollars, plus an FTZ bond',
                                   'Treated as nominal against the millions in savings the zone is being '
                                   'built to capture',
                                   '[SupplyChainBrain — skBo_70cY3I @ 00:39:29]'],
                                  ['3PL conversion of existing warehouse space',
                                   'Half of a roughly 700,000 square foot facility converted to FTZ',
                                   'Revenue rose about $600,000 to $650,000 a year against some $60,000 of '
                                   'expenses',
                                   '[International Warehouse Logistics Association — iiX9lgK74_I @ '
                                   '00:15:35]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Operator-Grade Moves Inside an Activated Zone',
                           'body': 'These are the specific execution details the zone runners volunteered '
                                   'unprompted, from boundary mapping to weekly estimate discipline, each '
                                   'one learned on a live floor under customs supervision [Scarbrough '
                                   'Global — 5ezApXvRLq4 @ 00:05:45] [Krypt Inc - SAP Consulting Services '
                                   '— LvUtcZpixB0 @ 00:44:34].',
                           'items': ['Map the parking lot into the zone boundary, because overflow cargo '
                                     'parked in an unzoned trailer has been removed from the zone the '
                                     'moment it rolls there [Scarbrough Global — 5ezApXvRLq4 @ 00:05:45].',
                                     'File the weekly 3461 estimate on or before the seven-day period and '
                                     'never under-estimate removals, since actuals exceeding the estimate '
                                     'is the problem you then fix by supplemental filing [Krypt Inc - SAP '
                                     'Consulting Services — LvUtcZpixB0 @ 00:44:34].',
                                     'Name the container yard in the FTZ or CFS designation too, because '
                                     'freight sits in those containers two or three or four days and loses '
                                     'the benefit otherwise [International Warehouse Logistics Association '
                                     '— iiX9lgK74_I @ 00:28:55].',
                                     'Get a customs ruling on where your product substantially transforms '
                                     'and hold onto it, because screwing a tip on a pen does not change '
                                     'essential character [Art of Procurement — 7Xeo68yTNCU @ 00:23:02].']},
               'sop_steps': [{'step': 1,
                              'title': 'Run the cost-benefit before touching an application',
                              'action': 'Analyze volumes, throughput, inventory carrying costs, space, '
                                        'rents and labor spend for both the zone and non-zone options.',
                              'detail': "Helly Hansen's team insists on this diligence to find out whether "
                                        'available cost savings make it worth the effort [Port of Seattle '
                                        "— Pvl-jyTPC6E @ 00:04:02], and Curtis Spencer's intake asks for "
                                        'seven or eight data elements and returns an answer the next day '
                                        '[Art of Procurement — 7Xeo68yTNCU @ 00:34:48].'},
                             {'step': 2,
                              'title': 'Run board designation and system build on parallel tracks',
                              'action': 'Push government approvals with CBP and the FTZ Board while '
                                        'simultaneously implementing the inventory control and '
                                        'recordkeeping system.',
                              'detail': 'Kimberly Coyne recommends running both concurrently with no '
                                        'dependencies on a realistic six to eight month window '
                                        '[SupplyChainBrain — skBo_70cY3I @ 00:33:17], while Mark Garcia '
                                        'reports Alternative Site Framework activation in 30 to 45 days '
                                        'against the prior process of up to a year [RGV Biz Journal — '
                                        '7wKBZuhVKDw @ 00:17:20].'},
                             {'step': 3,
                              'title': 'Set merchandise status per part number at admission',
                              'action': 'Assign privileged, non-privileged, domestic or zone restricted '
                                        'status before transfer, part by part across the bill of '
                                        'materials.',
                              'detail': 'Nadeem Virk warns that consulting on status first prevents being '
                                        'unable to act or overpaying, since privileged freezes 1% even '
                                        'when the rate jumps to 25% [Nadeem Virk — vFPCcn8XKII @ '
                                        '00:02:01], and Kimberly Coyne privileges a 0% headlight while '
                                        'leaving tires non-privileged [SupplyChainBrain — skBo_70cY3I @ '
                                        '00:21:11].'},
                             {'step': 4,
                              'title': 'Operate the weekly entry and daily reconciliation rhythm',
                              'action': 'Consolidate the week onto one entry, file 3461 before goods leave '
                                        'and close with the 7501, balancing the control system against ERP '
                                        'every day.',
                              'detail': 'The FTZ Board staff describe setting up a process with CBP to '
                                        'file one entry per week for one merchandise processing fee and '
                                        'one broker fee [SiliconValleyUSEAC — q7d0u1UJaH4 @ 00:14:58], and '
                                        'Kimberly Coyne requires the control system to balance daily '
                                        'because a missed transaction is a compliance risk '
                                        '[SupplyChainBrain — skBo_70cY3I @ 00:42:18]. [SupplyChainBrain — '
                                        'skBo_70cY3I @ 00:05:09]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split is bonded warehouse versus zone. Eric Edwards calls '
                              'bonded warehousing popular right now but warns "long term it may not be the '
                              'best option" [Boulder Chamber — YvJeSV-XnFU @ 00:10:43], and nails the '
                              'structural trap: "you put in a 40 foot container, you have to take out a '
                              '40ft container" [Boulder Chamber — YvJeSV-XnFU @ 00:14:15], which kills '
                              'deferral on boxes you did not need and kills partial export. Tom Cook '
                              'frames the same limit as identity lock — CFS and bonded mean "if it comes '
                              'in as a widget it has to go out as a widget," while in an FTZ it "could '
                              'come in as a widget and go out as a computer" [International Warehouse '
                              'Logistics Association — iiX9lgK74_I @ 00:13:29]. Curtis Spencer takes the '
                              'minority position that bonded still wins in narrow cases: roughly 1% of his '
                              'cases, specifically tariff rate quotas and anti-dumping, where bonded '
                              'warehouses set up over the "last 10 12 years" fit better, while "99% of the '
                              'time if the numbers work" he routes clients to a zone [Art of Procurement — '
                              '7Xeo68yTNCU @ 00:12:33]. Jeremy at Easy Logistics simply sells both, '
                              'stocking bonded and FTZ space in Los Angeles, Houston and New Jersey, "and '
                              'then we have a Miami Warehouse that\'s just bonded" [Easy Logistics '
                              'Management and Warehousing — ywRUy_I6L5I @ 00:04:45].',
                              'They also disagree about whether the inverted tariff play still exists. '
                              'Mark Garcia still teaches the BMW model, where component rates run "50% all '
                              'the way to 0%" and the finished vehicle lands almost duty free [RGV Biz '
                              'Journal — 7wKBZuhVKDw @ 00:05:18], and Kimberly Coyne still runs the car '
                              'math at 2.5% on vehicles against 4% tires and 3.5% batteries '
                              '[SupplyChainBrain — skBo_70cY3I @ 00:17:59]. Rebecca Williams says that '
                              'benefit is gone for most: privileged foreign status means "you are now '
                              'compelled through this legal status" to pay the parts rate, so '
                              '"effectively, for now at least, the government has removed the inverted '
                              'tariff benefit for most manufacturers" [OnScent Marketing — oW3tleAh4g0 @ '
                              '00:08:45]. Courtney Styers splits the difference on arithmetic rather than '
                              'law: inverted duty at "3 to 5%" barely moved the needle, but the whole math '
                              'gets revisited when you are staring at a "25 to 50% tariff" [Boulder '
                              'Chamber — YvJeSV-XnFU @ 00:33:17]. Kevin at Scarbrough keeps teaching the '
                              'vacuum version — motors dutiable at 4%, finished vacuums "dutiable at 0% so '
                              'what you did is you did all of that work in the United States" [Scarbrough '
                              'Global — 5ezApXvRLq4 @ 00:19:43].',
                              'The third fight is build-your-own versus rent a 3PL zone, and how honest '
                              'the MPF pitch is. Adam Hill torches the standard sales deck: the pitch '
                              'assumes 1,000 entries at the $485 max against 52 weekly entries, "but most '
                              'of you never hit the 485 dollar max in the first place" [Scarbrough Global '
                              '— 5ezApXvRLq4 @ 00:21:26], and one real client paying only about $30,000 a '
                              "year in MPF saw a $400,000 claim collapse to $5,000. Delaware's zone pitch "
                              'runs the opposite way, 10 shipments a week at $575 totaling $299,000 a year '
                              'against $29,900 weekly-entry cost [Delaware Division of Small Business — '
                              'tOISJzBhyZ8 @ 00:03:29]. Styers counters with a real MPF-only win, a '
                              'company that "automatically saved $300,000 a year without any additional '
                              'benefits" [Boulder Chamber — YvJeSV-XnFU @ 00:27:02]. Spencer prices the '
                              'alternative structure flatly: his operating-company model, set up 20 years '
                              'ago, provides labor and runs software the client owns or leases, and '
                              'third-party cost runs roughly equal to in-house [Art of Procurement — '
                              '7Xeo68yTNCU @ 00:14:20]. Stuart Spigerman sells pure tenancy instead, 34 '
                              'years running three FTZs [Tri-Link FTZ — ixeCwd7aTnQ @ 00:13:14].'],
               'table': {'caption': 'Competing playbooks as argued by the operators themselves, including '
                                    "Spencer's 1% bonded carve-out [Art of Procurement — 7Xeo68yTNCU @ "
                                    '00:12:33]. [Delaware Division of Small Business — tOISJzBhyZ8 @ '
                                    '00:03:29] [Scarbrough Global — 5ezApXvRLq4 @ 00:31:41]',
                         'headers': ['Decision Point',
                                     'Playbook A',
                                     'Playbook B / Counter-Position',
                                     'Expert Source'],
                         'rows': [['Storage clock on held inventory',
                                   'Bonded warehouse gives five years to enter or re-export the shipment',
                                   'FTZ storage runs indefinitely with no ticking clock on the goods',
                                   'Edwards, five-year bonded limit stated [Boulder Chamber — YvJeSV-XnFU '
                                   '@ 00:11:57]'],
                                  ['Bonded still justified at all',
                                   'Bonded is better in roughly 1% of cases, tariff rate quotas and '
                                   'anti-dumping',
                                   'Zone proceeds 99% of the time if the numbers actually work out',
                                   'Spencer on the 1% versus 99% split [Art of Procurement — 7Xeo68yTNCU @ '
                                   '00:12:33]'],
                                  ['Inverted tariff benefit today',
                                   'Finished vehicle rate 2.5% against tires 4% and batteries 3.5%',
                                   'Privileged foreign status compels paying the parts rate instead',
                                   'Coyne car math [SupplyChainBrain — skBo_70cY3I @ 00:17:59]'],
                                  ['MPF savings pitch credibility',
                                   'Ten shipments weekly at $575 equals $299,000 of annual fees',
                                   'Most importers never reach the $485 maximum entry fee anyway',
                                   'Hill debunking the standard deck [Scarbrough Global — 5ezApXvRLq4 @ '
                                   '00:21:26]'],
                                  ['Own the zone or rent capacity',
                                   'Attorney setup for a basic zone runs one hundred to one hundred fifty '
                                   'thousand dollars',
                                   'Small shipper pays about $100 monthly storage versus $3,000 of duty',
                                   'Hill on both the setup and 3PL pallet math [Scarbrough Global — '
                                   '5ezApXvRLq4 @ 00:31:08]'],
                                  ['Third party staffing model',
                                   'Operating company supplies labor while client owns or leases the '
                                   'software',
                                   'Pure 3PL tenancy with three zones and a customer portal available 24/7',
                                   'Spencer operating model versus Spigerman tenancy [Tri-Link FTZ — '
                                   'ixeCwd7aTnQ @ 00:13:14]']]},
               'key_metrics': [{'label': 'Bonded warehouse storage limit',
                                'metric': 'Bonded warehouse storage limit',
                                'value': '5 years to enter or re-export',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Edwards contrasts the bonded clock against indefinite FTZ '
                                           'storage when ranking the two structures.',
                                'source': '[Boulder Chamber — YvJeSV-XnFU @ 00:11:57]'},
                               {'label': 'Share of cases where bonded beats FTZ',
                                'metric': 'Share of cases where bonded beats FTZ',
                                'value': '1% bonded, 99% zone when numbers work',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Spencer reserves bonded for tariff rate quota and anti-dumping '
                                           'situations only.',
                                'source': '[Art of Procurement — 7Xeo68yTNCU @ 00:12:33]'},
                               {'label': 'Collapsed MPF savings claim',
                                'metric': 'Collapsed MPF savings claim',
                                'value': '$400,000 claim became $5,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Hill's client was paying only about $30,000 of MPF a year, so "
                                           "the deck's math evaporated.",
                                'source': '[Scarbrough Global — 5ezApXvRLq4 @ 00:21:44]'},
                               {'label': 'Weekly entry MPF math in Delaware pitch',
                                'metric': 'Weekly entry MPF math in Delaware pitch',
                                'value': '$299,000 per year cut to $29,900',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Ten shipments a week at the $575 maximum versus a single '
                                           'weekly entry fee.',
                                'source': '[Delaware Division of Small Business — tOISJzBhyZ8 @ '
                                          '00:03:29]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The cheapest failures are physical. Adam Hill tells operators to put '
                              'parking lots inside the zone boundary on the blueprint, because cargo '
                              'pushed into an unzoned parking-lot trailer during overflow has been removed '
                              'from the zone [Scarbrough Global — 5ezApXvRLq4 @ 00:05:45], and then states '
                              'the consequence plainly: "things that leave a Foreign Trade Zone that '
                              'didn\'t actually get cleared that\'s a felony" [Scarbrough Global — '
                              '5ezApXvRLq4 @ 00:22:34], down to a $20 hand tool walked out or a sales rep '
                              "grabbing four samples from a box. Helly Hansen's answer was a painted red "
                              'line on the warehouse floor plus employee communication that nothing '
                              'crosses it [Port of Seattle — Pvl-jyTPC6E @ 00:01:02]. Nick Gibbons and Uma '
                              'Taylor report that this delineation is interpreted inconsistently officer '
                              'to officer, with remedies ranging from painted lines to painted lines with '
                              'ceiling signs to fences up to six feet or floor-to-ceiling [International '
                              'Warehouse Logistics Association — iiX9lgK74_I @ 00:32:26], and a '
                              'cage-clearance argument over whether cargo can sit an inch below an '
                              'eight-foot fence or a foot below. Spencer blames most non-compliance on '
                              '"people moving so fast that they forget to do the procedure" [Art of '
                              'Procurement — 7Xeo68yTNCU @ 00:17:37].',
                              'The second failure mode is paper and systems. Nick Gibbons is blunt that "a '
                              'sheet of paper and a pen will not work" because Customs arrives with a '
                              'container number, pulls the file, then walks the floor to match records '
                              'against pallets [International Warehouse Logistics Association — '
                              'iiX9lgK74_I @ 00:34:44]. Spencer reduces the whole audit to one formula: '
                              '"beginning balance plus receipts minus shipments equals ending balance plus '
                              'or minus adjustments" [Art of Procurement — 7Xeo68yTNCU @ 00:16:42], and '
                              'warns that MID and country of origin are required data elements in every '
                              'admission. Aaron Scha surfaces the filing trap on the exit side: on the '
                              'weekly estimate, "if the estimated removals are less than the actual '
                              'that\'s a problem," fixed only by supplemental filing [Krypt Inc - SAP '
                              'Consulting Services — LvUtcZpixB0 @ 00:44:34]. Liz Connell adds that the '
                              'inventory control system must balance daily against ERP and WMS, because a '
                              'single missed transaction is a compliance exposure [SupplyChainBrain — '
                              'skBo_70cY3I @ 00:42:18], and she cuts against the rosy pitch by noting '
                              'FDA-regulated industries take longer and need more persuasion.',
                              'The third failure mode is economics that never clear the administrative '
                              "hurdle. Hill's threshold is explicit: if there is not a potential to save "
                              '"upwards of you know fifty seventy five thousand dollars it might not be '
                              'worth it to you because of that administrative burden" [Scarbrough Global — '
                              "5ezApXvRLq4 @ 00:31:41], once you load a dedicated zone administrator's "
                              "salary, benefits and software. Spencer's ROI frame is the inverse test — "
                              '$4.5 million in savings against $400,000 to operate it, a 10 to 1 he will '
                              'fund where 2 to 1 or 3 to 1 used to pass [Art of Procurement — 7Xeo68yTNCU '
                              '@ 00:11:31]. Nick Gibbons warns on sizing: carve out 50, 60 or 100,000 '
                              'square feet of bonded space with no pipeline and it sits empty, so "it\'s '
                              'smarter to go less square footage fill it up and then expand" '
                              '[International Warehouse Logistics Association — iiX9lgK74_I @ 00:20:15]. '
                              'Mark Garcia concedes the program "is not a fit for every company" and that '
                              'US-only sourcing may see no benefit at all [RGV Biz Journal — 7wKBZuhVKDw @ '
                              '00:07:23], while Coyne notes grantee annual operating fees are nominal, '
                              '"like ten thousand dollars," plus the bond [SupplyChainBrain — skBo_70cY3I '
                              '@ 00:39:29].'],
               'table': {'caption': 'Failure modes operators hit firsthand, from felony exposure to empty '
                                    'carved-out space [Scarbrough Global — 5ezApXvRLq4 @ 00:22:34].',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Operator Countermeasure',
                                     'Expert Source'],
                         'rows': [['Boundary breach during overflow',
                                   'Cargo parked in an unzoned lot trailer counts as removed',
                                   'Draw parking lots into the approved zone blueprint upfront',
                                   'Hill on the overflow trailer trap [Scarbrough Global — 5ezApXvRLq4 @ '
                                   '00:05:45]'],
                                  ['Uncleared goods walking out the door',
                                   'A $20 hand tool or four grabbed samples becomes a felony',
                                   'Lock sample pulls and tool removal out of zone space entirely',
                                   'Hill on felony exposure [Scarbrough Global — 5ezApXvRLq4 @ 00:22:34]'],
                                  ['Inconsistent delineation rulings',
                                   'Officers demand ceiling signs or fences up to six feet',
                                   'Negotiate the line or fence standard with the local port first',
                                   'Gibbons and Taylor on port variance [International Warehouse Logistics '
                                   'Association — iiX9lgK74_I @ 00:32:26]'],
                                  ['Under-estimated weekly removals',
                                   'Estimated removals below actual breaks the weekly filing',
                                   'Correct the shortfall through a supplemental filing',
                                   'Scha on weekly estimate error [Krypt Inc - SAP Consulting Services — '
                                   'LvUtcZpixB0 @ 00:44:34]'],
                                  ['Savings below the burden threshold',
                                   'Administrator salary, benefits and software eat thin savings',
                                   'Walk away unless savings potential clears fifty to seventy five '
                                   'thousand',
                                   'Hill on the economics gate [Scarbrough Global — 5ezApXvRLq4 @ '
                                   '00:31:41]'],
                                  ['Over-carved bonded square footage',
                                   'Space sits empty with no pipeline of signed clients',
                                   'Start small, fill it, then expand by Customs amendment',
                                   'Gibbons on sizing discipline [International Warehouse Logistics '
                                   'Association — iiX9lgK74_I @ 00:20:15]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before You Activate',
                           'body': 'Every gate below came from an operator who got burned or watched a '
                                   "client get burned, including Hill's warning that you must do the work "
                                   'on the front end "or else you\'re going to spend some money and then '
                                   'realize it\'s not worth it" [Scarbrough Global — 5ezApXvRLq4 @ '
                                   '00:56:05].',
                           'items': ['Run the real MPF spend from your own records before believing any '
                                     'savings deck, because most importers never hit the $485 maximum in '
                                     'the first place [Scarbrough Global — 5ezApXvRLq4 @ 00:21:26].',
                                     'Model operating cost against savings the way Spencer does, $4.5 '
                                     'million in savings versus $400,000 to operate it [Art of Procurement '
                                     '— 7Xeo68yTNCU @ 00:11:31].',
                                     'Budget the honest clock: roughly a six-month implementation, '
                                     'realistically a six to eight month window across both tracks '
                                     '[SupplyChainBrain — skBo_70cY3I @ 00:33:17].',
                                     'Stand up a WMS that tracks entry numbers, products, customers and '
                                     'release dates, since a sheet of paper and a pen will not work when '
                                     'Customs walks the floor [International Warehouse Logistics '
                                     'Association — iiX9lgK74_I @ 00:34:44].']},
               'key_metrics': [{'label': 'Savings floor to justify zone administration',
                                'metric': 'Savings floor to justify zone administration',
                                'value': 'fifty to seventy five thousand dollars',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Hill's threshold below which administrative burden outweighs "
                                           'the benefit.',
                                'source': '[Scarbrough Global — 5ezApXvRLq4 @ 00:31:41]'},
                               {'label': "Spencer's funded ROI ratio",
                                'metric': "Spencer's funded ROI ratio",
                                'value': '$4.5 million savings on $400,000 operating cost',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Spencer contrasts today's 10 to 1 against the 2 to 1 or 3 to 1 "
                                           'that used to make a good case.',
                                'source': '[Art of Procurement — 7Xeo68yTNCU @ 00:11:31]'},
                               {'label': 'Bonded space sizing warning threshold',
                                'metric': 'Bonded space sizing warning threshold',
                                'value': '50, 60 or 100,000 square feet carved out',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Gibbons says that space sitting empty without pipeline sales '
                                           'is lost revenue per square foot.',
                                'source': '[International Warehouse Logistics Association — iiX9lgK74_I @ '
                                          '00:19:42]'}]}],
 'pull_quote': 'But I certainly think that you need to make sure that you do the work on the front end '
               "before you start down the road or else you're going to spend some money and then realize "
               "it's not worth it [Scarbrough Global — 5ezApXvRLq4 @ 00:56:05].",
 'diagram_id': 'diag-01',
 'action_checklist': ['Pull your actual MPF spend from an ACE account import-spend analysis before '
                      'accepting any weekly-entry savings claim [Scarbrough Global — 5ezApXvRLq4 @ '
                      '00:53:52].',
                      'Draw the blueprint to include parking lots and the container yard, since freight '
                      'sits in containers two or three or four days and must be named for the benefit '
                      '[International Warehouse Logistics Association — iiX9lgK74_I @ 00:28:55].',
                      'Paint and police the boundary the way Helly Hansen did, with a red line on the '
                      'floor designating which areas can hold FTZ product [Port of Seattle — Pvl-jyTPC6E @ '
                      '00:01:02].',
                      'Decide status per item before transfer: privileged locks the rate at admission, so '
                      'a 1% part stays 1% even if the rate jumps to 25% [Nadeem Virk — vFPCcn8XKII @ '
                      '00:02:01].',
                      'Flag drawback-bound inventory as zone restricted, because drawback requires that '
                      'status on your items [Nadeem Virk — vFPCcn8XKII @ 00:05:14].',
                      'Run government approvals and the inventory control system build concurrently rather '
                      'than sequentially, since there are no dependencies between the two tracks '
                      '[SupplyChainBrain — skBo_70cY3I @ 00:32:36].'],
 'statutory_citations': [{'title': 'Scarbrough Global — Foreign Trade Zones Training [00:31:41]',
                          'url': 'https://www.youtube.com/watch?v=5ezApXvRLq4&t=1901s',
                          'relevance': 'Primary practitioner testimony on the savings threshold below '
                                       'which zone administration is not worth the burden.'},
                         {'title': 'Art of Procurement — Foreign-Trade Zones in a 20 Percent Tariff '
                                   'Environment W/ Curtis Spencer [00:11:31]',
                          'url': 'https://www.youtube.com/watch?v=7Xeo68yTNCU&t=691s',
                          'relevance': 'Primary practitioner testimony on FTZ return-on-investment math '
                                       'and the bonded warehouse carve-out.'},
                         {'title': 'International Warehouse Logistics Association — Warehousing Unboxed '
                                   'Episode Seven [00:34:44]',
                          'url': 'https://www.youtube.com/watch?v=iiX9lgK74_I&t=2084s',
                          'relevance': 'Primary practitioner testimony on WMS traceability requirements '
                                       'and Customs floor audits.'},
                         {'title': 'OnScent Marketing — What are Foreign Trade Zones (FTZs) [00:08:45]',
                          'url': 'https://www.youtube.com/watch?v=oW3tleAh4g0&t=525s',
                          'relevance': 'Primary practitioner testimony on privileged foreign status '
                                       'removing the inverted tariff benefit for manufacturers.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'YvJeSV-XnFU',
                       'title': 'Unlocking FTZ Strategies',
                       'channel': 'Boulder Chamber',
                       'author': 'Boulder Chamber',
                       'text': 'So, you put in a 40 foot container, you have to take out a 40ft container.',
                       'tip': 'So, you put in a 40 foot container, you have to take out a 40ft container.',
                       'timestamp': 855,
                       'timestamp_seconds': 855,
                       'timestamp_label': '[00:14:15]',
                       'url': 'https://www.youtube.com/watch?v=YvJeSV-XnFU&t=855s',
                       'markdown': '[00:14:15](https://www.youtube.com/watch?v=YvJeSV-XnFU&t=855s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'YvJeSV-XnFU',
                       'title': 'Unlocking FTZ Strategies',
                       'channel': 'Boulder Chamber',
                       'author': 'Boulder Chamber',
                       'text': 'Um, so they were paying so much merchandise processing fee by implementing '
                               'a FTZ, they automatically saved $300,000 a year without any additional '
                               'benefits, which is crazy.',
                       'tip': 'Um, so they were paying so much merchandise processing fee by implementing '
                              'a FTZ, they automatically saved $300,000 a year without any additional '
                              'benefits, which is crazy.',
                       'timestamp': 1622,
                       'timestamp_seconds': 1622,
                       'timestamp_label': '[00:27:02]',
                       'url': 'https://www.youtube.com/watch?v=YvJeSV-XnFU&t=1622s',
                       'markdown': '[00:27:02](https://www.youtube.com/watch?v=YvJeSV-XnFU&t=1622s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5ezApXvRLq4',
                       'title': 'Foreign Trade Zones Training',
                       'channel': 'Scarbrough Global',
                       'author': 'Scarbrough Global',
                       'text': 'We have seen this multiple times and the reason I say know your business '
                               'is because most of you never hit the 485 dollar max in the first place.',
                       'tip': 'We have seen this multiple times and the reason I say know your business is '
                              'because most of you never hit the 485 dollar max in the first place.',
                       'timestamp': 1286,
                       'timestamp_seconds': 1286,
                       'timestamp_label': '[00:21:26]',
                       'url': 'https://www.youtube.com/watch?v=5ezApXvRLq4&t=1286s',
                       'markdown': '[00:21:26](https://www.youtube.com/watch?v=5ezApXvRLq4&t=1286s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5ezApXvRLq4',
                       'title': 'Foreign Trade Zones Training',
                       'channel': 'Scarbrough Global',
                       'author': 'Scarbrough Global',
                       'text': "But you know I think that if you're not going to save or there's not a "
                               'potential to save upwards of you know fifty seventy five thousand dollars '
                               'it might not be worth it to you because of that administrative burden.',
                       'tip': "But you know I think that if you're not going to save or there's not a "
                              'potential to save upwards of you know fifty seventy five thousand dollars '
                              'it might not be worth it to you because of that administrative burden.',
                       'timestamp': 1901,
                       'timestamp_seconds': 1901,
                       'timestamp_label': '[00:31:41]',
                       'url': 'https://www.youtube.com/watch?v=5ezApXvRLq4&t=1901s',
                       'markdown': '[00:31:41](https://www.youtube.com/watch?v=5ezApXvRLq4&t=1901s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ywRUy_I6L5I',
                       'title': 'Bonded Warehousing Vs FTZ Warehouse Solutions and opportunities from  '
                                'Easy Logistics Management',
                       'channel': 'Easy Logistics Management and Warehousing',
                       'author': 'Easy Logistics Management and Warehousing',
                       'text': "And then we have a Miami Warehouse that's just bonded so a lot of "
                               'different locations to bring in cargo for these different Services.',
                       'tip': "And then we have a Miami Warehouse that's just bonded so a lot of different "
                              'locations to bring in cargo for these different Services.',
                       'timestamp': 285,
                       'timestamp_seconds': 285,
                       'timestamp_label': '[00:04:45]',
                       'url': 'https://www.youtube.com/watch?v=ywRUy_I6L5I&t=285s',
                       'markdown': '[00:04:45](https://www.youtube.com/watch?v=ywRUy_I6L5I&t=285s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ywRUy_I6L5I',
                       'title': 'Bonded Warehousing Vs FTZ Warehouse Solutions and opportunities from  '
                                'Easy Logistics Management',
                       'channel': 'Easy Logistics Management and Warehousing',
                       'author': 'Easy Logistics Management and Warehousing',
                       'text': 'In a foreign trade zone no Duties are paid on waste or destroyed '
                               "merchandise if it's destroyed within the ftz Zone.",
                       'tip': 'In a foreign trade zone no Duties are paid on waste or destroyed '
                              "merchandise if it's destroyed within the ftz Zone.",
                       'timestamp': 188,
                       'timestamp_seconds': 188,
                       'timestamp_label': '[00:03:08]',
                       'url': 'https://www.youtube.com/watch?v=ywRUy_I6L5I&t=188s',
                       'markdown': '[00:03:08](https://www.youtube.com/watch?v=ywRUy_I6L5I&t=188s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LvUtcZpixB0',
                       'title': 'Foreign Trade Zones FTZ with SAP GTS 11.0',
                       'channel': 'Krypt Inc - SAP Consulting Services',
                       'author': 'Krypt Inc - SAP Consulting Services',
                       'text': 'The issue the problem is if if the estimated removals are less than the '
                               "actual that's a problem.",
                       'tip': 'The issue the problem is if if the estimated removals are less than the '
                              "actual that's a problem.",
                       'timestamp': 2674,
                       'timestamp_seconds': 2674,
                       'timestamp_label': '[00:44:34]',
                       'url': 'https://www.youtube.com/watch?v=LvUtcZpixB0&t=2674s',
                       'markdown': '[00:44:34](https://www.youtube.com/watch?v=LvUtcZpixB0&t=2674s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'LvUtcZpixB0',
                       'title': 'Foreign Trade Zones FTZ with SAP GTS 11.0',
                       'channel': 'Krypt Inc - SAP Consulting Services',
                       'author': 'Krypt Inc - SAP Consulting Services',
                       'text': "It's very very important to understand all the points of integration and "
                               'any process variances that you have.',
                       'tip': "It's very very important to understand all the points of integration and "
                              'any process variances that you have.',
                       'timestamp': 2994,
                       'timestamp_seconds': 2994,
                       'timestamp_label': '[00:49:54]',
                       'url': 'https://www.youtube.com/watch?v=LvUtcZpixB0&t=2994s',
                       'markdown': '[00:49:54](https://www.youtube.com/watch?v=LvUtcZpixB0&t=2994s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vFPCcn8XKII',
                       'title': 'CBLE Course - 8- Warehouse, FTZ, ADD_CVD, Quotas, Penalties, Drawback, '
                                'etc.',
                       'channel': 'Nadeem Virk',
                       'author': 'Nadeem Virk',
                       'text': 'When you take those items out from the FTZ and make an entry inside the '
                               'US, you will still have to pay only 1% duty rate rather than the 25%.',
                       'tip': 'When you take those items out from the FTZ and make an entry inside the US, '
                              'you will still have to pay only 1% duty rate rather than the 25%.',
                       'timestamp': 121,
                       'timestamp_seconds': 121,
                       'timestamp_label': '[00:02:01]',
                       'url': 'https://www.youtube.com/watch?v=vFPCcn8XKII&t=121s',
                       'markdown': '[00:02:01](https://www.youtube.com/watch?v=vFPCcn8XKII&t=121s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vFPCcn8XKII',
                       'title': 'CBLE Course - 8- Warehouse, FTZ, ADD_CVD, Quotas, Penalties, Drawback, '
                                'etc.',
                       'channel': 'Nadeem Virk',
                       'author': 'Nadeem Virk',
                       'text': 'The fourth items if you plan to do drawback you need to make sure that '
                               'your items have a zone restricted status.',
                       'tip': 'The fourth items if you plan to do drawback you need to make sure that your '
                              'items have a zone restricted status.',
                       'timestamp': 314,
                       'timestamp_seconds': 314,
                       'timestamp_label': '[00:05:14]',
                       'url': 'https://www.youtube.com/watch?v=vFPCcn8XKII&t=314s',
                       'markdown': '[00:05:14](https://www.youtube.com/watch?v=vFPCcn8XKII&t=314s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Pvl-jyTPC6E',
                       'title': 'Foreign Trade Zones',
                       'channel': 'Port of Seattle',
                       'author': 'Port of Seattle',
                       'text': "So in our warehouse we'll have the red line on the floor um which "
                               'designates the Customs which areas can hold ftz product and which areas '
                               "can't.",
                       'tip': "So in our warehouse we'll have the red line on the floor um which "
                              'designates the Customs which areas can hold ftz product and which areas '
                              "can't.",
                       'timestamp': 83,
                       'timestamp_seconds': 83,
                       'timestamp_label': '[00:01:23]',
                       'url': 'https://www.youtube.com/watch?v=Pvl-jyTPC6E&t=83s',
                       'markdown': '[00:01:23](https://www.youtube.com/watch?v=Pvl-jyTPC6E&t=83s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Pvl-jyTPC6E',
                       'title': 'Foreign Trade Zones',
                       'channel': 'Port of Seattle',
                       'author': 'Port of Seattle',
                       'text': 'The Upfront costs are really where the financial burdens of establishing '
                               'foreign trade zone are but the recurring costs from year to year are '
                               'really the fdz software.',
                       'tip': 'The Upfront costs are really where the financial burdens of establishing '
                              'foreign trade zone are but the recurring costs from year to year are really '
                              'the fdz software.',
                       'timestamp': 290,
                       'timestamp_seconds': 290,
                       'timestamp_label': '[00:04:50]',
                       'url': 'https://www.youtube.com/watch?v=Pvl-jyTPC6E&t=290s',
                       'markdown': '[00:04:50](https://www.youtube.com/watch?v=Pvl-jyTPC6E&t=290s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-RY5tXg0-Mg',
                       'title': 'The LTL Podcast | What is a Foreign Trade Zone? | EP: 05',
                       'channel': 'The LTL Podcast',
                       'author': 'The LTL Podcast',
                       'text': 'So you can store the cargo up to 5 years in a Bonded Warehouse as opposed '
                               'to CFS 15 30 days give or take.',
                       'tip': 'So you can store the cargo up to 5 years in a Bonded Warehouse as opposed '
                              'to CFS 15 30 days give or take.',
                       'timestamp': 1200,
                       'timestamp_seconds': 1200,
                       'timestamp_label': '[00:20:00]',
                       'url': 'https://www.youtube.com/watch?v=-RY5tXg0-Mg&t=1200s',
                       'markdown': '[00:20:00](https://www.youtube.com/watch?v=-RY5tXg0-Mg&t=1200s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-RY5tXg0-Mg',
                       'title': 'The LTL Podcast | What is a Foreign Trade Zone? | EP: 05',
                       'channel': 'The LTL Podcast',
                       'author': 'The LTL Podcast',
                       'text': 'All you have to do is just keep a log book a record book for CBP to come '
                               'audit right.',
                       'tip': 'All you have to do is just keep a log book a record book for CBP to come '
                              'audit right.',
                       'timestamp': 1295,
                       'timestamp_seconds': 1295,
                       'timestamp_label': '[00:21:35]',
                       'url': 'https://www.youtube.com/watch?v=-RY5tXg0-Mg&t=1295s',
                       'markdown': '[00:21:35](https://www.youtube.com/watch?v=-RY5tXg0-Mg&t=1295s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7wKBZuhVKDw',
                       'title': 'Inside the McAllen foreign trade zone: How it works & why it matters. An '
                                'interview with Mark Garcia',
                       'channel': 'RGV Biz Journal',
                       'author': 'RGV Biz Journal',
                       'text': 'Um but they can take all those components, um defer those duties, '
                               'manufacture that vehicle, and at the end of the day, that vehicle has a '
                               'different a duty rate as a completed vehicle.',
                       'tip': 'Um but they can take all those components, um defer those duties, '
                              'manufacture that vehicle, and at the end of the day, that vehicle has a '
                              'different a duty rate as a completed vehicle.',
                       'timestamp': 318,
                       'timestamp_seconds': 318,
                       'timestamp_label': '[00:05:18]',
                       'url': 'https://www.youtube.com/watch?v=7wKBZuhVKDw&t=318s',
                       'markdown': '[00:05:18](https://www.youtube.com/watch?v=7wKBZuhVKDw&t=318s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7wKBZuhVKDw',
                       'title': 'Inside the McAllen foreign trade zone: How it works & why it matters. An '
                                'interview with Mark Garcia',
                       'channel': 'RGV Biz Journal',
                       'author': 'RGV Biz Journal',
                       'text': 'Um occupancy has been averaging around 90 95%.',
                       'tip': 'Um occupancy has been averaging around 90 95%.',
                       'timestamp': 1515,
                       'timestamp_seconds': 1515,
                       'timestamp_label': '[00:25:15]',
                       'url': 'https://www.youtube.com/watch?v=7wKBZuhVKDw&t=1515s',
                       'markdown': '[00:25:15](https://www.youtube.com/watch?v=7wKBZuhVKDw&t=1515s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7Xeo68yTNCU',
                       'title': 'Foreign-Trade Zones in a 20 Percent Tariff Environment W/ Curtis Spencer',
                       'channel': 'Art of Procurement',
                       'author': 'Art of Procurement',
                       'text': 'And then Okay, I got 4 and 1/2 million in savings and it cost you $400,000 '
                               'to operate it.',
                       'tip': 'And then Okay, I got 4 and 1/2 million in savings and it cost you $400,000 '
                              'to operate it.',
                       'timestamp': 691,
                       'timestamp_seconds': 691,
                       'timestamp_label': '[00:11:31]',
                       'url': 'https://www.youtube.com/watch?v=7Xeo68yTNCU&t=691s',
                       'markdown': '[00:11:31](https://www.youtube.com/watch?v=7Xeo68yTNCU&t=691s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '7Xeo68yTNCU',
                       'title': 'Foreign-Trade Zones in a 20 Percent Tariff Environment W/ Curtis Spencer',
                       'channel': 'Art of Procurement',
                       'author': 'Art of Procurement',
                       'text': "It It's all customs want is beginning balance plus receipts minus "
                               'shipments equals ending balance plus or minus adjustments, right?',
                       'tip': "It It's all customs want is beginning balance plus receipts minus shipments "
                              'equals ending balance plus or minus adjustments, right?',
                       'timestamp': 1002,
                       'timestamp_seconds': 1002,
                       'timestamp_label': '[00:16:42]',
                       'url': 'https://www.youtube.com/watch?v=7Xeo68yTNCU&t=1002s',
                       'markdown': '[00:16:42](https://www.youtube.com/watch?v=7Xeo68yTNCU&t=1002s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'q7d0u1UJaH4',
                       'title': 'Fundamentals of using a Foreign Trade Zone (abbreviated version).',
                       'channel': 'SiliconValleyUSEAC',
                       'author': 'SiliconValleyUSEAC',
                       'text': 'You can set up a process with CBP s that you only file one entry per week '
                               'so one merchandise processing fee one broker fee for the week.',
                       'tip': 'You can set up a process with CBP s that you only file one entry per week '
                              'so one merchandise processing fee one broker fee for the week.',
                       'timestamp': 898,
                       'timestamp_seconds': 898,
                       'timestamp_label': '[00:14:58]',
                       'url': 'https://www.youtube.com/watch?v=q7d0u1UJaH4&t=898s',
                       'markdown': '[00:14:58](https://www.youtube.com/watch?v=q7d0u1UJaH4&t=898s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'q7d0u1UJaH4',
                       'title': 'Fundamentals of using a Foreign Trade Zone (abbreviated version).',
                       'channel': 'SiliconValleyUSEAC',
                       'author': 'SiliconValleyUSEAC',
                       'text': "It's 120 days from the time you submit the application to us until the "
                               'time a decision is made.',
                       'tip': "It's 120 days from the time you submit the application to us until the time "
                              'a decision is made.',
                       'timestamp': 1724,
                       'timestamp_seconds': 1724,
                       'timestamp_label': '[00:28:44]',
                       'url': 'https://www.youtube.com/watch?v=q7d0u1UJaH4&t=1724s',
                       'markdown': '[00:28:44](https://www.youtube.com/watch?v=q7d0u1UJaH4&t=1724s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'skBo_70cY3I',
                       'title': 'Embracing Technology to Deliver a Compliant Global Supply Chain Within a '
                                'Foreign Trade Zone (FTZ)',
                       'channel': 'SupplyChainBrain',
                       'author': 'SupplyChainBrain',
                       'text': 'So as a US manufacturer not in an ftz if I make 10 000 cars the duty I '
                               'will pay on those imported foreign tires is 48 000 and for the batteries '
                               "it'll be 14 000.",
                       'tip': 'So as a US manufacturer not in an ftz if I make 10 000 cars the duty I will '
                              "pay on those imported foreign tires is 48 000 and for the batteries it'll "
                              'be 14 000.',
                       'timestamp': 1109,
                       'timestamp_seconds': 1109,
                       'timestamp_label': '[00:18:29]',
                       'url': 'https://www.youtube.com/watch?v=skBo_70cY3I&t=1109s',
                       'markdown': '[00:18:29](https://www.youtube.com/watch?v=skBo_70cY3I&t=1109s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'skBo_70cY3I',
                       'title': 'Embracing Technology to Deliver a Compliant Global Supply Chain Within a '
                                'Foreign Trade Zone (FTZ)',
                       'channel': 'SupplyChainBrain',
                       'author': 'SupplyChainBrain',
                       'text': "The most difficult ftz to implement is your first FTC uh because you're "
                               "learning a new language right there's a whole new set of rules.",
                       'tip': "The most difficult ftz to implement is your first FTC uh because you're "
                              "learning a new language right there's a whole new set of rules.",
                       'timestamp': 2868,
                       'timestamp_seconds': 2868,
                       'timestamp_label': '[00:47:48]',
                       'url': 'https://www.youtube.com/watch?v=skBo_70cY3I&t=2868s',
                       'markdown': '[00:47:48](https://www.youtube.com/watch?v=skBo_70cY3I&t=2868s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ixeCwd7aTnQ',
                       'title': 'Third-Party Logistics Explained: Benefits of 3PL & Foreign Trade Zones '
                                'for Your Business',
                       'channel': 'Tri-Link FTZ',
                       'author': 'Tri-Link FTZ',
                       'text': 'Well, the first thing that makes Triink different from other 3PL providers '
                               "is we've been in the three FTZ business for 34 years.",
                       'tip': 'Well, the first thing that makes Triink different from other 3PL providers '
                              "is we've been in the three FTZ business for 34 years.",
                       'timestamp': 794,
                       'timestamp_seconds': 794,
                       'timestamp_label': '[00:13:14]',
                       'url': 'https://www.youtube.com/watch?v=ixeCwd7aTnQ&t=794s',
                       'markdown': '[00:13:14](https://www.youtube.com/watch?v=ixeCwd7aTnQ&t=794s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ixeCwd7aTnQ',
                       'title': 'Third-Party Logistics Explained: Benefits of 3PL & Foreign Trade Zones '
                                'for Your Business',
                       'channel': 'Tri-Link FTZ',
                       'author': 'Tri-Link FTZ',
                       'text': 'Quota goods can only enter the United States on a quarterly basis.',
                       'tip': 'Quota goods can only enter the United States on a quarterly basis.',
                       'timestamp': 867,
                       'timestamp_seconds': 867,
                       'timestamp_label': '[00:14:27]',
                       'url': 'https://www.youtube.com/watch?v=ixeCwd7aTnQ&t=867s',
                       'markdown': '[00:14:27](https://www.youtube.com/watch?v=ixeCwd7aTnQ&t=867s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iiX9lgK74_I',
                       'title': 'Warehousing Unboxed Episode Seven - Bonded Warehouse, FTZs, and Other '
                                'Value-Adds for Global Trade',
                       'channel': 'International Warehouse Logistics Association',
                       'author': 'International Warehouse Logistics Association',
                       'text': "So it's I would say it's smarter to go less square footage fill it up and "
                               'then expand versus going in super super heavy without a client that you '
                               "don't currently have.",
                       'tip': "So it's I would say it's smarter to go less square footage fill it up and "
                              'then expand versus going in super super heavy without a client that you '
                              "don't currently have.",
                       'timestamp': 1215,
                       'timestamp_seconds': 1215,
                       'timestamp_label': '[00:20:15]',
                       'url': 'https://www.youtube.com/watch?v=iiX9lgK74_I&t=1215s',
                       'markdown': '[00:20:15](https://www.youtube.com/watch?v=iiX9lgK74_I&t=1215s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iiX9lgK74_I',
                       'title': 'Warehousing Unboxed Episode Seven - Bonded Warehouse, FTZs, and Other '
                                'Value-Adds for Global Trade',
                       'channel': 'International Warehouse Logistics Association',
                       'author': 'International Warehouse Logistics Association',
                       'text': 'So having a WMS in place that tracks uh all of their compliance is very '
                               'important a a sheet of paper and a pen will not work.',
                       'tip': 'So having a WMS in place that tracks uh all of their compliance is very '
                              'important a a sheet of paper and a pen will not work.',
                       'timestamp': 2084,
                       'timestamp_seconds': 2084,
                       'timestamp_label': '[00:34:44]',
                       'url': 'https://www.youtube.com/watch?v=iiX9lgK74_I&t=2084s',
                       'markdown': '[00:34:44](https://www.youtube.com/watch?v=iiX9lgK74_I&t=2084s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'tOISJzBhyZ8',
                       'title': 'Understanding Foreign Trade Zone #99 (Delaware)',
                       'channel': 'Delaware Division of Small Business',
                       'author': 'Delaware Division of Small Business',
                       'text': 'Over the course of a year you owe 299 thousand dollars in merchandise '
                               'processing fees if you could remove the merchandise processing fee per '
                               'shipment and make it a weekly cost of 575 dollars you would owe just '
                               'twenty nine thousand nine hundred dollars per year.',
                       'tip': 'Over the course of a year you owe 299 thousand dollars in merchandise '
                              'processing fees if you could remove the merchandise processing fee per '
                              'shipment and make it a weekly cost of 575 dollars you would owe just twenty '
                              'nine thousand nine hundred dollars per year.',
                       'timestamp': 209,
                       'timestamp_seconds': 209,
                       'timestamp_label': '[00:03:29]',
                       'url': 'https://www.youtube.com/watch?v=tOISJzBhyZ8&t=209s',
                       'markdown': '[00:03:29](https://www.youtube.com/watch?v=tOISJzBhyZ8&t=209s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-wPbdd02Eko',
                       'title': 'Windsor-Essex Foreign Trade Zone (FTZ)',
                       'channel': 'Invest WindsorEssex',
                       'author': 'Invest WindsorEssex',
                       'text': "An ftz enables companies to defer Duty payments on merchandise until it's "
                               'entered into Canadian Commerce.',
                       'tip': "An ftz enables companies to defer Duty payments on merchandise until it's "
                              'entered into Canadian Commerce.',
                       'timestamp': 35,
                       'timestamp_seconds': 35,
                       'timestamp_label': '[00:00:35]',
                       'url': 'https://www.youtube.com/watch?v=-wPbdd02Eko&t=35s',
                       'markdown': '[00:00:35](https://www.youtube.com/watch?v=-wPbdd02Eko&t=35s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'oW3tleAh4g0',
                       'title': 'What are Foreign Trade Zones (FTZs)',
                       'channel': 'OnScent Marketing',
                       'author': 'OnScent Marketing',
                       'text': 'So effectively, for now at least, the government has removed the inverted '
                               'tariff benefit for most manufacturers, resulting in a totally different '
                               'kind of FTZ environment for companies that are manufacturing.',
                       'tip': 'So effectively, for now at least, the government has removed the inverted '
                              'tariff benefit for most manufacturers, resulting in a totally different '
                              'kind of FTZ environment for companies that are manufacturing.',
                       'timestamp': 525,
                       'timestamp_seconds': 525,
                       'timestamp_label': '[00:08:45]',
                       'url': 'https://www.youtube.com/watch?v=oW3tleAh4g0&t=525s',
                       'markdown': '[00:08:45](https://www.youtube.com/watch?v=oW3tleAh4g0&t=525s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q7.'}]}
