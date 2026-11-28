from __future__ import annotations

CHAPTER_12 = {'id': 'Q12',
 'chapter_id': 'Q12',
 'chapter_number': 12,
 'question_number': 12,
 'slug': 'naics-codes-and-the-capability-statement',
 'question_prompt': 'Which NAICS codes should my company carry, and what has to be on the one-page '
                    'capability statement I hand a federal buyer?',
 'kicker': 'Q12 / THE BIG MONEY PLAYBOOKS',
 'title': 'NAICS Codes and the Capability Statement',
 'subtitle': 'Picking the right primary and secondary codes, reading the SBA size standard table, adding '
             'and changing codes in SAM.gov, construction code families, using codes to find and filter '
             'bids, and building the one-page capability statement with core competencies, '
             'differentiators, past performance, certifications, and codes in a format an 8(a) buyer will '
             'actually read',
 'layout_template': 'action_worksheet_summary',
 'reading_time_minutes': 15,
 'executive_summary': "Practitioners converge on one hard rule: the contracting officer's assigned NAICS "
                      'code, not your self-image, controls what you can find and bid. FedAccess warns that '
                      'misunderstanding NAICS cost millions and that engineering work hides under 541611 '
                      "while janitorial hides under 561210. Nick Bernardo's study of under a thousand SAM "
                      'titles found codes correct only 62 percent of the time, with services at 49 percent '
                      'correct. On the capability statement side, Neil McDonnell and Eric Coffie agree the '
                      'document exists only to land a meeting, inside a six- or seven-second read. They '
                      'split sharply on volume: McDonnell says five NAICS codes are more than enough and '
                      'nobody cares about the footer; FedAccess says list three to five; Bernardo says you '
                      'are not even required to carry the code to bid. [FedAccess — Ddf4SiaNHTc @ '
                      '00:00:00] [How To Sell To & Win Federal Government Contracts — rFjYOgT_cqk @ '
                      '00:12:08] [Neil McDonnell — DG853JfwnCs @ 00:12:40] [Neil McDonnell — DG853JfwnCs @ '
                      '00:23:18]',
 'key_metrics': [{'label': 'Service-Line NAICS Accuracy in SAM Notices',
                  'metric': 'Service-Line NAICS Accuracy in SAM Notices',
                  'value': '62 percent of the time they got it right',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Nick Bernardo of MyGovWatch reporting the result of his review of under a '
                             'thousand SAM opportunity titles, meaning 38% were coded wrong by the buyer',
                  'source': '[How To Sell To & Win Federal Government Contracts — rFjYOgT_cqk @ 00:12:08]'},
                 {'label': 'NAICS Codes a Buyer Will Actually Absorb',
                  'metric': 'NAICS Codes a Buyer Will Actually Absorb',
                  'value': 'five is more than enough, not 25 NAICS',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Neil McDonnell describing the volume error he sees on 8(a) capability '
                             'statements handed to market researchers',
                  'source': '[Neil McDonnell — DG853JfwnCs @ 00:12:40]'},
                 {'label': 'Buyer Attention Window on a Capability Statement',
                  'metric': 'Buyer Attention Window on a Capability Statement',
                  'value': "six seconds to capture people's attention",
                  'confidence': 'attributed_practitioner_claim',
                  'context': "McDonnell's stated truism driving his Z-format layout, where the header "
                             'alone must land identity in less than one second',
                  'source': '[Neil McDonnell — DG853JfwnCs @ 00:13:38]'},
                 {'label': 'SAM.gov NAICS Edit Turnaround',
                  'metric': 'SAM.gov NAICS Edit Turnaround',
                  'value': 'about a day or two for these changes to take effect',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Derek of GovKidMethod after walking the Goods and Services screen, adding '
                             '541330 and submitting the registration update',
                  'source': '[GovKidMethod — Nc2Ph2sY9cA @ 00:04:37]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['The first point every practitioner lands on is that the code is not yours '
                              'to define. FedAccess opens by saying misunderstanding NAICS cost him '
                              'millions, then states the rule flatly: it does not matter what you think '
                              'your NAICS code is, what matters is what the contracting officer lists for '
                              'the NAICS code [FedAccess — Ddf4SiaNHTc @ 00:00:00]. He proves it with '
                              'mismatches he has watched in live notices: engineering contracts sitting '
                              'under 541611 management consulting, janitorial sitting under 561210 '
                              'facilities support services, and technical editing buried under the '
                              'Environmental Services code, with the consequence that you cannot bid on it '
                              'if you cannot find it [FedAccess — Ddf4SiaNHTc @ 00:00:21]. Nick Bernardo, '
                              'president of MyGovWatch, quantifies the same problem from the buyer side: '
                              'against 48 CFR 19.102(b)(1), contracting officers shall assign one code '
                              'best describing the principal purpose, and sellers may list many while '
                              'flagging one primary [How To Sell To & Win Federal Government Contracts — '
                              'rFjYOgT_cqk @ 00:05:56]. Squared Compass frames the stakes in positioning '
                              'language, warning that the wrong code is like showing up to a black-tie '
                              'event in Crocs, and that the right diagnosis is simply noticing you are '
                              'standing in the wrong line [Squared Compass — phHxA4gx0A0 @ 00:00:00].',
                              'The second consensus point is that codes are a live, editable asset rather '
                              'than a permanent identity. Derek of GovKidMethod says it directly: NAICS '
                              'codes are not something that are set in stone, he says it all the time, do '
                              'not get too geeked out about your codes, and he tells operators to clean '
                              'the list at least quarterly [GovKidMethod — Nc2Ph2sY9cA @ 00:04:51]. '
                              'FedAccess teaches the same mechanic as a harvesting habit, writing down the '
                              'NAICS of any contract you want and then reusing that code to find others, '
                              'and adding it to the SAM registration at any time so buyers surface you '
                              'during market research [FedAccess — Ddf4SiaNHTc @ 00:02:06]. Nick Waters '
                              'reinforces the visibility logic, noting SAM requires only one code but you '
                              'can add many, and if a buyer or prime searches a code that is not in your '
                              'profile they are not going to find you [Nick Waters GovCon — -r8LCPwRH30 @ '
                              '00:03:30]. Waters also flags decay risk: codes change over time, so for '
                              'data past 2022 you verify the code has not shifted or you will miss awards '
                              '[Nick Waters GovCon — -r8LCPwRH30 @ 00:02:13].',
                              'On the capability statement, the agreement is almost word-for-word across '
                              'channels. Neil McDonnell states the purpose of the capability statement is '
                              'to land a meeting, it is not to inform, which is why multiple pages fail '
                              'and even front and back is too many [Neil McDonnell — fSGZXMgaIqU @ '
                              '00:00:15]. Eric Coffie says the same: the goal is to get a meeting, not a '
                              'contract, not an award, just a conversation, and he reports that 90% of '
                              'capability statements look identical and produce zero responses inside a 7 '
                              'second average review [Eric Coffie — hfICMt2ZAmg @ 00:03:54]. Jeff Lano of '
                              'Federal Government Advisors adds the credibility floor, comparing the '
                              'document to having a resume before you apply for a job and warning that a '
                              'contracting officer cannot just hand you a million dollar contract without '
                              'seeing prior jobs, vetting, and registration [Federal Government Advisors — '
                              'yQRJv-570Vg @ 00:00:14]. The Maryland APEX counselor sets the scan budget '
                              'that governs every layout decision, saying it has to be easy to scan in '
                              'under 30 seconds because government buyers scan quickly [Maryland APEX '
                              'Accelerator — o6ElzfKrsjY @ 01:30:08]. [Eric Coffie — hfICMt2ZAmg @ '
                              '00:00:36]'],
               'table': {'caption': 'Baseline prerequisites multiple practitioners agree on before any '
                                    'code or statement goes out [FedAccess — Ddf4SiaNHTc @ 00:00:00] [Eric '
                                    'Coffie — hfICMt2ZAmg @ 00:03:54]',
                         'headers': ['Consensus Rule',
                                     'What the Speaker Actually Said',
                                     'Operator Consequence',
                                     'Expert Source'],
                         'rows': [['Buyer owns the code, not the vendor',
                                   'What matters is what the contracting officer lists for the NAICS code',
                                   "You search the buyer's code or you never see the notice at all",
                                   '[FedAccess — Ddf4SiaNHTc @ 00:00:00]'],
                                  ['Codes are editable, not permanent',
                                   'NAICS codes are not set in stone, clean the list at least quarterly',
                                   'Treat the SAM Goods and Services screen as a rolling marketing asset',
                                   '[GovKidMethod — Nc2Ph2sY9cA @ 00:04:51]'],
                                  ['Codes drive who finds you',
                                   'If a prime searches a code not in your profile they are not going to '
                                   'find you',
                                   'Be very aggressive with codes in construction, IT, staffing, '
                                   'consulting',
                                   '[Nick Waters GovCon — -r8LCPwRH30 @ 00:03:30]'],
                                  ['Statement exists to buy a meeting',
                                   'The purpose of the capability statement is to land a meeting, not to '
                                   'inform',
                                   'Strip informing content and move it into the later briefing deck',
                                   '[Neil McDonnell — fSGZXMgaIqU @ 00:00:15]'],
                                  ['Scan window is brutally short',
                                   'A 7 seconds average review time and 90% of statements look exactly the '
                                   'same',
                                   'Specificity, not volume, is what separates you in the stack',
                                   '[Eric Coffie — hfICMt2ZAmg @ 00:00:36]'],
                                  ['Position is the whole point',
                                   'NAICS is not paperwork, it is positioning, set by agency competition '
                                   'rules',
                                   'Pick the code that puts you in the set-aside line you can actually win',
                                   '[Squared Compass — phHxA4gx0A0 @ 00:03:48]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The code-harvest workflow is mechanical. FedAccess goes to sam.gov, uses '
                              'the top bar Search, selects the domain, picks Contract Opportunities, types '
                              'the keyword administrative, opens the resulting personal security and '
                              'clearance support services notice, and scrolls to the Classification '
                              'section to read 541690, other scientific and technical consulting services '
                              '[FedAccess — Ddf4SiaNHTc @ 00:01:42]. He rates census.gov/naics as the fast '
                              'method that gets a first code only, and names FPDS as his favorite for '
                              'in-depth awarded-contract data, contract values, and contractor details '
                              'while admitting it is tricky to use, with USASpending as the third free '
                              'site [FedAccess — Ddf4SiaNHTc @ 00:03:08]. Nick Waters runs three parallel '
                              'methods: naics.com keyword paste with noise like general freight to filter '
                              'out, usaspending.gov keyword general construction set to year 2026 and '
                              'Prime Award with the grid scrolled right to expose codes that typically '
                              "land on 236220, then sbs.sba.gov to read competitors' primary and secondary "
                              'codes [Nick Waters GovCon — -r8LCPwRH30 @ 00:04:01]. His framing is that '
                              'NAICS codes are the highway and product service codes are lanes inside that '
                              'highway [Nick Waters GovCon — -r8LCPwRH30 @ 00:07:10].',
                              'Editing the registration is where operators lose awards. Derek walks the '
                              '2021 path: log into sam.gov, upper-right Workspace, click the active '
                              'entity, confirm purpose of registration, clear the Assertions glitch by '
                              'clicking Previous to unlock links, then in Goods and Services search 541330 '
                              'and hit Add, with PSC codes on the same screen, and Save and Continue '
                              'through every page to Submit, after which it takes about a day or two for '
                              'these changes to take effect [GovKidMethod — Nc2Ph2sY9cA @ 00:04:37]. In '
                              'the late-2025 rebuild he reports Workspace, All Entities, Update, '
                              'relationship of employee or officer, and the hard requirement to select '
                              'option two for a full registration update rather than POC-only, calling the '
                              'whole run probably only going to take around 10 minutes [GovKidMethod — '
                              'iv3whzEl7R8 @ 00:01:57]. On that run he added 561330 professional employer '
                              'organization and 561320 temporary help services, deleted landscaping and '
                              'janitorial, and warned never to delete the primary NAICS shown in the box '
                              'below [GovKidMethod — iv3whzEl7R8 @ 00:04:06]. His timing rule: add the '
                              'code around a week, a little less, before bidding, because missing codes '
                              'slow the award [GovKidMethod — iv3whzEl7R8 @ 00:06:14].',
                              "The statement itself is built to a fixed geometry. McDonnell's Z format "
                              'puts logo and company name top-left, the words Capability Statement, CAGE '
                              'code and UEI below the red line to prove SAM registration, and four SBA '
                              'set-aside designations plus a contract vehicle on the right, so the header '
                              'communicates identity in less than one second [Neil McDonnell — DG853JfwnCs '
                              '@ 00:19:06]. He caps the body at five major bullets with two sub bullets '
                              'each for ten sub bullets, holds past performance to six sample projects on '
                              'the logic that if he could not convince them with six how will they be '
                              'convinced by number seven, and mandates nothing less than 14 point font '
                              'except the footer [Neil McDonnell — DG853JfwnCs @ 00:22:18]. FedAccess '
                              'builds his in Word for easy per-person tailoring, exports PDF for the '
                              'website and SBA profile, and recommends listing about three to five NAICS '
                              'codes in the company data block [FedAccess — cMZ-HlrN_tM @ 00:03:20]. '
                              'Coffie runs six sections with core competencies at 3 to 5 specific things '
                              'and past performance at 2 to 3 relevant contracts carrying actual results '
                              '[Eric Coffie — hfICMt2ZAmg @ 00:04:28].'],
               'table': {'caption': 'Exact tools, screens, codes and numbers the practitioners execute '
                                    'against [GovKidMethod — iv3whzEl7R8 @ 00:04:06] [Neil McDonnell — '
                                    'DG853JfwnCs @ 00:22:18]',
                         'headers': ['Mechanic',
                                     'Tool or Screen Named',
                                     'Figure or Setting Spoken',
                                     'Expert Source'],
                         'rows': [["Read the buyer's code off a live notice",
                                   'sam.gov Contract Opportunities, Classification section of the notice',
                                   'Code 541690, other scientific and technical consulting services',
                                   '[FedAccess — Ddf4SiaNHTc @ 00:01:42]'],
                                  ['Add and prune codes in the registration',
                                   'SAM Goods and Services screen reached through Workspace and All '
                                   'Entities',
                                   'Added 561330 and 561320, deleted landscaping and janitorial',
                                   '[GovKidMethod — iv3whzEl7R8 @ 00:04:06]'],
                                  ['Time the edit before a bid',
                                   'Full registration update option two, then repeated Save and Continue',
                                   'Add it around a week, a little less, before bidding',
                                   '[GovKidMethod — iv3whzEl7R8 @ 00:06:14]'],
                                  ['Mine competitor code sets',
                                   'sbs.sba.gov DSBS search plus usaspending.gov keyword and Prime Award '
                                   'filter',
                                   'Year 2026 filter, construction keyword typically returning 236220',
                                   '[Nick Waters GovCon — -r8LCPwRH30 @ 00:04:29]'],
                                  ['Lock the statement header geometry',
                                   'Z format header with CAGE code, UEI and four SBA set-aside tags',
                                   'Nothing less than 14 point font anywhere except the footer',
                                   '[Neil McDonnell — DG853JfwnCs @ 00:19:53]'],
                                  ['Quantify past performance in the body',
                                   'Problem, solution, quantified output formula on an Army AWS migration',
                                   'Reducing downtime by 94% and saving $2.3 million annually',
                                   '[Eric Coffie — hfICMt2ZAmg @ 00:15:31]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Edges the Practitioners Teach but Rarely Publish',
                           'body': 'These are the leverage moves the speakers hand out after the basics: '
                                   'metadata so your PDF ranks before competitors, read receipts to force '
                                   'a reply, and code-adjacency mapping pulled straight off the Census '
                                   'file [Neil McDonnell — DG853JfwnCs @ 00:29:42] [Maryland APEX '
                                   'Accelerator — o6ElzfKrsjY @ 01:33:15] [How To Sell To & Win Federal '
                                   'Government Contracts — rFjYOgT_cqk @ 00:38:17]',
                           'items': ['Stuff File > Properties with keywords like cyber security, FISMA and '
                                     'AWS, because when you put the metadata in, your capability statement '
                                     'will come up before your competitors [Neil McDonnell — DG853JfwnCs @ '
                                     '00:29:42]',
                                     'Attach a read receipt so the recipient clicks confirm, which shifts '
                                     'the next-step contact burden onto them after a sources-sought or RFI '
                                     'response [Maryland APEX Accelerator — o6ElzfKrsjY @ 01:33:15]',
                                     'Download the Census Bureau NAICS file and map your adjacent, '
                                     'wholesale, manufacturing and retail equivalents instead of trusting '
                                     'one code [How To Sell To & Win Federal Government Contracts — '
                                     'rFjYOgT_cqk @ 00:38:17]',
                                     'Google a capability statement for your industry as a PDF, drag it '
                                     'into Canva on a free account to get an editable doc, and fix jumbled '
                                     'text with letter spacing, because you should never have to start '
                                     'from scratch [Sylvia Glanton — iJ1C24HE5Rg @ 00:49:18]']},
               'sop_steps': [{'step': 1,
                              'title': 'Harvest the code off a contract you actually want',
                              'action': 'Open the target notice in sam.gov and read the Classification '
                                        'block.',
                              'detail': 'FedAccess searches Contract Opportunities with the keyword '
                                        'administrative, opens the personal security and clearance support '
                                        'services notice, scrolls to Classification, reads 541690, writes '
                                        'it down, and reuses that code to find others [FedAccess — '
                                        'Ddf4SiaNHTc @ 00:02:06]'},
                             {'step': 2,
                              'title': 'Validate the code against award history and competitors',
                              'action': 'Cross-check on usaspending.gov and the SBA vendor search before '
                                        'you commit.',
                              'detail': 'Nick Waters runs usaspending.gov with keyword general '
                                        'construction, year 2026 and Prime Award, scrolls right to expose '
                                        "the codes that typically read 236220, then reads competitors' "
                                        'primary and secondary codes on sbs.sba.gov [Nick Waters GovCon — '
                                        '-r8LCPwRH30 @ 00:05:34]'},
                             {'step': 3,
                              'title': 'Push the codes into SAM a week ahead of the bid',
                              'action': 'Run the full registration update, not the POC-only path, and '
                                        'finish every screen.',
                              'detail': 'Derek selects option two, moves through Business Information, '
                                        'Taxpayer Information with the six-digit one-time passcode, adds '
                                        'codes on Goods and Services, and insists you go through the '
                                        'remaining screens or it will not actually get updated into your '
                                        'profile, adding the code around a week, a little less, before '
                                        'bidding [GovKidMethod — iv3whzEl7R8 @ 00:06:14]'},
                             {'step': 4,
                              'title': 'Build the one-page statement to the six-second geometry',
                              'action': 'Header identity, body competencies and past performance, '
                                        'differentiators, then contact.',
                              'detail': 'McDonnell runs the Z with logo and the words Capability Statement '
                                        'up top, CAGE and UEI plus SBA tags to prove validation, core '
                                        'competencies and past performance down the diagonal, '
                                        'differentiators bottom-right, and contact at the very bottom '
                                        'because that is not important until they decide they want to talk '
                                        'to you [Neil McDonnell — fSGZXMgaIqU @ 00:01:15] [GovKidMethod — '
                                        'iv3whzEl7R8 @ 00:01:57]'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this chapter is whether NAICS codes matter at all '
                              'once you are past registration. Derek at GovKidMethod tells operators '
                              'flatly that "guys next codes are not something that are set in stone i say '
                              'it all the time do not get too geeked out about your next codes" and says '
                              'to clean the list "at least quarterly" [GovKidMethod — Nc2Ph2sY9cA @ '
                              '00:04:51]. Squared Compass takes the opposite stance, framing the code as '
                              'the thing that decides who competes, which size standard applies, and '
                              'whether a requirement can be a small-business set-aside, closing with '
                              '"NAICS isn\'t paperwork. It\'s positioning." [Squared Compass — phHxA4gx0A0 '
                              '@ 00:03:48]. FedAccess splits the difference by moving authority off the '
                              'seller entirely: "it doesn\'t matter what you think your Nate\'s code is '
                              'what matters is what the Contracting officer lists for the Nate\'s code" '
                              '[FedAccess — Ddf4SiaNHTc @ 00:00:00], which is why engineering work shows '
                              'up under 541611 management consulting and janitorial under 561210 '
                              'facilities support services [FedAccess — Ddf4SiaNHTc @ 00:00:21]. Nick '
                              'Waters lands on aggression instead of minimalism, telling viewers to "be '
                              'very aggressive with these codes," especially in construction, IT, '
                              'staffing, and consulting [Nick Waters GovCon — -r8LCPwRH30 @ 00:06:40].',
                              'There is an outright contradiction on whether the code must sit in your SAM '
                              'profile before you bid. Derek warns that for sources-sought and full bid '
                              'responses the code must be in SAM before sending or the award becomes '
                              '"problematic" [GovKidMethod — Nc2Ph2sY9cA @ 00:05:07], and in the 2025 '
                              'walkthrough he tells operators to add the code "around a week, a little '
                              'less" before bidding because missing codes slow the award [GovKidMethod — '
                              'iv3whzEl7R8 @ 00:06:14]. Nick Bernardo of MyGovWatch states the opposite '
                              'rule directly: you are not required to have the code in your SAM profile to '
                              'bid [How To Sell To & Win Federal Government Contracts — rFjYOgT_cqk @ '
                              "00:31:04]. Bernardo's study of under 1,000 SAM titles explains why he "
                              'refuses to let the code govern anything — "for the data set that we looked '
                              'at again under a thousand Sam opportunities 62 percent of the time they got '
                              'it right," with products at 71% correct and services at only 49% correct '
                              '[How To Sell To & Win Federal Government Contracts — rFjYOgT_cqk @ '
                              '00:12:08]. His warning follows: do not buy a platform that uses NAICS to '
                              'drive your lead feed [How To Sell To & Win Federal Government Contracts — '
                              'rFjYOgT_cqk @ 00:39:10].',
                              'On the capability statement the fight is about page count and '
                              'customization. Neil McDonnell says multiple pages fail, "even front and '
                              'back is too many," because "the purpose of the capability statement is to '
                              'land a meeting it is not to inform" [Neil McDonnell — fSGZXMgaIqU @ '
                              '00:00:15], and he caps past performance at six sample projects: "if I '
                              "couldn't convince them with six sample projects how are they going to be "
                              'convinced by number seven" [Neil McDonnell — DG853JfwnCs @ 00:22:18]. Eric '
                              'Coffie agrees on one page, no exceptions, while admitting his own is one '
                              'page double-sided [Eric Coffie — hfICMt2ZAmg @ 00:26:42]. The Maryland APEX '
                              'counselor breaks ranks, saying the two-page version "is appropriate when '
                              'you are more established" with multiple relevant contracts and technical '
                              'depth [Maryland APEX Accelerator — o6ElzfKrsjY @ 01:35:19]. Sylvia Glanton '
                              'rejects the Fiverr sellers offering three to four pages and insists on one '
                              'page [Sylvia Glanton — iJ1C24HE5Rg @ 00:54:08]. On tailoring, the APEX '
                              'counselor refuses generic entirely — "There\'s no such thing as generic" '
                              '[Maryland APEX Accelerator — o6ElzfKrsjY @ 00:34:29] — while Glanton tells '
                              'operators to always keep one general copy on hand [Sylvia Glanton — '
                              'iJ1C24HE5Rg @ 00:33:44].'],
               'table': {'caption': 'Side-by-side practitioner positions on code counts, SAM timing, and '
                                    'page count [How To Sell To & Win Federal Government Contracts — '
                                    'rFjYOgT_cqk @ 00:31:04]',
                         'headers': ['Decision Point', 'Position A', 'Position B', 'Expert Source'],
                         'rows': [['How many NAICS codes to carry in SAM',
                                   'Be very aggressive with these codes, especially construction, IT, '
                                   'staffing, consulting',
                                   'People put 25 NAICS which is wrong, five is more than enough',
                                   '[Nick Waters GovCon — -r8LCPwRH30 @ 00:06:40]; [Neil McDonnell — '
                                   'DG853JfwnCs @ 00:12:40]'],
                                  ['Code required in profile before bidding',
                                   'Code must be in SAM before sending or the award becomes problematic',
                                   'You are not required to have the code in your SAM profile to bid',
                                   '[GovKidMethod — Nc2Ph2sY9cA @ 00:05:07]; [How To Sell To & Win Federal '
                                   'Government Contracts — rFjYOgT_cqk @ 00:31:04]'],
                                  ['How much weight the code deserves',
                                   'Do not get too geeked out about your next codes, clean the list '
                                   'quarterly',
                                   "NAICS isn't paperwork, it's positioning, it sets who competes and the "
                                   'size standard',
                                   '[GovKidMethod — Nc2Ph2sY9cA @ 00:04:51]; [Squared Compass — '
                                   'phHxA4gx0A0 @ 00:03:48]'],
                                  ['Codes listed on the capability statement',
                                   'List your NES codes, about three to five for most of you',
                                   'Footer only, nobody cares about NAICS codes on the sheet',
                                   '[FedAccess — cMZ-HlrN_tM @ 00:03:20]; [Neil McDonnell — DG853JfwnCs @ '
                                   '00:23:18]'],
                                  ['Page count for the capability statement',
                                   'One page only, no exceptions, his own runs one page double-sided',
                                   'Two pages appropriate once established with multiple relevant '
                                   'contracts',
                                   '[Eric Coffie — hfICMt2ZAmg @ 00:26:42]; [Maryland APEX Accelerator — '
                                   'o6ElzfKrsjY @ 01:35:19]'],
                                  ['Generic versus per-agency versions',
                                   "There's no such thing as generic, save a folder per agency and RFI",
                                   'Always keep one general copy on hand alongside the tailored versions',
                                   '[Maryland APEX Accelerator — o6ElzfKrsjY @ 00:34:29]; [Sylvia Glanton '
                                   '— iJ1C24HE5Rg @ 00:33:44]']]},
               'key_metrics': [{'label': 'Service-side NAICS accuracy in sampled SAM notices',
                                'metric': 'Service-side NAICS accuracy in sampled SAM notices',
                                'value': '49% correct, 51% incorrect',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Nick Bernardo's breakdown after studying under 1,000 SAM "
                                           'opportunity titles, versus 71% correct on products.',
                                'source': '[How To Sell To & Win Federal Government Contracts — '
                                          'rFjYOgT_cqk @ 00:13:13]'},
                               {'label': 'NAICS codes Neil McDonnell says are enough',
                                'metric': 'NAICS codes Neil McDonnell says are enough',
                                'value': 'five, not 25',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'He calls out operators loading 25 codes onto a sheet and says '
                                           'five is more than enough.',
                                'source': '[Neil McDonnell — DG853JfwnCs @ 00:12:40]'},
                               {'label': 'NAICS codes FedAccess recommends on the statement',
                                'metric': 'NAICS codes FedAccess recommends on the statement',
                                'value': 'about three to five',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Company data block guidance alongside UEI, CAGE, and '
                                           'purchase-card acceptance.',
                                'source': '[FedAccess — cMZ-HlrN_tM @ 00:03:20]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The first failure is invisibility. FedAccess opens by saying '
                              'misunderstanding NAICS "cost me Millions," then shows technical editing '
                              'buried under the Environmental Services code with the blunt consequence: '
                              '"you can\'t bid on it if you can\'t find it" [FedAccess — Ddf4SiaNHTc @ '
                              '00:00:00]. The Permit Loop reports the same failure from the registration '
                              'side — the wrong code means "you can miss bid invitations entirely" [The '
                              'Permit Loop — visKJS86uQc @ 00:00:00] — and warns that the generic '
                              'catch-alls "like 238990, are a last resort" [The Permit Loop — visKJS86uQc '
                              '@ 00:02:36]. Nick Waters describes the mirror-image trap: codes drive '
                              'vendor searches, so if a buyer or prime searches a code not in your '
                              'profile, "they\'re not going to find you" [Nick Waters GovCon — -r8LCPwRH30 '
                              '@ 00:03:30]. He adds a dating trap for anyone mining award history — codes '
                              "change over time, so for data past 2022 verify the code hasn't changed or "
                              "you'll miss awards [Nick Waters GovCon — -r8LCPwRH30 @ 00:02:13]. DJIGov's "
                              'counterweight is that entry-level codes still carry volume, with 561720 '
                              'janitorial contracts that "start as low as $10,000" and many reaching six '
                              'figures [DJIGov — cIRXhn9jEo0 @ 00:01:00].',
                              'The second failure is procedural: the update that never saves. In the 2025 '
                              'SAM walkthrough Derek shows that you must select option two, the full '
                              'registration update rather than the POC-only path, to add codes at all '
                              '[GovKidMethod — iv3whzEl7R8 @ 00:00:59], and that the whole pass is '
                              '"probably only going to take around 10 minutes" if you follow it through '
                              '[GovKidMethod — iv3whzEl7R8 @ 00:01:57]. He then names the exact trap: '
                              '"It\'s very important that you go through the remaining screens otherwise '
                              'this will not actually get updated into your profile" [GovKidMethod — '
                              'iv3whzEl7R8 @ 00:04:22], and warns never to delete the primary NAICS shown '
                              'in the box below the list [GovKidMethod — iv3whzEl7R8 @ 00:04:06]. In the '
                              'earlier system he flagged the Assertions glitch requiring a click on '
                              'Previous to unlock the links, and said changes take "about a day or two" to '
                              "take effect [GovKidMethod — Nc2Ph2sY9cA @ 00:03:48]. Bernardo's "
                              'misclassification examples show why mechanical fixes alone are not enough: '
                              'FY23 Passover meals coded as other animal food manufacturing when 722310 '
                              'food service contractors was correct [How To Sell To & Win Federal '
                              'Government Contracts — rFjYOgT_cqk @ 00:14:22].',
                              'The third failure is the statement itself. Neil McDonnell says you have '
                              '"six seconds to capture people\'s attention" and rejects small type '
                              'outright with "nothing on your capability statement should be less than 14 '
                              'point font" [Neil McDonnell — DG853JfwnCs @ 00:19:53]. Eric Coffie measures '
                              '"7 seconds" of average review time and says "90%" of statements look '
                              'identical and get zero responses [Eric Coffie — hfICMt2ZAmg @ 00:00:36]. '
                              'His killer-mistake list runs multiple pages, missing CAGE and UEI, outdated '
                              'SBA profiles, and buzzwords without proof [Eric Coffie — hfICMt2ZAmg @ '
                              '00:28:33], plus the flat correction "SAM.gov, by the way, is not a '
                              'certification" [Eric Coffie — hfICMt2ZAmg @ 00:17:39]. The Maryland APEX '
                              'counselor reports the distribution trap: an unsolicited statement, "I '
                              'don\'t know if it\'s going to get read," while one answering an RFI, market '
                              'research, or sources-sought notice "might get read" [Maryland APEX '
                              "Accelerator — o6ElzfKrsjY @ 01:32:59]. Sylvia Glanton's verification rule "
                              'closes the loop: "if they can\'t verify the information, you don\'t want to '
                              'put it here" [Sylvia Glanton — iJ1C24HE5Rg @ 00:30:01].'],
               'table': {'caption': 'Firsthand failure modes reported by the speakers with the correction '
                                    'each one taught [Eric Coffie — hfICMt2ZAmg @ 00:28:33] [Eric Coffie — '
                                    'hfICMt2ZAmg @ 00:00:36]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Reported Correction',
                                     'Expert Source'],
                         'rows': [['Opportunity never appears in your search',
                                   'Technical editing coded under the Environmental Services code',
                                   'Write down the NAICS of any contract you want and reuse it to find '
                                   'others',
                                   '[FedAccess — Ddf4SiaNHTc @ 00:02:06]'],
                                  ['SAM edits silently discarded',
                                   'Operator stops after the Goods and Services screen',
                                   'Go through the remaining screens or it never updates into your profile',
                                   '[GovKidMethod — iv3whzEl7R8 @ 00:04:22]'],
                                  ['Award slowed or made problematic',
                                   'Code missing from SAM when the bid or sources-sought goes out',
                                   'Add the code around a week, a little less, before bidding',
                                   '[GovKidMethod — iv3whzEl7R8 @ 00:06:14]'],
                                  ['Statement discarded on sight',
                                   'Font too small for the reader to bother with',
                                   'Nothing on the statement less than 14 point except the footer',
                                   '[Neil McDonnell — DG853JfwnCs @ 00:19:53]'],
                                  ['Zero responses from identical sheets',
                                   'Ninety percent of statements say the same things',
                                   'Swap generic lines for CMMC Level 2 compliance consulting style '
                                   'specificity',
                                   '[Eric Coffie — hfICMt2ZAmg @ 00:07:12]'],
                                  ['Mass-mailed sheet filed and forgotten',
                                   'Unsolicited statement arrives with no stated reason',
                                   'Tie outreach to an RFI, market research, or sources-sought notice',
                                   '[Maryland APEX Accelerator — o6ElzfKrsjY @ 01:32:59]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before You Send Anything',
                           'body': 'Every gate below came from a mistake a speaker watched happen, not a '
                                   "theory — Eric Coffie's list of killer mistakes starts with multiple "
                                   'pages and missing CAGE or UEI [Eric Coffie — hfICMt2ZAmg @ 00:28:33].',
                           'items': ['Confirm the primary NAICS in the box below the list is untouched '
                                     'before you delete any secondary code [GovKidMethod — iv3whzEl7R8 @ '
                                     '00:04:06].',
                                     'Strip SAM.gov from the certifications block and drop state, CBE, and '
                                     'association logos, keeping only federal items [Eric Coffie — '
                                     'hfICMt2ZAmg @ 00:17:39].',
                                     'Check that the purchase-card answer on your sheet matches your SAM '
                                     'profile, since some say yes on the statement but no in SAM [Maryland '
                                     'APEX Accelerator — o6ElzfKrsjY @ 01:52:51].',
                                     "Delete any claim a buyer cannot verify, because if they can't verify "
                                     "the information you don't want to put it here [Sylvia Glanton — "
                                     'iJ1C24HE5Rg @ 00:30:01].']},
               'key_metrics': [{'label': 'Average capability statement review time',
                                'metric': 'Average capability statement review time',
                                'value': '7 seconds',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Eric Coffie's opening measure of how long a reviewer spends "
                                           'before the sheet is set aside.',
                                'source': '[Eric Coffie — hfICMt2ZAmg @ 00:00:36]'},
                               {'label': 'Minimum font size on the sheet',
                                'metric': 'Minimum font size on the sheet',
                                'value': '14 point',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Neil McDonnell refuses anything smaller except the footer, '
                                           'saying below 14.5 you are trying to write a book.',
                                'source': '[Neil McDonnell — DG853JfwnCs @ 00:19:53]'},
                               {'label': 'Time to run a full SAM code update',
                                'metric': 'Time to run a full SAM code update',
                                'value': 'around 10 minutes',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Derek's estimate for the 2025 full registration update path "
                                           'that actually saves new codes.',
                                'source': '[GovKidMethod — iv3whzEl7R8 @ 00:01:57]'},
                               {'label': 'Entry point for janitorial contract values',
                                'metric': 'Entry point for janitorial contract values',
                                'value': 'as low as $10,000',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'DJIGov on 561720 janitorial, where many contracts reach six '
                                           'figures with only basic equipment.',
                                'source': '[DJIGov — cIRXhn9jEo0 @ 00:01:00]'}]}],
 'pull_quote': "It's very important that you go through the remaining screens otherwise this will not "
               'actually get updated into your profile. [GovKidMethod — iv3whzEl7R8 @ 00:04:22]',
 'diagram_id': 'diag-08',
 'action_checklist': ['Open a notice you want, scroll to the Classification section, and write down the '
                      'NAICS listed there to hunt for more like it [FedAccess — Ddf4SiaNHTc @ 00:02:06].',
                      'In SAM, choose the full registration update rather than the POC-only option, then '
                      'push Save and Continue through every remaining screen to Submit [GovKidMethod — '
                      'iv3whzEl7R8 @ 00:00:59].',
                      'Pick 236 for building construction, 237 for heavy and civil work, and 238 for the '
                      'specialty trades, then take the six-digit code matching the largest revenue share '
                      '[The Permit Loop — visKJS86uQc @ 00:00:18].',
                      'Search competitors on sbs.sba.gov and read their primary and secondary codes before '
                      'finalizing your own list [Nick Waters GovCon — -r8LCPwRH30 @ 00:05:34].',
                      'Build the header first with logo, the words capability statement, CAGE code, UEI, '
                      'and your SBA and GSA designations so identity reads in under a second [Neil '
                      'McDonnell — fSGZXMgaIqU @ 00:00:31].',
                      'Rewrite every generic service line into a specific one, turning IT services into '
                      'cloud migration for legacy DoD systems [Eric Coffie — hfICMt2ZAmg @ 00:07:12].'],
 'statutory_citations': [{'title': 'FedAccess — Only 1% Pick NAICS Codes Correctly (This is How) '
                                   '[00:00:00]',
                          'url': 'https://www.youtube.com/watch?v=Ddf4SiaNHTc&t=0s',
                          'relevance': "Primary practitioner testimony on the contracting officer's listed "
                                       'NAICS controlling what you can find and bid.'},
                         {'title': 'How To Sell To & Win Federal Government Contracts — SPONSORED CONTENT: '
                                   'MY GOV WATCH - NAICS Codes & Identifying Bids [00:12:08]',
                          'url': 'https://www.youtube.com/watch?v=rFjYOgT_cqk&t=728s',
                          'relevance': 'Primary practitioner testimony on measured NAICS misclassification '
                                       'rates across sampled SAM opportunities.'},
                         {'title': 'Neil McDonnell — (live) The Perfect Capability Statement for 8(a) '
                                   'Government Contractors [00:19:53]',
                          'url': 'https://www.youtube.com/watch?v=DG853JfwnCs&t=1210s',
                          'relevance': 'Primary practitioner testimony on Z-format layout, font floors, '
                                       'and past-performance limits for 8(a) sheets.'},
                         {'title': "Eric Coffie — Your Capability Statement Is Failing (Here's How to Fix "
                                   'It in 7 Seconds) [00:28:33]',
                          'url': 'https://www.youtube.com/watch?v=hfICMt2ZAmg&t=1727s',
                          'relevance': 'Primary practitioner testimony on the killer mistakes that get '
                                       'capability statements discarded.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Ddf4SiaNHTc',
                       'title': 'Only 1% Pick NAICS Codes Correctly (This is How)',
                       'channel': 'FedAccess',
                       'author': 'FedAccess',
                       'text': "It doesn't matter what you think your Nate's code is what matters is what "
                               "the Contracting officer lists for the Nate's code.",
                       'tip': "It doesn't matter what you think your Nate's code is what matters is what "
                              "the Contracting officer lists for the Nate's code.",
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=Ddf4SiaNHTc&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=Ddf4SiaNHTc&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Ddf4SiaNHTc',
                       'title': 'Only 1% Pick NAICS Codes Correctly (This is How)',
                       'channel': 'FedAccess',
                       'author': 'FedAccess',
                       'text': "You can't bid on it if you can't find it.",
                       'tip': "You can't bid on it if you can't find it.",
                       'timestamp': 44,
                       'timestamp_seconds': 44,
                       'timestamp_label': '[00:00:44]',
                       'url': 'https://www.youtube.com/watch?v=Ddf4SiaNHTc&t=44s',
                       'markdown': '[00:00:44](https://www.youtube.com/watch?v=Ddf4SiaNHTc&t=44s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Nc2Ph2sY9cA',
                       'title': 'How to change NAICS Codes in the New SAM.gov System (2021) for Government '
                                'Contractors | GovKidMethod',
                       'channel': 'GovKidMethod',
                       'author': 'GovKidMethod',
                       'text': 'Guys next codes are not something that are set in stone i say it all the '
                               'time do not get too geeked out about your next codes.',
                       'tip': 'Guys next codes are not something that are set in stone i say it all the '
                              'time do not get too geeked out about your next codes.',
                       'timestamp': 291,
                       'timestamp_seconds': 291,
                       'timestamp_label': '[00:04:51]',
                       'url': 'https://www.youtube.com/watch?v=Nc2Ph2sY9cA&t=291s',
                       'markdown': '[00:04:51](https://www.youtube.com/watch?v=Nc2Ph2sY9cA&t=291s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cIRXhn9jEo0',
                       'title': '5 Easy NAICS Codes in Government Contracting',
                       'channel': 'DJIGov',
                       'author': 'DJIGov',
                       'text': "You don't need a huge team to start, just basic equipment and a commitment "
                               'to quality.',
                       'tip': "You don't need a huge team to start, just basic equipment and a commitment "
                              'to quality.',
                       'timestamp': 60,
                       'timestamp_seconds': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=cIRXhn9jEo0&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=cIRXhn9jEo0&t=60s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iv3whzEl7R8',
                       'title': 'Change NAICS Codes (NEW!) in SAM.gov for Government Contractors in 2025',
                       'channel': 'GovKidMethod',
                       'author': 'GovKidMethod',
                       'text': "It's very important that you go through the remaining screens otherwise "
                               'this will not actually get updated into your profile.',
                       'tip': "It's very important that you go through the remaining screens otherwise "
                              'this will not actually get updated into your profile.',
                       'timestamp': 262,
                       'timestamp_seconds': 262,
                       'timestamp_label': '[00:04:22]',
                       'url': 'https://www.youtube.com/watch?v=iv3whzEl7R8&t=262s',
                       'markdown': '[00:04:22](https://www.youtube.com/watch?v=iv3whzEl7R8&t=262s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iv3whzEl7R8',
                       'title': 'Change NAICS Codes (NEW!) in SAM.gov for Government Contractors in 2025',
                       'channel': 'GovKidMethod',
                       'author': 'GovKidMethod',
                       'text': 'Probably only going to take around 10 minutes.',
                       'tip': 'Probably only going to take around 10 minutes.',
                       'timestamp': 117,
                       'timestamp_seconds': 117,
                       'timestamp_label': '[00:01:57]',
                       'url': 'https://www.youtube.com/watch?v=iv3whzEl7R8&t=117s',
                       'markdown': '[00:01:57](https://www.youtube.com/watch?v=iv3whzEl7R8&t=117s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'phHxA4gx0A0',
                       'title': 'FY 2026 Federal Contracting: Your NAICS Code Decides Everything',
                       'channel': 'Squared Compass',
                       'author': 'Squared Compass',
                       'text': "NAICS isn't paperwork. It's positioning.",
                       'tip': "NAICS isn't paperwork. It's positioning.",
                       'timestamp': 228,
                       'timestamp_seconds': 228,
                       'timestamp_label': '[00:03:48]',
                       'url': 'https://www.youtube.com/watch?v=phHxA4gx0A0&t=228s',
                       'markdown': '[00:03:48](https://www.youtube.com/watch?v=phHxA4gx0A0&t=228s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rFjYOgT_cqk',
                       'title': 'SPONSORED CONTENT:  MY GOV WATCH -  NAICS Codes & Identifying Bids  - '
                                'More Than Meets The Eye',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'For the data set that we looked at again under a thousand Sam '
                               'opportunities 62 percent of the time they got it right.',
                       'tip': 'For the data set that we looked at again under a thousand Sam opportunities '
                              '62 percent of the time they got it right.',
                       'timestamp': 728,
                       'timestamp_seconds': 728,
                       'timestamp_label': '[00:12:08]',
                       'url': 'https://www.youtube.com/watch?v=rFjYOgT_cqk&t=728s',
                       'markdown': '[00:12:08](https://www.youtube.com/watch?v=rFjYOgT_cqk&t=728s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'rFjYOgT_cqk',
                       'title': 'SPONSORED CONTENT:  MY GOV WATCH -  NAICS Codes & Identifying Bids  - '
                                'More Than Meets The Eye',
                       'channel': 'How To Sell To & Win Federal Government Contracts',
                       'author': 'How To Sell To & Win Federal Government Contracts',
                       'text': 'You could be right and still be wrong.',
                       'tip': 'You could be right and still be wrong.',
                       'timestamp': 1493,
                       'timestamp_seconds': 1493,
                       'timestamp_label': '[00:24:53]',
                       'url': 'https://www.youtube.com/watch?v=rFjYOgT_cqk&t=1493s',
                       'markdown': '[00:24:53](https://www.youtube.com/watch?v=rFjYOgT_cqk&t=1493s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'visKJS86uQc',
                       'title': 'Construction NAICS Codes Explained: 236, 237 and 238 (How to Pick Yours)',
                       'channel': 'The Permit Loop',
                       'author': 'The Permit Loop',
                       'text': 'Use 236 for building construction, 237 for heavy and civil work, and 238 '
                               'for the specialty trades.',
                       'tip': 'Use 236 for building construction, 237 for heavy and civil work, and 238 '
                              'for the specialty trades.',
                       'timestamp': 18,
                       'timestamp_seconds': 18,
                       'timestamp_label': '[00:00:18]',
                       'url': 'https://www.youtube.com/watch?v=visKJS86uQc&t=18s',
                       'markdown': '[00:00:18](https://www.youtube.com/watch?v=visKJS86uQc&t=18s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '-r8LCPwRH30',
                       'title': 'How to Find the Right NAICS Code for Government Contracts (Step-by-Step)',
                       'channel': 'Nick Waters GovCon',
                       'author': 'Nick Waters GovCon',
                       'text': 'I like to use an example of NAKES codes as being the highway, product '
                               'service codes being lanes inside of that highway.',
                       'tip': 'I like to use an example of NAKES codes as being the highway, product '
                              'service codes being lanes inside of that highway.',
                       'timestamp': 430,
                       'timestamp_seconds': 430,
                       'timestamp_label': '[00:07:10]',
                       'url': 'https://www.youtube.com/watch?v=-r8LCPwRH30&t=430s',
                       'markdown': '[00:07:10](https://www.youtube.com/watch?v=-r8LCPwRH30&t=430s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'yQRJv-570Vg',
                       'title': 'Why a Capability Statement is Essential for Winning Federal Contracts |  '
                                'Federal Government Advisors',
                       'channel': 'Federal Government Advisors',
                       'author': 'Federal Government Advisors',
                       'text': "Contracting officer can't just give you a million doll contract.",
                       'tip': "Contracting officer can't just give you a million doll contract.",
                       'timestamp': 14,
                       'timestamp_seconds': 14,
                       'timestamp_label': '[00:00:14]',
                       'url': 'https://www.youtube.com/watch?v=yQRJv-570Vg&t=14s',
                       'markdown': '[00:00:14](https://www.youtube.com/watch?v=yQRJv-570Vg&t=14s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'cMZ-HlrN_tM',
                       'title': 'Build Your Capabilities Statement to Open Doors with the Government',
                       'channel': 'FedAccess',
                       'author': 'FedAccess',
                       'text': 'List your NES codes and I recommend listing more than one for most of you '
                               'list about three to five nates codes.',
                       'tip': 'List your NES codes and I recommend listing more than one for most of you '
                              'list about three to five nates codes.',
                       'timestamp': 200,
                       'timestamp_seconds': 200,
                       'timestamp_label': '[00:03:20]',
                       'url': 'https://www.youtube.com/watch?v=cMZ-HlrN_tM&t=200s',
                       'markdown': '[00:03:20](https://www.youtube.com/watch?v=cMZ-HlrN_tM&t=200s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'fSGZXMgaIqU',
                       'title': 'Single Page Z Format for Government Contract Capability Statement',
                       'channel': 'Neil McDonnell',
                       'author': 'Neil McDonnell',
                       'text': 'The reason is because the purpose of the capability statement is to land a '
                               'meeting it is not to inform.',
                       'tip': 'The reason is because the purpose of the capability statement is to land a '
                              'meeting it is not to inform.',
                       'timestamp': 15,
                       'timestamp_seconds': 15,
                       'timestamp_label': '[00:00:15]',
                       'url': 'https://www.youtube.com/watch?v=fSGZXMgaIqU&t=15s',
                       'markdown': '[00:00:15](https://www.youtube.com/watch?v=fSGZXMgaIqU&t=15s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'o6ElzfKrsjY',
                       'title': 'Capabilities Statement 101 (Government Contracting)',
                       'channel': 'Maryland APEX Accelerator',
                       'author': 'Maryland APEX Accelerator',
                       'text': "There's no such thing as generic.",
                       'tip': "There's no such thing as generic.",
                       'timestamp': 2069,
                       'timestamp_seconds': 2069,
                       'timestamp_label': '[00:34:29]',
                       'url': 'https://www.youtube.com/watch?v=o6ElzfKrsjY&t=2069s',
                       'markdown': '[00:34:29](https://www.youtube.com/watch?v=o6ElzfKrsjY&t=2069s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'o6ElzfKrsjY',
                       'title': 'Capabilities Statement 101 (Government Contracting)',
                       'channel': 'Maryland APEX Accelerator',
                       'author': 'Maryland APEX Accelerator',
                       'text': 'Cuz government buyers scan quickly, often under 30 seconds.',
                       'tip': 'Cuz government buyers scan quickly, often under 30 seconds.',
                       'timestamp': 5630,
                       'timestamp_seconds': 5630,
                       'timestamp_label': '[01:33:50]',
                       'url': 'https://www.youtube.com/watch?v=o6ElzfKrsjY&t=5630s',
                       'markdown': '[01:33:50](https://www.youtube.com/watch?v=o6ElzfKrsjY&t=5630s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'iJ1C24HE5Rg',
                       'title': 'How to Create a Capability Statement for Government Contracts',
                       'channel': 'Sylvia Glanton',
                       'author': 'Sylvia Glanton',
                       'text': "So if they can't verify the information, you don't want to put it here.",
                       'tip': "So if they can't verify the information, you don't want to put it here.",
                       'timestamp': 1801,
                       'timestamp_seconds': 1801,
                       'timestamp_label': '[00:30:01]',
                       'url': 'https://www.youtube.com/watch?v=iJ1C24HE5Rg&t=1801s',
                       'markdown': '[00:30:01](https://www.youtube.com/watch?v=iJ1C24HE5Rg&t=1801s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'xTZ2i_k7CT8',
                       'title': 'Week 7 - How To Create A Winning Capability Statement for Government '
                                'Contractors w/ Sample HHS.gov',
                       'channel': 'Akiesha Foster',
                       'author': 'Akiesha Foster',
                       'text': "This is your marketing material that you're going to use and customize for "
                               'each agency because every agency says something different.',
                       'tip': "This is your marketing material that you're going to use and customize for "
                              'each agency because every agency says something different.',
                       'timestamp': 130,
                       'timestamp_seconds': 130,
                       'timestamp_label': '[00:02:10]',
                       'url': 'https://www.youtube.com/watch?v=xTZ2i_k7CT8&t=130s',
                       'markdown': '[00:02:10](https://www.youtube.com/watch?v=xTZ2i_k7CT8&t=130s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'DG853JfwnCs',
                       'title': '(live) The Perfect Capability Statement for 8(a) Government Contractors',
                       'channel': 'Neil McDonnell',
                       'author': 'Neil McDonnell',
                       'text': 'Nothing on your capability statement should be less than 14 point font.',
                       'tip': 'Nothing on your capability statement should be less than 14 point font.',
                       'timestamp': 1210,
                       'timestamp_seconds': 1210,
                       'timestamp_label': '[00:20:10]',
                       'url': 'https://www.youtube.com/watch?v=DG853JfwnCs&t=1210s',
                       'markdown': '[00:20:10](https://www.youtube.com/watch?v=DG853JfwnCs&t=1210s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hfICMt2ZAmg',
                       'title': 'Your Capability Statement Is Failing (Here’s How to Fix It in 7 Seconds)',
                       'channel': 'Eric Coffie',
                       'author': 'Eric Coffie',
                       'text': 'Most capability statements look exactly the same, say the same things, and '
                               'end up in the same place.',
                       'tip': 'Most capability statements look exactly the same, say the same things, and '
                              'end up in the same place.',
                       'timestamp': 36,
                       'timestamp_seconds': 36,
                       'timestamp_label': '[00:00:36]',
                       'url': 'https://www.youtube.com/watch?v=hfICMt2ZAmg&t=36s',
                       'markdown': '[00:00:36](https://www.youtube.com/watch?v=hfICMt2ZAmg&t=36s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q12.'}]}
