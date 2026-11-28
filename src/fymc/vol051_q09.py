from __future__ import annotations

CHAPTER_9 = {'id': 'Q9',
 'chapter_id': 'Q9',
 'chapter_number': 9,
 'question_number': 9,
 'slug': 'lead-flow-ping-post-distributing-loan-inquiries-to-buyers',
 'question_prompt': 'How do I buy and sell loan inquiries in real time with ping post, and what are the '
                    'unit economics of the loan the lead ends up in?',
 'kicker': 'Q9 / THE BIG MONEY PLAYBOOKS',
 'title': 'Lead Flow and Ping Post: Distributing Loan Inquiries to Buyers',
 'subtitle': 'How ping post works and how it differs from direct post, building ping-post delivery methods '
             'and mapping buyers to publishers in a ping tree, buyer setups against live API specs, lead '
             'types and posting specs, auto finance ping-post distribution, scaling lead flow, criticisms '
             'of ping post in lead gen, pay-per-lead affiliate business models and commissions per lead '
             'form, affiliate programs for loan brokers, how top lead-gen affiliates operate, and the '
             'economics of subprime auto and payday loan books the leads feed',
 'layout_template': 'tool_resource_directory',
 'reading_time_minutes': 15,
 'executive_summary': 'Practitioners running loan-inquiry distribution agree on one architecture: send a '
                      'stripped snippet to many buyers at once, let their algorithms bid, then post the '
                      'full record only to the winner. Elevarus strips phone, email, and all personal '
                      'identifying data, sending credit score alone, and sells to the highest of three '
                      'bids at 32, 33, and 34 dollars. boberdoo teaches the same auction with margin '
                      'stacking, where an $11 buyer price nets a $1 margin after vendor subtraction, and '
                      'warns that delivery responses above 10 seconds need a call to the buyer. PingTree '
                      'Systems and Databowl describe the rival ping tree, ordered highest price to lowest '
                      "with no auction. Databowl's Simon Delaney calls the whole practice an evil "
                      'comparison site that exploits data, and refuses to build it. [Elevarus — '
                      'QqQejBZzhD0 @ 00:01:26] [boberdoo.com — Ly-eMuw9cUw @ 00:35:28] [Databowl Ltd — '
                      'dT_sXWTtXCY @ 00:02:52]',
 'key_metrics': [{'label': 'Winning Ping Bid Spread Across Simultaneous Buyers',
                  'metric': 'Winning Ping Bid Spread Across Simultaneous Buyers',
                  'value': '32, 33 and 34 dollars from three buyers',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Elevarus walks the live auction: three buyers return bids simultaneously and '
                             'the lead goes to the highest bidder.',
                  'source': '[Elevarus — QqQejBZzhD0 @ 00:01:26]'},
                 {'label': 'Margin Captured On A Single Auctioned Auto Finance Lead',
                  'metric': 'Margin Captured On A Single Auctioned Auto Finance Lead',
                  'value': 'Sold for $11, cost $10, $1 margin',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'boberdoo recaps a worked auction: three buyers matched, margins taken out, '
                             'highest bidder presented and the lead sold to buyer 123.',
                  'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:35:28] [boberdoo.com — Ly-eMuw9cUw @ '
                            '00:34:32]'},
                 {'label': 'Maximum Acceptable Ping Response Time',
                  'metric': 'Maximum Acceptable Ping Response Time',
                  'value': 'Never in double digits higher than 10 seconds',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'boberdoo reads a delivery time of 62 as great and sets the escalation '
                             'threshold, noting one slow buyer blocks others from bidding.',
                  'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32]'},
                 {'label': 'Buyers Pinged Per Snippet In A Real-Time Auction',
                  'metric': 'Buyers Pinged Per Snippet In A Real-Time Auction',
                  'value': '10 different buyers',
                  'confidence': 'attributed_practitioner_claim',
                  'context': 'Simon Delaney describes the collector or broker sat in the middle blasting '
                             'postcode and name snippets out for bids.',
                  'source': '[Databowl Ltd — dT_sXWTtXCY @ 00:00:55]'}],
 'sections': [{'heading': 'Section 1: The Practitioner Consensus',
               'paragraphs': ['Every operator describes the same two-stage move, and they describe it '
                              'almost identically. Elevarus frames it bluntly: think of a ping post as two '
                              'separate things that occur when we send a lead, where stage one carries a '
                              'tiny bit of information such as the loan amount or the credit score and '
                              'explicitly carries no phone number, no email, and no personal identifying '
                              'information of the consumer [Elevarus — Bs0NnIfN98o @ 00:00:37] [Elevarus — '
                              'Bs0NnIfN98o @ 00:00:56]. ClickPoint Software says the same thing about its '
                              'LeadExec setup, sending a short ping with just the basics like zip code and '
                              'lead type and no contact info, with each buyer answering with a yes, a no, '
                              'or a bid, and the full lead posted only to the buyer who wins it '
                              '[ClickPoint Software — hrupNIcjBNo @ 00:00:00] [ClickPoint Software — '
                              "hrupNIcjBNo @ 00:00:18]. Databowl's Simon Delaney, who opposes the "
                              'practice, still confirms the mechanic unprompted: a lead generator or a '
                              'broker sat in the middle sends snippets of information of that lead to a '
                              'bunch of buyers, and whoever bids the most they get the lead, so it is like '
                              'a real-time auction [Databowl Ltd — dT_sXWTtXCY @ 00:00:55] [Databowl Ltd — '
                              'dT_sXWTtXCY @ 00:01:34]. The agreement is total on architecture even where '
                              'it is hostile on ethics.',
                              'The second consensus point is that the bid is machine-generated from the '
                              "buyer's own inventory position, not from a rate card. Elevarus says the "
                              'mortgage company runs algorithms that look at how much volume have they had '
                              'that day, what are their sales goals, and depending on that credit score '
                              'they decide both whether to accept the lead and how much they want to bid '
                              'on it [Elevarus — Bs0NnIfN98o @ 00:01:11]. In the companion walkthrough '
                              'Elevarus prices that logic out loud: a 780 score bids higher in a push '
                              'month, while a 590 credit score or 600 credit score might bid a lot less, '
                              'and when three buyers come back at 32, 33 and 34 the lead obviously goes to '
                              'the highest bidder [Elevarus — QqQejBZzhD0 @ 00:00:52] [Elevarus — '
                              'QqQejBZzhD0 @ 00:01:26]. Delaney describes buyer-side tech in the same '
                              'terms, saying buyers need technology to send bids back using algorithms on '
                              'economic demographics, whether the person has come in before, and age '
                              "[Databowl Ltd — dT_sXWTtXCY @ 00:07:52]. Jason Rudolph's PingPost.com "
                              'matching engine runs the identical criteria layer for life insurance '
                              'agents: state, zip code, gender, insurance amount, medical conditions, time '
                              'of day and more [Jason Rudolph — TEqnZzwHaws @ 00:01:21].',
                              'The third shared baseline is prerequisites, and here the operators converge '
                              "on specs, source tracking, and speed. boberdoo's workflow starts by handing "
                              'posting specs to lead sellers, pulled from settings into the API tab, where '
                              'the specs page shows what is required on ping versus required on post with '
                              'the required fields highlighted in red, and the integration tactic is '
                              'simply to grab the link at the top and send it to your vendors so they '
                              'never need a login [boberdoo.com — PHUtXf7MhKM @ 00:00:40] [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:03:19]. Source identity is the second prerequisite: '
                              'boberdoo calls src the main tracking variable, assigned by you under source '
                              'and vendor settings, and notes the value is never passed to your buyers so '
                              'they never see where your leads are coming from [boberdoo.com — Ly-eMuw9cUw '
                              '@ 00:12:04] [boberdoo.com — PHUtXf7MhKM @ 00:00:57]. Henry Melendy reduces '
                              'the same discipline to one sentence, saying it is all identified by a sub '
                              'ID, which is what lets an agency ramp up what works and kill what does not '
                              '[Henry Melendy — hxMJc67jjdw @ 00:02:31]. Speed is the third: PingPost.com '
                              'reports transmission to its distribution platform usually takes under one '
                              'second [Jason Rudolph — TEqnZzwHaws @ 00:00:59].'],
               'table': {'caption': 'Consensus architecture of a loan-inquiry ping post as taught by '
                                    'distribution operators [Elevarus — Bs0NnIfN98o @ 00:00:56] '
                                    '[ClickPoint Software — hrupNIcjBNo @ 00:00:18]',
                         'headers': ['Stage',
                                     'What Moves On The Wire',
                                     'Buyer Decision Made',
                                     'Expert Source'],
                         'rows': [['Stage one ping, minimal data snippet',
                                   'Loan amount or credit score only, no phone, no email, no personal '
                                   'identifying information',
                                   'Buyer accepts or declines and names a bid on that snippet',
                                   '[Elevarus — Bs0NnIfN98o @ 00:00:56]'],
                                  ['Stage one ping in a software platform',
                                   'Short ping with just the basics like zip code and lead type and no '
                                   'contact info',
                                   'Each buyer answers with a yes, a no, or a bid',
                                   '[ClickPoint Software — hrupNIcjBNo @ 00:00:00]'],
                                  ['Simultaneous multi-buyer auction',
                                   'Same packet sent out to multiple buyers simultaneously, bids returned '
                                   'as packets',
                                   'Three bids of 32, 33 and 34 resolve to the highest bidder',
                                   '[Elevarus — QqQejBZzhD0 @ 00:01:26]'],
                                  ['Required-on-ping fields in auto finance',
                                   'Zip code, monthly income and social security number travel on the ping',
                                   'Social security number doubles as the duplicate check against the '
                                   'buyer book',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:04:36]'],
                                  ['Ping response classification',
                                   'System returns matched, unmatched, or error back to the seller',
                                   'Matched returns a lead ID plus the price offer the seller can act on',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:07:32]'],
                                  ['Stage two post to the winner only',
                                   'Full lead body including contact data posted after the bid is won',
                                   'Winning buyer confirms accepted status, price and redirect handling',
                                   '[ClickPoint Software — hrupNIcjBNo @ 00:00:18]']]}},
              {'heading': 'Section 2: Exact Street Mechanics, Tools & Numbers',
               'paragraphs': ['The margin is manufactured in the subtraction layers, and boberdoo walks '
                              'the arithmetic live. Dynamic pricing and ping post usually go hand in hand, '
                              'and with return best price set to 1 the ping returns only the highest bid '
                              'minus your margin [boberdoo.com — Ly-eMuw9cUw @ 00:05:27] [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:05:45]. Under dynamic the lead cost is always going to be '
                              'zero, whereas a static flat rate example of $10 per lead marks every lead '
                              'at $10 cost [boberdoo.com — Ly-eMuw9cUw @ 00:15:20] [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:15:44]. Then the premium vendor margin fires after the '
                              'filter-set margin and can run positive or negative: a $10 bid less a $2 '
                              'filter set margin leaves $8, and a negative one pushes the offer to $7, '
                              'while a positive one lifts it to $9 so you can win the lead for your best '
                              'buyer when the seller is presenting better material [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:19:01] [boberdoo.com — Ly-eMuw9cUw @ 00:19:55]. A max best '
                              'price offer limit overrides the math entirely, returning 30 on a $50 bid '
                              'with a flat $2 margin [boberdoo.com — Ly-eMuw9cUw @ 00:17:17].',
                              'The worked auction shows the whole stack resolving in one lead. Three '
                              'buyers matched, buyer 137 carried a $2 margin, 123 had no filter-set '
                              'margin, and 135 had nothing at filter-set level and only the dollar at '
                              'vendor level [boberdoo.com — Ly-eMuw9cUw @ 00:32:28]. Offers came back 8 '
                              'for 137, 9 for 135 and $10 for 123, so $10 was returned as best, and after '
                              'the seller sent the post the lead sold to 123 for $11 against a $10 cost '
                              'for $1 margin from that lead [boberdoo.com — Ly-eMuw9cUw @ 00:32:49] '
                              '[boberdoo.com — Ly-eMuw9cUw @ 00:35:28]. A second lead hit an error on one '
                              "buyer's ping, returning that the required value for gross monthly income "
                              'was missing so no price was grabbed, leaving $8 and $9 live, a best offer '
                              'of $9 returned, and a sale for $10 [boberdoo.com — Ly-eMuw9cUw @ 00:36:07] '
                              '[boberdoo.com — Ly-eMuw9cUw @ 00:36:43]. Tuning guidance is explicit: lower '
                              'the margin to get more successful bids and raise it if you are not taking '
                              'enough [boberdoo.com — Ly-eMuw9cUw @ 00:25:38].',
                              'Buyer-side plumbing follows a fixed order in every platform. ClickPoint '
                              'routes outbound to the buyers list, opens delivery methods, creates one '
                              'under advanced options as ping post, and locks the lead type at creation, '
                              'then configures HTTP POST with production and sandbox URLs, content type '
                              'JSON, and a 30-second timeout [ClickPoint Software — hrupNIcjBNo @ '
                              '00:01:33] [ClickPoint Software — hrupNIcjBNo @ 00:01:14]; a bulk add mapped '
                              'all seven fields in one go [ClickPoint Software — hrupNIcjBNo @ 00:02:09]. '
                              'Lead Prosper mirrors it, starting with the testing ping URL before swapping '
                              'to production, using POST with JSON payload, adding the Accept header as '
                              'application/json, toggling Real Time Price on with price as the key, and '
                              'noting there is no need to set price again on the post [Lead Prosper — '
                              'SYzha_T8VAM @ 00:00:01] [Lead Prosper — SYzha_T8VAM @ 00:01:07] [Lead '
                              'Prosper — SYzha_T8VAM @ 00:02:08]. PingTree Systems builds the ordered '
                              'alternative, with eight campaigns mapped for the payday lead type, ordered '
                              'by price highest to lowest, cascading on rejection [PingTree Systems — '
                              '96-Q1jrXG7o @ 00:01:05].'],
               'table': {'caption': 'Buyer connection settings, margin layers and routing modes as '
                                    'configured by platform operators [ClickPoint Software — hrupNIcjBNo @ '
                                    '00:01:33] [boberdoo.com — Ly-eMuw9cUw @ 00:19:01]',
                         'headers': ['Configuration Item',
                                     'Exact Setting Or Number Used',
                                     'Operational Effect On Lead Flow',
                                     'Expert Source'],
                         'rows': [['Ping endpoint content type and timeout',
                                   'HTTP POST, content type JSON, 30-second timeout on the ping',
                                   'Matches buyer posting instructions so sandbox and production both '
                                   'answer cleanly',
                                   '[ClickPoint Software — hrupNIcjBNo @ 00:01:33]'],
                                  ['Real time price key on the buyer record',
                                   'Real Time Price toggled ON with price entered as the key',
                                   'Captures the bid off the ping so no price is needed on the post',
                                   '[Lead Prosper — SYzha_T8VAM @ 00:01:07]'],
                                  ['Dynamic versus static lead cost',
                                   'Dynamic sources carry lead cost of zero, static flat rate example $10 '
                                   'per lead',
                                   'Determines whether cost is auction-derived or stamped at signup',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:15:20]'],
                                  ['Premium vendor margin stacked after filter set',
                                   'A $10 bid less $2 filter set leaves $8, negative one yields a $7 offer',
                                   'Lets you bid up premium sellers or shave cheap ones before returning '
                                   'price',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:19:01]'],
                                  ['Max best price offer limit override',
                                   'Buyer bid $50 with flat $2 margin and limit set to 30 returns 30',
                                   'Caps exposure regardless of what the subtraction math would otherwise '
                                   'allow',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:17:17]'],
                                  ['Ping tree ordering versus round robin',
                                   'Eight campaigns mapped for the payday lead type, priced highest to '
                                   'lowest',
                                   'Rejection cascades to the next buyer until accepted or the list is '
                                   'exhausted',
                                   '[PingTree Systems — 96-Q1jrXG7o @ 00:01:21]']]},
               'callout': {'kind': 'INSIDER PRO-TIPS',
                           'title': 'Reading The Log Before You Touch The Margin',
                           'body': 'boberdoo calls the show lead log icon your best friend, present on '
                                   'both matched and unmatched records, and tells operators to scroll to '
                                   'the bottom and read up because the newest record sits at the top '
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:29:53] [boberdoo.com — Ly-eMuw9cUw @ '
                                   '00:30:08]. The color codes and the delivery timer are where lost '
                                   'auctions get diagnosed before anyone rewrites a filter set '
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32].',
                           'items': ['Treat green unmatched as your bid-too-low report: a successful ping '
                                     'where the post never came through means your offer was not high '
                                     'enough and the lead sold elsewhere [boberdoo.com — Ly-eMuw9cUw @ '
                                     '00:39:40].',
                                     'Watch the delivery timer on every buyer; a response of 62 is great '
                                     'and you never want to see it in double digits higher than 10 '
                                     'seconds, because sellers run timeouts and one slow buyer blocks '
                                     'others from bidding [boberdoo.com — Ly-eMuw9cUw @ 00:34:50].',
                                     'If you returned $25 and no post arrived, do not assume a technical '
                                     'fault; most likely 99% of the time your returned price offer was not '
                                     'the highest bidder, since sellers order by who pays most just like '
                                     'you do [boberdoo.com — Ly-eMuw9cUw @ 00:10:11].',
                                     "Grab the buyer's sample response before mapping, then define the "
                                     'success key, reference ID and bid price fields, and import the ping '
                                     'mappings into the post side in one click [ClickPoint Software — '
                                     'hrupNIcjBNo @ 00:02:27].']},
               'sop_steps': [{'step': 1,
                              'title': 'Publish Posting Specs And Lock The Source Value',
                              'action': 'Hand sellers a login-free spec page and assign each one its own '
                                        'src value before any traffic moves.',
                              'detail': 'Pull specs from settings into the API tab, click the ping post '
                                        'lead API, select auto finance, and copy the link so sellers need '
                                        'no login [boberdoo.com — Ly-eMuw9cUw @ 00:03:19]. The src value '
                                        'is unique to each source and is assigned by you under source and '
                                        'vendor settings, and since it is never passed to buyers you could '
                                        'literally name it ABC [boberdoo.com — PHUtXf7MhKM @ 00:00:57] '
                                        '[boberdoo.com — Ly-eMuw9cUw @ 00:13:07].'},
                             {'step': 2,
                              'title': 'Build The Buyer Ping Delivery Method',
                              'action': 'Create the ping post delivery method, confirm the lead type, and '
                                        'wire the endpoint and headers.',
                              'detail': 'Go outbound, open the buyer row, create a delivery method under '
                                        'advanced options as ping post, and double check the lead type '
                                        'because it cannot be changed once the method is created '
                                        '[ClickPoint Software — hrupNIcjBNo @ 00:01:14]. Paste the testing '
                                        'ping URL first and swap to production only after a successful '
                                        'campaign test, with request method POST and JSON payload [Lead '
                                        'Prosper — SYzha_T8VAM @ 00:00:01].'},
                             {'step': 3,
                              'title': 'Set Return Best Price And Stack The Margins',
                              'action': 'Enable price return on the source, then layer filter-set and '
                                        'vendor margins to shape the returned offer.',
                              'detail': 'Allow return best price must be set to yes or yes but sold non '
                                        'exclusively, otherwise the ping errors with return best price '
                                        'parameter is disabled [boberdoo.com — Ly-eMuw9cUw @ 00:16:03]. '
                                        'Then build the variable matrix, for example min 0 to max $5 at '
                                        '15% margin with a default profit margin of 20% for anything '
                                        'outside the ranges [boberdoo.com — Ly-eMuw9cUw @ 00:24:21].'},
                             {'step': 4,
                              'title': 'Order The Tree Or Run The Auction, Then Tune',
                              'action': 'Decide between price-ranked cascade and open bidding, then adjust '
                                        'margins from the ping log.',
                              'detail': 'In a tree, drag any campaign from the right side into the left '
                                        'ping tree list and reorder priority, with campaigns ordered by '
                                        'price from highest to lowest [PingTree Systems — 96-Q1jrXG7o @ '
                                        '00:01:53] [PingTree Systems — 96-Q1jrXG7o @ 00:01:21]. In an '
                                        'auction, review which leads you bid on but did not win, then '
                                        'lower the margin to get more successful bids or raise it if you '
                                        'are not taking enough [boberdoo.com — Ly-eMuw9cUw @ 00:25:38].'}]},
              {'heading': 'Where Practitioners Disagree & Alternative Playbooks',
               'paragraphs': ['The sharpest split in this trade is whether a real-time auction is a '
                              'distribution mechanism or an extraction mechanism. Simon Delaney calls it '
                              'outright: ping post is "someone who\'s collected a lead it could be the '
                              'lead generator or a broker sat in the middle" who sends "snippets of '
                              'information of that lead to a bunch of buyers," and "whoever bids the most '
                              'they get the lead um so it\'s like a real-time auction" [Databowl Ltd — '
                              'dT_sXWTtXCY @ 00:00:55] [Databowl Ltd — dT_sXWTtXCY @ 00:01:34]. He then '
                              'refuses the model entirely: "the way to think of a a sort of ping post ping '
                              'tree is like an evil comparison site" and "it\'s not i\'ve never known it '
                              'be used for good" [Databowl Ltd — dT_sXWTtXCY @ 00:02:52] [Databowl Ltd — '
                              'dT_sXWTtXCY @ 00:10:46]. The Elevarus operator describes the identical '
                              'auction with zero moral framing, walking through how three buyers reply '
                              'with bids and "if three buyers come back and one says 32 and one says 33 '
                              "and one says 34, we're obviously going to sell the lead to the highest "
                              'bidder" [Elevarus — QqQejBZzhD0 @ 00:01:26]. Henry Melendy goes further and '
                              'treats the mechanism as the only serious way to operate: "this is the '
                              'system that all the biggest of the big, right? Lead generation companies '
                              'operating at volume are simply using and that is a pingpost system" [Henry '
                              'Melendy — hxMJc67jjdw @ 00:00:59].',
                              'The second disagreement is auction versus ranked waterfall. Delaney '
                              'separates them cleanly: "so the difference is this auction based bidding '
                              'doesn\'t exist in a ping tree," where instead five buyers sit in a fixed '
                              'order and a mobile-phone inquiry routes to O2 then Vodafone, getting '
                              'rejected as "a current customer" or deduped off a prospect list [Databowl '
                              'Ltd — dT_sXWTtXCY @ 00:02:14] [Databowl Ltd — dT_sXWTtXCY @ 00:01:55]. '
                              'PingTree Systems builds the waterfall as the default product surface: "the '
                              'campaigns in the ping tree list are ordered by price from highest to '
                              'lowest," and "if that buyer rejects the lead, it moves down to the next '
                              'buyer in the tree and so on until the lead is accepted or the list is '
                              'exhausted" [PingTree Systems — 96-Q1jrXG7o @ 00:01:21]. That same platform '
                              'offers a third posture that abandons price ranking altogether: "you can '
                              'also enable roundroin mode using the toggle at the top" [PingTree Systems — '
                              '96-Q1jrXG7o @ 00:01:36]. The boberdoo operator sits on the dynamic-auction '
                              'side but concedes the static path exists: "ping post and dynamic pricing '
                              'usually go hand inand um you can do ping post on static pricing um however '
                              'most most people tend to to lean towards the dynamic side of things since '
                              'the functionality is there" [boberdoo.com — Ly-eMuw9cUw @ 00:05:27].',
                              'The third fault line is predictability versus yield. The Elevarus operator '
                              'defends plain direct post for buyer-side onboarding: a mortgage company '
                              'gives "a list of states and how many leads you want per day and we send you '
                              'leads and it\'s it really is that simple," and "whatever leads we have '
                              'post, we get paid on" except where a lead fails criteria or duplicates, '
                              'which makes it "very very predictable" [Elevarus — Bs0NnIfN98o @ 00:00:00] '
                              '[Elevarus — Bs0NnIfN98o @ 00:00:19]. Jason Rudolph markets the opposite of '
                              'an auction entirely, selling exclusivity: "now a couple of seconds after '
                              'tom clicked submit his request is transmitted to you and only you '
                              'instantly" [Jason Rudolph — TEqnZzwHaws @ 00:01:45]. Meanwhile the boberdoo '
                              'seat teaches that the auction itself is tunable rather than fixed, with a '
                              'premium vendor margin that "can be positive or negative" so you can add '
                              "money to win a strong seller's lead for your best buyer [boberdoo.com — "
                              "Ly-eMuw9cUw @ 00:18:40] [boberdoo.com — Ly-eMuw9cUw @ 00:20:13]. Delaney's "
                              'counter-measure is routing by fit rather than price, accepting that '
                              'best-option routing "might make you five pounds less per lead so let\'s say '
                              "it's the difference between like 45 pounds and 50 pounds to sell the lead "
                              'for" [Databowl Ltd — dT_sXWTtXCY @ 00:15:57].'],
               'table': {'caption': 'Competing distribution postures as taught by the operators themselves '
                                    '[boberdoo.com — Ly-eMuw9cUw @ 00:05:27] [Databowl Ltd — dT_sXWTtXCY @ '
                                    '00:02:14]',
                         'headers': ['Playbook', 'Routing Logic', 'Stated Trade-Off', 'Expert Source'],
                         'rows': [['Real-time bid auction on a snippet',
                                   'Snippet to a bunch of buyers, highest bid takes the full lead',
                                   'Maximum revenue per lead, but Delaney calls it an evil comparison site',
                                   '[Databowl Ltd — dT_sXWTtXCY @ 00:01:34]'],
                                  ['Ranked ping tree waterfall',
                                   'Campaigns ordered by price from highest to lowest, cascade on '
                                   'rejection',
                                   'Simple and deterministic until the list is exhausted with no sale',
                                   '[PingTree Systems — 96-Q1jrXG7o @ 00:01:21]'],
                                  ['Round robin distribution',
                                   'Toggle at the top distributes equally and ignores the price order',
                                   'Keeps every buyer fed, surrenders the top-dollar bid',
                                   '[PingTree Systems — 96-Q1jrXG7o @ 00:01:36]'],
                                  ['Dynamic pricing with return best price',
                                   'Ping returns only the highest bid minus your own margin',
                                   'Lead cost is always going to be zero on dynamic sources',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:15:20]'],
                                  ['Plain direct post to buyer CRM',
                                   'States plus leads per day, posted straight into their routing system',
                                   'Very very predictable billing, no bid upside per lead',
                                   '[Elevarus — Bs0NnIfN98o @ 00:00:19]'],
                                  ['Exclusive single-agent delivery',
                                   'Engine pings on state, zip, gender, insurance amount, medical '
                                   'conditions',
                                   'Request goes to you and only you, so no auction competition',
                                   '[Jason Rudolph — TEqnZzwHaws @ 00:01:21]']]},
               'key_metrics': [{'label': 'Buyers pinged on a single snippet',
                                'metric': 'Buyers pinged on a single snippet',
                                'value': '10 different buyers',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Delaney describes the collector sending postcode and name '
                                           'snippets out for bidding like an auction.',
                                'source': '[Databowl Ltd — dT_sXWTtXCY @ 00:00:55]'},
                               {'label': 'Yield sacrificed for best-option routing',
                                'metric': 'Yield sacrificed for best-option routing',
                                'value': '5 pounds less per lead',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Delaney frames the gap as 45 pounds versus 50 pounds to sell '
                                           'the lead for.',
                                'source': '[Databowl Ltd — dT_sXWTtXCY @ 00:15:57]'},
                               {'label': 'Competing bids returned on one ping',
                                'metric': 'Competing bids returned on one ping',
                                'value': '32, 33 and 34',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Elevarus walks three simultaneous buyer responses and awards '
                                           'the lead to the highest bidder.',
                                'source': '[Elevarus — QqQejBZzhD0 @ 00:01:26]'}]},
              {'heading': 'Firsthand Failure Modes, Traps & Economics Checks',
               'paragraphs': ['The first failure mode is silent non-winning. The boberdoo operator warns '
                              'that a clean returned price offer means nothing until the post arrives: if '
                              'you return $25 and no post follows, "most likely 99% of the time it means '
                              'that your price offer that you return back did not uh or was not maybe the '
                              'highest bidder" [boberdoo.com — Ly-eMuw9cUw @ 00:09:19] [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:10:11]. That bleed is diagnosable only in the log colours, '
                              'where "finally the green unmatched means that there was a successful ping '
                              'but then the post never came through" [boberdoo.com — Ly-eMuw9cUw @ '
                              '00:39:40]. The remedy taught is to read the matched-pings-only view and '
                              'then move your filter-set or source margin, lowering it to win more bids '
                              'and raising it when you are not taking enough [boberdoo.com — Ly-eMuw9cUw @ '
                              "00:40:35] [boberdoo.com — Ly-eMuw9cUw @ 00:25:38]. Melendy's answer to the "
                              'same blindness is attribution discipline rather than margin tinkering, '
                              'since every stream of inbound volume "is all identified by a sub ID" and '
                              'only that identifier lets you ramp what works and kill what does not [Henry '
                              'Melendy — hxMJc67jjdw @ 00:02:31] [Henry Melendy — hxMJc67jjdw @ 00:00:59].',
                              'The second trap is latency and configuration error, which quietly removes '
                              'you from auctions you would otherwise win. On a live delivery the boberdoo '
                              'seat reads the response time out loud: "this is how many seconds this '
                              "delivery took to process that response 62 that's great you never want to "
                              'see it in double digits higher than 10 seconds," because sellers run '
                              'timeout settings and one slow buyer blocks the rest from bidding '
                              '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32] [boberdoo.com — Ly-eMuw9cUw @ '
                              '00:34:50]. ClickPoint builds the same discipline into setup, instructing '
                              'operators to "set the content type to match what they expect, JSON in our '
                              'case, and pick a timeout" and flagging an irreversible step: "the lead type '
                              "can't be changed once the method is created, so double check it before you "
                              'click create" [ClickPoint Software — hrupNIcjBNo @ 00:01:33] [ClickPoint '
                              'Software — hrupNIcjBNo @ 00:01:14]. Lead Prosper adds the sequencing guard, '
                              'starting every buyer in testing: "you\'ll begin by copying and pasting the '
                              'TESTING PING URL into your buyer setup" [Lead Prosper — SYzha_T8VAM @ '
                              '00:00:01]. Field-level failures are just as fatal, with one ping returning '
                              'an error for missing gross monthly income and grabbing no price at all '
                              '[boberdoo.com — Ly-eMuw9cUw @ 00:36:28].',
                              'The third check is whether the spread actually exists. The boberdoo '
                              'walkthrough ends with the margin stated plainly: three buyers matched, the '
                              'highest bidder presented, the lead sold to buyer 123 for $11 against a $10 '
                              'cost, which is "$1 margin from that lead" [boberdoo.com — Ly-eMuw9cUw @ '
                              '00:35:28] [boberdoo.com — Ly-eMuw9cUw @ 00:35:46]; the next lead clears at '
                              '$10 against $9, "sold for 10 and you bought it for nine" [boberdoo.com — '
                              'Ly-eMuw9cUw @ 00:37:03]. Unselected filters are the quiet killer here, '
                              'because a blank filter accepts every state, zip, credit score and income '
                              'value [boberdoo.com — Ly-eMuw9cUw @ 00:27:05]. Downstream of the margin '
                              'sits consent exposure: "you need to start paying attention to uh to '
                              'consent," know whether your partners run a lead ID or screenshot '
                              'verification service, and ask how you know there are no Canadian emails in '
                              "your outbound marketing given this week's Canadian lawsuits [boberdoo.com — "
                              "Ly-eMuw9cUw @ 00:45:30] [boberdoo.com — Ly-eMuw9cUw @ 00:46:51]. Delaney's "
                              'parallel warning is the consumer end of that same funnel, where an '
                              'SMS-sourced single form and copy like "don\'t let your kids go hungry this '
                              'christmas" produces phone calls from multiple buyers [Databowl Ltd — '
                              'dT_sXWTtXCY @ 00:12:30]. [boberdoo.com — Ly-eMuw9cUw @ 00:34:50]'],
               'table': {'caption': 'Firsthand failure modes and the operator fix stated on tape '
                                    '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32] [ClickPoint Software — '
                                    'hrupNIcjBNo @ 00:01:14]',
                         'headers': ['Failure Mode',
                                     'How It Shows Up',
                                     'Operator Fix On Tape',
                                     'Expert Source'],
                         'rows': [['Ping accepted but post never arrives',
                                   'Green unmatched records sitting in the lead log',
                                   'Read matched pings only, then adjust filter set or source margin',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:39:40]'],
                                  ['Your bid was simply not the top bid',
                                   'Returned $25 offer with no post following it',
                                   'Assume 99% of the time you were not the highest bidder',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:10:11]'],
                                  ['Slow delivery response blocking the auction',
                                   'Processing time creeping into double digits above 10 seconds',
                                   'Reach out to the buyer because seller timeouts block other bidders',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32]'],
                                  ['Missing required field kills the ping',
                                   'Error response for required gross monthly income missing',
                                   'No price is grabbed at all from that buyer leg',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:36:28]'],
                                  ['Unselected filter accepts everything',
                                   'Buyer silently receives every state, zip and income band',
                                   'Select the income tiers explicitly, such as 3,000 plus',
                                   '[boberdoo.com — Ly-eMuw9cUw @ 00:26:45]'],
                                  ['Locked lead type on a delivery method',
                                   'Method created against the wrong lead type permanently',
                                   'Double check the lead type before you click create',
                                   '[ClickPoint Software — hrupNIcjBNo @ 00:01:14]']]},
               'callout': {'kind': 'OPERATOR GATE',
                           'title': 'Gate Checks Before You Turn A Ping Post Buyer Live',
                           'body': 'Every one of these gates comes from an operator describing something '
                                   'that already broke on their own tape, from locked lead types to '
                                   'timeout-blocked auctions [ClickPoint Software — hrupNIcjBNo @ '
                                   '00:01:14] [boberdoo.com — Ly-eMuw9cUw @ 00:34:50].',
                           'items': ['Confirm the lead type before creating the delivery method, because '
                                     '"the lead type can\'t be changed once the method is created" '
                                     '[ClickPoint Software — hrupNIcjBNo @ 00:01:14].',
                                     'Run the buyer on the TESTING PING URL first and swap to production '
                                     'only after a successful campaign test [Lead Prosper — SYzha_T8VAM @ '
                                     '00:00:01].',
                                     'Watch delivery seconds on every ping, since "you never want to see '
                                     'it in double digits higher than 10 seconds" [boberdoo.com — '
                                     'Ly-eMuw9cUw @ 00:34:32].',
                                     'Select each filter explicitly, because an unselected filter accepts '
                                     'every state, zip, credit score and income value [boberdoo.com — '
                                     'Ly-eMuw9cUw @ 00:27:05].']},
               'key_metrics': [{'label': 'Spread captured on the demo auction',
                                'metric': 'Spread captured on the demo auction',
                                'value': '$1 margin from that lead',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Lead sold to buyer 123 for $11 against a $10 cost after three '
                                           'buyers matched.',
                                'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:35:46]'},
                               {'label': 'Latency ceiling on a buyer response',
                                'metric': 'Latency ceiling on a buyer response',
                                'value': 'higher than 10 seconds',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'The live delivery processed at 62 and the operator calls '
                                           'double digits above ten a reason to call the buyer.',
                                'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:34:32]'},
                               {'label': 'Odds a silent post means you lost the bid',
                                'metric': 'Odds a silent post means you lost the bid',
                                'value': '99% of the time',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'Returned price offer with no post following almost always '
                                           'means another buyer bid higher.',
                                'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:10:11]'},
                               {'label': 'Buyer timeout setting consequence',
                                'metric': 'Buyer timeout setting consequence',
                                'value': 'second lead cleared at 10 against 9',
                                'confidence': 'attributed_practitioner_claim',
                                'context': 'After one buyer errored out, the remaining offers produced a '
                                           'sale at ten on a nine cost.',
                                'source': '[boberdoo.com — Ly-eMuw9cUw @ 00:37:03]'}]}],
 'pull_quote': '"And if it\'s a 590 credit score or 600 credit score, they might bid a lot less." '
               '[Elevarus — QqQejBZzhD0 @ 00:00:52]',
 'diagram_id': 'diag-05',
 'action_checklist': ['Pull your ping post posting specs from the API tab, click the ping post lead API, '
                      'then copy the link and send it so sellers need no login [boberdoo.com — Ly-eMuw9cUw '
                      '@ 00:03:19].',
                      'Grab the spec link at the top of the lead type page and send it to vendors, with '
                      'required fields highlighted in red [boberdoo.com — PHUtXf7MhKM @ 00:00:40].',
                      'Set the ping payload to POST with JSON, add Accept as application/json, and map the '
                      'accepted response on key status equal to success [Lead Prosper — SYzha_T8VAM @ '
                      '00:00:51].',
                      'Bulk add your ping mappings so first name, last name, email, address, city, state '
                      'and zip are mapped in one go [ClickPoint Software — hrupNIcjBNo @ 00:02:09].',
                      'Drag campaigns from the right pane into the ping tree and reorder them to set buyer '
                      'priority [PingTree Systems — 96-Q1jrXG7o @ 00:01:53].',
                      'Tag every inbound stream with a sub ID so the buyer feedback loop tells you what to '
                      'ramp and what to kill [Henry Melendy — hxMJc67jjdw @ 00:02:31].'],
 'statutory_citations': [{'title': 'boberdoo.com — Auto Finance Webinar Part 1 | boberdoo Lead '
                                   'Distribution [00:35:46]',
                          'url': 'https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=2146s',
                          'relevance': 'Primary practitioner testimony on dynamic ping post auction '
                                       'mechanics, margin stacking, and the dollar spread captured per '
                                       'lead.'},
                         {'title': 'Elevarus — How Ping Post Actually Works [00:01:26]',
                          'url': 'https://www.youtube.com/watch?v=QqQejBZzhD0&t=86s',
                          'relevance': 'Primary practitioner testimony on simultaneous multi-buyer pings '
                                       'and awarding the lead to the highest bidder.'},
                         {'title': 'Databowl Ltd — 45 - Ping Post: The Scourge Of Lead Gen [00:15:10]',
                          'url': 'https://www.youtube.com/watch?v=dT_sXWTtXCY&t=927s',
                          'relevance': 'Primary practitioner testimony on the dissenting position against '
                                       'auction-based lead selling and routing by fit instead of price.'},
                         {'title': 'PingTree Systems — How to Create a Ping Tree & Map Buyers to '
                                   'Publishers [00:01:21]',
                          'url': 'https://www.youtube.com/watch?v=96-Q1jrXG7o&t=81s',
                          'relevance': 'Primary practitioner testimony on price-ordered waterfall routing '
                                       'and rejection cascades through the buyer list.'}],
 'source_citations': [{'source_type': 'video_pro_tip',
                       'video_id': 'Ly-eMuw9cUw',
                       'title': 'Auto Finance Webinar Part 1 | boberdoo Lead Distribution',
                       'channel': 'boberdoo.com',
                       'author': 'boberdoo.com',
                       'text': "You' have to ask the vendor to know for sure but most likely 99% of the "
                               'time it means that your price offer that you return back did not uh or was '
                               'not maybe the highest bidder.',
                       'tip': "You' have to ask the vendor to know for sure but most likely 99% of the "
                              'time it means that your price offer that you return back did not uh or was '
                              'not maybe the highest bidder.',
                       'timestamp': 611,
                       'timestamp_seconds': 611,
                       'timestamp_label': '[00:10:11]',
                       'url': 'https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=611s',
                       'markdown': '[00:10:11](https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=611s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Ly-eMuw9cUw',
                       'title': 'Auto Finance Webinar Part 1 | boberdoo Lead Distribution',
                       'channel': 'boberdoo.com',
                       'author': 'boberdoo.com',
                       'text': 'This is how many seconds this delivery took to process that response 62 '
                               "that's great you never want to see it in double digits higher than 10 "
                               'seconds.',
                       'tip': 'This is how many seconds this delivery took to process that response 62 '
                              "that's great you never want to see it in double digits higher than 10 "
                              'seconds.',
                       'timestamp': 2072,
                       'timestamp_seconds': 2072,
                       'timestamp_label': '[00:34:32]',
                       'url': 'https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=2072s',
                       'markdown': '[00:34:32](https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=2072s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Ly-eMuw9cUw',
                       'title': 'Auto Finance Webinar Part 1 | boberdoo Lead Distribution',
                       'channel': 'boberdoo.com',
                       'author': 'boberdoo.com',
                       'text': 'Finally the green unmatched means that there was a successful ping but '
                               'then the post never came through.',
                       'tip': 'Finally the green unmatched means that there was a successful ping but then '
                              'the post never came through.',
                       'timestamp': 2380,
                       'timestamp_seconds': 2380,
                       'timestamp_label': '[00:39:40]',
                       'url': 'https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=2380s',
                       'markdown': '[00:39:40](https://www.youtube.com/watch?v=Ly-eMuw9cUw&t=2380s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PHUtXf7MhKM',
                       'title': 'How To Lead Types & Posting Specs | boberdoo Lead Distribution Software',
                       'channel': 'boberdoo.com',
                       'author': 'boberdoo.com',
                       'text': "Below that there's a list of fields and their types and allowed values "
                               'with the required fields highlighted in red.',
                       'tip': "Below that there's a list of fields and their types and allowed values with "
                              'the required fields highlighted in red.',
                       'timestamp': 40,
                       'timestamp_seconds': 40,
                       'timestamp_label': '[00:00:40]',
                       'url': 'https://www.youtube.com/watch?v=PHUtXf7MhKM&t=40s',
                       'markdown': '[00:00:40](https://www.youtube.com/watch?v=PHUtXf7MhKM&t=40s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'PHUtXf7MhKM',
                       'title': 'How To Lead Types & Posting Specs | boberdoo Lead Distribution Software',
                       'channel': 'boberdoo.com',
                       'author': 'boberdoo.com',
                       'text': 'The type value is unique to each lead type and it needs to be submitted '
                               "exactly the way it's in the specs and the src value is unique to each "
                               'source and is assigned by you under source and vendor settings.',
                       'tip': 'The type value is unique to each lead type and it needs to be submitted '
                              "exactly the way it's in the specs and the src value is unique to each "
                              'source and is assigned by you under source and vendor settings.',
                       'timestamp': 57,
                       'timestamp_seconds': 57,
                       'timestamp_label': '[00:00:57]',
                       'url': 'https://www.youtube.com/watch?v=PHUtXf7MhKM&t=57s',
                       'markdown': '[00:00:57](https://www.youtube.com/watch?v=PHUtXf7MhKM&t=57s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TMjGOWZDgY0',
                       'title': 'The Economics of Owning a Payday Loan Company',
                       'channel': 'Mr. Finance Insider',
                       'author': 'Mr. Finance Insider',
                       'text': 'The economics of owning a payday loan company.',
                       'tip': 'The economics of owning a payday loan company.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=TMjGOWZDgY0&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=TMjGOWZDgY0&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '5pK4VYKWkyM',
                       'title': 'Subprime Car Loans Are Going Bad… So Why Do Lenders Keep Lending?',
                       'channel': 'Profit Wiring',
                       'author': 'Profit Wiring',
                       'text': 'Subprime car loans are going bad, so why do lenders keep lending.',
                       'tip': 'Subprime car loans are going bad, so why do lenders keep lending.',
                       'timestamp': 0,
                       'timestamp_seconds': 0,
                       'timestamp_label': '[00:00:00]',
                       'url': 'https://www.youtube.com/watch?v=5pK4VYKWkyM&t=0s',
                       'markdown': '[00:00:00](https://www.youtube.com/watch?v=5pK4VYKWkyM&t=0s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v8LiuErO4go',
                       'title': 'Auto Fintech Lending',
                       'channel': 'Canadian Lenders Association',
                       'author': 'Canadian Lenders Association',
                       'text': "We've never relied on the credit scores and underwriting criteria we look "
                               'way beyond that.',
                       'tip': "We've never relied on the credit scores and underwriting criteria we look "
                              'way beyond that.',
                       'timestamp': 2089,
                       'timestamp_seconds': 2089,
                       'timestamp_label': '[00:34:49]',
                       'url': 'https://www.youtube.com/watch?v=v8LiuErO4go&t=2089s',
                       'markdown': '[00:34:49](https://www.youtube.com/watch?v=v8LiuErO4go&t=2089s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'v8LiuErO4go',
                       'title': 'Auto Fintech Lending',
                       'channel': 'Canadian Lenders Association',
                       'author': 'Canadian Lenders Association',
                       'text': 'The dealer has an agenda the dealer is out there to make profit for the '
                               'dealer.',
                       'tip': 'The dealer has an agenda the dealer is out there to make profit for the '
                              'dealer.',
                       'timestamp': 2752,
                       'timestamp_seconds': 2752,
                       'timestamp_label': '[00:45:52]',
                       'url': 'https://www.youtube.com/watch?v=v8LiuErO4go&t=2752s',
                       'markdown': '[00:45:52](https://www.youtube.com/watch?v=v8LiuErO4go&t=2752s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '4TVGZtVgLn0',
                       'title': 'Pay Per Lead Affiliate Business - HomeaGlow Business Model!',
                       'channel': 'affiliatemarketingmc',
                       'author': 'affiliatemarketingmc',
                       'text': 'TaskRabbit, you have $9 a lead.',
                       'tip': 'TaskRabbit, you have $9 a lead.',
                       'timestamp': 830,
                       'timestamp_seconds': 830,
                       'timestamp_label': '[00:13:50]',
                       'url': 'https://www.youtube.com/watch?v=4TVGZtVgLn0&t=830s',
                       'markdown': '[00:13:50](https://www.youtube.com/watch?v=4TVGZtVgLn0&t=830s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'mvBaddvaB2w',
                       'title': 'Best Affiliate Programs for Business Loan Brokers in 2026',
                       'channel': 'Moonshine Capital TV',
                       'author': 'Moonshine Capital TV',
                       'text': 'Meanwhile, the funding company takes your deal, makes $30k, then offers '
                               "you mentorship for $999/month like it's a favor.",
                       'tip': 'Meanwhile, the funding company takes your deal, makes $30k, then offers you '
                              "mentorship for $999/month like it's a favor.",
                       'timestamp': 61,
                       'timestamp_seconds': 61,
                       'timestamp_label': '[00:01:01]',
                       'url': 'https://www.youtube.com/watch?v=mvBaddvaB2w&t=61s',
                       'markdown': '[00:01:01](https://www.youtube.com/watch?v=mvBaddvaB2w&t=61s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'pdQiQxqOHC4',
                       'title': 'DealerRE: Collateral Protection Insurance versus Debt Cancellation '
                                'Coverage in BHPH',
                       'channel': 'DealerRE, Reinsurance Experts',
                       'author': 'DealerRE, Reinsurance Experts',
                       'text': 'It would take 40 man hours to complete an insurance claim.',
                       'tip': 'It would take 40 man hours to complete an insurance claim.',
                       'timestamp': 702,
                       'timestamp_seconds': 702,
                       'timestamp_label': '[00:11:42]',
                       'url': 'https://www.youtube.com/watch?v=pdQiQxqOHC4&t=702s',
                       'markdown': '[00:11:42](https://www.youtube.com/watch?v=pdQiQxqOHC4&t=702s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'QqQejBZzhD0',
                       'title': 'How Ping Post Actually Works',
                       'channel': 'Elevarus',
                       'author': 'Elevarus',
                       'text': 'So if three buyers come back and one says 32 and one says 33 and one says '
                               "34, we're obviously going to sell the lead to the highest bidder and that "
                               'lead goes to the highest bidder.',
                       'tip': 'So if three buyers come back and one says 32 and one says 33 and one says '
                              "34, we're obviously going to sell the lead to the highest bidder and that "
                              'lead goes to the highest bidder.',
                       'timestamp': 86,
                       'timestamp_seconds': 86,
                       'timestamp_label': '[00:01:26]',
                       'url': 'https://www.youtube.com/watch?v=QqQejBZzhD0&t=86s',
                       'markdown': '[00:01:26](https://www.youtube.com/watch?v=QqQejBZzhD0&t=86s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hrupNIcjBNo',
                       'title': 'How Do I Set Up a Ping/Post Delivery Method?',
                       'channel': 'ClickPoint Software',
                       'author': 'ClickPoint Software',
                       'text': "Quick heads up, the lead type can't be changed once the method is created, "
                               'so double check it before you click create.',
                       'tip': "Quick heads up, the lead type can't be changed once the method is created, "
                              'so double check it before you click create.',
                       'timestamp': 74,
                       'timestamp_seconds': 74,
                       'timestamp_label': '[00:01:14]',
                       'url': 'https://www.youtube.com/watch?v=hrupNIcjBNo&t=74s',
                       'markdown': '[00:01:14](https://www.youtube.com/watch?v=hrupNIcjBNo&t=74s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'hxMJc67jjdw',
                       'title': 'Implement Ping Post to Scale Lead Flow - The System For Scale',
                       'channel': 'Henry Melendy',
                       'author': 'Henry Melendy',
                       'text': "It's all identified by a sub ID.",
                       'tip': "It's all identified by a sub ID.",
                       'timestamp': 151,
                       'timestamp_seconds': 151,
                       'timestamp_label': '[00:02:31]',
                       'url': 'https://www.youtube.com/watch?v=hxMJc67jjdw&t=151s',
                       'markdown': '[00:02:31](https://www.youtube.com/watch?v=hxMJc67jjdw&t=151s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': '96-Q1jrXG7o',
                       'title': 'How to Create a Ping Tree & Map Buyers to Publishers | PingTree Lead '
                                'Distribution System',
                       'channel': 'PingTree Systems',
                       'author': 'PingTree Systems',
                       'text': 'The campaigns in the ping tree list are ordered by price from highest to '
                               'lowest.',
                       'tip': 'The campaigns in the ping tree list are ordered by price from highest to '
                              'lowest.',
                       'timestamp': 81,
                       'timestamp_seconds': 81,
                       'timestamp_label': '[00:01:21]',
                       'url': 'https://www.youtube.com/watch?v=96-Q1jrXG7o&t=81s',
                       'markdown': '[00:01:21](https://www.youtube.com/watch?v=96-Q1jrXG7o&t=81s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'TEqnZzwHaws',
                       'title': 'PingPost.com - Real-time life insurance inquiries',
                       'channel': 'Jason Rudolph',
                       'author': 'Jason Rudolph',
                       'text': 'Now a couple of seconds after tom clicked submit his request is '
                               'transmitted to you and only you instantly.',
                       'tip': 'Now a couple of seconds after tom clicked submit his request is transmitted '
                              'to you and only you instantly.',
                       'timestamp': 105,
                       'timestamp_seconds': 105,
                       'timestamp_label': '[00:01:45]',
                       'url': 'https://www.youtube.com/watch?v=TEqnZzwHaws&t=105s',
                       'markdown': '[00:01:45](https://www.youtube.com/watch?v=TEqnZzwHaws&t=105s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'SYzha_T8VAM',
                       'title': 'Jangl Ping Post Buyer Set Up',
                       'channel': 'Lead Prosper',
                       'author': 'Lead Prosper',
                       'text': "You'll begin by copying and pasting the TESTING PING URL into your buyer "
                               'setup.',
                       'tip': "You'll begin by copying and pasting the TESTING PING URL into your buyer "
                              'setup.',
                       'timestamp': 1,
                       'timestamp_seconds': 1,
                       'timestamp_label': '[00:00:01]',
                       'url': 'https://www.youtube.com/watch?v=SYzha_T8VAM&t=1s',
                       'markdown': '[00:00:01](https://www.youtube.com/watch?v=SYzha_T8VAM&t=1s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'dT_sXWTtXCY',
                       'title': '45 - Ping Post: The Scourge Of Lead Gen',
                       'channel': 'Databowl Ltd',
                       'author': 'Databowl Ltd',
                       'text': "It might make you five pounds less per lead so let's say it's the "
                               'difference between like 45 pounds and 50 pounds to sell the lead for.',
                       'tip': "It might make you five pounds less per lead so let's say it's the "
                              'difference between like 45 pounds and 50 pounds to sell the lead for.',
                       'timestamp': 957,
                       'timestamp_seconds': 957,
                       'timestamp_label': '[00:15:57]',
                       'url': 'https://www.youtube.com/watch?v=dT_sXWTtXCY&t=957s',
                       'markdown': '[00:15:57](https://www.youtube.com/watch?v=dT_sXWTtXCY&t=957s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'},
                      {'source_type': 'video_pro_tip',
                       'video_id': 'Bs0NnIfN98o',
                       'title': 'Direct Post vs Ping Post',
                       'channel': 'Elevarus',
                       'author': 'Elevarus',
                       'text': 'We are going to post that to your CRM or your lead routing system and '
                               'whatever leads we have post, we get paid on.',
                       'tip': 'We are going to post that to your CRM or your lead routing system and '
                              'whatever leads we have post, we get paid on.',
                       'timestamp': 19,
                       'timestamp_seconds': 19,
                       'timestamp_label': '[00:00:19]',
                       'url': 'https://www.youtube.com/watch?v=Bs0NnIfN98o&t=19s',
                       'markdown': '[00:00:19](https://www.youtube.com/watch?v=Bs0NnIfN98o&t=19s)',
                       'epistemic_status': 'attributed_practitioner_claim',
                       'relevance': 'Verbatim practitioner testimony from Chapter Q9.'}]}
