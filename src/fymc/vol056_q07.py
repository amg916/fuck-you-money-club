from __future__ import annotations

CHAPTER_7 = {'id': 'Q7',
 'chapter_id': 'Q7',
 'chapter_number': 7,
 'question_number': 7,
 'slug': 'community-solar-subscriptions-structure-savings-billing',
 'question_prompt': 'How does community solar work, who benefits, and what does the subscription and '
                    'billing actually look like?',
 'kicker': 'Q7 / THE BIG MONEY PLAYBOOKS',
 'title': 'Community Solar Subscriptions: Structure, Savings, and Billing',
 'subtitle': 'Bill credits and dual billing, subscription sizing, allocation and crediting timelines, '
             'residential versus business subscribers, and the real math behind advertised discounts',
 'layout_template': 'thirty_day_roadmap',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners across New York, Maryland, Illinois, Maine, Colorado and Minnesota '
                      'territories agree on one architecture: an off-site solar farm inside your named '
                      'utility service area feeds the grid, the utility posts virtual net-metering bill '
                      'credits to your account, and a separate subscription invoice bills you for those '
                      'credits at a discount. Neighborhood Sun invoices $90.83 for $100.92 of Pepco '
                      'credits, a 10% savings of $10.09 that month; SUNation quotes 16 cents per kilowatt '
                      'against a 20-cent PSE&G blended cost. Disagreement is sharp: Solar Insure warns '
                      "escalator contracts can flip negative by year 15, Maine's Public Advocate warns "
                      'subscribers can end up worse off than never signing up, and Nautilus says farms '
                      'under construction take 6 to 9 months before power flows. [Neighborhood Sun — '
                      'gkuiTczwcT4 @ 00:02:42] [SUNation Energy — dGwx_kbLKlM @ 00:01:12] [Nautilus Solar '
                      'Energy — 3fhxki2OxQo @ 00:01:21]',
 'key_metrics': [{'label': 'Neighborhood Sun Pepco invoice math',
                  'metric': 'Neighborhood Sun Pepco invoice math',
                  'value': '$90.83 paid for $100.92 of credits, saving $10.09 that month',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Neighborhood Sun walks its own invoice line by line, showing the 10% savings '
                             'applied to Pepco-priced solar credits deducted from the Pepco bill balance',
                  'source': '[Neighborhood Sun — gkuiTczwcT4 @ 00:02:42]'},
                 {'label': 'SUNation PSE&G per-kilowatt comparison',
                  'metric': 'SUNation PSE&G per-kilowatt comparison',
                  'value': '20 cents per kilowatt utility cost versus 16 cents community solar, $120.89 '
                           'savings on that bill',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Maria of SUNation divides $604.25 of consumption charges by 3,021 kilowatts '
                             'on a sample PSE&G bill to derive the blended 20 cents, then prices the '
                             'subscription at 16 cents',
                  'source': '[SUNation Energy — dGwx_kbLKlM @ 00:01:12]'},
                 {'label': 'Nautilus construction-stage wait before power flows',
                  'metric': 'Nautilus construction-stage wait before power flows',
                  'value': '6 to 9 months wait, with first invoice within 1 to 3 billing cycles',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Nautilus tells subscribers assigned to a farm still under construction when '
                             'generation actually starts and when the first discounted invoice lands after '
                             'energization',
                  'source': '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]'},
                 {'label': 'Pivot Energy enrollment-to-active timeline',
                  'metric': 'Pivot Energy enrollment-to-active timeline',
                  'value': '4 to 24 months from first conversation to active subscription',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Victoria at Pivot Energy sets commercial subscriber expectations for the '
                             'full span between the first educational call and the subscription going live',
                  'source': '[Pivot Energy — RdJeU5gTPcU @ 00:04:37]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator describes the same four-move machine, and none of them calls '
                              'it a supplier switch. Neighborhood Sun lays out the steps cleanly: you '
                              'subscribe through an organization, you are assigned a share based on your '
                              "past year's energy usage, the generated energy goes to the utility under "
                              'your name similar to rooftop solar, and the utility applies that energy as '
                              'solar credits on your bill reducing your total charges [Neighborhood Sun — '
                              'gkuiTczwcT4 @ 00:00:51]. The Solar Soldier makes the non-switching point '
                              'explicit as step one: you stay with your utility and still receive your '
                              'power through your utility just like you always have, with no switching and '
                              'no installations [The Solar Soldier — Q5hM33CXyMo @ 00:00:13]. Citizens '
                              'Utility Board grounds it in Illinois territory language: a company builds a '
                              'project somewhere in your electric utility territory, you enter an '
                              'agreement to pay a subscription for a share, and the owner reports the '
                              'output of your share to your utility [Citizens Utility Board — TUM_VoYqHFs '
                              '@ 00:00:00]. Ampion frames the same thing commercially as solar as a '
                              'service instead of equipment you buy, with your share translated to credits '
                              'that reduce your power generation charges [Ampion Renewable Energy — '
                              'H26bd8uAl3U @ 00:00:30].',
                              'The second consensus item is the credit-versus-invoice spread, stated in '
                              'near-identical arithmetic by four separate operators. EnergySage sets the '
                              'baseline example: on a $120 per month bill you subscribe to $100 worth of '
                              'electricity with a 10% discount, pay $90 to the community solar provider, '
                              'and they cover $100 worth of your electricity bill [EnergySage — '
                              "S7K0JTQV6NY @ 00:01:24]. Pivot Energy's billing walkthrough uses the same "
                              'shape for a $100 average electric bill, sizing the subscription to offset '
                              'that $100, sending a second invoice for ninety percent of those credits or '
                              'ninety dollars, which Kelly totals as $120 back in your pocket each year '
                              '[Pivot Energy — BNajX6dIBWw @ 00:03:03]. The Solar Soldier runs a deeper '
                              'discount on the same structure: credits worth $100 against a 20% discount '
                              'means you pay just $80 for them, netting $20 in savings on your bill [The '
                              'Solar Soldier — Q5hM33CXyMo @ 00:01:04]. Solar Insure describes the '
                              "identical money flow from the skeptic's chair, with a $50 credit, a 10% "
                              'discount, $45 charged, and $5 kept [Solar Insure — IzrGXQ4W_h0 @ 00:01:21].',
                              'Baseline prerequisites are narrow and the practitioners state them bluntly. '
                              'EnergySage says all you need is an electricity bill and to live in an area '
                              'with virtual net metering and an available community solar program, and '
                              "notes community solar still isn't available everywhere in the US "
                              '[EnergySage — S7K0JTQV6NY @ 00:00:51]. Matt Ferrell calls virtual net '
                              'metering the first hurdle toward either the ownership or subscription model '
                              'and reports that only 19 states have legislation supporting community solar '
                              'projects and virtual net metering [Undecided with Matt Ferrell — '
                              "buv-EE6IYaM @ 00:03:12]. Pivot's own counts move with the recording: Casey "
                              'cites 22 states and Washington D.C. with policies supporting community '
                              'solar in one video and 20 states with community solar legislation in '
                              'another, adding that even inside a legislating state your utility may or '
                              'may not have a program [Pivot Energy — ggS4Mm-E6xw @ 00:01:23] [Pivot '
                              "Energy — M-RB2dTfStA @ 00:03:13]. SUNation's eligibility test is a single "
                              'document: all you need is to have your name on the PSE&G bill [SUNation '
                              'Energy — dGwx_kbLKlM @ 00:02:10].'],
               'table': {'caption': 'Consensus structure of a community solar subscription as taught by '
                                    'operators across named utility territories [Neighborhood Sun — '
                                    'gkuiTczwcT4 @ 00:00:51] [Citizens Utility Board — TUM_VoYqHFs @ '
                                    '00:00:35]',
                         'headers': ['Structural Element',
                                     'What the Practitioner States',
                                     'Named Territory or Program',
                                     'Expert Source'],
                         'rows': [['Share sizing basis',
                                   "Subscriber is assigned a share based on their past year's energy "
                                   'usage, no panels installed',
                                   'Neighborhood Sun subscriber onboarding, dual-billing territories',
                                   '[Neighborhood Sun — gkuiTczwcT4 @ 00:00:51]'],
                                  ['Credit posting location on bill',
                                   'Share produced 800 kilowatt hours, credited in the supply section of '
                                   'the utility bill',
                                   'Illinois electric utility territory community solar',
                                   '[Citizens Utility Board — TUM_VoYqHFs @ 00:00:35]'],
                                  ['Remaining regulated charges',
                                   'Subscriber still pays remaining 200 kilowatt hours plus delivery and '
                                   'taxes and fees sections',
                                   'Illinois Shines and Illinois Solar for All framing',
                                   '[Citizens Utility Board — TUM_VoYqHFs @ 00:00:57]'],
                                  ['Fixed utility charge that never disappears',
                                   'You always get a bill from PSE&G for at least the basic service charge '
                                   'of 36 cents per day',
                                   'PSE&G sample bill, SUNation community solar, New York',
                                   '[SUNation Energy — dGwx_kbLKlM @ 00:01:33]'],
                                  ['Subscription invoice discount applied to credits',
                                   'Invoice of $90.83 for $100.92 worth of electricity, saving the '
                                   'subscriber $10.09 that month',
                                   'Pepco bill with community solar credit line',
                                   '[Neighborhood Sun — gkuiTczwcT4 @ 00:02:42]'],
                                  ['Coverage ceiling of the subscription',
                                   'Community solar targets 90% of normal usage and is never designed to '
                                   'cover 100%',
                                   'Potomac Edison territory in Maryland, Common Energy subscription',
                                   '[EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:04:54]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The sharpest street mechanic in the set is the blended-rate teardown '
                              'SUNation runs on a live bill. Maria takes the total charges line at the '
                              'bottom, $614.33, subtracts the basic service charge of ten dollars and '
                              'eight cents to isolate $604.25 of energy usage cost, then divides by the '
                              '3,021 kilowatts used in the billing cycle to land a cost per kilowatt of 20 '
                              'cents, against which SUNation community solar prices at 16 cents per '
                              'kilowatt for a savings of $120.89 on that one bill [SUNation Energy — '
                              'dGwx_kbLKlM @ 00:01:12]. Solar Insure teaches the identical '
                              "divide-and-check move as the subscriber's defense: take your total utility "
                              'bill, divide it by the kilowatt-hours you used for that month, and that is '
                              'your all-in rate, while flagging that the figure may include some fixed '
                              'costs [Solar Insure — IzrGXQ4W_h0 @ 00:04:48]. EV Outdoors runs the '
                              'arithmetic against a named territory instead of a national average, pulling '
                              'the standard offer service line off his Potomac Edison bill and taking the '
                              '10% discount off of that 9.525 figure [EV Outdoors | Electrified & Informed '
                              '— xawgvYb-Coo @ 00:07:04].',
                              'Enrollment and credit-timing mechanics are where operators get specific '
                              'about calendars. EV Outdoors reports that from the time you sign up for '
                              'Common Energy it can take up to three months because your utility company '
                              'has to process your enrollment before credits start, and that you will not '
                              'be billed for community solar until after you receive your first credit on '
                              'your regular utility bill [EV Outdoors | Electrified & Informed — '
                              'xawgvYb-Coo @ 00:02:36]. Nautilus adds the construction-stage number: most '
                              'customers assigned to a farm under construction may need to wait between 6 '
                              'and 9 months before the farm starts generating power, then receive their '
                              'first Nautilus invoice within one to three billing cycles, with monthly '
                              'discounts anywhere between 5 and 25% off [Nautilus Solar Energy — '
                              '3fhxki2OxQo @ 00:01:21]. Neighborhood Sun maps the monthly loop: in January '
                              'the farm generates all month, at month end the utility reads the meter to '
                              'calculate energy generated, credits appear on the next electric bill, and '
                              'only then does the invoice go out by email with the discount applied '
                              '[Neighborhood Sun — gkuiTczwcT4 @ 00:01:07].',
                              'On the commercial side, Pivot Energy sells a structured pre-contract '
                              'process rather than a doorstep close. Victoria describes a pre-contract '
                              'period that usually takes between one and six months depending on '
                              'stakeholder count, opening with a 30 to 60 minute educational phone call '
                              "covering the enrollment process, then a review of the company's historical "
                              'electricity usage data to build a custom subscription plan and contract '
                              '[Pivot Energy — RdJeU5gTPcU @ 00:02:09]. After signing, the point of '
                              "contact is handed to Pivot's SunCentral team, the software platform used to "
                              'manage community solar subscriptions, which sets staff up on the online '
                              'portal and walks the billing process before go-live [Pivot Energy — '
                              'RdJeU5gTPcU @ 00:03:22]. Capacity math constrains the whole pipeline: Casey '
                              'models a project at 1 MW or 1,000 kW of capacity fitting 100 subscribers at '
                              '10 kW of usage each, after which one more business goes on a waiting list '
                              '[Pivot Energy — M-RB2dTfStA @ 00:03:42]. Kelly sizes the operating range at '
                              'between 1 and 5 megawatts hosting anywhere from 10 to more than a thousand '
                              'subscribers [Pivot Energy — BNajX6dIBWw @ 00:02:18].'],
               'table': {'caption': 'Executable subscription mechanics, rates and calendars exactly as '
                                    'spoken by named operators [SUNation Energy — dGwx_kbLKlM @ 00:01:12] '
                                    '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]',
                         'headers': ['Mechanic or Lever',
                                     'Exact Figures and Terms as Spoken',
                                     'Territory, Term or Caveat Stated',
                                     'Expert Source'],
                         'rows': [['Blended cost-per-kilowatt teardown',
                                   'Total charges $614.33 minus $10.08 service charge leaves $604.25 over '
                                   '3,021 kilowatts',
                                   'PSE&G sample bill used to derive the 20 cents comparison baseline',
                                   '[SUNation Energy — dGwx_kbLKlM @ 00:00:56]'],
                                  ['Exit terms on a residential subscription',
                                   'No upfront charges and you can opt out after one year with 60 days '
                                   'notice',
                                   'SUNation community solar, New York, name must be on the PSE&G bill',
                                   '[SUNation Energy — dGwx_kbLKlM @ 00:02:10]'],
                                  ['Cancellation notice window',
                                   'Common Energy asks for 90 days notice to cancel so the utility can '
                                   'stop issuing credits',
                                   'Potomac Edison territory, Maryland, utility processing lag cited as '
                                   'the reason',
                                   '[EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:02:52]'],
                                  ['Discount band quoted by the asset operator',
                                   'Monthly discounts on solar generation anywhere between 5 and 25% off',
                                   'Nautilus Community Solar, after farm energization and first invoice',
                                   '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:42]'],
                                  ['Discount band quoted by the subscriber manager',
                                   'Ampion bills credits at a discount often between 10 and 15% depending '
                                   'on where you live',
                                   'Programs differ by state and even utility territory per Ampion',
                                   '[Ampion Renewable Energy — H26bd8uAl3U @ 00:01:00]'],
                                  ['Consolidated versus dual billing split',
                                   'Most markets give subscribers two bills; New York utilities move '
                                   'toward utility consolidated billing',
                                   'New York named as the one-bill market, other states beginning to '
                                   'follow',
                                   '[Pivot Energy — BNajX6dIBWw @ 00:03:30]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Rate-Teardown and Contract-Reading Moves the Operators Actually Use',
                           'body': 'The operators who sell these subscriptions and the ones who audit them '
                                   'converge on the same pre-signature checks: derive your own all-in rate '
                                   'from the bill, confirm the credit hits the supply section, and read '
                                   'the escalator before the discount headline [Solar Insure — IzrGXQ4W_h0 '
                                   '@ 00:04:48] [Citizens Utility Board — TUM_VoYqHFs @ 00:00:57].',
                           'items': ['Derive the all-in rate yourself: take the total utility bill and '
                                     'divide it by the kilowatt-hours used for that month, knowing that '
                                     'figure may include some fixed costs [Solar Insure — IzrGXQ4W_h0 @ '
                                     '00:04:48].',
                                     'Check what the net metering actually credits; a one-for-one credit '
                                     'against everything is the good case, while a credit only against the '
                                     'supply portion is less of a value [Solar Insure — IzrGXQ4W_h0 @ '
                                     '00:05:03].',
                                     'Hunt for a 0% escalator, since a 16 cents a kilowatt-hour deal '
                                     'against 18 cents flips negative by year 15 when the contract rises '
                                     '3% per year and the utility rises only 2% [Solar Insure — '
                                     'IzrGXQ4W_h0 @ 00:06:02].',
                                     'Stack the subscription against a separate supply contract: EV '
                                     'Outdoors runs an alternative energy provider generation line '
                                     'alongside community solar that targets 90% of usage for maximum '
                                     'savings [EV Outdoors | Electrified & Informed — xawgvYb-Coo @ '
                                     '00:04:54].']},
               'sop_steps': [{'step': 1,
                              'title': 'Confirm territory, program and virtual net metering before '
                                       'anything else',
                              'action': 'Verify the project sits in your named utility service territory '
                                        'and that credits can legally flow.',
                              'detail': 'Any residential or business customer can subscribe to a project '
                                        'located in their electric utility service territory, and all you '
                                        'need is an electricity bill plus an area with virtual net '
                                        'metering and an available program [Citizens Utility Board — '
                                        'TUM_VoYqHFs @ 00:01:50] [EnergySage — S7K0JTQV6NY @ 00:00:51].'},
                             {'step': 2,
                              'title': 'Pull 12 months of usage and let the provider size the share',
                              'action': 'Hand over historical usage so the subscription is sized to your '
                                        'actual consumption, not a guess.',
                              'detail': 'SUNation determines the percentage of energy your home will '
                                        'require based on your past 12 months usage, and Pivot reviews the '
                                        "company's historical electricity usage data to create a custom "
                                        'subscription plan and contract [SUNation Energy — dGwx_kbLKlM @ '
                                        '00:01:50] [Pivot Energy — RdJeU5gTPcU @ 00:02:52].'},
                             {'step': 3,
                              'title': 'Price the discount against your own derived rate and the escalator',
                              'action': 'Compare the quoted cents per kilowatt-hour and discount shape to '
                                        'the rate you computed off the bill.',
                              'detail': 'SUNation quotes 16 cents per kilowatt against a 20-cent derived '
                                        'cost for a $120.89 savings on that bill, while Solar Insure '
                                        'prefers a flat 10% discount because percentages move with the '
                                        'utility and stay positive [SUNation Energy — dGwx_kbLKlM @ '
                                        '00:01:12] [Solar Insure — IzrGXQ4W_h0 @ 00:05:32].'},
                             {'step': 4,
                              'title': 'Set the credit and invoice calendar, then watch the first two '
                                       'bills',
                              'action': 'Expect an enrollment lag, then reconcile the utility credit line '
                                        'against the subscription invoice.',
                              'detail': 'Enrollment can take up to three months for the utility to process '
                                        'and you will not be billed until after your first credit appears, '
                                        'while a farm under construction may need 6 to 9 months before '
                                        'generating and the first invoice lands within one to three '
                                        'billing cycles [EV Outdoors | Electrified & Informed — '
                                        'xawgvYb-Coo @ 00:02:36] [Nautilus Solar Energy — 3fhxki2OxQo @ '
                                        '00:01:21].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in the field is whether a subscription is the best deal '
                              'available to a household that actually has a usable roof. Solar Insure runs '
                              'the arithmetic head-on: an 8 kW system at a median residential price of '
                              'about $2.57 a watt lands at roughly $20,500, producing about 226,000 kWh '
                              'over a 25-year lifetime, which divides out to roughly 9.1 cents per kWh, '
                              'versus an average US residential rate around 18.2 cents per kWh that a 10% '
                              'community solar discount only pulls down to roughly 16.4 cents per kWh '
                              '[Solar Insure — IzrGXQ4W_h0 @ 00:02:52]. In one year that gap is about $175 '
                              'of savings from community solar against over $870 from owning the panels — '
                              'roughly five times more savings for the owner [Solar Insure — IzrGXQ4W_h0 @ '
                              '00:03:29]. Pivot Energy does not dispute the ownership advantage so much as '
                              'reframe the eligible audience, noting that without ownership in a project, '
                              'subscribers are not eligible for any local, state, or tax incentives, and '
                              'that NREL and the DOE estimate only 50% of rooftops for residential and '
                              'commercial buildings are suitable for solar arrays [Pivot Energy — '
                              'M-RB2dTfStA @ 00:01:45] [Pivot Energy — M-RB2dTfStA @ 00:02:58]. Matt '
                              'Ferrell lands in the middle, describing two models — ownership and '
                              'subscription — and conceding the subscription route does not offer as much '
                              'return on investment but carries no upfront costs or sign-up fees '
                              '[Undecided with Matt Ferrell — buv-EE6IYaM @ 00:03:00].',
                              'Savings-range claims diverge wildly by who is selling. Neighborhood Sun '
                              'advertises competitive, fixed, discounted rates offering at least a 10% '
                              'savings, and walks a Pepco example where $100.92 worth of electricity '
                              'becomes a $90.83 invoice, saving the subscriber $10.09 that month '
                              '[Neighborhood Sun — gkuiTczwcT4 @ 00:00:33] [Neighborhood Sun — gkuiTczwcT4 '
                              '@ 00:02:42]. Ampion puts the discount often between 10 and 15% depending on '
                              'where you live, stressing that programs differ by state and even utility '
                              'territory [Ampion Renewable Energy — H26bd8uAl3U @ 00:01:00]. Nautilus '
                              'stretches the band to anywhere between 5 and 25% off the solar generation '
                              '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:02:04], and Mikey Gomez pushes '
                              'the top of the market with up to 5 to 25% guaranteed savings off the entire '
                              'electric bill for up to 20 years [Mikey Gomez — DIQTlQm2lKw @ 00:00:16]. '
                              "Matt Ferrell's field survey of subscription programs is more conservative, "
                              'putting monthly savings on your bill between 5 and 15% [Undecided with Matt '
                              'Ferrell — buv-EE6IYaM @ 00:03:12], while Solar Insure cites EnergySage that '
                              'average savings run anywhere from about 5 to 20% based on the utility rates '
                              '[Solar Insure — IzrGXQ4W_h0 @ 00:02:26].',
                              'Contract structure is the third fault line, and the operators recommend '
                              'opposite instruments. Solar Insure prefers the percentage discount — a 10% '
                              'flat discount that moves up and down with the utility and always comes out '
                              'positive — and warns that a specific kilowatt-hour rate with an escalator '
                              'is where you can get into trouble: a 16 cents a kilowatt-hour deal against '
                              '18 cents a kilowatt-hour looks good, but if the contract escalates at 3% '
                              'per year while the utility only increases at 2%, by year 15 you are paying '
                              'more than you did with just the utility [Solar Insure — IzrGXQ4W_h0 @ '
                              '00:05:32] [Solar Insure — IzrGXQ4W_h0 @ 00:06:02]. Matt Ferrell catalogs '
                              'the full menu instead of picking one, listing utility rate discounts at a '
                              '10% discount versus what you pay now, escalating solar rate, flat per '
                              'kilowatt rate, fixed monthly fees, lease-to-own where payments stop after a '
                              'certain number of years, and partial or full upfront payments for a deeper '
                              'discounted rate [Undecided with Matt Ferrell — buv-EE6IYaM @ 00:08:43] '
                              '[Undecided with Matt Ferrell — buv-EE6IYaM @ 00:09:23]. On exit terms the '
                              'operators also split: Pivot says most programs allow you to cancel without '
                              'notice [Pivot Energy — ggS4Mm-E6xw @ 00:04:22], SUNation requires opting '
                              'out after one year with 60 days notice [SUNation Energy — dGwx_kbLKlM @ '
                              '00:02:10], and EV Outdoors reports common energy asks for 90 days notice to '
                              'cancel [EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:02:52].'],
               'table': {'caption': 'Competing subscription playbooks, discount structures, and exit terms '
                                    'as taught by each operator',
                         'headers': ['Playbook',
                                     'Discount / Rate Structure',
                                     'Term & Exit Terms',
                                     'Who It Fits',
                                     'Expert Source'],
                         'rows': [['Own the array outright instead of subscribing',
                                   'Roughly 9.1 cents per kWh from an 8 kW system',
                                   '25-year lifetime producing about 226,000 kWh',
                                   'Homeowners with good usable roof space and sunlight',
                                   '[Solar Insure — IzrGXQ4W_h0 @ 00:02:52]'],
                                  ['Flat percentage discount off the utility rate',
                                   'A 10% flat discount that tracks utility up and down',
                                   'Always comes out in the positive for the subscriber',
                                   'Subscribers who want protection from escalator math',
                                   '[Solar Insure — IzrGXQ4W_h0 @ 00:05:32]'],
                                  ['Fixed cents-per-kWh contract carrying an escalator',
                                   '16 cents a kilowatt-hour against 18 cents a kilowatt-hour',
                                   'At 3% per year escalation you lose by year 15',
                                   'Only where escalation sits comfortably under utility history',
                                   '[Solar Insure — IzrGXQ4W_h0 @ 00:06:02]'],
                                  ['Dual-bill credit resale at a fixed discount',
                                   'At least a 10% savings on competitive fixed rates',
                                   'Joining is free with no fees to cancel with notice',
                                   'Anyone who pays an electric bill in the territory',
                                   '[Neighborhood Sun — gkuiTczwcT4 @ 00:00:33]'],
                                  ['Territory-indexed discount that varies by utility',
                                   'Often between 10 and 15% depending on where you live',
                                   'No introductory rate or big hidden cancellation fees',
                                   'Subscribers in states with strict consumer protections',
                                   '[Ampion Renewable Energy — H26bd8uAl3U @ 00:01:00]'],
                                  ['Stack an alternative supplier on top of the subscription',
                                   '10% discount off the 9.525 cent standard offer service',
                                   'Supplier contract rate only good for one year',
                                   'Potomac Edison customers chasing maximum stacked savings',
                                   '[EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:04:33]']]},
               'key_metrics': [{'label': 'Owner-versus-subscriber first-year savings gap',
                                'metric': 'Owner-versus-subscriber first-year savings gap',
                                'value': 'about $175 vs. over $870',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Solar Insure's side-by-side of a 10% community solar discount "
                                           'against owning an 8 kW array',
                                'source': '[Solar Insure — IzrGXQ4W_h0 @ 00:03:29]'},
                               {'label': 'Subscription savings band seen across programs',
                                'metric': 'Subscription savings band seen across programs',
                                'value': 'between 5 and 15%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Matt Ferrell's survey of subscription-model monthly bill "
                                           'savings',
                                'source': '[Undecided with Matt Ferrell — buv-EE6IYaM @ 00:03:12]'},
                               {'label': 'Territory-dependent discount range',
                                'metric': 'Territory-dependent discount range',
                                'value': 'often between 10 and 15%',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Ampion bills subscribers for credits at a discount that '
                                           'differs by state and utility territory',
                                'source': '[Ampion Renewable Energy — H26bd8uAl3U @ 00:01:00]'},
                               {'label': 'Escalator crossover year on a 16-cent contract',
                                'metric': 'Escalator crossover year on a 16-cent contract',
                                'value': 'year 15',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Contract escalating 3% per year against a utility rising only '
                                           '2% per year',
                                'source': '[Solar Insure — IzrGXQ4W_h0 @ 00:06:02]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The most expensive firsthand trap reported is oversubscribing relative to '
                              "actual consumption. Maine's Public Advocate Bill Harwood told Maine Public "
                              'to take a look at your electric bill and make sure you will actually use '
                              'all of the electricity you are paying for, because if you are away from '
                              'your house for part of the year you could end up paying for a lot of solar '
                              'energy you do not actually use, pay the solar developer as if you used it, '
                              'and be worse off than if you had never signed up for the program [Maine '
                              'Public — 4lGsFUVJv3Q @ 00:02:27] [Maine Public — 4lGsFUVJv3Q @ 00:02:43]. '
                              'Sizing discipline is how operators pre-empt this: SUNation determines the '
                              'percentage of energy a home will require based on past 12 months usage '
                              '[SUNation Energy — dGwx_kbLKlM @ 00:01:50], Neighborhood Sun assigns a '
                              "share based on your past year's energy usage [Neighborhood Sun — "
                              'gkuiTczwcT4 @ 00:00:51], and EV Outdoors reports community solar targets '
                              '90% of normal usage and is never going to cover 100% of electricity usage '
                              'because that is not what it is designed for [EV Outdoors | Electrified & '
                              'Informed — xawgvYb-Coo @ 00:04:54]. Solar Insure adds the inverse failure: '
                              'signing up for a subscription only designed to cover 10% of your energy and '
                              'barely saving anything [Solar Insure — IzrGXQ4W_h0 @ 00:07:09].',
                              'The second bottleneck is the waiting period between signature and the first '
                              'credit — the solar gap. Pivot Energy names it directly, warning that '
                              'projects are often subscribed before they are constructed, that in some '
                              'cases it can take up to a year before subscribers see credits on their '
                              'energy bill, and that permitting and diligence precede construction, which '
                              'is often the quickest part of the development process [Pivot Energy — '
                              'M-RB2dTfStA @ 00:04:56] [Pivot Energy — M-RB2dTfStA @ 00:05:12]. Nautilus '
                              'quantifies it for farms still in the ground: most customers assigned to a '
                              'farm under construction may need to wait between 6 and 9 months before the '
                              'farm starts generating power, and once it does, the first Nautilus invoice '
                              'arrives within one to three billing cycles [Nautilus Solar Energy — '
                              '3fhxki2OxQo @ 00:01:21] [Nautilus Solar Energy — 3fhxki2OxQo @ 00:02:04]. '
                              'On the commercial side Pivot says it usually takes anywhere from 4 to 24 '
                              'months from first conversation to the subscription becoming active, with a '
                              'pre-contract period of between one and six months [Pivot Energy — '
                              'RdJeU5gTPcU @ 00:04:37] [Pivot Energy — RdJeU5gTPcU @ 00:02:09]. Robbie '
                              'Feinberg lived the delay: he signed up in April of 2023 and soon learned '
                              'his solar farm was not expected to go live for more than a year [Maine '
                              'Public — 4lGsFUVJv3Q @ 00:03:18].',
                              'Enrollment friction, credential handover, and program-level reversals round '
                              'out the trap list. Feinberg reports he had to give his username and his '
                              'password to the solar company, which felt very strange, and warns '
                              'subscribers to be prepared for complicated paperwork [Maine Public — '
                              '4lGsFUVJv3Q @ 00:03:01]. EV Outdoors notes enrollment can take up to three '
                              'months because the utility has to process the enrollment before credits '
                              'start appearing, and cancellation needs 90 days notice for the same '
                              'processing reason [EV Outdoors | Electrified & Informed — xawgvYb-Coo @ '
                              '00:02:36] [EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:02:52]. '
                              'Capacity is finite: Pivot illustrates a 1 MW or 1,000 kW project fitting '
                              '100 subscribers at 10 kW of usage each, after which one more business goes '
                              'on a waiting list [Pivot Energy — M-RB2dTfStA @ 00:03:42]. And the program '
                              'itself can move under you — Harwood has called for big changes, arguing '
                              "Maine's current structure gives big incentives to solar developers and "
                              'could lead to much higher electric bills, with only about 40,000 Maine '
                              'households estimated to have signed up so far [Maine Public — 4lGsFUVJv3Q @ '
                              '00:03:54] [Maine Public — 4lGsFUVJv3Q @ 00:03:37].'],
               'table': {'caption': 'Firsthand failure modes, measured delays, and the economics check '
                                    'each practitioner applies',
                         'headers': ['Failure Mode',
                                     'Measured Impact',
                                     'Economics Check Applied',
                                     'Expert Source'],
                         'rows': [['Oversubscribing beyond actual household consumption',
                                   'You pay the developer as if you used it',
                                   'Check your bill and confirm you will use all the power',
                                   '[Maine Public — 4lGsFUVJv3Q @ 00:02:43]'],
                                  ['Solar gap before any credit lands on the bill',
                                   'Can take up to a year to see credits',
                                   'Nobody pays anything until the system is energized',
                                   '[Pivot Energy — M-RB2dTfStA @ 00:04:56]'],
                                  ['Assignment to a farm still under construction',
                                   'Wait between 6 and 9 months for generation',
                                   'First invoice arrives within one to three billing cycles',
                                   '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]'],
                                  ['Undersized subscription that barely moves the bill',
                                   'Covers only 10% of your energy',
                                   'Confirm the actual size of the subscription before signing',
                                   '[Solar Insure — IzrGXQ4W_h0 @ 00:07:09]'],
                                  ['Utility enrollment and cancellation processing lag',
                                   'Up to three months to enroll, 90 days notice out',
                                   'No community solar bill until the first utility credit posts',
                                   '[EV Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:02:36]'],
                                  ['Project capacity fills and new demand is queued',
                                   '1 MW or 1,000 kW fits 100 subscribers at 10 kW',
                                   'Subscribe while allocation remains in your territory',
                                   '[Pivot Energy — M-RB2dTfStA @ 00:03:42]']]},
               'key_metrics': [{'label': 'Wait for a farm still under construction',
                                'metric': 'Wait for a farm still under construction',
                                'value': 'between 6 and 9 months',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Nautilus's stated expectation before an assigned farm starts "
                                           'generating power',
                                'source': '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]'},
                               {'label': 'Commercial signing-to-active subscription timeline',
                                'metric': 'Commercial signing-to-active subscription timeline',
                                'value': 'anywhere from 4 to 24 months',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Pivot Energy's span from first conversation to a live business "
                                           'subscription',
                                'source': '[Pivot Energy — RdJeU5gTPcU @ 00:04:37]'},
                               {'label': 'Maine household adoption to date',
                                'metric': 'Maine household adoption to date',
                                'value': 'about 40,000 households',
                                'confidence': 'attributed_practitioner_claim',
                                'context': "Maine Public's estimate of statewide community solar sign-ups "
                                           'amid legislative fighting',
                                'source': '[Maine Public — 4lGsFUVJv3Q @ 00:03:37]'}],
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Clear These Before You Let a Subscription Agreement Go Live',
                           'body': 'Every one of these gates was failed or flagged firsthand by a named '
                                   'operator, from credential handover to escalator math that flips '
                                   'negative by year 15 [Maine Public — 4lGsFUVJv3Q @ 00:03:01] [Solar '
                                   'Insure — IzrGXQ4W_h0 @ 00:06:02].',
                           'items': ['Pull your all-in rate by dividing the total utility bill by the '
                                     'kilowatt-hours used that month, and know whether net metering '
                                     'credits everything or only the supply portion [Solar Insure — '
                                     'IzrGXQ4W_h0 @ 00:04:48].',
                                     'Reject or heavily discount any escalator contract: 16 cents a '
                                     'kilowatt-hour against 18 cents looks good until a 3% annual '
                                     'escalator versus 2% utility growth puts you behind by year 15 [Solar '
                                     'Insure — IzrGXQ4W_h0 @ 00:06:02].',
                                     'Confirm the share is sized to real consumption using past 12 months '
                                     'usage, or you will pay the developer as if you used power you never '
                                     'consumed [SUNation Energy — dGwx_kbLKlM @ 00:01:50] [Maine Public — '
                                     '4lGsFUVJv3Q @ 00:02:43].',
                                     'Budget for the gap: up to a year before credits appear on a '
                                     'pre-construction project, and up to three months of utility '
                                     'enrollment processing before the first credit posts [Pivot Energy — '
                                     'M-RB2dTfStA @ 00:04:56] [EV Outdoors | Electrified & Informed — '
                                     'xawgvYb-Coo @ 00:02:36].']}}],
 'pull_quote': '"You will end up having to pay the solar developer as if you used it, but you will '
               'actually be worse off than if you had never signed up for the program." [Maine Public — '
               '4lGsFUVJv3Q @ 00:02:43]',
 'diagram_id': 'diag-01',
 'action_checklist': ['Compute your all-in rate by subtracting the basic service charge from total charges '
                      'and dividing by the kilowatt-hours in the billing cycle, the way a 20 cents per '
                      'kilowatt figure was derived from a PSE&G bill [SUNation Energy — dGwx_kbLKlM @ '
                      '00:00:56].',
                      'Demand the discount in writing as a flat percentage rather than a cents-per-kWh '
                      'rate with an escalator, since a 10% flat discount moves with the utility and stays '
                      'positive [Solar Insure — IzrGXQ4W_h0 @ 00:05:32].',
                      'Verify the credit mechanics on your own bill format: confirm the community solar '
                      'credit line and credited kilowatt-hours appear in the supply section before paying '
                      'any subscription invoice [Citizens Utility Board — TUM_VoYqHFs @ 00:00:35] [EV '
                      'Outdoors | Electrified & Informed — xawgvYb-Coo @ 00:06:24].',
                      'Ask the developer for the energization date and plan for a wait of between 6 and 9 '
                      'months on a farm under construction, with the first invoice landing within one to '
                      'three billing cycles [Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21] [Nautilus '
                      'Solar Energy — 3fhxki2OxQo @ 00:02:04].',
                      'Nail down exit mechanics up front: whether cancellation requires 60 days notice '
                      'after one year, 90 days notice, or no notice at all, plus whether the subscription '
                      'transfers when you move [SUNation Energy — dGwx_kbLKlM @ 00:02:10] [Pivot Energy — '
                      'ggS4Mm-E6xw @ 00:04:22]. [Undecided with Matt Ferrell — buv-EE6IYaM @ 00:08:43]',
                      "Vet the developer's track record in your state, read the fine print of the "
                      'contract, and get help with language you do not understand before committing [Maine '
                      'Public — 4lGsFUVJv3Q @ 00:02:10].'],
 'statutory_citations': [{'title': 'Pivot Energy - How Billing Works for Community Solar (Shared Solar) '
                                   '[00:03:03]',
                          'url': 'https://www.youtube.com/watch?v=BNajX6dIBWw&t=183s',
                          'relevance': 'Primary practitioner testimony on the two-bill community solar '
                                       'structure, sizing a subscription to offset a $100 average electric '
                                       'bill, and the 10 percent discount on utility bill credits.'},
                         {'title': 'Neighborhood Sun - Community Solar 101 with Neighborhood Sun - Utility '
                                   'Territories with Dual Billing [00:01:55]',
                          'url': 'https://www.youtube.com/watch?v=gkuiTczwcT4&t=115s',
                          'relevance': 'Primary practitioner testimony on virtual net-metering solar '
                                       'credits applied to a Pepco bill and the Neighborhood Sun invoice '
                                       'math of $90.83 for $100.92 of electricity.'},
                         {'title': 'Solar Insure - Is Community Solar Worth It? The Real Math Behind the '
                                   'Savings [00:06:02]',
                          'url': 'https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=362s',
                          'relevance': 'Primary practitioner testimony on escalator traps where a 16 cents '
                                       'per kWh contract rising 3% per year overtakes an 18 cents per kWh '
                                       'utility rising 2% by year 15.'},
                         {'title': 'EV Outdoors | Electrified & Informed - Community Solar Clearly '
                                   'Explained - Save Money On Electricity [00:04:54]',
                          'url': 'https://www.youtube.com/watch?v=xawgvYb-Coo&t=294s',
                          'relevance': 'Primary practitioner testimony on stacking a separate competitive '
                                       'generation supplier with a Potomac Edison community solar credit '
                                       'targeting 90 percent of normal usage in Maryland.'}],
 'source_citations': [{'video_id': 'dGwx_kbLKlM',
                       'timestamp_seconds': 72,
                       'text': 'The cost per kilowatt is 20 cents; with SUNation community solar the cost '
                               'would be 16 cents per kilowatt, and for this bill there would be a savings '
                               'of 120 dollars and 89 cents.',
                       'timestamp': 72,
                       'timestamp_label': '[00:01:12]',
                       'url': 'https://www.youtube.com/watch?v=dGwx_kbLKlM&t=72s',
                       'markdown': '[00:01:12](https://www.youtube.com/watch?v=dGwx_kbLKlM&t=72s)',
                       'channel': 'SUNation Energy',
                       'author': 'SUNation Energy',
                       'title': 'How Does Community Solar Work? Answers from SUNation Energy | Solar '
                                'Energy Subscriptions | New York',
                       'tip': 'The cost per kilowatt is 20 cents; with SUNation community solar the cost '
                              'would be 16 cents per kilowatt, and for this bill there would be a savings '
                              'of 120 dollars and 89 cents.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'dGwx_kbLKlM',
                       'timestamp_seconds': 130,
                       'text': 'SUNation will be able to determine the percentage of energy that your home '
                               'will require based on your past 12 months usage; there are no upfront '
                               'charges and you can opt out after one year with 60 days notice.',
                       'timestamp': 130,
                       'timestamp_label': '[00:02:10]',
                       'url': 'https://www.youtube.com/watch?v=dGwx_kbLKlM&t=130s',
                       'markdown': '[00:02:10](https://www.youtube.com/watch?v=dGwx_kbLKlM&t=130s)',
                       'channel': 'SUNation Energy',
                       'author': 'SUNation Energy',
                       'title': 'How Does Community Solar Work? Answers from SUNation Energy | Solar '
                                'Energy Subscriptions | New York',
                       'tip': 'SUNation will be able to determine the percentage of energy that your home '
                              'will require based on your past 12 months usage; there are no upfront '
                              'charges and you can opt out after one year with 60 days notice.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'S7K0JTQV6NY',
                       'timestamp_seconds': 84,
                       'text': 'Say you have a $120 per month bill and you subscribe to $100 worth of '
                               'electricity from a community solar project with a 10% discount; each month '
                               "you'll pay $90 to the community solar provider and they'll cover $100 "
                               'worth of your electricity bill.',
                       'timestamp': 84,
                       'timestamp_label': '[00:01:24]',
                       'url': 'https://www.youtube.com/watch?v=S7K0JTQV6NY&t=84s',
                       'markdown': '[00:01:24](https://www.youtube.com/watch?v=S7K0JTQV6NY&t=84s)',
                       'channel': 'EnergySage',
                       'author': 'EnergySage',
                       'title': 'How Does Community Solar Work?',
                       'tip': 'Say you have a $120 per month bill and you subscribe to $100 worth of '
                              'electricity from a community solar project with a 10% discount; each month '
                              "you'll pay $90 to the community solar provider and they'll cover $100 worth "
                              'of your electricity bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'S7K0JTQV6NY',
                       'timestamp_seconds': 51,
                       'text': 'To participate in community solar, all you need is an electricity bill and '
                               'to live in an area with virtual net metering and available community solar '
                               'program.',
                       'timestamp': 51,
                       'timestamp_label': '[00:00:51]',
                       'url': 'https://www.youtube.com/watch?v=S7K0JTQV6NY&t=51s',
                       'markdown': '[00:00:51](https://www.youtube.com/watch?v=S7K0JTQV6NY&t=51s)',
                       'channel': 'EnergySage',
                       'author': 'EnergySage',
                       'title': 'How Does Community Solar Work?',
                       'tip': 'To participate in community solar, all you need is an electricity bill and '
                              'to live in an area with virtual net metering and available community solar '
                              'program.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'RdJeU5gTPcU',
                       'timestamp_seconds': 129,
                       'text': 'The first step to subscribing to community solar with Pivot is what we '
                               "call the pre-contract period, and depending on your business's knowledge "
                               'and how many stakeholders you have, this phase usually takes between one '
                               'and six months.',
                       'timestamp': 129,
                       'timestamp_label': '[00:02:09]',
                       'url': 'https://www.youtube.com/watch?v=RdJeU5gTPcU&t=129s',
                       'markdown': '[00:02:09](https://www.youtube.com/watch?v=RdJeU5gTPcU&t=129s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Community Solar Subscriptions for Businesses: What to Expect, Timeline, '
                                'and More',
                       'tip': 'The first step to subscribing to community solar with Pivot is what we call '
                              "the pre-contract period, and depending on your business's knowledge and how "
                              'many stakeholders you have, this phase usually takes between one and six '
                              'months.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'RdJeU5gTPcU',
                       'timestamp_seconds': 277,
                       'text': 'It usually takes anywhere from 4 to 24 months from your first conversation '
                               'with us to your subscription becoming active.',
                       'timestamp': 277,
                       'timestamp_label': '[00:04:37]',
                       'url': 'https://www.youtube.com/watch?v=RdJeU5gTPcU&t=277s',
                       'markdown': '[00:04:37](https://www.youtube.com/watch?v=RdJeU5gTPcU&t=277s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Community Solar Subscriptions for Businesses: What to Expect, Timeline, '
                                'and More',
                       'tip': 'It usually takes anywhere from 4 to 24 months from your first conversation '
                              'with us to your subscription becoming active.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ggS4Mm-E6xw',
                       'timestamp_seconds': 83,
                       'text': 'Currently there are 22 states and Washington D.C. that have policies '
                               'supporting community solar.',
                       'timestamp': 83,
                       'timestamp_label': '[00:01:23]',
                       'url': 'https://www.youtube.com/watch?v=ggS4Mm-E6xw&t=83s',
                       'markdown': '[00:01:23](https://www.youtube.com/watch?v=ggS4Mm-E6xw&t=83s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Community Solar, Explained: Who Benefits from Community Solar?',
                       'tip': 'Currently there are 22 states and Washington D.C. that have policies '
                              'supporting community solar.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'ggS4Mm-E6xw',
                       'timestamp_seconds': 149,
                       'text': 'You, the subscriber, will receive solar credits from the utility for the '
                               'energy that is produced from the offset solar array, and since the cost of '
                               'a community solar subscription is generally lower than the amount credited '
                               'from the utility, it lowers your overall utility bill.',
                       'timestamp': 149,
                       'timestamp_label': '[00:02:29]',
                       'url': 'https://www.youtube.com/watch?v=ggS4Mm-E6xw&t=149s',
                       'markdown': '[00:02:29](https://www.youtube.com/watch?v=ggS4Mm-E6xw&t=149s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Community Solar, Explained: Who Benefits from Community Solar?',
                       'tip': 'You, the subscriber, will receive solar credits from the utility for the '
                              'energy that is produced from the offset solar array, and since the cost of '
                              'a community solar subscription is generally lower than the amount credited '
                              'from the utility, it lowers your overall utility bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '4lGsFUVJv3Q',
                       'timestamp_seconds': 113,
                       'text': 'Many companies are now offering community solar subscriptions touting 10 '
                               'or 15% savings on your energy bill.',
                       'timestamp': 113,
                       'timestamp_label': '[00:01:53]',
                       'url': 'https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=113s',
                       'markdown': '[00:01:53](https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=113s)',
                       'channel': 'Maine Public',
                       'author': 'Maine Public',
                       'title': 'What is community solar? | Maine Explained',
                       'tip': 'Many companies are now offering community solar subscriptions touting 10 or '
                              '15% savings on your energy bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '4lGsFUVJv3Q',
                       'timestamp_seconds': 163,
                       'text': "You could end up paying for a lot of solar energy that you don't actually "
                               'use, and you will end up having to pay the solar developer as if you used '
                               'it, but you will actually be worse off than if you had never signed up for '
                               'the program.',
                       'timestamp': 163,
                       'timestamp_label': '[00:02:43]',
                       'url': 'https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=163s',
                       'markdown': '[00:02:43](https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=163s)',
                       'channel': 'Maine Public',
                       'author': 'Maine Public',
                       'title': 'What is community solar? | Maine Explained',
                       'tip': "You could end up paying for a lot of solar energy that you don't actually "
                              'use, and you will end up having to pay the solar developer as if you used '
                              'it, but you will actually be worse off than if you had never signed up for '
                              'the program.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '4lGsFUVJv3Q',
                       'timestamp_seconds': 198,
                       'text': "I signed up in April of 2023 and I soon learned that my solar farm wasn't "
                               'expected to go live for more than a year.',
                       'timestamp': 198,
                       'timestamp_label': '[00:03:18]',
                       'url': 'https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=198s',
                       'markdown': '[00:03:18](https://www.youtube.com/watch?v=4lGsFUVJv3Q&t=198s)',
                       'channel': 'Maine Public',
                       'author': 'Maine Public',
                       'title': 'What is community solar? | Maine Explained',
                       'tip': "I signed up in April of 2023 and I soon learned that my solar farm wasn't "
                              'expected to go live for more than a year.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'DIQTlQm2lKw',
                       'timestamp_seconds': 170,
                       'text': 'Think Energy pays a $60 to $120 bonus on every homeowner that you '
                               'personally help subscribe to a community solar farm; these bonuses are '
                               'paid weekly, half of that bonus is paid up front and the other half is '
                               'paid once the homeowner becomes active on the community solar farm as it '
                               'goes live.',
                       'timestamp': 170,
                       'timestamp_label': '[00:02:50]',
                       'url': 'https://www.youtube.com/watch?v=DIQTlQm2lKw&t=170s',
                       'markdown': '[00:02:50](https://www.youtube.com/watch?v=DIQTlQm2lKw&t=170s)',
                       'channel': 'Mikey Gomez',
                       'author': 'Mikey Gomez',
                       'title': 'What is Community Solar? “Solar Farm” Think+ Short Business Overview',
                       'tip': 'Think Energy pays a $60 to $120 bonus on every homeowner that you '
                              'personally help subscribe to a community solar farm; these bonuses are paid '
                              'weekly, half of that bonus is paid up front and the other half is paid once '
                              'the homeowner becomes active on the community solar farm as it goes live.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'DIQTlQm2lKw',
                       'timestamp_seconds': 192,
                       'text': 'In Illinois, if you personally help 20 homeowners subscribe to a community '
                               "solar farm, you'll get paid $60 per subscriber; that's $1,200.",
                       'timestamp': 192,
                       'timestamp_label': '[00:03:12]',
                       'url': 'https://www.youtube.com/watch?v=DIQTlQm2lKw&t=192s',
                       'markdown': '[00:03:12](https://www.youtube.com/watch?v=DIQTlQm2lKw&t=192s)',
                       'channel': 'Mikey Gomez',
                       'author': 'Mikey Gomez',
                       'title': 'What is Community Solar? “Solar Farm” Think+ Short Business Overview',
                       'tip': 'In Illinois, if you personally help 20 homeowners subscribe to a community '
                              "solar farm, you'll get paid $60 per subscriber; that's $1,200.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'M-RB2dTfStA',
                       'timestamp_seconds': 296,
                       'text': "Community solar projects are often subscribed before they're constructed, "
                               'and in some cases it can take up to a year before subscribers start to see '
                               'credits on their energy bill.',
                       'timestamp': 296,
                       'timestamp_label': '[00:04:56]',
                       'url': 'https://www.youtube.com/watch?v=M-RB2dTfStA&t=296s',
                       'markdown': '[00:04:56](https://www.youtube.com/watch?v=M-RB2dTfStA&t=296s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Pros and Cons of Community Solar (AKA Shared Solar) | Do you SAVE money?',
                       'tip': "Community solar projects are often subscribed before they're constructed, "
                              'and in some cases it can take up to a year before subscribers start to see '
                              'credits on their energy bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'M-RB2dTfStA',
                       'timestamp_seconds': 193,
                       'text': 'The second con is limited availability; currently there are 20 states with '
                               'community solar legislation, and that number is growing.',
                       'timestamp': 193,
                       'timestamp_label': '[00:03:13]',
                       'url': 'https://www.youtube.com/watch?v=M-RB2dTfStA&t=193s',
                       'markdown': '[00:03:13](https://www.youtube.com/watch?v=M-RB2dTfStA&t=193s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'Pros and Cons of Community Solar (AKA Shared Solar) | Do you SAVE money?',
                       'tip': 'The second con is limited availability; currently there are 20 states with '
                              'community solar legislation, and that number is growing.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'gkuiTczwcT4',
                       'timestamp_seconds': 162,
                       'text': "In this case it's a 10% savings, resulting in a payment of $90.83 for "
                               '$100.92 worth of electricity, saving the subscriber $10.09 that month.',
                       'timestamp': 162,
                       'timestamp_label': '[00:02:42]',
                       'url': 'https://www.youtube.com/watch?v=gkuiTczwcT4&t=162s',
                       'markdown': '[00:02:42](https://www.youtube.com/watch?v=gkuiTczwcT4&t=162s)',
                       'channel': 'Neighborhood Sun',
                       'author': 'Neighborhood Sun',
                       'title': 'Community Solar 101 with Neighborhood Sun - Utility Territories with Dual '
                                'Billing',
                       'tip': "In this case it's a 10% savings, resulting in a payment of $90.83 for "
                              '$100.92 worth of electricity, saving the subscriber $10.09 that month.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'gkuiTczwcT4',
                       'timestamp_seconds': 132,
                       'text': 'Notice the community solar credit is applied directly to the balance on '
                               'your bill, reducing the amount you owe to Pepco.',
                       'timestamp': 132,
                       'timestamp_label': '[00:02:12]',
                       'url': 'https://www.youtube.com/watch?v=gkuiTczwcT4&t=132s',
                       'markdown': '[00:02:12](https://www.youtube.com/watch?v=gkuiTczwcT4&t=132s)',
                       'channel': 'Neighborhood Sun',
                       'author': 'Neighborhood Sun',
                       'title': 'Community Solar 101 with Neighborhood Sun - Utility Territories with Dual '
                                'Billing',
                       'tip': 'Notice the community solar credit is applied directly to the balance on '
                              'your bill, reducing the amount you owe to Pepco.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'buv-EE6IYaM',
                       'timestamp_seconds': 192,
                       'text': 'You typically have to live within a certain zone of a solar farm to sign '
                               "up, and you'll see monthly savings on your bill between 5 and 15%.",
                       'timestamp': 192,
                       'timestamp_label': '[00:03:12]',
                       'url': 'https://www.youtube.com/watch?v=buv-EE6IYaM&t=192s',
                       'markdown': '[00:03:12](https://www.youtube.com/watch?v=buv-EE6IYaM&t=192s)',
                       'channel': 'Undecided with Matt Ferrell',
                       'author': 'Undecided with Matt Ferrell',
                       'title': 'Get Solar Energy Without Solar Panels On Your Home - Community Solar '
                                'Explained',
                       'tip': 'You typically have to live within a certain zone of a solar farm to sign '
                              "up, and you'll see monthly savings on your bill between 5 and 15%.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'buv-EE6IYaM',
                       'timestamp_seconds': 512,
                       'text': "Many of the programs I've seen don't have early termination fees, but they "
                               'just require 90 days notice.',
                       'timestamp': 512,
                       'timestamp_label': '[00:08:32]',
                       'url': 'https://www.youtube.com/watch?v=buv-EE6IYaM&t=512s',
                       'markdown': '[00:08:32](https://www.youtube.com/watch?v=buv-EE6IYaM&t=512s)',
                       'channel': 'Undecided with Matt Ferrell',
                       'author': 'Undecided with Matt Ferrell',
                       'title': 'Get Solar Energy Without Solar Panels On Your Home - Community Solar '
                                'Explained',
                       'tip': "Many of the programs I've seen don't have early termination fees, but they "
                              'just require 90 days notice.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '3fhxki2OxQo',
                       'timestamp_seconds': 81,
                       'text': 'Most customers assigned to a farm under construction may need to wait '
                               'between 6 and 9 months before the farm starts generating power.',
                       'timestamp': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=3fhxki2OxQo&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=3fhxki2OxQo&t=81s)',
                       'channel': 'Nautilus Solar Energy',
                       'author': 'Nautilus Solar Energy',
                       'title': 'When Will You Start Saving with Community Solar?',
                       'tip': 'Most customers assigned to a farm under construction may need to wait '
                              'between 6 and 9 months before the farm starts generating power.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': '3fhxki2OxQo',
                       'timestamp_seconds': 124,
                       'text': 'Once your solar farm starts generating power, you should receive your '
                               'first Nautilus invoice within one to three billing cycles, and you start '
                               'receiving monthly discounts on your solar generation anywhere between 5 '
                               'and 25% off.',
                       'timestamp': 124,
                       'timestamp_label': '[00:02:04]',
                       'url': 'https://www.youtube.com/watch?v=3fhxki2OxQo&t=124s',
                       'markdown': '[00:02:04](https://www.youtube.com/watch?v=3fhxki2OxQo&t=124s)',
                       'channel': 'Nautilus Solar Energy',
                       'author': 'Nautilus Solar Energy',
                       'title': 'When Will You Start Saving with Community Solar?',
                       'tip': 'Once your solar farm starts generating power, you should receive your first '
                              'Nautilus invoice within one to three billing cycles, and you start '
                              'receiving monthly discounts on your solar generation anywhere between 5 and '
                              '25% off.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'IzrGXQ4W_h0',
                       'timestamp_seconds': 81,
                       'text': 'Your bill gets lowered by $50 with the utility virtually net metering that '
                               'to you, but then the community solar company charges you based on a '
                               "discount from the utility rate, so let's say they gave you a 10% discount; "
                               "that means they're going to charge you $45.",
                       'timestamp': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=81s)',
                       'channel': 'Solar Insure',
                       'author': 'Solar Insure',
                       'title': 'Is Community Solar Worth It? The Real Math Behind the Savings',
                       'tip': 'Your bill gets lowered by $50 with the utility virtually net metering that '
                              'to you, but then the community solar company charges you based on a '
                              "discount from the utility rate, so let's say they gave you a 10% discount; "
                              "that means they're going to charge you $45.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'IzrGXQ4W_h0',
                       'timestamp_seconds': 362,
                       'text': "Let's say you have your community solar agreement that is 16 cents a "
                               'kilowatt-hour compared to 18 cents a kilowatt-hour; but if your contract '
                               'increases at 3% per year and the utility only increases at 2%, by year 15 '
                               "you're actually paying more than you did with just the utility.",
                       'timestamp': 362,
                       'timestamp_label': '[00:06:02]',
                       'url': 'https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=362s',
                       'markdown': '[00:06:02](https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=362s)',
                       'channel': 'Solar Insure',
                       'author': 'Solar Insure',
                       'title': 'Is Community Solar Worth It? The Real Math Behind the Savings',
                       'tip': "Let's say you have your community solar agreement that is 16 cents a "
                              'kilowatt-hour compared to 18 cents a kilowatt-hour; but if your contract '
                              'increases at 3% per year and the utility only increases at 2%, by year 15 '
                              "you're actually paying more than you did with just the utility.",
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'IzrGXQ4W_h0',
                       'timestamp_seconds': 303,
                       'text': 'You need to go find out what your electric rate is, and you can do this by '
                               'taking your total utility bill and dividing it by the kilowatt-hours you '
                               'used for that month.',
                       'timestamp': 303,
                       'timestamp_label': '[00:05:03]',
                       'url': 'https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=303s',
                       'markdown': '[00:05:03](https://www.youtube.com/watch?v=IzrGXQ4W_h0&t=303s)',
                       'channel': 'Solar Insure',
                       'author': 'Solar Insure',
                       'title': 'Is Community Solar Worth It? The Real Math Behind the Savings',
                       'tip': 'You need to go find out what your electric rate is, and you can do this by '
                              'taking your total utility bill and dividing it by the kilowatt-hours you '
                              'used for that month.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'H26bd8uAl3U',
                       'timestamp_seconds': 60,
                       'text': 'With community solar, your share of the solar farm is translated to '
                               'credits on your utility bill that reduce your power generation charges, '
                               'and Ampion bills you for those credits at a discount, often between 10 and '
                               '15% depending on where you live.',
                       'timestamp': 60,
                       'timestamp_label': '[00:01:00]',
                       'url': 'https://www.youtube.com/watch?v=H26bd8uAl3U&t=60s',
                       'markdown': '[00:01:00](https://www.youtube.com/watch?v=H26bd8uAl3U&t=60s)',
                       'channel': 'Ampion Renewable Energy',
                       'author': 'Ampion Renewable Energy',
                       'title': 'What is Community Solar? - Ampion Renewable Energy',
                       'tip': 'With community solar, your share of the solar farm is translated to credits '
                              'on your utility bill that reduce your power generation charges, and Ampion '
                              'bills you for those credits at a discount, often between 10 and 15% '
                              'depending on where you live.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'TUM_VoYqHFs',
                       'timestamp_seconds': 35,
                       'text': "Let's imagine that your home used 1,000 kilowatt hours of electricity in a "
                               'month and your community solar share produced 800 kilowatt hours in that '
                               'same month; your utility bill would be credited for that 800 kilowatt '
                               'hours in the supply section of the bill.',
                       'timestamp': 35,
                       'timestamp_label': '[00:00:35]',
                       'url': 'https://www.youtube.com/watch?v=TUM_VoYqHFs&t=35s',
                       'markdown': '[00:00:35](https://www.youtube.com/watch?v=TUM_VoYqHFs&t=35s)',
                       'channel': 'Citizens Utility Board',
                       'author': 'Citizens Utility Board',
                       'title': 'What is Community Solar? (Illinois)',
                       'tip': "Let's imagine that your home used 1,000 kilowatt hours of electricity in a "
                              'month and your community solar share produced 800 kilowatt hours in that '
                              'same month; your utility bill would be credited for that 800 kilowatt hours '
                              'in the supply section of the bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'TUM_VoYqHFs',
                       'timestamp_seconds': 57,
                       'text': "On that month's bill you would only need to pay for the remaining 200 "
                               'kilowatt hours of electricity that you used along with the delivery and '
                               'taxes and fees sections.',
                       'timestamp': 57,
                       'timestamp_label': '[00:00:57]',
                       'url': 'https://www.youtube.com/watch?v=TUM_VoYqHFs&t=57s',
                       'markdown': '[00:00:57](https://www.youtube.com/watch?v=TUM_VoYqHFs&t=57s)',
                       'channel': 'Citizens Utility Board',
                       'author': 'Citizens Utility Board',
                       'title': 'What is Community Solar? (Illinois)',
                       'tip': "On that month's bill you would only need to pay for the remaining 200 "
                              'kilowatt hours of electricity that you used along with the delivery and '
                              'taxes and fees sections.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'BNajX6dIBWw',
                       'timestamp_seconds': 183,
                       'text': 'If your average electric bill is a hundred dollars we aim to size your '
                               'subscription to offset that hundred dollars; you then would receive a '
                               'second invoice for ninety percent of those credits or ninety dollars and '
                               "you save ten percent of the credits each month, that's 120 bucks back in "
                               'your pocket each year.',
                       'timestamp': 183,
                       'timestamp_label': '[00:03:03]',
                       'url': 'https://www.youtube.com/watch?v=BNajX6dIBWw&t=183s',
                       'markdown': '[00:03:03](https://www.youtube.com/watch?v=BNajX6dIBWw&t=183s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'How Billing Works for Community Solar (Shared Solar)',
                       'tip': 'If your average electric bill is a hundred dollars we aim to size your '
                              'subscription to offset that hundred dollars; you then would receive a '
                              'second invoice for ninety percent of those credits or ninety dollars and '
                              "you save ten percent of the credits each month, that's 120 bucks back in "
                              'your pocket each year.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'BNajX6dIBWw',
                       'timestamp_seconds': 210,
                       'text': 'In some markets like New York, utilities are moving toward a one bill '
                               'system called utility consolidated billing, so a subscriber would simply '
                               'see their credits and net savings all in the same place.',
                       'timestamp': 210,
                       'timestamp_label': '[00:03:30]',
                       'url': 'https://www.youtube.com/watch?v=BNajX6dIBWw&t=210s',
                       'markdown': '[00:03:30](https://www.youtube.com/watch?v=BNajX6dIBWw&t=210s)',
                       'channel': 'Pivot Energy',
                       'author': 'Pivot Energy',
                       'title': 'How Billing Works for Community Solar (Shared Solar)',
                       'tip': 'In some markets like New York, utilities are moving toward a one bill '
                              'system called utility consolidated billing, so a subscriber would simply '
                              'see their credits and net savings all in the same place.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'Q5hM33CXyMo',
                       'timestamp_seconds': 64,
                       'text': "Let's say your credits were worth $100; if your discount is 20%, you'll "
                               'pay just $80 for them.',
                       'timestamp': 64,
                       'timestamp_label': '[00:01:04]',
                       'url': 'https://www.youtube.com/watch?v=Q5hM33CXyMo&t=64s',
                       'markdown': '[00:01:04](https://www.youtube.com/watch?v=Q5hM33CXyMo&t=64s)',
                       'channel': 'The Solar Soldier',
                       'author': 'The Solar Soldier',
                       'title': 'How Dual Billing Works with Community Solar (Explained Simply)',
                       'tip': "Let's say your credits were worth $100; if your discount is 20%, you'll pay "
                              'just $80 for them.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'xawgvYb-Coo',
                       'timestamp_seconds': 36,
                       'text': 'Here in Maryland our electricity rate just went up by about 30%; it went '
                               'from somewhere in the range of 6 cents per kilowatt hour up to 9 cents, so '
                               'about a 33% increase in the course of one year.',
                       'timestamp': 36,
                       'timestamp_label': '[00:00:36]',
                       'url': 'https://www.youtube.com/watch?v=xawgvYb-Coo&t=36s',
                       'markdown': '[00:00:36](https://www.youtube.com/watch?v=xawgvYb-Coo&t=36s)',
                       'channel': 'EV Outdoors | Electrified & Informed',
                       'author': 'EV Outdoors | Electrified & Informed',
                       'title': 'Community Solar Clearly Explained - Save Money On Electricity',
                       'tip': 'Here in Maryland our electricity rate just went up by about 30%; it went '
                              'from somewhere in the range of 6 cents per kilowatt hour up to 9 cents, so '
                              'about a 33% increase in the course of one year.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'xawgvYb-Coo',
                       'timestamp_seconds': 156,
                       'text': 'From the time that you sign up for Common Energy it can take up to three '
                               'months because your utility company has to process your enrollment, and '
                               'you will not be billed for community solar until after you receive your '
                               'first credit on your regular utility bill.',
                       'timestamp': 156,
                       'timestamp_label': '[00:02:36]',
                       'url': 'https://www.youtube.com/watch?v=xawgvYb-Coo&t=156s',
                       'markdown': '[00:02:36](https://www.youtube.com/watch?v=xawgvYb-Coo&t=156s)',
                       'channel': 'EV Outdoors | Electrified & Informed',
                       'author': 'EV Outdoors | Electrified & Informed',
                       'title': 'Community Solar Clearly Explained - Save Money On Electricity',
                       'tip': 'From the time that you sign up for Common Energy it can take up to three '
                              'months because your utility company has to process your enrollment, and you '
                              'will not be billed for community solar until after you receive your first '
                              'credit on your regular utility bill.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'},
                      {'video_id': 'xawgvYb-Coo',
                       'timestamp_seconds': 294,
                       'text': 'Community solar targets 90% of your normal usage, so the community solar '
                               "is never going to cover 100% of your electricity usage; that's not what "
                               "it's designed for, but they aim for 90% of it.",
                       'timestamp': 294,
                       'timestamp_label': '[00:04:54]',
                       'url': 'https://www.youtube.com/watch?v=xawgvYb-Coo&t=294s',
                       'markdown': '[00:04:54](https://www.youtube.com/watch?v=xawgvYb-Coo&t=294s)',
                       'channel': 'EV Outdoors | Electrified & Informed',
                       'author': 'EV Outdoors | Electrified & Informed',
                       'title': 'Community Solar Clearly Explained - Save Money On Electricity',
                       'tip': 'Community solar targets 90% of your normal usage, so the community solar is '
                              "never going to cover 100% of your electricity usage; that's not what it's "
                              'designed for, but they aim for 90% of it.',
                       'source_type': 'video_pro_tip',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony.'}]}
