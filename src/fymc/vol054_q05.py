from __future__ import annotations

CHAPTER_5 = {'id': 'Q5',
 'chapter_id': 'Q5',
 'chapter_number': 5,
 'question_number': 5,
 'slug': 'labs-rngs-licenses-certifying-games-getting-approved-to-operate',
 'question_prompt': 'How does a game, device or wagering platform get tested, certified and licensed '
                    'before it can legally take a real wager?',
 'kicker': 'Q5 / THE BIG MONEY PLAYBOOKS',
 'title': 'Labs, RNGs, and Licenses: Certifying Games and Getting Approved to Operate',
 'subtitle': 'Independent lab testing and certification of gaming devices and sports betting systems, '
             'random number generator and math-model review for engineers and mathematicians, lab '
             'technical roles and programming languages used in evaluation, regulator roundtables and '
             'leadership perspectives on industry testing, gambling-industry tester certification, the '
             'unwritten rules of safeguarding a United States online gaming license, and offshore and '
             'First Nation licensing routes including Anjouan and Tobique plus the case against starting '
             'with a white label',
 'layout_template': 'case_study',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners split the approval problem into two halves: lab certification of the '
                      'math and the machine, and jurisdictional licensure of the people and the money. On '
                      'the lab side, GLI operators describe RNG projects running four to six business '
                      'weeks at $7,000 to $15,000 USD first-pass, with letter transfers to new '
                      'jurisdictions billed around USD 1,000 per letter, and certification reach claimed '
                      'for more than 700 jurisdictions. On the license side, SBSB quotes Anjouan at '
                      '€17,800 setup in three to six weeks while Tobique runs €33,500 to €36,000, and '
                      'License Gentlemen argues white label never produces ownership. Disagreements run '
                      'hot on scope: Lorenzo pushes separated RNG modules, while Nathan Zhang warns '
                      'against over-certifying. [Gaming Laboratories International — I7C3hqRSsns @ '
                      '00:26:12] [SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:01:12] [Gaming Laboratories '
                      'International — zqZqv3WxyBQ @ 00:01:21] [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ '
                      '00:02:33]',
 'key_metrics': [{'label': 'RNG certification turnaround',
                  'metric': 'RNG certification turnaround',
                  'value': 'four to six business weeks',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Nathan Zhang states the span from receiving project materials to delivering '
                             'the final report to the client.',
                  'source': '[Gaming Laboratories International — I7C3hqRSsns @ 00:26:12]'},
                 {'label': 'First-pass RNG test cost',
                  'metric': 'First-pass RNG test cost',
                  'value': 'seven thousand US dollar to fifteen thousand US dollar',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Scope-dependent pricing quoted for most RNG submission cases on the GLI Asia '
                             'webinar.',
                  'source': '[Gaming Laboratories International — I7C3hqRSsns @ 00:26:34]'},
                 {'label': 'Anjouan license setup fee',
                  'metric': 'Anjouan license setup fee',
                  'value': 'around EUR 17,800 setup with EUR 15,000 annual renewal',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Victoria of SBSB prices Anjouan against Malta and the new Curacao regime.',
                  'source': '[SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:01:12]'},
                 {'label': 'Tobique license pricing band',
                  'metric': 'Tobique license pricing band',
                  'value': 'EUR 2,500 initial review, EUR 33,500 to EUR 36,000 license, about EUR 18,000 '
                           'renewal',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Valerie itemizes Tobique Gaming Commission costs excluding company setup, '
                             'policies and banking fees.',
                  'source': '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:30]'}],
 'sections': [{'heading': 'Section 1 — The Practitioner Consensus',
               'paragraphs': ['The speakers converge on one structural fact: the platform vendor never '
                              'issues the permission to operate. Max of License Gentlemen is blunt that '
                              'platforms cannot hand out sub-licenses at all, only the gaming commission '
                              'can after its own qualification work, so "you cannot get the sub license '
                              'but you definitely can get the white label platform" [License Gentlemen — '
                              'U1NJRALNr_k @ 00:01:38]. That split is why he insists you own the domain '
                              'and not the license under white label [License Gentlemen — U1NJRALNr_k @ '
                              '00:02:19]. On the testing side the same separation holds: independent test '
                              'labs issue the certificate of compliance before deployment, and ByteLife '
                              'notes testers have to satisfy hundreds of jurisdictional laws '
                              'simultaneously across Nevada, Macau and tribal regimes, with over 440 '
                              'different certification boards worldwide in play [ByteLife — Mc-3_jrVkBA @ '
                              '00:01:36]. GLI frames the same breadth from the supply side, claiming it '
                              'can certify games for more than 700 jurisdictions around the world [Gaming '
                              'Laboratories International — zqZqv3WxyBQ @ 00:01:21]. Every practitioner '
                              'treats the lab certificate and the operating license as two distinct, '
                              'sequenced assets that must both be held by the entity whose name is on the '
                              'brand.',
                              'The second consensus point is that disclosure behavior, not paperwork '
                              'volume, decides license survival. Michael Daley of Catena Media describes '
                              'background work that "goes into your financial backgrounds in some cases '
                              'going back years or all the way back to your finishing of high school" '
                              '[iDEA Growth — GgdiSEx508k @ 00:08:58], and says the posture has to be '
                              'cultural rather than episodic: "it\'s in the dna this is just part of how '
                              'we operate" [iDEA Growth — GgdiSEx508k @ 00:08:20]. Chris Toriano traces '
                              'the New Jersey framework back to a fear of organized crime and player '
                              "distrust [iDEA Growth — GgdiSEx508k @ 00:20:31], and the panel's operating "
                              'rule is that "losing a license is a reportable function to the next '
                              'jurisdiction in every jurisdiction" [iDEA Growth — GgdiSEx508k @ 00:27:26]. '
                              'Ilkem Hinser of Hard Rock defines the standard that triggers reporting as '
                              '"any event or circumstance that may have an adverse effect on the '
                              'reputation of the company" [iDEA Growth — GgdiSEx508k @ 00:32:41]. '
                              "Toriano's one-word summary of what regulators actually buy is transparency "
                              '[iDEA Growth — GgdiSEx508k @ 00:26:20] — the same instinct SBSB applies '
                              'offshore when Valerie tells operators the license is just one piece of the '
                              'puzzle [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:05:15].',
                              'Third, the baseline prerequisites look remarkably similar whether the '
                              'destination is a tribal commission or an island board. Valerie lists three '
                              'review pillars at Tobique: business model with player geography and '
                              'platform, background checks on directors and owners with fund verification, '
                              'and an AML/KYC/responsible-gaming stack including "a reliable system for '
                              'keeping player records for at least 5 years" [SBSB FINTECH LAWYERS — '
                              "ijeEOpxo5HA @ 00:03:11]. Victoria's Anjouan checklist is the same shape — "
                              'structured company, shareholders, directors and UBOs, business plan, '
                              'AML/KYC, responsible gambling policies, technical details — and she warns '
                              'that "crypto-friendly does not mean no compliance" [SBSB FINTECH LAWYERS — '
                              'ShdCqDj2Cfc @ 00:02:46]. The technology side mirrors it: Paul Magno '
                              'describes GLI holding source code and IP as its own, with employee '
                              'backgrounds, servers in a locked room, fob systems and paper destruction '
                              'exceeding requirements [yourguidedirectories — T87qlftjJmY @ 00:03:45]. '
                              'Jeff Warmkessel adds the protocol floor, noting GLI deals heavily with SAS '
                              'and G2S as the two most popular protocols in the industry today [Gaming '
                              'Laboratories International — 5P7rwPepfrg @ 00:00:46].'],
               'table': {'caption': 'Baseline approval prerequisites as stated by each practitioner [SBSB '
                                    'FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:11]',
                         'headers': ['Prerequisite',
                                     'What the Speaker Requires',
                                     'Stated Consequence of Skipping It',
                                     'Expert Source'],
                         'rows': [['Commission-issued license, not a platform sub-license',
                                   'Only the gaming commission issues after its own KYC and qualification '
                                   'work',
                                   'Under white label you own the domain and you do not own the license',
                                   '[License Gentlemen — U1NJRALNr_k @ 00:01:38]'],
                                  ['Independent lab certificate of compliance',
                                   'Independent test labs issue compliance certification before any '
                                   'deployment',
                                   'An escaped compliance defect can literally cost millions in legal '
                                   'liabilities',
                                   '[ByteLife — Mc-3_jrVkBA @ 00:01:07]'],
                                  ['Player record retention system',
                                   'Reliable system keeping player records for at least 5 years',
                                   'Regulator checks stall at the AML and responsible-gaming pillar',
                                   '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:11]'],
                                  ['Owner, director and UBO background file',
                                   'Financial backgrounds traced back years or all the way to finishing '
                                   'high school',
                                   'Interim and temporary license status persists instead of converting',
                                   '[iDEA Growth — GgdiSEx508k @ 00:08:58]'],
                                  ['Reputational event reporting discipline',
                                   'Report any event or circumstance that may adversely affect company '
                                   'reputation',
                                   'Losing a license is reportable to the next jurisdiction in every '
                                   'jurisdiction',
                                   '[iDEA Growth — GgdiSEx508k @ 00:32:41]'],
                                  ['Banking and payment rails verified before launch',
                                   'Verify banking and payment options earlier, before planning the whole '
                                   'launch',
                                   'Newer jurisdiction means banks and payment providers are still getting '
                                   'used to it',
                                   '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:02:33]']]}},
              {'heading': 'Section 2 — Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The RNG submission has a priced, timed mechanic. Nathan Zhang runs quoting '
                              'off an RNG questionnaire capturing the core algorithm, platform OS, source '
                              'language and device, plus range and selections — roulette is one selection '
                              'from 0 to 36, baccarat is six selections from 416 cards, which is eight '
                              'decks of 52 cards [Gaming Laboratories International — I7C3hqRSsns @ '
                              '00:07:44]. From receipt of project materials to delivery of the final '
                              'report he budgets four to six business weeks [Gaming Laboratories '
                              'International — I7C3hqRSsns @ 00:26:12], and prices most cases between '
                              'seven thousand US dollar and fifteen thousand US dollar depending on scope '
                              '[Gaming Laboratories International — I7C3hqRSsns @ 00:26:34]. '
                              'Jurisdictional expansion is cheap by comparison: a letter transfer runs '
                              'around US dollar one thousand per letter [Gaming Laboratories International '
                              '— I7C3hqRSsns @ 00:28:42]. The trap Lorenzo teaches is scaling bias — '
                              'mapping a 0 to 99 output across 100 numbers down onto a 37-wide 0 to 36 '
                              'range by remainder gives numbers 0 through 25 three inputs and 26 through '
                              '36 only two, "mainly because 100 is not a multiple of 37" [Gaming '
                              'Laboratories International — I7C3hqRSsns @ 00:13:03].',
                              'License pricing is equally explicit. Victoria quotes Anjouan at an initial '
                              'setup fee around EUR 17,800 with annual renewal around EUR 15,000, '
                              'significantly cheaper than Malta or the new Curacao regime, with 0% GGR tax '
                              'and 0% corporate tax on offshore profits [SBSB FINTECH LAWYERS — '
                              'ShdCqDj2Cfc @ 00:01:12], and says a well-prepared application can be '
                              'completed in just three to six weeks [SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ '
                              '00:00:55] with no local resident employee, no heavy local substance and no '
                              'statutory minimum capital requirement [SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ '
                              '00:01:35]. Tobique sits higher: Valerie itemizes 2,500 euros for the '
                              'initial review, 33,500 euros to 36,000 euros for the license itself and '
                              'about 18,000 euros for renewal [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ '
                              '00:03:30]. Max models the platform layer instead, contrasting white label '
                              'at roughly 8K plus 15% revenue share against turnkey at about 30k plus 6%, '
                              'which means "you have to generate approximately 250 000 in ggr in order to '
                              'be break even" [License Gentlemen — U1NJRALNr_k @ 00:13:31], and he '
                              'qualifies white label only for someone with traffic plus about 10K of risk '
                              'capital [License Gentlemen — U1NJRALNr_k @ 00:11:54].',
                              'Standards selection and sequencing are the levers that compress both '
                              'clocks. Nathan Zhang separates GLI 11 for land-based slots from GLI-19 for '
                              'online, and notes GLI-19 work transfers across jurisdictions "sometimes '
                              'even just paperwork" [Gaming Laboratories International — I7C3hqRSsns @ '
                              "00:24:51]. For sports betting, GLI's product is GLI 33, a solutions-based "
                              'framework built collaboratively in consultation with industry stakeholders, '
                              'where the team "looked at all of the global requirements tried to melt them '
                              'down in a way so that it made sense at a small level" [Gaming Laboratories '
                              "International — KGFrND93eBE @ 00:02:00]. The operator's first decision is "
                              'method mix — kiosk retail cashier driven versus interactive online through '
                              'mobile handsets and internet PC [Gaming Laboratories International — '
                              'KGFrND93eBE @ 00:02:17]. Jeff Warmkessel shortens the lab cycle by '
                              'embedding engineers inside supplier studios so GLI can "test their product '
                              "before it's ready for final deployment or even ready to be tested at the "
                              'lab" [Gaming Laboratories International — 5P7rwPepfrg @ 00:02:05], and runs '
                              'parallel reviews with regulators so supplier and regulator expectations '
                              'match [Gaming Laboratories International — 5P7rwPepfrg @ 00:02:24]. Holly '
                              'Burton handles the math identically on both sides, either analytically '
                              'calculating return to player or developing a simulation modeling game play '
                              '[Gaming Laboratories International — ebEcFLMQfr0 @ 00:01:25].'],
               'table': {'caption': "Priced mechanics and stated timelines pulled from each practitioner's "
                                    'own numbers [Gaming Laboratories International — I7C3hqRSsns @ '
                                    '00:26:34]',
                         'headers': ['Line Item',
                                     'Stated Price or Scope',
                                     'Stated Timeline or Condition',
                                     'Expert Source'],
                         'rows': [['First-pass RNG certification project',
                                   'Seven thousand US dollar to fifteen thousand US dollar depending on '
                                   'client scope',
                                   'Four to six business weeks from materials received to final report',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:26:34]'],
                                  ['Existing certificate moved to a new jurisdiction',
                                   'Service charge around US dollar one thousand per letter',
                                   'Previous certificate cannot be applied directly to a new usage',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:28:42]'],
                                  ['Anjouan Betting and Gaming Board license',
                                   'Around EUR 17,800 initial setup with annual renewal around EUR 15,000',
                                   'Well-prepared application completed in just three to six weeks',
                                   '[SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:01:12]'],
                                  ['Tobique Gaming Commission license stack',
                                   '2,500 euros review, 33,500 to 36,000 euros license, about 18,000 euros '
                                   'renewal',
                                   'Excludes company setup, legal policies and banking fees',
                                   '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:30]'],
                                  ['White label versus turnkey platform economics',
                                   'White label about 8K plus 15% share against turnkey about 30k plus 6%',
                                   'Approximately 250 000 in GGR required to reach break even',
                                   '[License Gentlemen — U1NJRALNr_k @ 00:13:31]'],
                                  ['CT-GT gambling industry tester exam',
                                   '40 multiple-choice questions requiring 26 points out of 40, which is '
                                   '65%',
                                   'Fast-paced 60-minute test with 25% time extension for non-native '
                                   'speakers',
                                   '[ByteLife — Mc-3_jrVkBA @ 00:03:52]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Compression Tactics the Lab and License Operators Actually Use',
                           'body': 'The speakers all shave cost at the scoping stage rather than the '
                                   "testing stage. Nathan Zhang's standing advice is to keep testing costs "
                                   'down by not requesting a more extensive certification than you think '
                                   'you will need [Gaming Laboratories International — I7C3hqRSsns @ '
                                   '00:20:04], while Max argues the platform decision is upstream of '
                                   'everything and that if capital is your only concern in this business '
                                   "then don't even start [License Gentlemen — U1NJRALNr_k @ 00:13:52].",
                           'items': ["Never write your own RNG core — GLI's position is that this task is "
                                     'always best left to RNG experts [Gaming Laboratories International — '
                                     'I7C3hqRSsns @ 00:21:03].',
                                     'Encapsulate and separate the RNG module; Lorenzo calls it preferable '
                                     'because it saves time and money, and Nathan Zhang agrees on the '
                                     'webinar [Gaming Laboratories International — I7C3hqRSsns @ '
                                     '00:18:00].',
                                     'Verify banking and payment options earlier, before you plan your '
                                     'whole launch around a newer license [SBSB FINTECH LAWYERS — '
                                     'ijeEOpxo5HA @ 00:02:33].',
                                     'Use the Regulators Roundtable to meet regulators in one spot and set '
                                     'up equipment without having to travel to 90 different locations, '
                                     'with admission free for all GLI regulatory clients [Gaming '
                                     'Laboratories International — 3HoFaUMBYAA @ 00:01:12].']},
               'sop_steps': [{'step': 1,
                              'title': 'Scope the submission before you pay for anything',
                              'action': 'Complete the RNG questionnaire and fix the exact usage, range and '
                                        'selections.',
                              'detail': 'Capture core algorithm, platform OS, source language or device, '
                                        'then range plus selections — roulette is one selection from 0 to '
                                        '36 and baccarat is six selections from 416, eight decks of 52 '
                                        'cards [Gaming Laboratories International — I7C3hqRSsns @ '
                                        '00:07:44].'},
                             {'step': 2,
                              'title': 'Pick the standard that matches the channel',
                              'action': 'Choose GLI 11 for land-based slots or GLI-19 for online, and GLI '
                                        '33 for sports betting.',
                              'detail': 'GLI-19 work transfers across jurisdictions sometimes even just '
                                        'paperwork [Gaming Laboratories International — I7C3hqRSsns @ '
                                        '00:24:51], while GLI 33 provides guidelines that help '
                                        'jurisdictions build the foundation of their sports betting '
                                        'operations [Gaming Laboratories International — KGFrND93eBE @ '
                                        '00:01:29].'},
                             {'step': 3,
                              'title': 'Onboard, budget the clock and the invoice',
                              'action': 'Clear due diligence, new client form, signed proposal and '
                                        'deposit, then hold the schedule.',
                              'detail': 'Budget four to six business weeks from materials received to '
                                        'final report [Gaming Laboratories International — I7C3hqRSsns @ '
                                        '00:26:12] and between seven thousand US dollar and fifteen '
                                        'thousand US dollar for most first-pass scopes [Gaming '
                                        'Laboratories International — I7C3hqRSsns @ 00:26:34].'},
                             {'step': 4,
                              'title': 'Run the license filing on the same calendar',
                              'action': 'File strategy, structure and documents through the licensed local '
                                        'agent while testing runs.',
                              'detail': 'Anjouan moves in three to six weeks on a well-prepared '
                                        'application [SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:00:55], and '
                                        'Max notes turnkey runs incorporation, license application, '
                                        'platform agreements, APIs, banking and PSP work in parallel '
                                        'rather than in sequence [License Gentlemen — U1NJRALNr_k @ '
                                        '00:05:23].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this chapter is over whether you buy a license or '
                              "rent somebody else's. Max at License Gentlemen is blunt that platforms "
                              'cannot hand you regulatory standing at all — "so you cannot get the sub '
                              'license but you definitely can get the white label platform" [License '
                              'Gentlemen — U1NJRALNr_k @ 00:01:38] — and that under white label "so you '
                              'own the domain and you do not own the license" [License Gentlemen — '
                              'U1NJRALNr_k @ 00:02:19]. He narrows the remaining window further: "the only '
                              'license that allows white label now is Curacao and out of four licensors '
                              'just one or two actually allow white label" [License Gentlemen — '
                              'U1NJRALNr_k @ 00:07:22]. The SBSB side argues the opposite route — go get '
                              'your own paper in a small jurisdiction fast. Victoria pitches Anjouan where '
                              '"a well-prepared application can be completed in just three to six weeks" '
                              '[SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:00:55], while Valerie pushes a '
                              'Canadian First Nation framework: "It\'s a Canadian First Nation and it\'s '
                              'quickly becoming a massive hub for online casino licensing" [SBSB FINTECH '
                              'LAWYERS — ijeEOpxo5HA @ 00:00:08]. Both camps agree on one thing only: '
                              'control of your own cash flow. Max frames it as "the best way how to do '
                              'that is to control your cash flow" [License Gentlemen — U1NJRALNr_k @ '
                              '00:02:52].',
                              'On price, the playbooks diverge in both direction and currency. Max models '
                              'white label at roughly eight thousand plus a fifteen percent revenue share '
                              'against turnkey at about thirty thousand plus six percent, concluding "so '
                              'you have to generate approximately 250 000 in ggr in order to be break '
                              'even" [License Gentlemen — U1NJRALNr_k @ 00:13:31], and he refuses to '
                              'soften the capital question: "if capital is your only concern in this '
                              'business then don\'t even start" [License Gentlemen — U1NJRALNr_k @ '
                              '00:13:52]. Victoria\'s counter-model is a flat sovereign fee: "The initial '
                              'setup fee is around €17,800 with an annual renewal of around €15,000" [SBSB '
                              'FINTECH LAWYERS — ShdCqDj2Cfc @ 00:01:12], which she positions as '
                              '"significantly cheaper than Malta or the new Curaçao regime" [SBSB FINTECH '
                              "LAWYERS — ShdCqDj2Cfc @ 00:01:12]. Valerie's Tobique numbers run materially "
                              'higher — "2,500 euros for the initial review, 33,500 euros to 36,000 euros '
                              'for the license itself and about 18,000 euros for all the renewal" [SBSB '
                              "FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:30]. Against all of that sits GLI's "
                              'lab-side quote for a single RNG engagement: "it depends on the scope of '
                              'which client provides it to us but in most cases it will between seven '
                              'thousand us dollar to fifteen 000 yeah u.s dollar" [Gaming Laboratories '
                              'International — I7C3hqRSsns @ 00:26:34].',
                              'Inside the lab, the disagreements are architectural rather than commercial, '
                              'and they get resolved on camera. Lorenzo argues for separating the RNG into '
                              'its own module because it saves time and money, and Nathan concedes '
                              'directly: "i agree with you lorenzo" [Gaming Laboratories International — '
                              'I7C3hqRSsns @ 00:18:41]. Both reject the instinct to buy maximum coverage — '
                              '"an advice to clients here to keep the the testing costs down do not uh '
                              'request a more extensive certification than what you think you will need" '
                              '[Gaming Laboratories International — I7C3hqRSsns @ 00:20:04] — while '
                              'warning that scope is not portable: "in general you can\'t apply a previous '
                              'certificate directly to a new usage" [Gaming Laboratories International — '
                              'I7C3hqRSsns @ 00:15:01]. Holly Burton flattens the land-based versus online '
                              'methodology debate entirely, saying "the approach the map analysis between '
                              'eye gaming land-based markets is essentially the same we either '
                              'analytically calculate the return to player or develop a simulation '
                              'modeling game play" [Gaming Laboratories International — ebEcFLMQfr0 @ '
                              '00:01:25]. And the sports-betting side refuses the one-size framework: GLI '
                              '33 "is not necessarily an end-all be-all" and the team enters "not '
                              'necessarily with a script" [Gaming Laboratories International — KGFrND93eBE '
                              '@ 00:02:00].'],
               'table': {'caption': 'Competing licensing and certification playbooks as argued by the '
                                    'speakers [License Gentlemen — U1NJRALNr_k @ 00:13:31]',
                         'headers': ['Playbook', 'Core Claim', 'Stated Cost or Timing', 'Expert Source'],
                         'rows': [['Turnkey over white label, always',
                                   'You own the domain but never own the license itself',
                                   'Break-even at approximately 250 000 GGR',
                                   '[License Gentlemen — U1NJRALNr_k @ 00:13:31]'],
                                  ['Anjouan island license for speed',
                                   'Prepared application clears in weeks, not quarters',
                                   'Three to six weeks for a well-prepared file',
                                   '[SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:00:55]'],
                                  ['Anjouan island license for cost',
                                   'Cheaper than Malta or the new Curacao regime',
                                   'Around €17,800 setup, €15,000 annual renewal',
                                   '[SBSB FINTECH LAWYERS — ShdCqDj2Cfc @ 00:01:12]'],
                                  ['Tobique First Nation framework',
                                   'Usable for online gambling anywhere in the world',
                                   '€2,500 review, €33,500 to €36,000 license',
                                   '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:03:30]'],
                                  ['Modular RNG submitted separately',
                                   'Separating the module saves both time and money',
                                   'Four to six business weeks to final report',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:26:12]'],
                                  ['Tribal compact bundling in Arizona',
                                   'Fold sports betting into a larger gaming compact',
                                   "Seven of the state's nine gaming tribes represented",
                                   '[Arizona’s Family (3TV / CBS 5) — XFOJ8B-C7vI @ 00:00:30]']]}},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive failures start with mapping math, not with regulators. '
                              'Lorenzo walks a scaling-bias case where a generator producing one hundred '
                              'numbers is squeezed into a thirty-seven-slot roulette range, leaving the '
                              'low numbers with three inputs and the high ones with two, "and this is '
                              'mainly because 100 is not a multiple of 37" [Gaming Laboratories '
                              'International — I7C3hqRSsns @ 00:13:03]. His remedy is to stop writing core '
                              'algorithms in-house: "we never recommend the client to attempt to write '
                              'their own rng core algorithm since this is a task that we think is always '
                              'best left to rng experts" [Gaming Laboratories International — I7C3hqRSsns '
                              "@ 00:21:03]. Paul Magno frames the same precision threshold from the lab's "
                              'side, insisting "it either is correct and precise or it doesn\'t go out the '
                              'door" [yourguidedirectories — T87qlftjJmY @ 00:02:03], a standard he built '
                              'with "400 engineers that are working on new technology every day" '
                              '[yourguidedirectories — T87qlftjJmY @ 00:01:10]. ByteLife puts the downside '
                              'in blunt money terms for the tester side: "But in this industry, an escape '
                              'compliance defect can literally cost millions in legal liabilities" '
                              '[ByteLife — Mc-3_jrVkBA @ 00:01:07].',
                              'The second failure cluster is disclosure and reputational contagion across '
                              'jurisdictions. The iDEA Growth panel is unsparising on consequence: "losing '
                              'a license is a reportable function to the next jurisdiction in every '
                              'jurisdiction" [iDEA Growth — GgdiSEx508k @ 00:27:26], and the trigger '
                              'threshold is far wider than criminal conduct — "any event or circumstance '
                              'that may have an adverse effect on the reputation of the company" [iDEA '
                              'Growth — GgdiSEx508k @ 00:32:41]. Their prescribed posture is relentless '
                              'contact: "when things are going well you communicate with your regulator a '
                              'lot when you have a problem you communicate with your regulator even more" '
                              '[iDEA Growth — GgdiSEx508k @ 00:40:49]. The single most-cited trap on that '
                              'panel is shelfware: "worse than having no compliance plan is having a '
                              'compliance plan that\'s not implemented" [iDEA Growth — GgdiSEx508k @ '
                              '00:53:40]. Background scrutiny runs deeper than most applicants budget for '
                              '— "it goes into your financial backgrounds in some cases going back years '
                              'or all the way back to your finishing of high school" [iDEA Growth — '
                              'GgdiSEx508k @ 00:08:58] — and the panel traces the whole regime back to its '
                              'origin: "it was organized crime and this fear that the players will not '
                              'trust the industry" [iDEA Growth — GgdiSEx508k @ 00:20:31].',
                              'The third cluster is operational dependency: payments, platform control, '
                              "and legislative timing. Valerie's hard warning is to sequence banking "
                              'before launch planning, since "some banks and payment providers are still '
                              'getting used to it" [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:02:10] and '
                              '"you need to verify your banking and payment options earlier before you '
                              'plan your whole launch around this license" [SBSB FINTECH LAWYERS — '
                              'ijeEOpxo5HA @ 00:02:33]. Victoria adds the geography trap directly: "Don\'t '
                              'assume that an Antillephone license works everywhere" [SBSB FINTECH LAWYERS '
                              "— ShdCqDj2Cfc @ 00:03:23]. Max's version of dependency failure is "
                              'existential — under a rented platform "it takes one switch and you are '
                              'blacked out" [License Gentlemen — U1NJRALNr_k @ 00:08:33] — and his '
                              'economics check shows the revenue-share model inverting at scale, where '
                              '"you will end up overspending 70k" [License Gentlemen — U1NJRALNr_k @ '
                              "00:15:07]. On the legislative clock, Arizona's reporting shows how narrow "
                              'the window can be: "if they do not pass this committee tomorrow it means '
                              'that it is likely dead for the year" [Arizona’s Family (3TV / CBS 5) — '
                              'XFOJ8B-C7vI @ 00:01:02]. Maida\'s forward warning is cyber: "I think cyber '
                              'security is still undervalued by the gaming industry" [Gaming Laboratories '
                              'International — dWaueFRmf2c @ 00:08:50].'],
               'table': {'caption': 'Firsthand failure modes and the practitioner-stated economics check '
                                    'for each [Gaming Laboratories International — I7C3hqRSsns @ 00:13:03]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Stated Cost or Consequence',
                                     'Expert Source'],
                         'rows': [['Scaling bias in range mapping',
                                   'Low numbers receive three inputs, high numbers two',
                                   'Because 100 is not a multiple of 37',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:13:03]'],
                                  ['Writing your own RNG core',
                                   'Teams build the algorithm instead of licensing expertise',
                                   'Task always best left to RNG experts',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:21:03]'],
                                  ['Unimplemented compliance plan',
                                   'Document exists on paper, nobody operates it',
                                   'Worse than having no compliance plan at all',
                                   '[iDEA Growth — GgdiSEx508k @ 00:53:40]'],
                                  ['Platform dependency under white label',
                                   'Provider controls games, payments and the kill switch',
                                   'One switch and you are blacked out',
                                   '[License Gentlemen — U1NJRALNr_k @ 00:08:33]'],
                                  ['Banking verified too late',
                                   'Launch planned around paper before payment rails exist',
                                   'Verify banking and payment options earlier',
                                   '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:02:33]'],
                                  ['Certificate scope assumed portable',
                                   'New usage submitted against an old certificate',
                                   'Previous certificate cannot apply to new usage',
                                   '[Gaming Laboratories International — I7C3hqRSsns @ 00:15:01]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Six Before You Submit Anything',
                           'body': 'Every pitfall below was reported firsthand by a named practitioner, '
                                   'and each one kills launches on its own timeline rather than at the end '
                                   'of the process [iDEA Growth — GgdiSEx508k @ 00:27:26].',
                           'items': ["Do not over-scope your certification request; the lab's own advice "
                                     'is to not request a more extensive certification than you think you '
                                     'will need [Gaming Laboratories International — I7C3hqRSsns @ '
                                     '00:20:04].',
                                     'Expect background review reaching into financial history, in some '
                                     'cases all the way back to your finishing of high school [iDEA Growth '
                                     '— GgdiSEx508k @ 00:08:58].',
                                     'Price the renewal line before launch: about €18,000 for the renewal '
                                     'on top of the license itself [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ '
                                     '00:03:30].',
                                     'Budget mid-project change orders, since a letter transfer alone runs '
                                     'around US dollar one thousand per letter [Gaming Laboratories '
                                     'International — I7C3hqRSsns @ 00:28:42].']}}],
 'pull_quote': "It either is correct and precise or it doesn't go out the door [yourguidedirectories — "
               'T87qlftjJmY @ 00:02:03].',
 'diagram_id': 'diag-05',
 'action_checklist': ['Submit the RNG as an encapsulated module with full documentation and plan for four '
                      'to six business weeks from materials received to final report [Gaming Laboratories '
                      'International — I7C3hqRSsns @ 00:26:12].',
                      'Scope the first-pass RNG budget at seven thousand to fifteen thousand US dollars '
                      'depending on what you hand the lab [Gaming Laboratories International — I7C3hqRSsns '
                      '@ 00:26:34].',
                      'Model white label against turnkey honestly and know you need roughly 250 000 in GGR '
                      'to break even [License Gentlemen — U1NJRALNr_k @ 00:13:31].',
                      'Verify banking and payment options before you plan your entire launch around a '
                      'newer license [SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:02:33].',
                      'Open a continuous regulator channel: communicate a lot when things go well and even '
                      'more when you have a problem [iDEA Growth — GgdiSEx508k @ 00:40:49].',
                      'Decide your delivery methods first, kiosk and retail cashier driven versus '
                      'interactive mobile, before contemplating sports betting [Gaming Laboratories '
                      'International — KGFrND93eBE @ 00:02:17].'],
 'statutory_citations': [{'title': "Gaming Laboratories International — RNG: An Engineer's and "
                                   "Mathematician's Guide Webinar (Eng) - Gaming Laboratories "
                                   'International (GLI) [00:26:12]',
                          'url': 'https://www.youtube.com/watch?v=I7C3hqRSsns&t=1572s',
                          'relevance': 'Primary practitioner testimony on RNG certification timelines, '
                                       'scope limits and first-pass pricing.'},
                         {'title': 'iDEA Growth — The Unwritten Licensing Rules in the U.S.: How to '
                                   'Safeguard Your Online Gaming License [00:27:26]',
                          'url': 'https://www.youtube.com/watch?v=GgdiSEx508k&t=1646s',
                          'relevance': 'Primary practitioner testimony on cross-jurisdictional '
                                       'reportability and suitability exposure.'},
                         {'title': 'License Gentlemen — Why not to  start with a white label casino in '
                                   '2025. Final Warning [00:13:31]',
                          'url': 'https://www.youtube.com/watch?v=U1NJRALNr_k&t=811s',
                          'relevance': 'Primary practitioner testimony on white label versus turnkey unit '
                                       'economics and break-even GGR.'},
                         {'title': 'SBSB FINTECH LAWYERS — Tobique Gambling License: How to Obtain a '
                                   'Gaming License in Tobique [00:03:30]',
                          'url': 'https://www.youtube.com/watch?v=ijeEOpxo5HA&t=210s',
                          'relevance': 'Primary practitioner testimony on First Nation licensing pricing, '
                                       'renewals and record retention.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Mc-3_jrVkBA',
                       'title': 'ISTQB Gambling Industry Tester (CT-GT) Certification Explained! 🎰',
                       'channel': 'ByteLife',
                       'author': 'ByteLife',
                       'text': 'But in this industry, an escape compliance defect can literally cost '
                               'millions in legal liabilities.',
                       'tip': 'But in this industry, an escape compliance defect can literally cost '
                              'millions in legal liabilities.',
                       'timestamp': 67,
                       'timestamp_seconds': 67,
                       'timestamp_label': '[00:01:07]',
                       'url': 'https://www.youtube.com/watch?v=Mc-3_jrVkBA&t=67s',
                       'markdown': '[00:01:07](https://www.youtube.com/watch?v=Mc-3_jrVkBA&t=67s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Mc-3_jrVkBA',
                       'title': 'ISTQB Gambling Industry Tester (CT-GT) Certification Explained! 🎰',
                       'channel': 'ByteLife',
                       'author': 'ByteLife',
                       'text': 'Get this, there are over 440 different certification boards worldwide.',
                       'tip': 'Get this, there are over 440 different certification boards worldwide.',
                       'timestamp': 96,
                       'timestamp_seconds': 96,
                       'timestamp_label': '[00:01:36]',
                       'url': 'https://www.youtube.com/watch?v=Mc-3_jrVkBA&t=96s',
                       'markdown': '[00:01:36](https://www.youtube.com/watch?v=Mc-3_jrVkBA&t=96s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ShdCqDj2Cfc',
                       'title': 'Anjouan Gaming License: How to Get an Online Gaming License',
                       'channel': 'SBSB FINTECH LAWYERS',
                       'author': 'SBSB FINTECH LAWYERS',
                       'text': 'The initial setup fee is around €17,800 with an annual renewal of around '
                               '€15,000.',
                       'tip': 'The initial setup fee is around €17,800 with an annual renewal of around '
                              '€15,000.',
                       'timestamp': 72,
                       'timestamp_seconds': 72,
                       'timestamp_label': '[00:01:12]',
                       'url': 'https://www.youtube.com/watch?v=ShdCqDj2Cfc&t=72s',
                       'markdown': '[00:01:12](https://www.youtube.com/watch?v=ShdCqDj2Cfc&t=72s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ShdCqDj2Cfc',
                       'title': 'Anjouan Gaming License: How to Get an Online Gaming License',
                       'channel': 'SBSB FINTECH LAWYERS',
                       'author': 'SBSB FINTECH LAWYERS',
                       'text': 'A well-prepared application can be completed in just three to six weeks.',
                       'tip': 'A well-prepared application can be completed in just three to six weeks.',
                       'timestamp': 55,
                       'timestamp_seconds': 55,
                       'timestamp_label': '[00:00:55]',
                       'url': 'https://www.youtube.com/watch?v=ShdCqDj2Cfc&t=55s',
                       'markdown': '[00:00:55](https://www.youtube.com/watch?v=ShdCqDj2Cfc&t=55s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'XFOJ8B-C7vI',
                       'title': 'Will AZ lawmakers legalize sports betting?',
                       'channel': 'Arizona’s Family (3TV / CBS 5)',
                       'author': 'Arizona’s Family (3TV / CBS 5)',
                       'text': "jaime molera represents seven of the state's nine gaming tribes in "
                               'Arizona.',
                       'tip': "jaime molera represents seven of the state's nine gaming tribes in Arizona.",
                       'timestamp': 30,
                       'timestamp_seconds': 30,
                       'timestamp_label': '[00:00:30]',
                       'url': 'https://www.youtube.com/watch?v=XFOJ8B-C7vI&t=30s',
                       'markdown': '[00:00:30](https://www.youtube.com/watch?v=XFOJ8B-C7vI&t=30s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'XFOJ8B-C7vI',
                       'title': 'Will AZ lawmakers legalize sports betting?',
                       'channel': 'Arizona’s Family (3TV / CBS 5)',
                       'author': 'Arizona’s Family (3TV / CBS 5)',
                       'text': 'if they do not pass this committee tomorrow it means that it is likely '
                               'dead for the year.',
                       'tip': 'if they do not pass this committee tomorrow it means that it is likely dead '
                              'for the year.',
                       'timestamp': 62,
                       'timestamp_seconds': 62,
                       'timestamp_label': '[00:01:02]',
                       'url': 'https://www.youtube.com/watch?v=XFOJ8B-C7vI&t=62s',
                       'markdown': '[00:01:02](https://www.youtube.com/watch?v=XFOJ8B-C7vI&t=62s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'U1NJRALNr_k',
                       'title': 'Why not to  start with a white label casino in 2025. Final Warning',
                       'channel': 'License Gentlemen',
                       'author': 'License Gentlemen',
                       'text': 'so you have to generate approximately 250 000 in ggr in order to be break '
                               'even.',
                       'tip': 'so you have to generate approximately 250 000 in ggr in order to be break '
                              'even.',
                       'timestamp': 811,
                       'timestamp_seconds': 811,
                       'timestamp_label': '[00:13:31]',
                       'url': 'https://www.youtube.com/watch?v=U1NJRALNr_k&t=811s',
                       'markdown': '[00:13:31](https://www.youtube.com/watch?v=U1NJRALNr_k&t=811s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'U1NJRALNr_k',
                       'title': 'Why not to  start with a white label casino in 2025. Final Warning',
                       'channel': 'License Gentlemen',
                       'author': 'License Gentlemen',
                       'text': 'the only license that allows white label now is Curacao and out of four '
                               'licensors just one or two actually allow white label.',
                       'tip': 'the only license that allows white label now is Curacao and out of four '
                              'licensors just one or two actually allow white label.',
                       'timestamp': 442,
                       'timestamp_seconds': 442,
                       'timestamp_label': '[00:07:22]',
                       'url': 'https://www.youtube.com/watch?v=U1NJRALNr_k&t=442s',
                       'markdown': '[00:07:22](https://www.youtube.com/watch?v=U1NJRALNr_k&t=442s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'GgdiSEx508k',
                       'title': 'The Unwritten Licensing Rules in the U.S.: How to Safeguard Your Online '
                                'Gaming License',
                       'channel': 'iDEA Growth',
                       'author': 'iDEA Growth',
                       'text': "worse than having no compliance plan is having a compliance plan that's "
                               'not implemented.',
                       'tip': "worse than having no compliance plan is having a compliance plan that's not "
                              'implemented.',
                       'timestamp': 3220,
                       'timestamp_seconds': 3220,
                       'timestamp_label': '[00:53:40]',
                       'url': 'https://www.youtube.com/watch?v=GgdiSEx508k&t=3220s',
                       'markdown': '[00:53:40](https://www.youtube.com/watch?v=GgdiSEx508k&t=3220s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'GgdiSEx508k',
                       'title': 'The Unwritten Licensing Rules in the U.S.: How to Safeguard Your Online '
                                'Gaming License',
                       'channel': 'iDEA Growth',
                       'author': 'iDEA Growth',
                       'text': 'losing a license is a reportable function to the next jurisdiction in '
                               'every jurisdiction.',
                       'tip': 'losing a license is a reportable function to the next jurisdiction in every '
                              'jurisdiction.',
                       'timestamp': 1646,
                       'timestamp_seconds': 1646,
                       'timestamp_label': '[00:27:26]',
                       'url': 'https://www.youtube.com/watch?v=GgdiSEx508k&t=1646s',
                       'markdown': '[00:27:26](https://www.youtube.com/watch?v=GgdiSEx508k&t=1646s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ijeEOpxo5HA',
                       'title': 'Tobique Gambling License: How to Obtain a Gaming License in Tobique',
                       'channel': 'SBSB FINTECH LAWYERS',
                       'author': 'SBSB FINTECH LAWYERS',
                       'text': '2,500 euros for the initial review, 33,500 euros to 36,000 euros for the '
                               'license itself and about 18,000 euros for all the renewal.',
                       'tip': '2,500 euros for the initial review, 33,500 euros to 36,000 euros for the '
                              'license itself and about 18,000 euros for all the renewal.',
                       'timestamp': 210,
                       'timestamp_seconds': 210,
                       'timestamp_label': '[00:03:30]',
                       'url': 'https://www.youtube.com/watch?v=ijeEOpxo5HA&t=210s',
                       'markdown': '[00:03:30](https://www.youtube.com/watch?v=ijeEOpxo5HA&t=210s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ijeEOpxo5HA',
                       'title': 'Tobique Gambling License: How to Obtain a Gaming License in Tobique',
                       'channel': 'SBSB FINTECH LAWYERS',
                       'author': 'SBSB FINTECH LAWYERS',
                       'text': 'You need to verify your banking and payment options earlier before you '
                               'plan your whole launch around this license.',
                       'tip': 'You need to verify your banking and payment options earlier before you plan '
                              'your whole launch around this license.',
                       'timestamp': 153,
                       'timestamp_seconds': 153,
                       'timestamp_label': '[00:02:33]',
                       'url': 'https://www.youtube.com/watch?v=ijeEOpxo5HA&t=153s',
                       'markdown': '[00:02:33](https://www.youtube.com/watch?v=ijeEOpxo5HA&t=153s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'T87qlftjJmY',
                       'title': 'GLI, Gaming Laboratories International',
                       'channel': 'yourguidedirectories',
                       'author': 'yourguidedirectories',
                       'text': 'we have 400 engineers that are working on new technology every day.',
                       'tip': 'we have 400 engineers that are working on new technology every day.',
                       'timestamp': 70,
                       'timestamp_seconds': 70,
                       'timestamp_label': '[00:01:10]',
                       'url': 'https://www.youtube.com/watch?v=T87qlftjJmY&t=70s',
                       'markdown': '[00:01:10](https://www.youtube.com/watch?v=T87qlftjJmY&t=70s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'T87qlftjJmY',
                       'title': 'GLI, Gaming Laboratories International',
                       'channel': 'yourguidedirectories',
                       'author': 'yourguidedirectories',
                       'text': "it either is correct and precise or it doesn't go out the door.",
                       'tip': "it either is correct and precise or it doesn't go out the door.",
                       'timestamp': 123,
                       'timestamp_seconds': 123,
                       'timestamp_label': '[00:02:03]',
                       'url': 'https://www.youtube.com/watch?v=T87qlftjJmY&t=123s',
                       'markdown': '[00:02:03](https://www.youtube.com/watch?v=T87qlftjJmY&t=123s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'zqZqv3WxyBQ',
                       'title': 'GLI Recruitment Video   Gaming Laboratories International GLI',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': 'We can certify games for more than 700 jurisdictions around the world.',
                       'tip': 'We can certify games for more than 700 jurisdictions around the world.',
                       'timestamp': 81,
                       'timestamp_seconds': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=zqZqv3WxyBQ&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=zqZqv3WxyBQ&t=81s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'KGFrND93eBE',
                       'title': 'Sports Betting Overview Video - Gaming Laboratories International (GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': "the operator that's beginning to contemplate sports betting should really "
                               "want to look at what methods of sports betting that they're going to "
                               'offer.',
                       'tip': "the operator that's beginning to contemplate sports betting should really "
                              "want to look at what methods of sports betting that they're going to offer.",
                       'timestamp': 137,
                       'timestamp_seconds': 137,
                       'timestamp_label': '[00:02:17]',
                       'url': 'https://www.youtube.com/watch?v=KGFrND93eBE&t=137s',
                       'markdown': '[00:02:17](https://www.youtube.com/watch?v=KGFrND93eBE&t=137s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'jnrZ7WIDfVM',
                       'title': 'Gaming Laboratories International',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': "the high tech company that's performed machine testing and certification "
                               'on more than 300,000 gaming devices since its founding in 1987.',
                       'tip': "the high tech company that's performed machine testing and certification on "
                              'more than 300,000 gaming devices since its founding in 1987.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=jnrZ7WIDfVM&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=jnrZ7WIDfVM&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'I7C3hqRSsns',
                       'title': "RNG: An Engineer's and Mathematician's Guide Webinar (Eng) - Gaming "
                                'Laboratories International (GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': 'it depends on the scope of which client provides it to us but in most '
                               'cases it will between seven thousand us dollar to fifteen 000 yeah u.s '
                               'dollar.',
                       'tip': 'it depends on the scope of which client provides it to us but in most cases '
                              'it will between seven thousand us dollar to fifteen 000 yeah u.s dollar.',
                       'timestamp': 1594,
                       'timestamp_seconds': 1594,
                       'timestamp_label': '[00:26:34]',
                       'url': 'https://www.youtube.com/watch?v=I7C3hqRSsns&t=1594s',
                       'markdown': '[00:26:34](https://www.youtube.com/watch?v=I7C3hqRSsns&t=1594s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'ebEcFLMQfr0',
                       'title': 'Holly Burton Illuminating Questions - Gaming Laboratories International '
                                '(GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': 'the approach the map analysis between eye gaming land-based markets is '
                               'essentially the same we either analytically calculate the return to player '
                               'or develop a simulation modeling game play.',
                       'tip': 'the approach the map analysis between eye gaming land-based markets is '
                              'essentially the same we either analytically calculate the return to player '
                              'or develop a simulation modeling game play.',
                       'timestamp': 85,
                       'timestamp_seconds': 85,
                       'timestamp_label': '[00:01:25]',
                       'url': 'https://www.youtube.com/watch?v=ebEcFLMQfr0&t=85s',
                       'markdown': '[00:01:25](https://www.youtube.com/watch?v=ebEcFLMQfr0&t=85s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '3HoFaUMBYAA',
                       'title': '2022 Regulators Roundtable Overview - Gaming Laboratories International '
                                '(GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': "we're able to ask questions of the regulatory folks and meet with "
                               'regulators in one spot set up equipment without having to travel to 90 '
                               'different locations.',
                       'tip': "we're able to ask questions of the regulatory folks and meet with "
                              'regulators in one spot set up equipment without having to travel to 90 '
                              'different locations.',
                       'timestamp': 72,
                       'timestamp_seconds': 72,
                       'timestamp_label': '[00:01:12]',
                       'url': 'https://www.youtube.com/watch?v=3HoFaUMBYAA&t=72s',
                       'markdown': '[00:01:12](https://www.youtube.com/watch?v=3HoFaUMBYAA&t=72s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5P7rwPepfrg',
                       'title': 'Jeff Warmkessel Illuminating Questions - Gaming Laboratories '
                                'International (GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': 'we deal heavily with the sas communication protocol as well as g2s both of '
                               'those protocols are the two most popular protocols used in the gaming '
                               'industry today.',
                       'tip': 'we deal heavily with the sas communication protocol as well as g2s both of '
                              'those protocols are the two most popular protocols used in the gaming '
                              'industry today.',
                       'timestamp': 46,
                       'timestamp_seconds': 46,
                       'timestamp_label': '[00:00:46]',
                       'url': 'https://www.youtube.com/watch?v=5P7rwPepfrg&t=46s',
                       'markdown': '[00:00:46](https://www.youtube.com/watch?v=5P7rwPepfrg&t=46s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dWaueFRmf2c',
                       'title': 'G2E 2025 - President and CEO James Maida, Gaming Laboratories '
                                'International GLI',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': 'We have 1,600 clients around the world that 1,700 of our employees work on '
                               'on a daily basis.',
                       'tip': 'We have 1,600 clients around the world that 1,700 of our employees work on '
                              'on a daily basis.',
                       'timestamp': 264,
                       'timestamp_seconds': 264,
                       'timestamp_label': '[00:04:24]',
                       'url': 'https://www.youtube.com/watch?v=dWaueFRmf2c&t=264s',
                       'markdown': '[00:04:24](https://www.youtube.com/watch?v=dWaueFRmf2c&t=264s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'j8Ubs0IUnp0',
                       'title': 'Illuminating Your Path to Greatness Video - Gaming Laboratories '
                                'International (GLI)',
                       'channel': 'Gaming Laboratories International',
                       'author': 'Gaming Laboratories International',
                       'text': "we've been trusted to know when our customers are ready for over 30 years.",
                       'tip': "we've been trusted to know when our customers are ready for over 30 years.",
                       'timestamp': 41,
                       'timestamp_seconds': 41,
                       'timestamp_label': '[00:00:41]',
                       'url': 'https://www.youtube.com/watch?v=j8Ubs0IUnp0&t=41s',
                       'markdown': '[00:00:41](https://www.youtube.com/watch?v=j8Ubs0IUnp0&t=41s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q5.'}]}
