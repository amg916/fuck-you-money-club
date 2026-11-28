from __future__ import annotations

CHAPTER_3 = {'id': 'Q3',
 'chapter_id': 'Q3',
 'chapter_number': 3,
 'question_number': 3,
 'slug': 'powering-ai-data-centers-behind-the-meter',
 'question_prompt': 'Why are AI data centers buying their own power, and how do behind-the-meter gas and '
                    "on-site generation deals get structured where the grid can't deliver?",
 'kicker': 'Q3 / THE BIG MONEY PLAYBOOKS',
 'title': 'Powering AI Data Centers Behind the Meter',
 'subtitle': 'On-site natural gas generation and bridge power, behind-the-meter contracting and legal '
             'structure, rising rack densities and high-density colocation, interconnection queue delays, '
             'prefabricated and modular build methods, the electricity-to-inference stack, and why a '
             'nearby transmission line does not mean available power',
 'layout_template': 'financial_analysis',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners converge on one diagnosis: the wire is the constraint, not the chips. '
                      'Scott Johnson at Sapphire Gas Solutions reports the grid already sitting at 95% '
                      'capacity and a five-to-seven-year gap that virtual pipelines bridge at two to three '
                      'times pipeline gas cost while skipping a $15 million ten-mile pipeline build. Jamie '
                      'Smith at Stella Power puts grid interconnection at two to five to even seven years '
                      'and pairs one megawatt of two-hour storage per megawatt of generation. Pooya Kabiri '
                      'at METIS Power sells against a three-to-five-year queue and treats the 250 ton per '
                      'year air threshold as a design input. Disagreements are sharp: Johnson dismisses '
                      'solar on cost, Dylan at Inside Climate News reports soot and resident backlash, and '
                      'Smith concedes on-site generation is more expensive than grid power [Not Your Story '
                      '— dmsXvhw5aBc @ 00:11:06] [Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57] [Data '
                      'Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:09:52] [Not Your '
                      'Story — dmsXvhw5aBc @ 00:07:38] [Phillips Lytle LLP — W3zDXWoxRMs @ 00:06:46]',
 'key_metrics': [{'label': 'Pipeline Build Cost Avoided Per Ten-Mile Lateral',
                  'metric': 'Pipeline Build Cost Avoided Per Ten-Mile Lateral',
                  'value': '$15 million',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Scott Johnson prices pipeline construction at $1.5M per mile and asks '
                             'whether a site ten miles from the line has $15 million in its budget, which '
                             'is the exact CapEx a virtual pipeline avoids.',
                  'source': '[Not Your Story — dmsXvhw5aBc @ 00:11:00] [Congress in Context — QynJvN7dgOk '
                            '@ 00:13:38]'},
                 {'label': 'Grid Interconnection Wait For Firm Power',
                  'metric': 'Grid Interconnection Wait For Firm Power',
                  'value': 'two to five to even seven years or beyond',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Jamie Smith of Stella Power Company states the interconnection queue '
                             'timeline that pushes offtakers toward colocated behind-the-meter generation.',
                  'source': '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57]'},
                 {'label': 'Storage Sized Per Megawatt Of Generation',
                  'metric': 'Storage Sized Per Megawatt Of Generation',
                  'value': 'one megawatt of storage, two hour duration',
                  'confidence': 'attributed_practitioner_claim',
                  'context': "Smith describes Stella's standard design ratio of storage to generation "
                             'inside the behind-the-meter plant architecture.',
                  'source': '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24]'},
                 {'label': 'CNG Tube Trailer Payload And Fill Rate',
                  'metric': 'CNG Tube Trailer Payload And Fill Rate',
                  'value': '450,000 to 470,000 cubic feet at roughly 90% fill',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Johnson gives the average Hydra, Quantum, or Hexagon trailer volume and '
                             'explains heat of compression limits usable fill.',
                  'source': '[Not Your Story — dmsXvhw5aBc @ 00:08:40]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['Every operator working this trade starts from the same diagnosis: the '
                              'socket, not the software, is the ceiling. Swoosh Economics frames it '
                              'bluntly, calling the ability to get enough clean reliable electricity the '
                              'number one bottleneck for scaling AI [Swoosh Economics — GFa5BI9L-yg @ '
                              '00:00:55]. Scott Johnson of Sapphire Gas Solutions quantifies the squeeze '
                              'from the supply side, reporting the grid already running at 95% capacity '
                              'and explaining that a nameplate 500 megawatt plant is actually producing '
                              '480 to 500 megawatts and must hold 90% to 95% availability year-round, so '
                              'there is no hidden headroom to hand a new load [Not Your Story — '
                              'dmsXvhw5aBc @ 00:03:40] [Not Your Story — dmsXvhw5aBc @ 00:05:33]. Leo Cui '
                              'reaches the same conclusion from the queue data, stating the grid '
                              'physically cannot say yes [Leo Cui, Ph.D., CFA — ckoi0RTEgcY @ 00:11:20]. '
                              'The scale comparison every speaker uses is municipal: Johnson notes a data '
                              'center asking for 500 megawatts is asking for what the entire town uses '
                              '[Not Your Story — dmsXvhw5aBc @ 00:05:52], and Dylan at Inside Climate News '
                              'reports the largest facilities can use as much power or more than a large '
                              'city while small ones consume as much as thousands of average homes [KXAN — '
                              'vY70DYcDrJ0 @ 00:00:19].',
                              'The second consensus point is that waiting in line is not a strategy. Jamie '
                              'Smith of Stella Power Company puts grid power at two to five to even seven '
                              'years or beyond, with some hyperscaler discussions stretching to 10 plus '
                              'years [Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57] [Phillips Lytle LLP — '
                              'W3zDXWoxRMs @ 00:10:48]. Pooya Kabiri of METIS Power cites a utility '
                              'interconnection queue of three to five years and argues that siting gas '
                              'generation next to an existing pipeline is simply faster [Data Center Sales '
                              "& Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:09:52]. Kabiri's framing "
                              'of the grid is instructive: he calls it the largest machine humans built, '
                              'designed for small pockets to millions, and says plainly that he is not '
                              'claiming the grid cannot support large loads, only that it prefers not to '
                              '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:07:16] '
                              '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:08:15]. '
                              "Behind-the-meter is the answer all three reach independently, and Smith's "
                              'definition is the working one on the street: producing electricity and '
                              'consuming it on the site, with the plant colocated next to the offtaker '
                              '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:06:46].',
                              'Third, the practitioners agree on fuel and on precedent. Kabiri notes '
                              'cement and automotive plants already self-generate and keep the grid as '
                              'backup, so heavy industry behind the meter is not novel [Data Center Sales '
                              '& Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:07:56]. Johnson reports '
                              'the California Energy Commission said roughly ten years ago that heavy '
                              'industry must go behind the meter with the grid as backup [Not Your Story — '
                              'dmsXvhw5aBc @ 00:21:03]. On fuel choice, Chad at Williams calls US produced '
                              'natural gas the most dispatchable, fastest solution for powering data '
                              'centers and notes low cost gas on an MMBtu equivalent is four times cheaper '
                              'than a barrel of oil [CNBC Television — Xq7yb-I0CPQ @ 00:03:03] [CNBC '
                              'Television — Xq7yb-I0CPQ @ 00:01:46]. Dylan explains why renewables alone '
                              'do not close it: they are intermittent, work best inside a diversified '
                              'grid, and cannot really power a data center, at least not with current '
                              'battery technology [KXAN — vY70DYcDrJ0 @ 00:01:14] [KXAN — vY70DYcDrJ0 @ '
                              '00:01:28]. The baseline prerequisite, per MegaWatt Path, is that a '
                              'transmission line next door is not a plug and nearby infrastructure and '
                              'deliverable power are not the same thing [MegaWatt Path — Lu63VAJnLKU @ '
                              '00:00:16].'],
               'table': {'caption': 'Consensus constraints and the behind-the-meter response as stated by '
                                    'operating practitioners [Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57] '
                                    '[Not Your Story — dmsXvhw5aBc @ 00:03:40]',
                         'headers': ['Constraint',
                                     'Practitioner Figure Or Claim',
                                     'Behind-The-Meter Response',
                                     'Expert Source'],
                         'rows': [['Existing generation fleet has no spare headroom',
                                   'Grid already at 95% capacity; a 500 MW plant produces 480 to 500 MW',
                                   'Build dedicated on-site generation instead of competing for fleet '
                                   'capacity',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:03:40]'],
                                  ['Utility interconnection queue blocks schedule',
                                   'Grid power runs two to five to even seven years or beyond',
                                   'Colocate the plant next to the offtaker and consume power on site',
                                   '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57]'],
                                  ['Queue wait makes utility service non-viable for merchant loads',
                                   'Utility interconnection queue of three to five years',
                                   'Site gas generation directly next to an existing pipeline',
                                   '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                                   '00:09:52]'],
                                  ['Load size rivals a municipality, so utilities stall',
                                   'Largest centers use as much power or more than a large city',
                                   'Texas officials encourage developers to build their own power plants',
                                   '[KXAN — vY70DYcDrJ0 @ 00:00:19]'],
                                  ['Renewables alone cannot carry a continuous compute load',
                                   'Intermittent output cannot power a data center with current battery '
                                   'technology',
                                   'Firm gas generation fills the blanks; renewables stay a grid-side '
                                   'resource',
                                   '[KXAN — vY70DYcDrJ0 @ 00:01:28]'],
                                  ['Adjacent transmission creates a false sense of availability',
                                   "A line isn't a plug; nearby infrastructure is not deliverable power",
                                   'Verify serving utility, transformer rating, and spare capacity before '
                                   'marketing land',
                                   '[MegaWatt Path — Lu63VAJnLKU @ 00:00:16]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ["Johnson's virtual pipeline is the fastest mechanic in the stack. The "
                              'definition he teaches is mechanical: compress or liquefy the gas, move it '
                              'point A to B by truck, store it at the customer site, and flow it as if a '
                              'pipeline existed [Not Your Story — dmsXvhw5aBc @ 00:07:38]. On the CNG '
                              'side, methane is compressed to 3,600 PSI, and because molecules rubbing '
                              'together produce heat of compression, an average Hydra, Quantum, or Hexagon '
                              'tube trailer carrying 450,000 to 470,000 cubic feet only fills to roughly '
                              '90% [Not Your Story — dmsXvhw5aBc @ 00:08:25] [Not Your Story — dmsXvhw5aBc '
                              '@ 00:08:40]. At the site, a pressure reduction skid decants 3,600 PSI down '
                              "to the client's 70 PSI [Not Your Story — dmsXvhw5aBc @ 00:09:58]. On the "
                              'LNG side, heptane, pentane, butane, and propane are stripped to purified '
                              'methane, which shrinks 600 times at cryogenic minus 265 degrees Fahrenheit, '
                              "and Johnson is emphatic that this is not a chemical change, it's a phase "
                              'change [Not Your Story — dmsXvhw5aBc @ 00:09:18] [Not Your Story — '
                              'dmsXvhw5aBc @ 00:09:36]. CNG Delivery runs the same tactic, delivering '
                              'compressed natural gas directly to sites with no infrastructure: no '
                              'permanent pipeline, no problem [CNG Delivery — eeJ-vfhwfKY @ 00:01:17].',
                              'The unit economics are explicit. Johnson prices pipeline gas at $3.50 per '
                              'decatherm, roughly $4 with transmission fees, then prices the virtual '
                              'pipeline at two to three times that cost — and justifies the premium '
                              'because pipeline construction runs $1.5 million per mile, so a line ten '
                              'miles away means asking whether the customer has $15 million in the budget '
                              '[Not Your Story — dmsXvhw5aBc @ 00:10:20] [Not Your Story — dmsXvhw5aBc @ '
                              '00:11:00] [Not Your Story — dmsXvhw5aBc @ 00:11:06]. Storage is sized as an '
                              'arbitrage instrument, not just buffer: a 10 million gallon tank against a '
                              '500 megawatt facility equals five to six days of demand, which is exactly '
                              'the window that mattered when a polar vortex spiked Northeast gas to $120 '
                              'to $140 per decatherm before falling back to the teens in two to three days '
                              '[Not Your Story — dmsXvhw5aBc @ 00:31:54] [Not Your Story — dmsXvhw5aBc @ '
                              "00:32:31]. Smith's counterweight on the plant side is honest: on-site "
                              'generation is more expensive than grid power, and data centers are learning '
                              'realism without paying $400 power [Phillips Lytle LLP — W3zDXWoxRMs @ '
                              '00:20:04].',
                              "Plant architecture and permitting run in parallel. Smith's standard design "
                              'adds one megawatt of storage at two hour duration for every megawatt of '
                              'generation, oversizes for three nines reliability in worst conditions '
                              'accounting for heat and altitude derate, and delivers at 35 KV or 34.5 KV; '
                              'simulations show plus four nines but he commercially signs for less '
                              '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24] [Phillips Lytle LLP — '
                              'W3zDXWoxRMs @ 00:22:20]. He sets 10, 15, 20, 25 modularized containers on '
                              'site, each with its own exhaust gas treatment on a common switchgear bus, '
                              'and chose the turbine size because it is dry-fired and consumes no water '
                              '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:29:42] [Phillips Lytle LLP — '
                              "W3zDXWoxRMs @ 00:31:06]. Kabiri's permitting mechanic is the hard gating "
                              'number: treat the 250 ton per year major-source threshold as a project '
                              'requirement rather than a roadblock, because the major-source path means 12 '
                              'to 24 months of air dispersion modeling and public hearings, and regional '
                              'limits swing from Wyoming capped at 250 ton per year to Dallas severe '
                              'non-attainment at roughly 70 ton per year [Data Center Sales & Marketing '
                              'Institute (DCSMI) — W7snbBW_JoA @ 00:12:22] [Data Center Sales & Marketing '
                              'Institute (DCSMI) — W7snbBW_JoA @ 00:14:37].'],
               'table': {'caption': 'Street mechanics, pricing, and sizing figures as taught by the '
                                    'operators [Not Your Story — dmsXvhw5aBc @ 00:11:06] [Phillips Lytle '
                                    'LLP — W3zDXWoxRMs @ 00:16:24]',
                         'headers': ['Mechanic Or Tool',
                                     'Spoken Specification',
                                     'Operator Use Case',
                                     'Expert Source'],
                         'rows': [['CNG tube trailer decant to site load',
                                   "Compressed to 3,600 PSI and reduced to the client's 70 PSI by skid",
                                   'Flow gas as if a pipeline existed while the real lateral is years out',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:09:58]'],
                                  ['LNG phase change for dense trucking',
                                   'Purified methane shrinks 600 times, cryogenic at minus 265 degrees '
                                   'Fahrenheit',
                                   'Move far more energy per truck to sites with no firm transport',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:09:36]'],
                                  ['Virtual pipeline pricing versus pipeline CapEx',
                                   'Priced at two to three times pipeline gas while avoiding the build '
                                   'cost',
                                   'Sell speed to offtakers who will not fund a greenfield lateral',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:11:06]'],
                                  ['On-site storage sized as price arbitrage',
                                   'A 10 million gallon tank equals five to six days of a 500 MW facility',
                                   'Ride out spikes instead of buying into a vortex-priced spot market',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:31:54]'],
                                  ['Generation plus storage ratio in plant design',
                                   'One megawatt of storage at two hour duration per megawatt of '
                                   'generation',
                                   'Hold reliability targets through derate and maintenance windows',
                                   '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24]'],
                                  ['Air permit threshold as a design input',
                                   'The 250 ton per year major-source threshold treated as a requirement',
                                   'Pick emissions-per-megawatt equipment that keeps the fast permit path '
                                   'open',
                                   '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                                   '00:12:22]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'What The Operators Actually Do Differently',
                           'body': 'The edge is not the turbine, it is sequencing and qualification. '
                                   'Kabiri runs permitting simultaneously with equipment selection rather '
                                   'than in series [Data Center Sales & Marketing Institute (DCSMI) — '
                                   'W7snbBW_JoA @ 00:15:36], while Johnson sells against the '
                                   'five-to-seven-year gap that is his entire entry point [Not Your Story '
                                   '— dmsXvhw5aBc @ 00:07:01].',
                           'items': ['Run the air permit in parallel with equipment selection; Kabiri '
                                     'warns sequencing them kills the schedule [Data Center Sales & '
                                     'Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:15:36].',
                                     'Price the bridge against avoided CapEx, not against commodity gas: '
                                     '$1.5 million per mile means a ten-mile lateral is a $15 million ask '
                                     '[Not Your Story — dmsXvhw5aBc @ 00:11:00]. [Native Organizers '
                                     'Alliance — 69LpmkDhLIE @ 00:48:07]',
                                     'Sell the engineer and the CFO at the same time or the deal dies, per '
                                     'Kabiri [Data Center Sales & Marketing Institute (DCSMI) — '
                                     'W7snbBW_JoA @ 00:32:06].',
                                     'Screen land on gas permittability and proximity to firm transport '
                                     'first; Smith notes 10,000 acres with no gas within miles gets '
                                     'expensive fast [Phillips Lytle LLP — W3zDXWoxRMs @ 00:13:12].']},
               'sop_steps': [{'step': 1,
                              'title': 'Qualify The Site Before Anyone Markets It As Powered',
                              'action': 'Confirm the serving utility, available capacity, required '
                                        'studies, upgrade scope, and a realistic service date.',
                              'detail': 'MegaWatt Path runs five diligence questions and insists you '
                                        'evaluate power availability before marketing land as data center '
                                        'ready, not after, because the company that owns the line may not '
                                        'be the utility that would serve the site at all [MegaWatt Path — '
                                        'Lu63VAJnLKU @ 00:02:38] [MegaWatt Path — Lu63VAJnLKU @ '
                                        '00:00:33].'},
                             {'step': 2,
                              'title': 'Screen For Gas Permittability And Firm Transport',
                              'action': 'Rank candidate parcels by gas permittability and proximity to '
                                        'firm transport before engineering spend.',
                              'detail': 'Smith screens land exactly this way and notes that without firm '
                                        'transport you land in the secondary market paying pricier gas, '
                                        'and that a parcel with no gas within miles gets expensive '
                                        '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:13:12].'},
                             {'step': 3,
                              'title': 'Bridge The Gap With A Virtual Pipeline',
                              'action': 'Deploy trucked CNG or LNG with on-site storage and a pressure '
                                        'reduction skid while the permanent lateral is developed.',
                              'detail': 'Johnson compresses to 3,600 PSI, trucks 450,000 to 470,000 cubic '
                                        "feet per trailer at roughly 90% fill, and decants to the client's "
                                        '70 PSI — and reports running a 50 or 100 MW data center in a '
                                        "matter of days is not just achievable, it's being done [Not Your "
                                        'Story — dmsXvhw5aBc @ 00:08:40] [Not Your Story — dmsXvhw5aBc @ '
                                        '00:52:23].'},
                             {'step': 4,
                              'title': 'Build The Permanent Behind-The-Meter Plant In Modules',
                              'action': 'Set modular generation containers on a common bus with storage '
                                        'sized per megawatt and nominate gas day ahead.',
                              'detail': 'Smith sets 10, 15, 20, 25 containers each with its own exhaust '
                                        'gas treatment on common switchgear, adds one megawatt of two-hour '
                                        'storage per megawatt of generation, and warns that a customer '
                                        'asking for 300 megawatts a day on a 300 megawatt data center is '
                                        'terribly inefficient [Phillips Lytle LLP — W3zDXWoxRMs @ '
                                        '00:29:42] [Phillips Lytle LLP — W3zDXWoxRMs @ 00:19:08].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ["Scott Johnson's playbook starts from a refusal to wait: he treats the "
                              'five-to-seven-year lag between a data center asking for load and a pipeline '
                              'lateral actually arriving as the entire business, bridging it by '
                              'compressing or liquefying methane and trucking it to site so gas flows as '
                              'if the pipe already existed [Not Your Story — dmsXvhw5aBc @ 00:07:01]. He '
                              'prices that bridge openly at two to three times the cost of pipeline gas, '
                              'which runs about $3.50 a decatherm plus transmission fees, and argues the '
                              'premium is cheap against a lateral at $1.5 million per mile, meaning $15 '
                              'million if the pipeline sits 10 miles away [Not Your Story — dmsXvhw5aBc @ '
                              '00:11:00]. InvestTalk describes the opposite instinct dominating the field '
                              'right now: most operators connect to existing natural gas lines and stand '
                              'up their own mini power plants using gas turbines rather than paying for '
                              'molecules on wheels [InvestTalk — mKPsJX75w2w @ 00:02:19]. Jamie Smith '
                              'splits the difference and warns both camps about the honest comparison, '
                              'noting on-site generation is more expensive than grid power and that data '
                              'centers are only now learning realism without having to pay $400 power '
                              '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:20:04].',
                              'The equipment fight is just as real. Jamie Smith separates the market into '
                              'two prime movers with different heritages, reciprocating gas engines that '
                              'grew out of backup duty and behave like a scaled-up gasoline car engine, '
                              'versus combustion gas turbines that were built for prime power from the '
                              'beginning [Phillips Lytle LLP — W3zDXWoxRMs @ 00:14:01]. Stella oversizes '
                              'whichever one it picks, adding one megawatt of storage at two-hour duration '
                              'for every megawatt of generation and engineering toward three nines under '
                              'worst-case heat and altitude D-rate rather than nameplate conditions '
                              '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:40]. Swoosh Economics describes '
                              "the same architecture from the buyer's side as a sequence rather than a "
                              'box: when the grid drops, the battery system kicks in and bridges in '
                              'milliseconds rather than seconds, so the servers never miss a beat, then '
                              'on-site solar or wind keeps feeding the local system before heavy-duty gas '
                              'generators fire up for a sustained outage [Swoosh Economics — GFa5BI9L-yg @ '
                              '00:03:49]. Pooya Kabiri lands in the same place commercially, framing '
                              'generation paired with storage as the millisecond-response microgrid buyers '
                              'now specify and summarizing the whole sell as translating megawatt to '
                              'months [Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                              '00:42:17].',
                              'On alternatives the practitioners split hard. Dylan, reporting from Texas, '
                              'says renewables work best when they are inside the grid precisely because '
                              'they are intermittent and do not generate energy all the time, and that by '
                              'themselves they cannot really power a data center, at least not with '
                              'current battery technology, which is why developers are reaching back '
                              'toward natural gas [KXAN — vY70DYcDrJ0 @ 00:01:28]. CNG Delivery sells the '
                              'hybrid instead, pitching natural gas generators combined with renewables '
                              'like solar or wind plus battery storage as the mix that holds reliability '
                              'and sustainability together [CNG Delivery — eeJ-vfhwfKY @ 00:01:33]. Scott '
                              'Johnson is blunter, calling solar too expensive per megawatt and pointing '
                              'at the landfill and recycling problem it leaves behind, while recalling '
                              'that California regulators told heavy industry roughly 10 years ago to move '
                              'behind the meter and keep the grid only as backup [Not Your Story — '
                              "dmsXvhw5aBc @ 00:21:40]. Jamie Smith's counterweight is nuclear, and even "
                              'there he expects small modular reactors to need gas standing behind them to '
                              'hold 99.9% uptime, with bridges of five, seven years before anything else '
                              'carries the load [Phillips Lytle LLP — W3zDXWoxRMs @ 00:46:21].'],
               'key_metrics': [{'label': 'Virtual pipeline premium over pipeline gas',
                                'metric': 'Virtual pipeline premium over pipeline gas',
                                'value': '2x to 3x the cost of pipeline gas',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Scott Johnson prices trucked molecules above pipeline gas but '
                                           'against a $15 million lateral the customer may not have '
                                           'budgeted.',
                                'source': '[Not Your Story — dmsXvhw5aBc @ 00:11:06]'},
                               {'label': 'Storage paired to each megawatt of generation',
                                'metric': 'Storage paired to each megawatt of generation',
                                'value': 'One megawatt of storage, two hour duration',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Jamie Smith's standard Stella design ratio behind the meter, "
                                           'sized for three nines in worst conditions.',
                                'source': '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24]'},
                               {'label': 'Switch Evo cabinet density claim',
                                'metric': 'Switch Evo cabinet density claim',
                                'value': 'More than 2 megawatts per cabinet',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Nick Prosser notes the Evo design mixes air and liquid to chip '
                                           "and claims density far beyond today's hardware.",
                                'source': '[Data Center Hunter — F_7fkjN8Zek @ 00:03:12]'}],
               'table': {'caption': 'Side-by-side playbooks where the practitioners openly diverge on '
                                    'fuel, iron, density, and grid posture [Phillips Lytle LLP — '
                                    'W3zDXWoxRMs @ 00:14:01]',
                         'headers': ['Decision Point', 'Playbook A', 'Playbook B', 'Expert Source'],
                         'rows': [['Fuel delivery when the pipeline sits ten miles away',
                                   'Trucked virtual pipeline priced at two to three times pipeline gas',
                                   'Build the lateral at $1.5 million per mile, $15 million total',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:11:00]'],
                                  ['Getting power faster than the interconnection queue allows',
                                   'Wait two to five to even seven years or beyond for grid power',
                                   'Site gas generation next to an existing pipeline instead of queuing',
                                   '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:05:57]; [Data Center Sales & '
                                   'Marketing Institute (DCSMI) — W7snbBW_JoA @ 00:09:52]'],
                                  ['Choosing the prime mover for a behind-the-meter plant',
                                   'Reciprocating gas engines carrying a backup power heritage',
                                   'Combustion gas turbines built for prime power duty from the start',
                                   '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:14:01]'],
                                  ['Reaching extreme rack density through a colocation provider',
                                   'Switch Evo mixes air and liquid, claiming more than 2 megawatts per '
                                   'cabinet',
                                   'Digital Realty runs 30 to over 150 kilowatts per rack across roughly '
                                   '170 data centers',
                                   '[Data Center Hunter — F_7fkjN8Zek @ 00:03:49]'],
                                  ['Building the shell around AI-ready power and thermal blocks',
                                   'Traditional sequential build with materials arriving individually, '
                                   'progressing ground-up',
                                   'Prefabricated blocks built and tested in controlled factory '
                                   'environments before shipping',
                                   '[Vertiv — TXRAZ16HVHY @ 00:00:42]'],
                                  ['Deciding whether the private plant touches the grid at all',
                                   'In many cases the private power plants simply will not be connected',
                                   'Others connect, sending a small amount to the grid and a large amount '
                                   'to private customers',
                                   '[KXAN — vY70DYcDrJ0 @ 00:02:04]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['Air permitting is where Pooya Kabiri says these projects actually die, and '
                              'his fix is educational rather than technical. He teaches buyers to treat '
                              'the 250 ton per year major-source threshold as a design requirement instead '
                              'of a roadblock, because crossing it drops the project into a major-source '
                              'permitting path of 12 to 24 months of air dispersion modeling and public '
                              'hearings before a single generator ships [Data Center Sales & Marketing '
                              'Institute (DCSMI) — W7snbBW_JoA @ 00:12:22]. That ceiling is regional, not '
                              'national: Wyoming is capped at 250 tons per year while Dallas, sitting in '
                              'severe non-attainment, allows roughly 70 tons per year, so identical '
                              'equipment sizes out completely differently depending on the zone it lands '
                              'in [Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                              "00:14:37]. Jamie Smith's version of the trap is geographic rather than "
                              'numeric, pointing out that a gigawatt in downtown Houston sits inside a '
                              'nonattainment zone and is simply not doable in six months no matter how '
                              'much capital stands behind it [Phillips Lytle LLP — W3zDXWoxRMs @ '
                              '00:38:46]. InvestTalk reports the shortcut and its consequence, noting xAI '
                              "bought a batch of gas turbines and actually didn't go through regulatory "
                              'approval, while most other operators run the process so siting stays away '
                              'from city centers [InvestTalk — mKPsJX75w2w @ 00:01:28].',
                              'The second bottleneck is iron. Jamie Smith went long on turbines through '
                              "Solar Gas Turbines, and even as an early mover those turbines don't get "
                              'delivered until mid-28 [Phillips Lytle LLP — W3zDXWoxRMs @ 00:26:18]. The '
                              'vendor posture hardened as the order book filled: lead times slid from 18 '
                              'months out to 2028, factories are booked into 28 and 29, and OEMs who once '
                              "high-fived over an order for three generators now don't even want to pick "
                              "up the phone if the buyer isn't ordering 400 or 500 megawatts [Phillips "
                              'Lytle LLP — W3zDXWoxRMs @ 00:28:04]. Leo Cui quantifies the same squeeze '
                              'upstream of the fence line, describing an interconnection queue running '
                              'four to five years with roughly 410 gigawatts waiting and 87% of that queue '
                              'being data centers, while transformers carry 2.5 to 4 year lead times at '
                              'prices up about 80% [Leo Cui, Ph.D., CFA — ckoi0RTEgcY @ 00:11:49]. Swoosh '
                              "Economics reads the same shortage off the supplier's books, with Eaton "
                              'sitting on a record electrical backlog of nearly 20 billion and the plain '
                              "conclusion that they can't make this stuff fast enough [Swoosh Economics — "
                              'GFa5BI9L-yg @ 00:07:22].',
                              'Day-to-day economics then break on fuel scheduling and sales discipline. '
                              'Gas has to be nominated a day ahead, so Jamie Smith calls it terribly '
                              'inefficient when a customer simply says it has a 300 megawatt data center '
                              'and wants 300 megawatts a day, and he adds that a single lateral forces '
                              'maintenance scheduling around one pipe while a second lateral is pretty '
                              'damn expensive [Phillips Lytle LLP — W3zDXWoxRMs @ 00:19:08]. Pooya '
                              "Kabiri's bleed is commercial instead of mechanical: unvetted inquiries turn "
                              'into cycles stretching past a year, and the tire-kickers learn what they '
                              'needed to learn and move on, leaving the seller with all the time, energy '
                              'and engineering resources spent [Data Center Sales & Marketing Institute '
                              '(DCSMI) — W7snbBW_JoA @ 00:30:24]. The cost of getting any of it wrong is '
                              'priced by CNG Delivery, which warns that when a data center goes down even '
                              'for a minute the costs are staggering, over $5,000 a minute gone just like '
                              'that [CNG Delivery — eeJ-vfhwfKY @ 00:00:16]. MegaWatt Path closes the loop '
                              'on land, stressing that preliminary guidance from a utility is not a '
                              'service commitment and that required work may involve equipment '
                              'procurement, permitting and construction [MegaWatt Path — Lu63VAJnLKU @ '
                              '00:01:41].'],
               'key_metrics': [{'label': 'Major-source air permit threshold',
                                'metric': 'Major-source air permit threshold',
                                'value': '250 tons per year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Pooya Kabiri teaches buyers to treat the threshold as a '
                                           'project requirement rather than a roadblock.',
                                'source': '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA '
                                          '@ 00:12:22]'},
                               {'label': 'Dallas severe non-attainment ceiling',
                                'metric': 'Dallas severe non-attainment ceiling',
                                'value': 'Roughly 70 tons per year',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Same equipment permits very differently by zone, against '
                                           "Wyoming's 250 ton per year cap.",
                                'source': '[Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA '
                                          '@ 00:14:37]'},
                               {'label': 'Transformer lead time and price move',
                                'metric': 'Transformer lead time and price move',
                                'value': '2.5 to 4 years, prices up about 80%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Leo Cui places transformers alongside a four to five year '
                                           'interconnection queue as the hard constraint.',
                                'source': '[Leo Cui, Ph.D., CFA — ckoi0RTEgcY @ 00:11:49]'},
                               {'label': 'Cost of data center downtime',
                                'metric': 'Cost of data center downtime',
                                'value': 'Over $5,000 a minute',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'CNG Delivery uses the per-minute loss to justify gas '
                                           'generation and mobile fuel delivery.',
                                'source': '[CNG Delivery — eeJ-vfhwfKY @ 00:00:16]'}],
               'table': {'caption': 'Failure modes the practitioners hit firsthand, how each one surfaces, '
                                    'and the counter-move they now run [Data Center Sales & Marketing '
                                    'Institute (DCSMI) — W7snbBW_JoA @ 00:15:36]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up On Site',
                                     'Practitioner Counter-Move',
                                     'Expert Source'],
                         'rows': [['Treating a nearby transmission line as available power',
                                   'Not every substation even has step-down transformers for a large new '
                                   'load',
                                   'Verify transformer rating, existing demand, and wider network '
                                   'capability first',
                                   '[MegaWatt Path — Lu63VAJnLKU @ 00:00:50]'],
                                  ['Confusing pipeline capacity with deliverable gas volume',
                                   'A new turbine does not mean capacity to run the entire 500 megawatts',
                                   'Confirm firm volume behind the pipe before committing the load',
                                   '[Not Your Story — dmsXvhw5aBc @ 00:06:10]'],
                                  ['Permitting consuming more time and money than the steel',
                                   'Projects stall long before any equipment is installed in the ground',
                                   'Budget permitting as the longer line item, ahead of procurement',
                                   '[CNBC Television — Xq7yb-I0CPQ @ 00:00:48]'],
                                  ['Skipping regulatory approval on self-owned gas turbines',
                                   "xAI bought a batch of turbines and didn't go through regulatory "
                                   'approval',
                                   'Run the process so siting is not too close to city centers',
                                   '[InvestTalk — mKPsJX75w2w @ 00:01:28]'],
                                  ['Flat day-ahead gas nomination against a ramping load',
                                   'Customer asks for 300 megawatts a day for a 300 megawatt data center',
                                   'Nominate against how the load actually behaves, not nameplate',
                                   '[Phillips Lytle LLP — W3zDXWoxRMs @ 00:19:08]'],
                                  ['Colocation density promised at brand level, not building level',
                                   'Plenty of providers support high density on paper only',
                                   'Get density and the date in writing, and ask who maintains the liquid '
                                   'cooling',
                                   '[Data Center Hunter — F_7fkjN8Zek @ 00:06:11]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Five Answers Before You Call A Site Powered',
                           'body': 'Before marketing acreage or signing an offtake, MegaWatt Path says you '
                                   'need the serving utility named, the available capacity known, the '
                                   'required studies and applications listed, the needed upgrades scoped '
                                   'with who pays, and a realistic service date, because cost allocation '
                                   'depends on tariffs, regulations and signed agreements [MegaWatt Path — '
                                   'Lu63VAJnLKU @ 00:02:38].',
                           'items': ['Neighbors can slow a private gas plant if they get the project '
                                     'reviewed by administrative courts, though in most Texas cases '
                                     'citizens have little power to stop it [KXAN — vY70DYcDrJ0 @ '
                                     '00:03:09]',
                                     'Check the zone before the equipment list: Wyoming caps at 250 tons '
                                     'per year while Dallas, in severe non-attainment, allows roughly 70 '
                                     'tons per year [Data Center Sales & Marketing Institute (DCSMI) — '
                                     'W7snbBW_JoA @ 00:14:37]',
                                     'Vet inquiries hard, because tire-kickers create cycles stretching '
                                     'past a year that bleed engineering resources and end with them '
                                     'moving on [Data Center Sales & Marketing Institute (DCSMI) — '
                                     'W7snbBW_JoA @ 00:30:24]',
                                     "Jamie Smith's single most critical screen as people enter these "
                                     'projects is bankability, which means tier one EPCs, OEM-direct '
                                     'equipment and long-term service agreements [Phillips Lytle LLP — '
                                     'W3zDXWoxRMs @ 00:51:12]']}}],
 'pull_quote': 'I think that the most critical thing that people have to be cognizant as they get into '
               'these projects is bankability. [Phillips Lytle LLP — W3zDXWoxRMs @ 00:51:12]',
 'diagram_id': 'diag-03',
 'action_checklist': ['Screen candidate land for gas permittability and proximity to firm transport first, '
                      'because 10,000 acres with no gas within miles gets expensive fast and no firm '
                      'transport pushes you into the secondary market at pricier gas [Phillips Lytle LLP — '
                      'W3zDXWoxRMs @ 00:13:12]',
                      'Run air permitting simultaneously with equipment selection rather than '
                      'sequentially, so the emissions envelope and the generator package are chosen '
                      'against each other [Data Center Sales & Marketing Institute (DCSMI) — W7snbBW_JoA @ '
                      '00:15:36]',
                      'For a trucked bridge, compress methane up to 3,600 PSI for tube trailers [Not Your '
                      "Story — dmsXvhw5aBc @ 00:08:25] and decant it down to the client's 70 PSI through a "
                      'pressure reduction skid [Not Your Story — dmsXvhw5aBc @ 00:09:58]',
                      'Pair every megawatt of generation with one megawatt of storage at two hour duration '
                      'as the standing design ratio [Phillips Lytle LLP — W3zDXWoxRMs @ 00:16:24]',
                      'Get the rack density and the ready date in writing for the specific building, and '
                      'ask who owns and maintains the liquid cooling equipment [Data Center Hunter — '
                      'F_7fkjN8Zek @ 00:06:11]',
                      'Stage on-site fuel storage against a real demand window: a 10 million gallon tank '
                      'at a 500 megawatt facility covers 5 to 6 days of demand [Not Your Story — '
                      'dmsXvhw5aBc @ 00:31:54]'],
 'statutory_citations': [{'title': 'Phillips Lytle LLP — Behind-the-Meter Power: New Power for Data '
                                   'Centers [00:08:41]',
                          'url': 'https://www.youtube.com/watch?v=W3zDXWoxRMs&t=521s',
                          'relevance': 'Primary practitioner testimony on behind-the-meter plant design, '
                                       'Texas large-load rules, turbine procurement and bankability.'},
                         {'title': 'Not Your Story — How Natural Gas Is Powering AI Data Centers Where the '
                                   "Grid Can't Reach [00:11:00]",
                          'url': 'https://www.youtube.com/watch?v=dmsXvhw5aBc&t=660s',
                          'relevance': 'Primary practitioner testimony on virtual pipeline pricing against '
                                       'pipeline capital cost per mile.'},
                         {'title': 'Data Center Sales & Marketing Institute (DCSMI) — Solving AI Power '
                                   'Bottlenecks with Behind-the-Meter Microgrids [00:12:22]',
                          'url': 'https://www.youtube.com/watch?v=W7snbBW_JoA&t=742s',
                          'relevance': 'Primary practitioner testimony on air permit thresholds, regional '
                                       'emissions ceilings and deal qualification.'},
                         {'title': 'CNBC Television — U.S. natural gas is fastest solution to power AI '
                                   'data centers, says Williams CEO [00:03:19]',
                          'url': 'https://www.youtube.com/watch?v=Xq7yb-I0CPQ&t=199s',
                          'relevance': 'Primary practitioner testimony on behind-the-meter utility-scale '
                                       'gas generation schedules and permitting friction.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'dmsXvhw5aBc',
                       'title': "How Natural Gas Is Powering AI Data Centers Where the Grid Can't Reach",
                       'channel': 'Not Your Story',
                       'author': 'Not Your Story',
                       'text': 'If that pipeline is 10 miles away, do they have it in their budget for $15 '
                               'million?.',
                       'tip': 'If that pipeline is 10 miles away, do they have it in their budget for $15 '
                              'million?.',
                       'timestamp': 660,
                       'timestamp_seconds': 660,
                       'timestamp_label': '[00:11:00]',
                       'url': 'https://www.youtube.com/watch?v=dmsXvhw5aBc&t=660s',
                       'markdown': '[00:11:00](https://www.youtube.com/watch?v=dmsXvhw5aBc&t=660s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dmsXvhw5aBc',
                       'title': "How Natural Gas Is Powering AI Data Centers Where the Grid Can't Reach",
                       'channel': 'Not Your Story',
                       'author': 'Not Your Story',
                       'text': 'But being able to run a 50 or 100 MW data center in a matter of days is '
                               "not just achievable, it's being done.",
                       'tip': 'But being able to run a 50 or 100 MW data center in a matter of days is not '
                              "just achievable, it's being done.",
                       'timestamp': 3143,
                       'timestamp_seconds': 3143,
                       'timestamp_label': '[00:52:23]',
                       'url': 'https://www.youtube.com/watch?v=dmsXvhw5aBc&t=3143s',
                       'markdown': '[00:52:23](https://www.youtube.com/watch?v=dmsXvhw5aBc&t=3143s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'eeJ-vfhwfKY',
                       'title': 'How Natural Gas Powers the Future of Data Centers | Reliable Energy for '
                                'the Digital Age',
                       'channel': 'CNG Delivery',
                       'author': 'CNG Delivery',
                       'text': 'They need reliable power because when a data center goes down even for a '
                               'minute the costs are staggering, over $5,000 a minute gone just like that.',
                       'tip': 'They need reliable power because when a data center goes down even for a '
                              'minute the costs are staggering, over $5,000 a minute gone just like that.',
                       'timestamp': 16,
                       'timestamp_seconds': 16,
                       'timestamp_label': '[00:00:16]',
                       'url': 'https://www.youtube.com/watch?v=eeJ-vfhwfKY&t=16s',
                       'markdown': '[00:00:16](https://www.youtube.com/watch?v=eeJ-vfhwfKY&t=16s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Xq7yb-I0CPQ',
                       'title': 'U.S. natural gas is fastest solution to power AI data centers, says '
                                'Williams CEO',
                       'channel': 'CNBC Television',
                       'author': 'CNBC Television',
                       'text': 'And it can take longer and cost more to permit a project than it does to '
                               'buy the steel that we install when we build our projects.',
                       'tip': 'And it can take longer and cost more to permit a project than it does to '
                              'buy the steel that we install when we build our projects.',
                       'timestamp': 48,
                       'timestamp_seconds': 48,
                       'timestamp_label': '[00:00:48]',
                       'url': 'https://www.youtube.com/watch?v=Xq7yb-I0CPQ&t=48s',
                       'markdown': '[00:00:48](https://www.youtube.com/watch?v=Xq7yb-I0CPQ&t=48s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Xq7yb-I0CPQ',
                       'title': 'U.S. natural gas is fastest solution to power AI data centers, says '
                                'Williams CEO',
                       'channel': 'CNBC Television',
                       'author': 'CNBC Television',
                       'text': "So American produced energy, and we're going to deliver that in under 18 "
                               'months so that we can win the race for AI.',
                       'tip': "So American produced energy, and we're going to deliver that in under 18 "
                              'months so that we can win the race for AI.',
                       'timestamp': 214,
                       'timestamp_seconds': 214,
                       'timestamp_label': '[00:03:34]',
                       'url': 'https://www.youtube.com/watch?v=Xq7yb-I0CPQ&t=214s',
                       'markdown': '[00:03:34](https://www.youtube.com/watch?v=Xq7yb-I0CPQ&t=214s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'R8aPI_liEGs',
                       'title': 'AI Data Center Power - Why Data Centers Order Their Own Power Plants',
                       'channel': 'ReneEnergy',
                       'author': 'ReneEnergy',
                       'text': 'AI data center power, why data centers order their own power plants.',
                       'tip': 'AI data center power, why data centers order their own power plants.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=R8aPI_liEGs&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=R8aPI_liEGs&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'B-oO7nszzrQ',
                       'title': 'Data Centers Need Power NOW: Why On-Site Natural Gas is the Answer | GPC '
                                'Infrastructure',
                       'channel': 'GPC Infrastructure',
                       'author': 'GPC Infrastructure',
                       'text': 'Data centers need power now, why on-site natural gas is the answer.',
                       'tip': 'Data centers need power now, why on-site natural gas is the answer.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=B-oO7nszzrQ&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=B-oO7nszzrQ&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'kz1tV_9bXFA',
                       'title': 'Powering a Data Center Off the Grid: Part 2 - Natural Gas Solutions',
                       'channel': 'VoltaGrid',
                       'author': 'VoltaGrid',
                       'text': 'Powering a data center off the grid, part two, natural gas solutions.',
                       'tip': 'Powering a data center off the grid, part two, natural gas solutions.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=kz1tV_9bXFA&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=kz1tV_9bXFA&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'W3zDXWoxRMs',
                       'title': 'Behind-the-Meter Power: New Power for Data Centers',
                       'channel': 'Phillips Lytle LLP',
                       'author': 'Phillips Lytle LLP',
                       'text': "Behind the meter, I just simply think of it as you're producing "
                               'electricity and consuming it on the site.',
                       'tip': "Behind the meter, I just simply think of it as you're producing electricity "
                              'and consuming it on the site.',
                       'timestamp': 406,
                       'timestamp_seconds': 406,
                       'timestamp_label': '[00:06:46]',
                       'url': 'https://www.youtube.com/watch?v=W3zDXWoxRMs&t=406s',
                       'markdown': '[00:06:46](https://www.youtube.com/watch?v=W3zDXWoxRMs&t=406s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'W3zDXWoxRMs',
                       'title': 'Behind-the-Meter Power: New Power for Data Centers',
                       'channel': 'Phillips Lytle LLP',
                       'author': 'Phillips Lytle LLP',
                       'text': "And now they don't even want to pick up the phone if they're not ordering "
                               '400 or 500 megawatts.',
                       'tip': "And now they don't even want to pick up the phone if they're not ordering "
                              '400 or 500 megawatts.',
                       'timestamp': 1701,
                       'timestamp_seconds': 1701,
                       'timestamp_label': '[00:28:21]',
                       'url': 'https://www.youtube.com/watch?v=W3zDXWoxRMs&t=1701s',
                       'markdown': '[00:28:21](https://www.youtube.com/watch?v=W3zDXWoxRMs&t=1701s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mKPsJX75w2w',
                       'title': 'How Natural Gas Is Powering the AI Data Center Boom',
                       'channel': 'InvestTalk',
                       'author': 'InvestTalk',
                       'text': "And this is happening with actually xAI, so Elon's AI company, and now "
                               'they bought a bunch of these turbines, gas turbines, and they actually '
                               "didn't go through regulatory approval.",
                       'tip': "And this is happening with actually xAI, so Elon's AI company, and now they "
                              "bought a bunch of these turbines, gas turbines, and they actually didn't go "
                              'through regulatory approval.',
                       'timestamp': 88,
                       'timestamp_seconds': 88,
                       'timestamp_label': '[00:01:28]',
                       'url': 'https://www.youtube.com/watch?v=mKPsJX75w2w&t=88s',
                       'markdown': '[00:01:28](https://www.youtube.com/watch?v=mKPsJX75w2w&t=88s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '9h-HoUZOUnY',
                       'title': 'Behind-the-meter MicroGrid reliability with Shoreline AI',
                       'channel': 'Shoreline AI',
                       'author': 'Shoreline AI',
                       'text': 'Leveraging its pre-built library of 30,000 plus physics models, '
                               "Shoreline's AI powered analytics predict machine health failures such as "
                               'seal failures, cavitation, mechanical imbalances, bearing degradation, '
                               'mechanical looseness, and misalignment due to vibration, temperature, and '
                               'process anomalies.',
                       'tip': "Leveraging its pre-built library of 30,000 plus physics models, Shoreline's "
                              'AI powered analytics predict machine health failures such as seal failures, '
                              'cavitation, mechanical imbalances, bearing degradation, mechanical '
                              'looseness, and misalignment due to vibration, temperature, and process '
                              'anomalies.',
                       'timestamp': 52,
                       'timestamp_seconds': 52,
                       'timestamp_label': '[00:00:52]',
                       'url': 'https://www.youtube.com/watch?v=9h-HoUZOUnY&t=52s',
                       'markdown': '[00:00:52](https://www.youtube.com/watch?v=9h-HoUZOUnY&t=52s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'GFa5BI9L-yg',
                       'title': 'Powering the AI Revolution: The Rise of Data Center Microgrids '
                                '(Caterpillar, Eaton, Schneider)',
                       'channel': 'Swoosh Economics',
                       'author': 'Swoosh Economics',
                       'text': 'And even a tiny flicker from the grid, what engineers call dirty power, '
                               'can literally fry millions of dollars worth of servers in an instant.',
                       'tip': 'And even a tiny flicker from the grid, what engineers call dirty power, can '
                              'literally fry millions of dollars worth of servers in an instant.',
                       'timestamp': 90,
                       'timestamp_seconds': 90,
                       'timestamp_label': '[00:01:30]',
                       'url': 'https://www.youtube.com/watch?v=GFa5BI9L-yg&t=90s',
                       'markdown': '[00:01:30](https://www.youtube.com/watch?v=GFa5BI9L-yg&t=90s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'vY70DYcDrJ0',
                       'title': 'Inside Climate News: Data Centers Are Building Their Own Gas Power Plants '
                                'in Texas',
                       'channel': 'KXAN',
                       'author': 'KXAN',
                       'text': 'So in fact, officials in Texas have encourage data center developers to '
                               'build their own power plants.',
                       'tip': 'So in fact, officials in Texas have encourage data center developers to '
                              'build their own power plants.',
                       'timestamp': 74,
                       'timestamp_seconds': 74,
                       'timestamp_label': '[00:01:14]',
                       'url': 'https://www.youtube.com/watch?v=vY70DYcDrJ0&t=74s',
                       'markdown': '[00:01:14](https://www.youtube.com/watch?v=vY70DYcDrJ0&t=74s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'W7snbBW_JoA',
                       'title': 'Solving AI Power Bottlenecks with Behind-the-Meter Microgrids',
                       'channel': 'Data Center Sales & Marketing Institute (DCSMI)',
                       'author': 'Data Center Sales & Marketing Institute (DCSMI)',
                       'text': "We're trying to, in a nutshell, translate megawatt to months.",
                       'tip': "We're trying to, in a nutshell, translate megawatt to months.",
                       'timestamp': 2493,
                       'timestamp_seconds': 2493,
                       'timestamp_label': '[00:41:33]',
                       'url': 'https://www.youtube.com/watch?v=W7snbBW_JoA&t=2493s',
                       'markdown': '[00:41:33](https://www.youtube.com/watch?v=W7snbBW_JoA&t=2493s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TXRAZ16HVHY',
                       'title': 'A smarter, faster way to build AI-ready data centers | Vertiv OneCore',
                       'channel': 'Vertiv',
                       'author': 'Vertiv',
                       'text': 'Infrastructure building blocks are made in controlled factory environments '
                               'and tested before shipping to the site, where installation is quicker and '
                               'easier compared to traditional methods.',
                       'tip': 'Infrastructure building blocks are made in controlled factory environments '
                              'and tested before shipping to the site, where installation is quicker and '
                              'easier compared to traditional methods.',
                       'timestamp': 42,
                       'timestamp_seconds': 42,
                       'timestamp_label': '[00:00:42]',
                       'url': 'https://www.youtube.com/watch?v=TXRAZ16HVHY&t=42s',
                       'markdown': '[00:00:42](https://www.youtube.com/watch?v=TXRAZ16HVHY&t=42s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ckoi0RTEgcY',
                       'title': 'The Entire AI Data Center Explained - From Electricity to ChatGPT',
                       'channel': 'Leo Cui, Ph.D., CFA',
                       'author': 'Leo Cui, Ph.D., CFA',
                       'text': 'The grid physically cannot say yes.',
                       'tip': 'The grid physically cannot say yes.',
                       'timestamp': 680,
                       'timestamp_seconds': 680,
                       'timestamp_label': '[00:11:20]',
                       'url': 'https://www.youtube.com/watch?v=ckoi0RTEgcY&t=680s',
                       'markdown': '[00:11:20](https://www.youtube.com/watch?v=ckoi0RTEgcY&t=680s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'F_7fkjN8Zek',
                       'title': 'Best High-Density Colocation Providers 2026 for AI and GPU Clusters',
                       'channel': 'Data Center Hunter',
                       'author': 'Data Center Hunter',
                       'text': "Air can't cool that, so the building needs liquid cooling piped right to "
                               'the chips and the power to match.',
                       'tip': "Air can't cool that, so the building needs liquid cooling piped right to "
                              'the chips and the power to match.',
                       'timestamp': 35,
                       'timestamp_seconds': 35,
                       'timestamp_label': '[00:00:35]',
                       'url': 'https://www.youtube.com/watch?v=F_7fkjN8Zek&t=35s',
                       'markdown': '[00:00:35](https://www.youtube.com/watch?v=F_7fkjN8Zek&t=35s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Lu63VAJnLKU',
                       'title': "A Power Line Doesn't Mean You Have Power | Data Center Site Selection",
                       'channel': 'MegaWatt Path',
                       'author': 'MegaWatt Path',
                       'text': 'Nearby infrastructure and deliverable power are not the same thing.',
                       'tip': 'Nearby infrastructure and deliverable power are not the same thing.',
                       'timestamp': 16,
                       'timestamp_seconds': 16,
                       'timestamp_label': '[00:00:16]',
                       'url': 'https://www.youtube.com/watch?v=Lu63VAJnLKU&t=16s',
                       'markdown': '[00:00:16](https://www.youtube.com/watch?v=Lu63VAJnLKU&t=16s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q3.'}]}
