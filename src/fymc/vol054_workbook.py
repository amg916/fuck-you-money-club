from __future__ import annotations

def build_volume_054_workbook() -> dict:
    return {'workbook_id': 'wb-054-igra-class-ii-slots-and-hub-spoke-gaming',
 'volume_id': 'vol-054-igra-class-ii-slots-and-hub-spoke-gaming',
 'title': 'Tribal Class II Gaming Tech & Hub-and-Spoke Mobile Gaming — Practitioner Testimony Operator '
          'Workbook',
 'subtitle': 'A practitioner-sourced field workbook for operators, compliance staff, and floor technicians '
             'working the three federal gaming classes, the electronic bingo aid behind the reel glass, '
             'red-screen pattern play, the federal and tribal regulatory floor, laboratory certification '
             'and licensure routes, and the compact negotiations and court fights that decide whether a '
             'tribal sportsbook or a hub-and-spoke mobile build exists at all — built entirely from '
             'attributed testimony by Jon Friedl of Professor Slots, Cowboy Slots, Angela Sanchez, John '
             "Kane of Let's Talk Native TV, Russ Witt of Eclipse Gaming, Dave and Mark at Gamble Smart, "
             'Red Screen Ninjas, Emerald Jackpots, Reluctant Gambler, Jackpot Judo, RandomSlots, National '
             'Indian Gaming Commission leadership, VVCH Compliance, Tribal Gaming Radio, Gaming '
             'Laboratories International, SBSB Fintech Lawyers, License Gentlemen, iDEA Growth, and the '
             'attorneys on the ICE Barcelona tribal gaming panel, so every number you plan against is '
             'traceable to the person who said it',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': 'Class Determination Worksheet: Fixing Your Device Class Before Any Capital '
                          'Moves',
                 'purpose': 'Force a written class determination for every device, bank, and planned '
                            'purchase before money is committed, using the federal three-class split the '
                            'practitioners describe. Jon Friedl teaches Class I as ceremonial, Class II as '
                            'bingo aided or not aided by electronics played against other players, and '
                            'Class III as the casino-style catch-all requiring a state permit, a '
                            'Secretary-approved compact, and an ordinance approved by the Commission '
                            'Chairman. This worksheet captures the authority chain, the floor-level tells, '
                            'and the compact dependencies that decide what you may deploy.',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Work device by device, bank by bank. Do not fill one row for a whole '
                                  'floor, because Cowboy Slots reports that on Class II the payback '
                                  'percentage is going to be in unison with every machine on the floor and '
                                  'casino wide [Cowboy Slots — BlYkW5Bc3Cs @ 00:06:51], which means the '
                                  'unit of analysis is the network, not the cabinet.',
                                  'Verify class by asking, not by inspecting. Vegas Education states that '
                                  "if you want to know if you're playing a Class 2 or a class 3 machine "
                                  'just ask an attendant [Vegas Education — aDaAhrsdkfQ @ 00:04:52], and '
                                  'Cowboy Slots technicians report it is not confidential and a supervisor '
                                  'can answer [Cowboy Slots — XvInFNGr-IQ @ 00:01:48].',
                                  'Record the three Class III preconditions separately and mark any that '
                                  'are missing as unresolved, following the Professor Slots gate: the '
                                  'state must permit that form of gaming, there must be a '
                                  'Secretary-approved Tribal-State Compact or approved procedures, and an '
                                  'ordinance approved by the Commission Chairman [Professor Slots — '
                                  'azm_LQQp5sM @ 00:02:55].',
                                  'Quote your sources inline in every field. Each entry needs a channel, '
                                  'video ID, and timestamp in the bracketed format used throughout, so a '
                                  'reviewer can re-listen to the exact claim rather than argue about '
                                  'recollection.',
                                  'Close the worksheet only after you have written at least one '
                                  'disagreement into the record. John Kane disputes the whole framing, '
                                  "saying a state was entitled to no revenue from Indian Gaming [Let's "
                                  'Talk Native TV — x7O0Twq8jvk @ 00:03:39], and that dissent belongs in '
                                  'your file next to the regulatory summaries.'],
                 'fields': [{'name': 'device_class_declaration',
                             'type': 'textarea',
                             'prompt': 'Name the specific cabinet, bank, or planned purchase and state in '
                                       'writing which federal class it sits in. Record who told you, how '
                                       'you confirmed it, and whether the answer came from an attendant, a '
                                       'supervisor, or documentation you can produce on request.',
                             'example': 'Bank 14, eight linked cabinets, declared Class II. Confirmation '
                                        'method: asked the floor supervisor directly, following Vegas '
                                        "Education — if you want to know if you're playing a Class 2 or a "
                                        'class 3 machine just ask an attendant [Vegas Education — '
                                        'aDaAhrsdkfQ @ 00:04:52]. Cowboy Slots technicians confirm this is '
                                        'not confidential and a supervisor can answer [Cowboy Slots — '
                                        'XvInFNGr-IQ @ 00:01:48]. Documentation pending from compliance.'},
                            {'name': 'class_iii_precondition_chain',
                             'type': 'textarea',
                             'prompt': 'For anything you are calling Class III, list each of the three '
                                       'preconditions separately with its current status. Mark missing '
                                       'items unresolved rather than assumed, and name the office or '
                                       'document that would close each gap for you.',
                             'example': 'Precondition one, state permits this form of gaming: confirmed. '
                                        'Two, Secretary-approved Tribal-State Compact or approved '
                                        'procedures: on file. Three, ordinance approved by the Commission '
                                        'Chairman: unresolved, copy requested. Gate language from '
                                        'Professor Slots — Class III needs the state to permit that form '
                                        'of gaming, a Secretary-approved compact or approved procedures, '
                                        'and an ordinance approved by the Commission Chairman [Professor '
                                        'Slots — azm_LQQp5sM @ 00:02:55].'},
                            {'name': 'compact_dependency_note',
                             'type': 'textarea',
                             'prompt': 'Describe how your compact terms limit the devices you can actually '
                                       'buy, not merely what class is theoretically available in your '
                                       'state. Capture the practitioner caution that availability and '
                                       'permission are different questions answered by different '
                                       'documents.',
                             'example': 'Our compact enumerates permitted games rather than granting all '
                                        'Class III. Jon Friedl states that 27 out of the 31 u.s states '
                                        'with tribal casinos can offer class 3 gaming machines but much '
                                        'depends on the terms of the compact [Professor Slots — '
                                        'wIkZ9w_t0rM @ 00:00:38]. Professor Slots adds that a tribal-state '
                                        'gaming compact sets the terms under which a tribe may offer '
                                        'casino style gaming [Professor Slots — IZArG2K2R9g @ 00:01:00].'},
                            {'name': 'class_ii_networking_tell',
                             'type': 'textarea',
                             'prompt': 'Record the physical evidence you gathered that a bank is '
                                       'networked, including what you observed on the glass and which '
                                       'neighbouring cabinets shared the same state. Note the time of '
                                       'observation and the number of cabinets you walked.',
                             'example': 'Walked the bank at shift change and watched for the Professor '
                                        'Slots tell: watch for bingo machines showing an active bingo '
                                        'screen having the same pattern [Professor Slots — wIkZ9w_t0rM @ '
                                        '00:01:49]. Same pattern appeared across the row, which Friedl '
                                        'reports reveals that the cabinets are networked together. Cowboy '
                                        'Slots confirms a Class II spin pulls bingo balls off a server '
                                        'while reels are entertainment only [Cowboy Slots — BlYkW5Bc3Cs @ '
                                        '00:03:26].'},
                            {'name': 'player_versus_machine_structure',
                             'type': 'textarea',
                             'prompt': 'Explain who the player is actually competing against on this '
                                       'device and what minimum participation the game structure requires. '
                                       'Cite the vendor-side and player-side testimony separately so your '
                                       'file shows the claim from both directions.',
                             'example': 'Competition structure, not house structure. Russ Witt of Eclipse '
                                        'Gaming states the bingo game is played on the server and requires '
                                        'a minimum of two players, player versus player rather than player '
                                        'versus machine [Indian Nations Gaming & Governance Program — '
                                        'EzPlItolQqk @ 00:12:48]. RandomSlots agrees you need at least two '
                                        'players to make this work, with players possibly spread across '
                                        'different casinos [RandomSlots — XKPmrvNjtmc @ 00:09:13].'},
                            {'name': 'no_rng_verification',
                             'type': 'textarea',
                             'prompt': 'State what you found when you asked whether a random number '
                                       'generator sits inside the cabinet itself, and who gave you the '
                                       'answer. Distinguish between what a technician told you and what '
                                       'you personally verified by opening or observing hardware.',
                             'example': 'Asked the technician whether the terminal holds its own '
                                        'generator. Dave at Gamble Smart opens a VGT terminal and reports '
                                        'there is no random number generator inside it [Gamble Smart — '
                                        "YueIyS1DasM @ 00:00:21]. Let's Talk Slots frames the same point "
                                        "about classification, stating so they're not technically slots, "
                                        "they're electronic bingo aids [Let's Talk Slots — vGEma522-Xw @ "
                                        '00:13:32]. Our own inspection is scheduled, not complete.'},
                            {'name': 'payback_math_unit',
                             'type': 'textarea',
                             'prompt': 'Write the unit you will model payback against and state explicitly '
                                       'that you are abandoning any per-cabinet assumption on Class II '
                                       'product. Name the practitioner who taught you the correct unit and '
                                       'the words they used.',
                             'example': 'Modeling unit changed from cabinet to floor network. Cowboy Slots '
                                        'warns to stop assuming per-machine math on Class 2, since the '
                                        'payback percentage is going to be in unison with every machine on '
                                        'the floor and casino wide [Cowboy Slots — BlYkW5Bc3Cs @ '
                                        '00:06:51]. Our prior spreadsheet assumed per-unit settings and '
                                        'has been retired. Revised model treats the whole bank as one '
                                        'configuration object.'},
                            {'name': 'disclosed_payback_floor',
                             'type': 'textarea',
                             'prompt': 'Record any disclosed or reported payback floor applying to your '
                                       'property or a comparable property, naming the commission or '
                                       'practitioner who stated it. Note whether the figure is a published '
                                       "requirement or a practitioner's reported authority.",
                             'example': 'Comparable disclosure: Reluctant Gambler reports the Choctaw '
                                        "Nation's gaming commission requires every game, bingo or not, to "
                                        'pay back at least 75% over its lifetime [Reluctant Gambler — '
                                        'EdMYmEheJFo @ 00:04:35]. Separately, Dave says he has it on very '
                                        'good authority that the payback percentage on those VGT-style '
                                        'Class II games is 95% or higher, while cautioning not every Class '
                                        'II game is set that high [Gamble Smart — YueIyS1DasM @ '
                                        '00:16:37].'},
                            {'name': 'sovereignty_authority_trace',
                             'type': 'textarea',
                             'prompt': 'Trace the authority your class determination ultimately rests on '
                                       'and record at least one practitioner who disputes the standard '
                                       'framing. Your file should show both the regulatory lineage and the '
                                       'dissent, not a single tidy narrative.',
                             'example': 'Angela Sanchez traces the authority back through the Marshall '
                                        'trilogy, Bryan v. Itasca County, and Cabazon, and reports the '
                                        'Commissioner oversees 472 tribally owned and operated or licensed '
                                        'gaming establishments [Angela Sanchez — zv7kkVCWfcU @ 00:08:51]. '
                                        'Dissent on file: John Kane argues the act never legalized native '
                                        'gaming, stating let me say it again, a state was entitled to no '
                                        "revenue from Indian Gaming [Let's Talk Native TV — x7O0Twq8jvk @ "
                                        '00:03:39].'},
                            {'name': 'exclusivity_and_recurring_obligations',
                             'type': 'textarea',
                             'prompt': 'Price any exclusivity being sold or bought and list the recurring '
                                       'compact obligations you must budget alongside it. Separate the '
                                       'concession test from the ongoing commitments, and name the '
                                       'practitioner who supplied each standard.',
                             'example': 'Exclusivity test applied: John Kane holds the concession has to '
                                        'be both substantial and quantifiable before a state is owed '
                                        "anything [Let's Talk Native TV — x7O0Twq8jvk @ 00:04:37]. "
                                        'Recurring line budgeted per Angela Sanchez, including a '
                                        'responsible-gaming commitment that cannot be no less than one '
                                        'quarter of one percent of its adjusted slot revenues [Angela '
                                        'Sanchez — zv7kkVCWfcU @ 00:15:35]. Comparable: Seneca paid 18% of '
                                        "slot drop, then 22% [Let's Talk Native TV — x7O0Twq8jvk @ "
                                        '00:08:33].'}],
                 'completion_gate': 'This worksheet is complete only when every device line carries a '
                                    'written class declaration sourced to a named attendant or supervisor, '
                                    'all three Class III preconditions are individually marked confirmed '
                                    'or unresolved per [Professor Slots — azm_LQQp5sM @ 00:02:55], your '
                                    'payback model has been rewritten to the floor network rather than the '
                                    'cabinet per [Cowboy Slots — BlYkW5Bc3Cs @ 00:06:51], at least one '
                                    'recorded dissent appears in the sovereignty trace, and the recurring '
                                    'responsible-gaming commitment of no less than one quarter of one '
                                    'percent of adjusted slot revenues is budgeted [Angela Sanchez — '
                                    'zv7kkVCWfcU @ 00:15:35]. Any unanswered scope question stays labeled '
                                    'unresolved.'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': 'Bingo Aid Mechanics and Red-Screen Pattern Reading: Building a Readable Floor '
                          'Procedure',
                 'purpose': 'Convert the practitioner mechanics of electronic bingo aids and red-screen '
                            'pattern play into a written floor procedure your staff and your own sessions '
                            'can follow. Mark teaches that yellow numbers pay and white call-outs only '
                            'block, and that cashing out does not reset a card. Red Screen Ninjas teaches '
                            'abandonment on uncovered yellow and coverage inspection before cash goes in. '
                            'Emerald Jackpots reports each red screen win is equal to or greater than the '
                            'spin before it. This worksheet forces each of those claims into a step you '
                            'can hand to another person.',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ['Write procedures as observable steps, not theories. Red Screen Ninjas '
                                  'insists memorized pay amounts are worthless, stating if you study the '
                                  "kite and you know it pays out 320, the four-leaf clover is 200, it's "
                                  'meaningless [Red Screen Ninjas — 6Wh5WPFKO9I @ 00:02:22], so your steps '
                                  'must reference live coverage instead.',
                                  'Separate paying marks from blocking marks everywhere in your notes. '
                                  'Jackpot Judo reports on white call-outs: no, all those doing are '
                                  'blocking you [Jackpot Judo — tSVdwvlf6ys @ 00:23:04], and a procedure '
                                  'that conflates the two will mislead whoever reads it next.',
                                  'Record every verification test you actually ran with another player, '
                                  'using the first-column matching method. Dave uses 6, 25 and 39 as the '
                                  'tell, and Eric runs the same check with 9, 20, 39 and later 15, 30, 43 '
                                  '[Jackpot Judo — tSVdwvlf6ys @ 00:02:29].',
                                  'Set stop conditions in writing before the first spin, the way Cowboy '
                                  "Slots did when stating so I'm going to say my stopping point is going "
                                  'to be 500 or a pinball whichever comes first [Cowboy Slots — '
                                  'KQHp8qmuEbY @ 00:27:30]. A stop written after play has started is not a '
                                  'stop.',
                                  'Log the disagreements rather than resolving them. Techs insist timing, '
                                  'card-swapping and demo-mode tells are worthless, while players still '
                                  'hunt seasonal and slow-floor edges, and Reluctant Gambler simply says '
                                  "don't pick a machine by its class [Reluctant Gambler — EdMYmEheJFo @ "
                                  '00:08:47].'],
                 'fields': [{'name': 'pay_table_verification_step',
                             'type': 'textarea',
                             'prompt': 'Write the exact step a person takes to confirm the pattern they '
                                       'are hoping for is actually printed on the machine in front of '
                                       'them. State what they do if the pattern is absent, and name the '
                                       'practitioner behind the rule.',
                             'example': 'Step one before any bet: read the printed pay table and locate '
                                        "the target pattern. Gamble Smart's rule governs — so now if it's "
                                        "not on this pay table you're not winning it [Gamble Smart — "
                                        'YueIyS1DasM @ 00:02:45]. If absent, leave the cabinet. Dave also '
                                        "notes it's only a multiplier of your bet you will see that "
                                        'different things pay differently based on number of balls called '
                                        '[Gamble Smart — YueIyS1DasM @ 00:01:48].'},
                            {'name': 'coverage_screen_before_cash',
                             'type': 'textarea',
                             'prompt': 'Describe the coverage inspection you perform before inserting '
                                       'money, including which options must be visible on the card for you '
                                       'to proceed. Record what you do when the card offers nothing worth '
                                       'chasing.',
                             'example': 'Pre-cash coverage check adopted verbatim: if the card is not even '
                                        'giving you the open diamond or inside corners option, go to '
                                        'something else that at least gives you a false hope or a '
                                        'potential hope [Red Screen Ninjas — 6Wh5WPFKO9I @ 00:03:02]. We '
                                        'walk rather than sit. Logged three cabinets rejected on this test '
                                        'during the Thursday swing, each noted with cabinet number and '
                                        'time.'},
                            {'name': 'yellow_coverage_abandonment_rule',
                             'type': 'textarea',
                             'prompt': "State your abandonment trigger in the practitioner's own terms and "
                                       'describe how a staffer or player recognizes it mid-session. '
                                       'Include what they log when they leave, so the decision is '
                                       'auditable afterward.',
                             'example': "Abandonment trigger from the tech side: and if you're sitting at "
                                        "a machine where your yellow isn't getting covered up and it's "
                                        'broken, walk away from it [Red Screen Ninjas — kXrqO-ywLcA @ '
                                        '00:03:51]. Mid-session recognition is dabs completed with yellow '
                                        'still exposed. Log entry records cabinet, denomination, and spin '
                                        'count at abandonment so the pattern of broken cards is '
                                        'reviewable.'},
                            {'name': 'blocking_versus_paying_marks',
                             'type': 'textarea',
                             'prompt': 'Explain in writing which marks on the card pay and which only '
                                       'block, and give the plain-language sentence you will use to '
                                       'correct a player or new employee who has these reversed. Cite the '
                                       'practitioner source.',
                             'example': 'Mark teaches that yellow numbers pay and white call-outs only '
                                        'block. Correction sentence used on the floor: the white numbers '
                                        'are not helping you. Jackpot Judo puts it directly — no, all '
                                        'those doing are blocking you [Jackpot Judo — tSVdwvlf6ys @ '
                                        "00:23:04]. Let's Talk Slots adds the display caution, saying so, "
                                        "it's it's called visual trickery, if you want to call it that "
                                        "[Let's Talk Slots — vGEma522-Xw @ 00:06:43]."},
                            {'name': 'same_game_verification_test',
                             'type': 'textarea',
                             'prompt': 'Record the verification you ran with a neighbouring player to '
                                       'prove you share the same bingo game, listing the numbers you '
                                       'compared and the result. Note whether crowd size changed the draw '
                                       'and who told you so.',
                             'example': 'Ran the first-column match with the player beside me. Dave uses '
                                        '6, 25 and 39 as the tell, and Eric runs the same check with 9, '
                                        '20, 39 and later 15, 30, 43 [Jackpot Judo — tSVdwvlf6ys @ '
                                        '00:02:29] [Gamble Smart — YueIyS1DasM @ 00:13:23]. Match '
                                        'confirmed. On crowd effects, Jackpot Judo states the number of '
                                        "people doesn't matter because the ball is being called the same "
                                        '[Jackpot Judo — tSVdwvlf6ys @ 00:03:32].'},
                            {'name': 'reset_superstition_correction',
                             'type': 'textarea',
                             'prompt': 'Write the correction you will deliver to anyone who believes '
                                       'cashing out or cycling bets resets the card, quoting the '
                                       'practitioner who observed that behavior. Describe how often you '
                                       'have seen it on your own floor.',
                             'example': 'Correction script: cashing out does not reset a card. Mark '
                                        'reports seeing people cash out and cash back in thinking that '
                                        'resets the bingo card and says none of that stuff is going on '
                                        '[Gamble Smart — wVSahXuTaYA @ 00:12:51]. Observed four times on '
                                        'our bank last week, all at the same two cabinets. Staff now '
                                        'counter it at the point of the cash-out request rather than '
                                        'afterward.'},
                            {'name': 'red_screen_stacking_logic',
                             'type': 'textarea',
                             'prompt': 'Document what triggers red-screen respins on your product and the '
                                       'ordering rule that governs each successive payout. State where the '
                                       'top awards sit relative to those respins and attribute every '
                                       'mechanic you record.',
                             'example': 'Trigger: more than one pattern on a card produces free red-screen '
                                        'respins, with top awards behind them. Ordering rule from Emerald '
                                        'Jackpots — each red screen win is equal to or greater than the '
                                        'spin before it [Emerald Jackpots — mxe-tQaXQCk @ 00:06:11]. Mark '
                                        'adds that red screens start with the smallest-paying pattern such '
                                        'as cherry or mixed bars, each subsequent spin equal or greater '
                                        '[Gamble Smart — wVSahXuTaYA @ 00:09:01].'},
                            {'name': 'per_respin_threshold_watch',
                             'type': 'textarea',
                             'prompt': 'Record the per-event number you watch during a respin chain and '
                                       'explain why the chain total is not the relevant figure. Name the '
                                       'technician who taught the distinction and give a sample chain you '
                                       'observed.',
                             'example': 'We watch the single-respin figure, not the chain sum. The Cowboy '
                                        'Slots tech explains each respin is its own event, and states the '
                                        "other cool thing is that you don't have to pay tax if you don't "
                                        'get up to the 1200 on a single respin [Cowboy Slots — RgkntY1xDCo '
                                        '@ 00:03:58]. Sample chain observed Friday: 400, 500, 600, no '
                                        'single event reaching the threshold, paperwork avoided.'},
                            {'name': 'bank_uniformity_and_bet_entry',
                             'type': 'textarea',
                             'prompt': 'Note whether pay tables across the bank are identical and describe '
                                       'the bet-entry method you use on multi-line bingo cabinets. Explain '
                                       'why you distrust a maximum-bet shortcut and cite the practitioner '
                                       'who warned you.',
                             'example': 'Checked the row: Cowboy Slots observes notice how the pay tables '
                                        'on all of these machines are exactly the same [Cowboy Slots — '
                                        'RgkntY1xDCo @ 00:02:07], confirmed across our bank. Bet entry per '
                                        'Emerald Jackpots — hit bet five lines one time so you are betting '
                                        'five quarters, one per line, rather than trusting a back-bet max '
                                        'button the manufacturers switch on purpose [Emerald Jackpots — '
                                        'mxe-tQaXQCk @ 00:01:46].'},
                            {'name': 'stop_condition_and_profit_rule',
                             'type': 'textarea',
                             'prompt': 'Write your stop condition and your profit-banking rule before the '
                                       'session begins, in the words the practitioners used. Include the '
                                       'bankroll-building sequence you follow and who recommended that '
                                       'ordering of games.',
                             'example': "Stop set pre-session, following Cowboy Slots: so I'm going to say "
                                        'my stopping point is going to be 500 or a pinball whichever comes '
                                        'first [Cowboy Slots — KQHp8qmuEbY @ 00:27:30]. Profit rule: most '
                                        'most time I would say cash out just take your profit and cash it '
                                        'out [Cowboy Slots — KQHp8qmuEbY @ 00:15:21]. Mark recommends '
                                        'starting on some of these Class II bingo machines to build up '
                                        'your bankroll first [Gamble Smart — wVSahXuTaYA @ 00:04:05].'}],
                 'completion_gate': 'Complete only when the procedure can be handed to another person and '
                                    'executed without you present. That requires: a printed pay-table '
                                    'verification step citing [Gamble Smart — YueIyS1DasM @ 00:02:45]; a '
                                    'pre-cash coverage check citing [Red Screen Ninjas — 6Wh5WPFKO9I @ '
                                    '00:03:02]; an abandonment trigger on uncovered yellow citing [Red '
                                    'Screen Ninjas — kXrqO-ywLcA @ 00:03:51]; a documented first-column '
                                    'match test run with a real neighbouring player; the per-respin watch '
                                    'of 1200 on a single respin recorded per [Cowboy Slots — RgkntY1xDCo @ '
                                    '00:03:58]; a written stop condition set before the first spin; and at '
                                    'least one logged practitioner disagreement left unresolved on the '
                                    'page.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Compliance Floor, Certification Routes, and the Compact Decision for Mobile '
                          'Builds',
                 'purpose': 'Build the regulatory, certification, and compact record that has to exist '
                            'before a tribal operator launches a sportsbook or a hub-and-spoke mobile '
                            'product. NIGC leadership reports every tribe must by law submit audits '
                            'annually, and warns gross gaming revenue is not an indicator of profit '
                            'available to tribes. The ICE Barcelona panel teaches that sports wagering is '
                            'a Class III game, so the compact decides whether a sportsbook exists at all. '
                            'This worksheet captures the audit baseline, the lab and license pricing, and '
                            'the all-or-nothing pleading risk Florida exposed.',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ["Start with the regulator, not the vendor. Jonathan Chowdhury's best "
                                  'advice is to reach out to NIGC early, because NIGC decides whether a '
                                  'vendor deal is a management agreement and unapproved agreements bring '
                                  'penalties [SBC Events — Y4AmBUXqFoU @ 00:13:07].',
                                  'Separate the two halves of approval in your file: lab certification of '
                                  'the math and the machine, and jurisdictional licensure of the people '
                                  'and the money. Practitioners treat these as distinct projects with '
                                  'distinct costs and distinct timelines, and conflating them hides '
                                  'budget.',
                                  'Quote the compact language itself rather than summarizing it, because '
                                  'the panel gate turns on whether your compact authorizes all class three '
                                  'games or a specific list, and if sports betting is not on that list the '
                                  'compact will need to be amended to specifically authorize it [ICE '
                                  'Barcelona — H4KMF4a-nNk @ 00:05:10].',
                                  'Write the downside scenario as an explicit line item. The Florida '
                                  'record shows the whole compact can go on hold, not just sports betting, '
                                  'taking craps and roulette with it [WFLA News Channel 8 — 2nfMY9EYrlI @ '
                                  '00:02:10], and that exposure belongs beside your revenue projection.',
                                  "Never close an open question with an optimistic label. Gambit Stream's "
                                  'rule applies to this whole file: do not replace an unanswered scope '
                                  'question with a green completion label [Gambit Stream | iGaming & '
                                  'Sportsbook Software — rgoDP__edY8 @ 00:03:13].'],
                 'fields': [{'name': 'audit_and_reporting_baseline',
                             'type': 'textarea',
                             'prompt': 'Record your annual audit submission status and the revenue figures '
                                       'you are reporting, distinguishing gross gaming revenue from profit '
                                       'available to the tribal government. Name the NIGC statements that '
                                       'define each term for you.',
                             'example': 'Annual audit submitted; NIGC leadership reports every tribe must '
                                        'by law submit audits annually. Definition on file: gross gaming '
                                        'revenue is the amount wagered minus winnings returned to players '
                                        '[National Indian Gaming Commission — qwaHDjrZKus @ 00:09:39]. '
                                        'Scale caution logged: of all tribal gaming facilities 57% earn '
                                        'less than 25 million dollars in annual revenue [National Indian '
                                        'Gaming Commission — qwaHDjrZKus @ 00:10:55].'},
                            {'name': 'adopted_codes_inventory',
                             'type': 'textarea',
                             'prompt': 'List the codes and regulations your tribe has formally adopted '
                                       'that an inspector would measure you against, and identify the gaps '
                                       'you found while compiling the list. Record who audits against them '
                                       'and how they open the conversation.',
                             'example': 'Compiled the adopted-code list after the NNAHRA prompt: when I go '
                                        'onto a property I ask the tribes what codes regulations have you '
                                        'adopted for me to help you meet those requirements [NNAHRA — '
                                        '-w_K0NRZO-A @ 00:17:28]. Gap found in equipment lifecycle items, '
                                        "in the spirit of the same speaker's admission: I didn't know that "
                                        'ladders had expiration dates, I had no idea, but now I know '
                                        '[NNAHRA — -w_K0NRZO-A @ 00:54:36].'},
                            {'name': 'title_31_threshold_procedure',
                             'type': 'textarea',
                             'prompt': 'Write the cash-reporting procedure your cage follows, including '
                                       'the triggering amount, the measurement window, the filing '
                                       'deadline, and the records retention requirement. Attribute each '
                                       'element to the compliance practitioner who stated it.',
                             'example': 'Procedure per VVCH Compliance: cash in or out over $10,000 across '
                                        'a single gaming day triggers reporting, filed electronically '
                                        'within 15 calendar days [VVCH Compliance — jof8Yi1mdnk @ '
                                        '00:02:01]. Records kept as required for 5 years, with electronic '
                                        'storage in machine-readable format [VVCH Compliance — jof8Yi1mdnk '
                                        '@ 00:05:00]. Sharing restricted to FinCEN, law enforcement, '
                                        'regulators or under 314(b) [VVCH Compliance — jof8Yi1mdnk @ '
                                        '00:07:54].'},
                            {'name': 'information_leak_controls',
                             'type': 'textarea',
                             'prompt': 'Describe the operational information your staff are trained never '
                                       'to disclose, and the patron behaviors that are treated as probes '
                                       'rather than curiosity. Name the training source and the escalation '
                                       'chain you actually use.',
                             'example': 'Gaming day is never divulged, no matter what, because launderers '
                                        'strike when it ends [eTitle31 — _opYwH7q_GI @ 00:02:30]. Probe '
                                        'recognition trained: a patron claiming never to have been to a '
                                        'casino asking how often you empty the coins is designed to '
                                        'pinpoint specific times, so never be fooled [eTitle31 — '
                                        '_opYwH7q_GI @ 00:02:46]. Escalation runs dealer to supervisor to '
                                        'shift manager to surveillance [Tribal Gaming Radio — K0YziPftwk8 '
                                        '@ 00:09:47].'},
                            {'name': 'internal_controls_versus_technology',
                             'type': 'textarea',
                             'prompt': 'State where your internal control manuals currently fail in '
                                       'practice and record the practitioner dissent about whether '
                                       'technology can substitute for procedure. Keep the disagreement '
                                       'visible instead of adopting one side silently.',
                             'example': 'Manual adherence is the gap, not the tooling. Tribal Gaming Radio '
                                        "argues if casinos follow their manuals to a T, they wouldn't need "
                                        'AI whatsoever for anything when it comes to game protection '
                                        '[Tribal Gaming Radio — K0YziPftwk8 @ 00:18:38]. Marcus goes '
                                        'further, saying surveillance has no chance of catching a serious '
                                        'cheating move in real time even with AI help [Tribal Gaming Radio '
                                        '— K0YziPftwk8 @ 00:27:44]. Dissent retained.'},
                            {'name': 'indicator_culture_check',
                             'type': 'textarea',
                             'prompt': 'Record how your staff are taught to treat a single suspicious '
                                       'indicator and what contextual information must accompany it before '
                                       'anyone acts. Cite the awareness-program language you adopted and '
                                       'note your logging default.',
                             'example': 'Training rule adopted verbatim: no single indicator is proof that '
                                        'human trafficking is occurring, context and indicators go hand in '
                                        'hand [National Indian Gaming Commission — XsG9AuB2vlM @ '
                                        "00:28:26]. Baseline assumption also trained: whether it's a Reno, "
                                        'a card club or frankly any other gaming establishment, the '
                                        'chances are excellent that criminals are trying to launder money '
                                        'through it [National Indian Gaming Commission — XsG9AuB2vlM @ '
                                        '00:55:08]. Default is log and escalate.'},
                            {'name': 'lab_certification_scope_and_cost',
                             'type': 'textarea',
                             'prompt': 'Record the certification scope you are requesting, the quoted '
                                       'turnaround, the first-pass cost band, and the transfer cost per '
                                       "additional jurisdiction. Note the lab's own warning about "
                                       'over-scoping and the module architecture advice you followed.',
                             'example': "Scope limited deliberately; the lab's advice is to not request a "
                                        'more extensive certification than you think you will need [Gaming '
                                        'Laboratories International — I7C3hqRSsns @ 00:20:04]. Nathan '
                                        'Zhang states four to six business weeks from receiving materials '
                                        'to final report [Gaming Laboratories International — I7C3hqRSsns '
                                        '@ 00:26:12], at seven thousand US dollar to fifteen thousand US '
                                        'dollar first pass [Gaming Laboratories International — '
                                        'I7C3hqRSsns @ 00:26:34]. Letter transfers around US dollar one '
                                        'thousand per letter.'},
                            {'name': 'licensure_route_comparison',
                             'type': 'textarea',
                             'prompt': 'Compare the licensing routes you priced, including setup fees, '
                                       'renewal lines, and the banking verification you completed before '
                                       'committing. Record the argument against starting from a '
                                       'white-label arrangement and who made it.',
                             'example': 'Anjouan priced by SBSB at around EUR 17,800 setup with annual '
                                        'renewal of around EUR 15,000, and a well-prepared application can '
                                        'be completed in just three to six weeks [SBSB FINTECH LAWYERS — '
                                        'ShdCqDj2Cfc @ 00:01:12]. Tobique runs EUR 33,500 to EUR 36,000 '
                                        'with about EUR 18,000 renewal [SBSB FINTECH LAWYERS — ijeEOpxo5HA '
                                        "@ 00:03:30]. Banking verified first, per the same firm's warning "
                                        '[SBSB FINTECH LAWYERS — ijeEOpxo5HA @ 00:02:33].'},
                            {'name': 'background_and_disclosure_readiness',
                             'type': 'textarea',
                             'prompt': 'Describe how far back your key personnel disclosures reach and '
                                       'what prior regulatory events must be reported forward to a new '
                                       'jurisdiction. Note the compliance-plan failure mode the panel '
                                       'identified as worse than having no plan.',
                             'example': 'Disclosure packets prepared for review reaching into financial '
                                        'history, in some cases all the way back to your finishing of high '
                                        'school [iDEA Growth — GgdiSEx508k @ 00:08:58]. Reporting '
                                        'obligation noted: losing a license is a reportable function to '
                                        'the next jurisdiction in every jurisdiction [iDEA Growth — '
                                        'GgdiSEx508k @ 00:27:26]. Implementation flagged, since worse than '
                                        "having no compliance plan is having a compliance plan that's not "
                                        'implemented [iDEA Growth — GgdiSEx508k @ 00:53:40].'},
                            {'name': 'compact_scope_and_channel_decision',
                             'type': 'textarea',
                             'prompt': 'State whether your compact authorizes all Class III games or an '
                                       'enumerated list, name your chosen offering channel in writing, and '
                                       'record the downside scenario where the entire compact is suspended '
                                       'rather than only the wagering product.',
                             'example': 'Compact enumerates games, so amendment is required if sports '
                                        'betting is not on that list [ICE Barcelona — H4KMF4a-nNk @ '
                                        '00:05:10]. Channel chosen in writing before build, because the '
                                        'server versus patron locale rule is unresolved [ICE Barcelona — '
                                        'H4KMF4a-nNk @ 00:35:17]. Downside modeled: the whole compact goes '
                                        'on hold, taking craps and roulette with it [WFLA News Channel 8 — '
                                        '2nfMY9EYrlI @ 00:02:10]. Vendor declination letter requested.'}],
                 'completion_gate': 'Sign off only when all of the following are documented with '
                                    'citations: the annual audit submission and the gross-gaming-revenue '
                                    'definition per [National Indian Gaming Commission — qwaHDjrZKus @ '
                                    '00:09:39]; a cash-reporting procedure stating over $10,000 in a '
                                    'single gaming day filed within 15 calendar days and records kept for '
                                    '5 years per [VVCH Compliance — jof8Yi1mdnk @ 00:02:01] and [VVCH '
                                    'Compliance — jof8Yi1mdnk @ 00:05:00]; a deliberately narrowed lab '
                                    'scope with turnaround and cost band from [Gaming Laboratories '
                                    'International — I7C3hqRSsns @ 00:26:12]; a licensure route comparison '
                                    'with banking verified first; a written compact scope finding and '
                                    'channel decision per [ICE Barcelona — H4KMF4a-nNk @ 00:05:10]; a '
                                    'vendor agreement structured so it is not a management agreement with '
                                    'a declination letter requested from the National Indian Gaming '
                                    'Commission per [ICE Barcelona — H4KMF4a-nNk @ 00:26:59]; and a '
                                    'full-compact-suspension downside modeled rather than assumed away. '
                                    'Leave unanswered questions marked unresolved, never green.'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'Hub-and-Spoke Architecture Audit: The Seminole Compact, the Deeming Clock, and '
                          'Sourcing the Floor',
                 'purpose': 'Force a written structural audit of any hub-and-spoke mobile build and the '
                            'tradeshow sourcing pipeline that feeds the floor behind it, using only what '
                            'Florida practitioners and Indian Gaming Association floor organizers stated '
                            'on the record about server-locale theory, pleading scope, vendor exposure, '
                            'exhibitor inventory, and paid-event registration.',
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Work entry by entry and answer in full sentences; every number you '
                                  'write must be traceable to a cited practitioner quote in the digest, '
                                  'never to your own estimate or a figure you remember from elsewhere.',
                                  'Before answering any entry about statewide mobile wagering, reread the '
                                  'Florida architecture claim that the compact views mobile bets as legal '
                                  'because the servers are on tribal land, even if the betters are not, as '
                                  'reported by FOX 13 Tampa Bay.',
                                  'Separate the legal theory from the counterparty chain: answer the '
                                  'vendor, payment-processor, and bank questions independently of the '
                                  'court questions, because NBC 6 South Florida described those exposures '
                                  'as the reason the discontinuation was not purely voluntary.',
                                  'For every tradeshow sourcing entry, treat booth space, room nights, '
                                  'golf slots, freight, and flooring as hard inventory with a count, not '
                                  'as a courtesy you can arrange late.',
                                  'Mark any entry you cannot support with a cited practitioner statement '
                                  'as unresolved and leave it open rather than filling it with a guessed '
                                  'figure, then route the open item to counsel or to the show organizer by '
                                  'name.'],
                 'fields': [{'name': 'server_locale_theory_statement',
                             'type': 'textarea',
                             'prompt': 'State in writing the exact legal theory your mobile build depends '
                                       'on, then record whether a court has already tested it. Describe '
                                       'who placed the bet, where the server physically sat, and which '
                                       'practitioner language you are relying on for that structure.',
                             'example': 'Our build copies the Florida structure FOX 13 Tampa Bay '
                                        'described: the compact views mobile bets as legal because the '
                                        "servers are on tribal land, even if the betters aren't [FOX 13 "
                                        'Tampa Bay — KWJsIdqTkBU @ 00:01:37]. That theory has already been '
                                        'tested, because the same outlet reported the judge called the '
                                        'argument quote legal fiction [FOX 13 Tampa Bay — q96VdGzGUu0 @ '
                                        '00:02:51].'},
                            {'name': 'pleading_scope_decision',
                             'type': 'textarea',
                             'prompt': 'Document how your litigation posture would scope relief if the '
                                       'mobile theory is challenged. Specify whether you would ask a court '
                                       'to rule narrowly on online wagering alone or accept an '
                                       'all-or-nothing posture, and name the consequence you are '
                                       'accepting.',
                             'example': 'We will plead the narrow online issue separately. FOX 13 Tampa '
                                        'Bay reported the tribe and federal government took a gamble on '
                                        'having the case dismissed and in doing so they failed to ask the '
                                        'judge to rule over just the narrow issue of online gambling and '
                                        'sports betting [FOX 13 Tampa Bay — q96VdGzGUu0 @ 00:01:25]. Our '
                                        'counsel will file the narrow alternative request in the same '
                                        'brief.'},
                            {'name': 'land_based_firewall',
                             'type': 'textarea',
                             'prompt': 'Describe the firewall protecting your land-based gaming if the '
                                       'mobile component is voided. Name which games sit on the protected '
                                       'side, who authorized the structure, and what the practitioner on '
                                       'record said about preserving that core.',
                             'example': 'DeSantis said they knew hub and spoke was an unsettled legal '
                                        'issue and structured the compact so that the compact is preserved '
                                        'for the casinos and the other stuff [CBS Miami — KwQUdv31RHw @ '
                                        '00:00:43]. Our firewall copies that: house-banked floor games '
                                        'stay severable. We also model the downside WFLA described, where '
                                        'the whole compact goes on hold, taking craps and roulette with it '
                                        '[WFLA News Channel 8 — 2nfMY9EYrlI @ 00:02:10].'},
                            {'name': 'counterparty_exposure_map',
                             'type': 'textarea',
                             'prompt': 'Map every third party whose exposure could stop your book even '
                                       'when you still want to operate. List platform vendors, payment '
                                       'processors, banks, and card companies, then record what the '
                                       'practitioner said forced the Florida suspension.',
                             'example': 'NBC 6 South Florida reported the discontinuation was not purely '
                                        'voluntary because of the risk posed to third party vendors which '
                                        'power the sports book, and that you are dealing with payment '
                                        'processing companies, which are banks and credit card companies '
                                        '[NBC 6 South Florida — YKcQ6s9WUe8 @ 00:01:44]. Our map lists the '
                                        'platform supplier, the processor, the sponsor bank, and both card '
                                        'networks with a named escalation contact.'},
                            {'name': 'launch_timing_versus_hearing',
                             'type': 'textarea',
                             'prompt': 'Record your go-live date against every scheduled court date and '
                                       'regulatory hearing. State explicitly whether you will launch '
                                       'before a pending hearing, and cite the practitioner commentary on '
                                       'what that sequencing looked like to the court.',
                             'example': 'We will not launch ahead of a hearing. FOX 13 Tampa Bay reported '
                                        'that launching November 1st, four days before the November 5th '
                                        'hearing, was called at variance with the representations made to '
                                        'the court [FOX 13 Tampa Bay — Rx6skx716fk @ 00:01:30]. Our '
                                        'calendar therefore sets go-live only after the hearing date '
                                        'clears, with counsel signing the release.'},
                            {'name': 'retail_fallback_economics',
                             'type': 'textarea',
                             'prompt': 'Write the honest economics of your fallback if statewide mobile is '
                                       'shut off and wagering reverts to on-property only. Describe the '
                                       'revenue you lose, who said what about that reduction, and whether '
                                       'the fallback still funds the build.',
                             'example': 'Gaming attorney Daniel Wallach said letting people bet in person '
                                        'on tribal land would cut out a tremendous amount of profit [10 '
                                        'Tampa Bay News — WZmTa7Djgks @ 00:01:23]. He also told 10 Tampa '
                                        'Bay that the appellate process will play out over the next 6 to '
                                        '12 months and there was no legal basis under which the tribe '
                                        'could continue to operate [10 Tampa Bay News — WZmTa7Djgks @ '
                                        '00:00:31].'},
                            {'name': 'state_payment_floor_commitment',
                             'type': 'textarea',
                             'prompt': 'Record the payment commitment your structure promises the state '
                                       'and what exclusivity you receive for it. Use only figures a named '
                                       'practitioner stated, and note what the state expected to receive '
                                       'once the arrangement was revived.',
                             'example': 'WPLG Local 10 reported that for the hub arrangement, the tribe '
                                        'would pay Florida $500 million a year [WPLG Local 10 — '
                                        'rkvVX0vTjBA @ 00:00:59]. Once revived, 10 Tampa Bay reported the '
                                        'state gets a guarantee of 2.5 billion over the next five years, 6 '
                                        'billion by the year 2030 [10 Tampa Bay News — KOG6HldkL90 @ '
                                        '00:00:27]. We will price our own floor against that pattern.'},
                            {'name': 'spoke_dependency_terms',
                             'type': 'textarea',
                             'prompt': 'Describe how non-tribal operators access your hub, if at all. '
                                       'State whether they route through you, what cut they surrender, and '
                                       'which exclusive games you retain, citing the practitioner account '
                                       'of the Florida spoke arrangement.',
                             'example': 'WPLG Local 10 reported pari-mutuals could offer sports betting '
                                        'only by going through the tribe and giving up a cut, while the '
                                        'tribe paid Florida $500 million a year for craps and roulette '
                                        'exclusively [WPLG Local 10 — rkvVX0vTjBA @ 00:01:10]. Our term '
                                        'sheet keeps spokes dependent on the hub account layer and '
                                        'reserves the house-banked exclusives to the tribe.'},
                            {'name': 'exhibitor_inventory_and_booking',
                             'type': 'textarea',
                             'prompt': 'Document your tradeshow sourcing plan as inventory management '
                                       'rather than discovery. Record booth sell-through, room-night pace, '
                                       'and golf field capacity using only counts the show organizers '
                                       'stated, then name your own booking deadline.',
                             'example': 'Brian Sullivan reported the organizers had sold over 350 '
                                        'exhibitors into the show right now [Indian Gaming Association — '
                                        'etmmCU1maME @ 00:07:28]. Victor Rocha said they were tracking '
                                        'about 800 room nights ahead of last San Diego [Indian Gaming '
                                        'Association — WNW_yZOBXmQ @ 00:09:46], and counted golf at 30 '
                                        'openings altogether, currently at number 17 [Indian Gaming '
                                        'Association — WNW_yZOBXmQ @ 00:16:11].'},
                            {'name': 'freight_flooring_and_paid_events',
                             'type': 'textarea',
                             'prompt': 'Record your move-in logistics and which show activities require '
                                       'separate paid registration. Name the ordering deadline for freight '
                                       'and floor covering, and state who on your team holds the shipping '
                                       'tracking numbers.',
                             'example': 'Organizers warned exhibitors you cannot order the miles of carpet '
                                        'the day before and expect it to go in the next day, and told them '
                                        'to keep their shipping tracking numbers [Indian Gaming '
                                        "Association — A3WWme_JUP4 @ 00:38:47]. Rocha closed with don't "
                                        "forget the luncheon and the golf are paid I don't have freebies "
                                        'so you folks got to sign up for those and get registered [Indian '
                                        'Gaming Association — WNW_yZOBXmQ @ 00:59:12].'}],
                 'completion_gate': 'This worksheet is complete only when every entry names a cited '
                                    'practitioner source, the narrow-issue pleading language is drafted in '
                                    'writing, the counterparty list includes platform vendor, payment '
                                    'processor, bank and card networks with named contacts, the go-live '
                                    'date sits after every scheduled hearing, and the paid luncheon and '
                                    'golf registrations plus freight and floor-covering orders are placed '
                                    'rather than planned.'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Unit Economics and Gaming-Dollar Accountability: Hold, Cabinets, Compact Share, '
                          'and Exclusivity Pressure',
                 'purpose': 'Build the operator-side arithmetic that practitioners say is settled before '
                            'anyone walks in, covering slot hold, per-cabinet win, lease-versus-buy '
                            'payback, sportsbook blended hold, cash reserves, compact contribution rates, '
                            'and the governmental services that tribal gaming dollars actually fund, using '
                            'exclusively the figures named on the record.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ['Write every economic line as hold, win per unit, fee per day, or share '
                                  'of gross, and attach the cited practitioner source to each figure '
                                  'before you accept it into your model.',
                                  'Model cost structure before growth: rent, interest, state tax and '
                                  'promotional spend are described as taking their cut first, so enter '
                                  'them above handle in your worksheet order.',
                                  'Treat a sportsbook as a separate book from the floor, with its own '
                                  'blended hold band and its own cash reserve line, and never net the two '
                                  'together in one summary number.',
                                  'When you record gaming-dollar impact, express it as governmental '
                                  'revenue routed to named services, not as profit, and keep the '
                                  'revenue-versus-profit distinction explicit in every entry.',
                                  'Flag any assumption you cannot tie to a cited quote as unresolved, then '
                                  'name the person who owes you the real number and the date you expect '
                                  'it.'],
                 'fields': [{'name': 'statewide_hold_baseline',
                             'type': 'textarea',
                             'prompt': 'Record the realized machine hold you are modelling against and the '
                                       'regulatory ceiling above it. Note who reported the figure, whether '
                                       'the configuration can be changed by the house mid-session, and '
                                       'what that means for your floor assumptions.',
                             'example': 'Capital mechanics reports Nevada statewide slot hold at 7.15% '
                                        'hold, roughly 92.85% payback, against a 25% regulatory cap, on '
                                        'machines whose configuration is preset and fixed [Capital '
                                        'mechanics — mkBPcE3rlyc @ 00:01:33]. That same practitioner '
                                        'closes the arithmetic flatly: the math never loses [Capital '
                                        'mechanics — mkBPcE3rlyc @ 00:17:17]. Our model holds the preset '
                                        'configuration constant.'},
                            {'name': 'per_unit_daily_win',
                             'type': 'textarea',
                             'prompt': 'Enter the per-machine daily win benchmark you will hold your floor '
                                       'against, name the property and practitioner behind it, and state '
                                       'what share of total property revenue came from the casino in that '
                                       'same analysis.',
                             'example': 'Economics With Data derives about $442 a day per machine at '
                                        "Encore Boston Harbor from the property's filings, while noting "
                                        'about 74 cents of every revenue dollar came from the casino '
                                        '[Economics With Data — 2H5sPp6AQw4 @ 00:05:08]. We will compare '
                                        'each of our banks against that per-unit figure monthly and '
                                        'escalate any bank running materially under it.'},
                            {'name': 'lease_versus_buy_payback',
                             'type': 'textarea',
                             'prompt': 'Run the lease-versus-buy decision cabinet by cabinet in writing. '
                                       'Record the leased-unit count and daily rate, the average outright '
                                       'sale price, the implied payback period, and the supplier '
                                       'fee-per-day benchmark you are negotiating against.',
                             'example': 'Capital mechanics runs about 34,500 leased units at roughly $48 a '
                                        'day against an average sale price near $20,000, implying a '
                                        'payback a little over a year [Capital mechanics — mkBPcE3rlyc @ '
                                        '00:04:47]. CasinoLove reads Aristocrat North America at US$53.23 '
                                        'per installed unit per day across 75,225 units [CasinoLove — '
                                        'bfHjecFUJmw @ 00:07:58]. We negotiate against both.'},
                            {'name': 'route_pruning_threshold',
                             'type': 'textarea',
                             'prompt': 'Set the written threshold at which you remove units from an '
                                       'underperforming location instead of subsidising it. Name the '
                                       'per-machine daily figure the practitioner calls a non-customer and '
                                       'the hold-per-location improvement that followed pruning.',
                             'example': 'Capital mechanics reports Illinois hold per location per day rose '
                                        '9% to $992 while low-volume sites were cut, and states a site '
                                        'averaging $77 a day per machine is not a customer anymore '
                                        '[Capital mechanics — mkBPcE3rlyc @ 00:14:52]. Our route committee '
                                        'will pull cabinets at that floor rather than funding dead '
                                        'locations out of winning ones.'},
                            {'name': 'sportsbook_blended_hold',
                             'type': 'textarea',
                             'prompt': 'Document the blended hold band you will model for your book and '
                                       'the per-hundred-of-handle figure that implies. Note which bet '
                                       'types hold wide and which hold thin, citing the practitioner who '
                                       'set the band.',
                             'example': 'Ownerly sets a healthy blended hold band of 8% to 10% for a '
                                        'mid-sized book and models 8.5% hold, or $8.50 per $100 of handle, '
                                        'with parlays holding 20% or more and straight two-way pricing far '
                                        'thinner [Ownerly — _gsvZdZIzLM @ 00:04:05]. Our pricing committee '
                                        'reviews the parlay mix separately from straight two-way lines '
                                        'each week.'},
                            {'name': 'fixed_cost_cash_reserve',
                             'type': 'textarea',
                             'prompt': 'State the cash reserve your book will hold against a cold run of '
                                       'results, expressed in both months of fixed costs and dollars, '
                                       'using only the practitioner figure. Name who authorizes drawing on '
                                       'that reserve.',
                             'example': 'Ownerly instructs operators to keep roughly a year of fixed '
                                        'costs, about $23 million for a mid-sized book, sitting in cash so '
                                        'a cold run of results never becomes a capital event [Ownerly — '
                                        '_gsvZdZIzLM @ 00:19:28]. Our treasurer holds that reserve under '
                                        'board resolution, and only the board may authorize a draw against '
                                        'it.'},
                            {'name': 'amenity_versus_profit_center',
                             'type': 'textarea',
                             'prompt': 'Decide in writing whether your sportsbook is a profit center or an '
                                       'amenity that drives other spend, and record the practitioner '
                                       'testimony supporting that classification plus what it means for '
                                       'how you price revenue sharing.',
                             'example': 'An Indian Gaming Association panelist reported being advised that '
                                        'it may not be the money-making opportunity that you would think '
                                        "it would be, but it's another amenity to our facility [Indian "
                                        'Gaming Association — cMorslZihMQ @ 00:12:25]. Catherine Rand '
                                        'likewise warned sports books do not generate a lot of gaming '
                                        'revenue although they attract customers [ICE Barcelona — '
                                        'H4KMF4a-nNk @ 00:06:32].'},
                            {'name': 'compact_contribution_rate',
                             'type': 'textarea',
                             'prompt': 'Record the contribution share your compact sends to the state, the '
                                       'gross revenue it applies against, and the tiered structure if one '
                                       'exists. Use only rates and amounts a named practitioner stated on '
                                       'the record.',
                             'example': 'ABC15 data analyst Garrett Archer reports tribes typically '
                                        'contribute anywhere from 5 to 6% of gross revenues to the state '
                                        'coffers [ABC15 Arizona — VFRv7A82Cco @ 00:01:31], and breaks the '
                                        'tier ladder as one percent for the first 25 million, 3% of the '
                                        'next 50 million, and thereafter 8% on every additional 100 '
                                        'million dollars in revenue after operating costs [ABC15 Arizona — '
                                        'TYwy-jkBSp0 @ 00:00:34].'},
                            {'name': 'governmental_services_funded',
                             'type': 'textarea',
                             'prompt': 'List the governmental services your gaming revenue funds and the '
                                       'employment it supports, keeping revenue distinct from profit. Cite '
                                       'practitioner statements on employment scale, local spillover, and '
                                       'the tribes that see little profit at all.',
                             'example': 'The Puyallup tribe reports here at the Puyallup tribe we employ '
                                        '3200 people [Washington Tribes — o8eLEwsXZkc @ 00:00:24]. '
                                        'Minneapolis Fed researchers measured almost 200% increase, a '
                                        'three-fold increase in visitors to businesses within a half mile '
                                        'after casinos reopened [Minneapolis Fed — 7BX_qa4VflM @ '
                                        '00:09:48]. We report employment and spillover separately from net '
                                        'profit.'},
                            {'name': 'exclusivity_and_partner_terms',
                             'type': 'textarea',
                             'prompt': 'Record the deal shapes you will refuse and the ownership terms you '
                                       'will demand from any online partner. Name the revenue-split '
                                       'pattern the practitioner warned against, the handle-tax outcome, '
                                       'and who owns the player database.',
                             'example': 'Brian warned of deals where 90 of net revenue is flowing to the '
                                        'partner [SBC Events — Y4AmBUXqFoU @ 00:06:42], and called taxing '
                                        'handle an absolutely terrible idea [SBC Events — Y4AmBUXqFoU @ '
                                        '00:36:59], citing Pennsylvania netting just 390 000 in taxes on '
                                        '463 million in handle [SBC Events — Y4AmBUXqFoU @ 00:32:50]. Our '
                                        'term sheet keeps brand and player file with the tribe.'}],
                 'completion_gate': 'This worksheet is complete when the hold baseline, per-unit daily '
                                    'win, lease payback, route-pruning floor, blended sportsbook hold and '
                                    'cash reserve are each written with a cited practitioner figure; the '
                                    'sportsbook is formally classified as profit center or amenity in '
                                    'board minutes; the compact contribution tiers are transcribed from '
                                    'the cited rate schedule; and the term sheet language reserving brand '
                                    'and player-database ownership is signed rather than merely '
                                    'discussed.'},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Account Layer, Kiosks, and the Prediction-Market Threat: Owning the Book Before '
                          'Someone Else Does',
                 'purpose': 'Convert practitioner testimony on player account management, migration '
                            'discipline, retail kiosk deployment, cash-reporting thresholds, account '
                            'limiting, and CFTC-only prediction markets into a written ownership and '
                            'defense plan, so the account layer, the player file, and the jurisdictional '
                            'authority all stay in tribal hands. [Ownerly — _gsvZdZIzLM @ 00:04:05]',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Begin with the ownership ladder, white label to turnkey to modular to '
                                  'in-house, and write down which rung you occupy today and which rung you '
                                  'are moving to with a named date.',
                                  'Treat every migration question as a records question: demand the '
                                  'records behind each balance, name the target system of record in '
                                  'writing, and never close an unanswered item with a completion label.',
                                  'Document retail kiosk deployment as licensed inventory with '
                                  'per-location and per-unit reporting, and record both the licensed and '
                                  'the active counts separately.',
                                  'Interrogate any competing product by asking what it is, how it '
                                  'operates, and under what authority, before you argue about its front '
                                  'end or its marketing.',
                                  'Treat geolocation and other technology as controls rather than '
                                  'permissions, and state in writing which jurisdictional authority '
                                  'actually authorizes each wager you accept.'],
                 'fields': [{'name': 'pam_ownership_ladder_position',
                             'type': 'textarea',
                             'prompt': 'State your current position on the platform ownership ladder and '
                                       'your target position. Record what the practitioner says white '
                                       'label and turnkey deals cost you in perpetuity, and when in-house '
                                       'economics are described as working.',
                             'example': 'Altenar calls PAM the central nervous system and warns white '
                                        'label and turnkey deals charge a percentage of GGR forever, while '
                                        'in-house costs plummet to just maintenance and the math works by '
                                        'year two or three [Altenar — aRnBRatXEqs @ 00:05:10]. The same '
                                        'source warns the first two rungs deliver fast market entry with '
                                        'zero real ownership or control over your own data [Altenar — '
                                        'aRnBRatXEqs @ 00:03:09].'},
                            {'name': 'build_timeline_interrogation',
                             'type': 'textarea',
                             'prompt': 'Record the launch timeline for each sourcing route you are '
                                       'considering and who gave you that estimate. Compare independent '
                                       'development against a turnkey path, and state which risk your '
                                       'tribe is choosing to carry.',
                             'example': 'Casino Market warns that independent development of the platform '
                                        'may take more than one year versus a few weeks turnkey [Casino '
                                        'Market: Turnkey Casino Software Solutions — WvoHoDvCN5A @ '
                                        '00:01:58]. We are choosing modular over full in-house for launch, '
                                        'then migrating the account layer afterward, with the vendor '
                                        'contractually naming the migration window in the master services '
                                        'agreement.'},
                            {'name': 'migration_records_discipline',
                             'type': 'textarea',
                             'prompt': 'Write the migration controls for any account-layer replacement. '
                                       'Specify what evidence you demand behind each balance, what the '
                                       'agreed scope covers, and how unresolved scope questions are '
                                       'tracked rather than closed.',
                             'example': 'Gambit Stream insists a PAM swap only replaces the agreed account '
                                        'layer and that a matching balance total alone proves nothing, so '
                                        'we demand the records behind each balance and name the target '
                                        'system of record in writing [Gambit Stream | iGaming & Sportsbook '
                                        'Software — rgoDP__edY8 @ 00:01:28]. Their rule governs our '
                                        'tracker: do not replace an unanswered scope question with a green '
                                        'completion label [Gambit Stream | iGaming & Sportsbook Software — '
                                        'rgoDP__edY8 @ 00:03:13].'},
                            {'name': 'kiosk_footprint_and_funding',
                             'type': 'textarea',
                             'prompt': 'Document your retail terminal footprint, how patrons fund tickets, '
                                       'and the physical form factor and jurisdictional reach of the '
                                       'supplier you are evaluating. Use only counts practitioners stated '
                                       'on the record.',
                             'example': 'Hollywood Casino at Charles Town Races describes 30 kiosks as '
                                        'very popular on property, funded by cash, vouchers, and winning '
                                        'tickets [Hollywood Casino at Charles Town Races — YJ5QOs4i93A @ '
                                        '00:00:00]. DB Solutions ships two-foot-by-two-foot terminals '
                                        'across 24 jurisdictions, which sets the cabinet envelope we must '
                                        'plan floor space and cabling around before install day.'},
                            {'name': 'licensed_versus_active_kiosk_count',
                             'type': 'textarea',
                             'prompt': 'Record licensed location counts against actually active counts for '
                                       'any bar and restaurant kiosk rollout, and state what reporting you '
                                       'require per location and per unit from a supplier offering a '
                                       'no-cost install.',
                             'example': 'LOCAL 12 reports about 1,100 licensed, about 780 active Ohio '
                                        'kiosk businesses [LOCAL 12 — F9RkUdEvbRM @ 00:02:43]. Because '
                                        'Paul Mason describes suppliers offering no startup costs, no '
                                        'remodeling, and no additional employees while providing all risk '
                                        'management, we pin down the comprehensive reporting per location '
                                        'and per unit before signing [Paul Mason — WJFt6yuvDAE @ '
                                        '00:01:05].'},
                            {'name': 'cash_threshold_controls',
                             'type': 'textarea',
                             'prompt': 'Write the cash thresholds your cage and kiosk staff must '
                                       'recognize, what each one triggers, and the one response staff may '
                                       'never accept from a patron attempting to avoid identification.',
                             'example': 'Unabated lays the ladder out: $1,000 in may prompt a '
                                        "player's-card ask, $3,000 and up a soft check for card or ID, and "
                                        'more than $10,000 in a single gaming day a currency transaction '
                                        'report with Social Security number and occupation [Unabated — '
                                        'SHV86fz9wfo @ 00:09:12]. Unabated calls handing over fake '
                                        'information perjury, so our staff decline the transaction instead '
                                        '[Unabated — SHV86fz9wfo @ 00:09:27].'},
                            {'name': 'limited_account_side_door',
                             'type': 'textarea',
                             'prompt': 'Describe how limited online accounts migrate to your retail '
                                       'terminals and what that means for your kiosk risk settings. Cite '
                                       'the practitioner account of a limited account moving to a kiosk '
                                       'and the limiting data you are planning against.',
                             'example': 'Unabated describes betting $200 on an NBA total at a kiosk while '
                                        'the online account is limited to $20 [Unabated — SHV86fz9wfo @ '
                                        '00:02:09]. Moneyplainer reports Massachusetts data showing 0.64% '
                                        'of accounts, roughly 13,400 people, were limited, with almost 13% '
                                        'of limited accounts cut to under 1% of the normal limit '
                                        '[Moneyplainer — wK4ukH8GKu0 @ 00:10:57]. Our kiosk risk rules '
                                        'account for that migration.'},
                            {'name': 'competing_book_cost_structure',
                             'type': 'textarea',
                             'prompt': 'Record the cost structure and bad-debt profile of the offshore and '
                                       'illegal books your platform competes against, and the standard '
                                       'price a bettor pays on a straight wager, using only figures '
                                       'practitioners stated firsthand.',
                             'example': 'Matthew Boyer says in my heyday, I was paying anywhere from 20 to '
                                        '25,000 a month in paper head fees to Costa Rica to run the '
                                        'website or multiple websites [Insider — 1lnm93UeYx0 @ 00:06:52], '
                                        'and that running an illegal operation, 10 to 20 30% of the people '
                                        'are going to end up not paying you eventually [Insider — '
                                        '1lnm93UeYx0 @ 00:18:35]. He prices straight bets at risking $110 '
                                        'to make $100.'},
                            {'name': 'prediction_market_exposure_model',
                             'type': 'textarea',
                             'prompt': 'Quantify your exposure to federally labelled prediction markets '
                                       'using only the modelled figures practitioners put on the record, '
                                       'covering tribal revenue loss, wider industry loss, jobs, and the '
                                       'scale of the business being defended.',
                             'example': 'James Klas modelled unfettered access throughout all 50 states '
                                        'regulated solely by the CFTC at $1.5 billion per year in lost '
                                        'tribal government gaming revenue [Indian Gaming Association — '
                                        'gYP8P_MjvaU @ 00:11:08], and the operator-migration scenario at '
                                        '92,700 gaming industry jobs and $4.8 billion in wages [Indian '
                                        'Gaming Association — gYP8P_MjvaU @ 00:22:01]. Victor Rocha sizes '
                                        'the business defended as a $50 billion industry.'},
                            {'name': 'authority_and_geolocation_controls',
                             'type': 'textarea',
                             'prompt': 'State which jurisdictional authority authorizes each wager you '
                                       'accept and how you verify the platform behind any competing or '
                                       'partner product. Record why technology alone cannot stand in for '
                                       'that authority, and note the settlement risk you expect.',
                             'example': 'Practitioners instruct operators to ask what it is, how it '
                                        'operates and under what authority, because when they have '
                                        'shuffled the cards it is still the same deck [Indian Nations '
                                        'Gaming & Governance Program — IfGRsLBHbQ8 @ 01:28:45], and to '
                                        'treat geolocation as a control, not an authorization, since '
                                        'technology alone does not establish compliance [Indian Nations '
                                        'Gaming & Governance Program — IfGRsLBHbQ8 @ 01:31:07]. Chairman '
                                        'Keyes reports bets left unpaid after definitions were changed.'}],
                 'completion_gate': 'This worksheet is complete when your current and target rungs on the '
                                    'white-label-to-in-house ladder are written with dates, the target '
                                    'system of record is named in the migration contract, every unresolved '
                                    'scope item is still flagged open rather than labelled complete, '
                                    'licensed and active kiosk counts are tracked separately with '
                                    'per-location reporting contracted, the cash-threshold ladder is '
                                    'posted for cage and kiosk staff, and the authority behind each '
                                    'accepted wager is documented alongside your geolocation controls.'}]}
