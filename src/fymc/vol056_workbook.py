from __future__ import annotations

def build_volume_056_workbook() -> dict:
    return {'workbook_id': 'wb-056-deregulated-energy-switching-and-utility-brokerage',
 'volume_id': 'vol-056-deregulated-energy-switching-and-utility-brokerage',
 'title': 'Deregulated Energy Auto-Switching, Retail Utility Brokerage & Community Solar Arbitrage — '
          'Practitioner Testimony Operator Workbook',
 'subtitle': 'From the household Electricity Facts Label to the commercial bid sheet: price actual usage, '
             'assign switching authority, trace broker compensation and distinguish a lower offer from a '
             'lower bill.',
 'worksheets': [{'worksheet_id': 'ws-01',
                 'number': 1,
                 'title': "Price the label at the household's actual usage",
                 'purpose': 'Decide whether a Texas retail offer fits the household by rebuilding the bill '
                            'from its Electricity Facts Label rather than treating the advertised average '
                            'as the price of additional electricity.',
                 'chapter_ref': 'Q1-Q2',
                 'instructions': ['Check the service ZIP code on Power to Choose before spending time '
                                  'comparing suppliers.',
                                  'Match the delivery territory on the label to the territory on the '
                                  'household bill.',
                                  'Copy billed consumption into the comparison rather than substituting '
                                  'the usage level that makes an offer look cheapest.',
                                  'Apply recurring charges, delivery charges and conditional credits '
                                  'according to the language attached to each item.',
                                  'Read the cancellation and service terms before recording the preferred '
                                  'offer and putting the contract end date on the calendar.'],
                 'fields': [{'name': 'shopping_area',
                             'type': 'textarea',
                             'prompt': 'Record the service ZIP code and whether the search returns retail '
                                       'offers for that location. Explain what you would do with an empty '
                                       'result rather than allowing an attractive listing from another '
                                       'city to stand in for local availability.',
                             'example': 'I would stop the comparison for the Austin address when Power to '
                                        'Choose returns no plans. A search that produces offers in Lubbock '
                                        'tells me something about the Lubbock address, not what an Austin '
                                        'household can buy. I would keep the result with the address '
                                        'rather than transferring the shortlist. [Power Grid Charted — '
                                        'qtFMxz3rAPQ @ 00:02:59]'},
                            {'name': 'coverage_of_search',
                             'type': 'textarea',
                             'prompt': 'Identify where the shortlist came from and what the listing tells '
                                       'you about provider participation. Write the qualification you '
                                       'would attach to a recommendation if the shopping service might '
                                       'leave suppliers out of its results.',
                             'example': 'My note would say that this is the most attractive offer among '
                                        'the brokerage listings I reviewed, not necessarily the cheapest '
                                        'offer available at the address. WFAA warns that a brokerage may '
                                        'show only providers that pay it. The absence of another retailer '
                                        'therefore tells me little about its price. [WFAA — iVhpb9QgQ1w @ '
                                        '00:02:39]'},
                            {'name': 'delivery_pass_through',
                             'type': 'textarea',
                             'prompt': 'Find the delivery company on competing labels for the address. '
                                       'Separate its recurring charge from its usage charge and explain '
                                       'how you will include delivery in the household budget without '
                                       'crediting a retailer for setting that price.',
                             'example': 'On the Oncor labels I would carry forward 6.8673 cents per '
                                        'kilowatt-hour plus 4.06 dollars a month as delivery. The retailer '
                                        'names change but the delivery line does not. I would include that '
                                        'expense when estimating the bill and look elsewhere on the label '
                                        'for a difference attributable to retail supply. [Power Grid '
                                        'Charted — qtFMxz3rAPQ @ 00:07:43]'},
                            {'name': 'label_profile',
                             'type': 'textarea',
                             'prompt': 'Transcribe the official average prices alongside their usage '
                                       'levels and describe the shape of the resulting comparison. Which '
                                       'part of the label would you investigate before using the lowest '
                                       'displayed average to estimate the bill for this home?',
                             'example': 'The Oncor label reads 19.2 cents at 500 kWh, 6.3 cents at 1,000 '
                                        'kWh, and 12.3 cents at 2,000 kWh. The average falls and then '
                                        'rises. I would mark the dip for inspection rather than applying '
                                        "the middle price to the household's usage as though it were the "
                                        'energy charge. [Power Grid Charted — qtFMxz3rAPQ @ 00:05:37]'},
                            {'name': 'credit_boundary',
                             'type': 'textarea',
                             'prompt': 'Describe what happens to the estimated bill when usage falls just '
                                       'short of the credit threshold instead of reaching it. Keep the '
                                       'plan and service address unchanged so the effect of the credit is '
                                       'visible in the comparison.',
                             'example': 'For the Houston-area house I would put about $185 at 999 kWh next '
                                        'to about $60 at 1,000 kWh. The lower consumption does not produce '
                                        'the lower bill. I would flag the credit boundary on the '
                                        'comparison so a household just below it does not budget for the '
                                        'credited price. [FindEnergyRates — fBYRVnlyUI4 @ 00:00:00]'},
                            {'name': 'bill_reconstruction',
                             'type': 'textarea',
                             'prompt': 'Lay out the bill calculation in the order you would use to verify '
                                       'the displayed average. Identify what belongs in the total before '
                                       'division and which consumption figure belongs in the denominator '
                                       'when testing the plan against a prior bill.',
                             'example': 'I would add the base charge, energy cost, CenterPoint delivery '
                                        'for the billing cycle, delivery on consumption and the '
                                        "securitization fee. Katherine's calculation at 1,000 kWh comes to "
                                        '13.54 cents after dividing by usage. To test my own bill I would '
                                        'rebuild the usage-dependent amounts before dividing by my billed '
                                        'consumption. [Energy Texas — F4mG4F5KAl4 @ 00:03:30]'},
                            {'name': 'low_usage_costs',
                             'type': 'textarea',
                             'prompt': 'Distinguish the fee owed for having service from the fee triggered '
                                       'by low consumption. Describe how each would enter the estimate for '
                                       'a light-use billing period and what language you need before '
                                       'deciding that a charge applies.',
                             'example': 'I would carry a base charge into the estimate regardless of '
                                        'consumption; BKV flags charges sometimes up to $14.95 per month. '
                                        'A minimum usage fee needs a separate condition, such as use under '
                                        '800 kilowatt hours. I would apply the condition on the selected '
                                        'label rather than automatically adding a low-use fee. [BKV Energy '
                                        '— j8zecHOKEJU @ 00:01:42]'},
                            {'name': 'historical_comparison',
                             'type': 'textarea',
                             'prompt': 'Compare a straight energy rate with a conditional bill credit '
                                       "using the household's billing history. Describe what the "
                                       'spreadsheet should preserve about consumption in each billing '
                                       'period and how you will decide whether the credit actually '
                                       'improves the result.',
                             'example': "I would keep Garrett's actual billed usage in each row and price "
                                        'Champion and Jexa against that same row, crediting Jexa only '
                                        'where the usage qualifies. His flat Champion comparison came out '
                                        'almost 350 dollars cheaper a year. I would use the method for '
                                        'another household without transferring his result to it. '
                                        '[Smithfield Methodist Church — wPDN40uEs7Y @ 00:10:32]'},
                            {'name': 'service_fee_review',
                             'type': 'textarea',
                             'prompt': 'Scan the Terms of Service for charges linked to payment trouble, '
                                       'disconnection or routine contact. Record the event that makes each '
                                       'relevant charge payable and distinguish those amounts from the '
                                       'cost already included in your normal consumption estimate.',
                             'example': "Wilson's terms list a $30 return payment fee and a $20 disconnect "
                                        'notice charge. A customer call carries a $5 charge. I would show '
                                        'these beside their triggers, not fold them into the energy charge '
                                        'or assume that a household paying normally incurs the return '
                                        'payment fee on every bill. [Houston Real Estate BOSS Leslie Don '
                                        'Wilson — BAO2isAuBpc @ 00:05:31]'},
                            {'name': 'exit_decision',
                             'type': 'textarea',
                             'prompt': 'Record the cancellation provision in terms that someone '
                                       'considering a switch could actually apply. Describe how to tell '
                                       'whether remaining time matters to the fee and what information '
                                       'must be checked before comparing an exit with staying under '
                                       'contract.',
                             'example': 'BKV contrasts a flat fee like $250 with a charge such as $20 per '
                                        'remaining month. For the declining charge I need the remaining '
                                        'contract term before I can price the exit. I would use the '
                                        "provision on the household's signed plan, not whichever example "
                                        'makes switching look more attractive. [BKV Energy — j8zecHOKEJU @ '
                                        '00:01:23]'}],
                 'completion_gate': 'Release the recommendation only when the address, delivery territory, '
                                    'usage history, credit conditions and exit provision support it. The '
                                    'household should be able to see why the preferred label wins at its '
                                    'own consumption.'},
                {'worksheet_id': 'ws-02',
                 'number': 2,
                 'title': "Assign account authority and trace the broker's pay",
                 'purpose': "Separate a household's paid shopping arrangement from the supplier pricing "
                            'and compensation of a commercial brokerage. Make clear who shops, who handles '
                            'notices, who earns a payment and what the customer is comparing.',
                 'chapter_ref': 'Q3-Q4',
                 'instructions': ['Identify the arrangement as a managed household membership or a '
                                  'commercial request for supplier pricing.',
                                  'For managed service, write the membership expense separately from the '
                                  'electric bill and identify who handles renewal.',
                                  'Specify how provider notices reach the manager when the member remains '
                                  'responsible for receiving them.',
                                  'For commercial pricing, obtain the complete bill and compare supplier '
                                  'terms alongside prices collected on the same day.',
                                  'Explain the compensation path before describing the cost of brokerage '
                                  'to a customer or the income opportunity to a recruit.'],
                 'fields': [{'name': 'membership_offer',
                             'type': 'textarea',
                             'prompt': 'Write the managed service offer as a household expense paired with '
                                       'a specific shopping task. What is the member paying the manager to '
                                       'do, and why should that fee remain visible rather than being '
                                       'described as an electricity rate?',
                             'example': 'Energy Ogre describes searching thousands of plans from hundreds '
                                        'of providers for $12 a month. I would enter that amount under '
                                        'membership, not supply. The member is buying help finding a plan '
                                        'for the home; the quoted membership price does not tell me what '
                                        'the provider will charge for electricity. [Energy Ogre — '
                                        'e8WlB4ueyqg @ 00:00:19]'},
                            {'name': 'switch_evaluation',
                             'type': 'textarea',
                             'prompt': 'List the household information the agent needs before proposing a '
                                       'mid-contract move. Explain how the answer could differ for '
                                       'customers seeing the same market offer and what would prevent you '
                                       'from recommending a switch on the advertised rate alone.',
                             'example': 'I would ask for the current rate, time left under contract, early '
                                        'termination fee and actual usage. A market offer that looks '
                                        'attractive does not tell me the cost of leaving this particular '
                                        'contract. I would compare the replacement against staying using '
                                        "the member's consumption and the applicable exit charge. [Energy "
                                        'Ogre — kEway82Bz9w @ 00:00:17]'},
                            {'name': 'extension_alternative',
                             'type': 'textarea',
                             'prompt': 'Describe the alternative to leaving the current provider when a '
                                       'more attractive rate becomes available. Record what happens to the '
                                       'existing contract and explain why the treatment of the termination '
                                       'fee differs from breaking the agreement to switch suppliers.',
                             'example': 'I would label the proposal an extension with the current '
                                        "provider. In Energy Ogre's description the existing contract "
                                        'rolls into the new agreement, allowing the member to take the '
                                        'more attractive rate without an early termination fee. That is '
                                        'different from claiming that an unrelated provider can waive the '
                                        "existing contract's charge. [Energy Ogre — kEway82Bz9w @ "
                                        '00:00:56]'},
                            {'name': 'renewal_owner',
                             'type': 'textarea',
                             'prompt': 'Draft a handoff for a member who receives a renewal invitation '
                                       'directly from the provider. State who should arrange the next '
                                       'contract and describe what could happen if the household accepts '
                                       'the invitation while the agent is also arranging service.',
                             'example': 'My handoff would read: leave renewal with Energy Ogre as the '
                                        'current agreement approaches its end. Do not accept the '
                                        "provider's renewal separately. The member could wind up with two "
                                        'contracts and might face an early termination fee to break the '
                                        'renewal, even though the intention was simply to keep service. '
                                        '[Energy Ogre — at_V7CE7Lj4 @ 00:00:36]'},
                            {'name': 'payment_notice',
                             'type': 'textarea',
                             'prompt': 'Write the response to a provider notice that a payment failed to '
                                       'process. Identify who receives the warning, who needs to hear '
                                       'about it next and why delegating plan shopping does not close this '
                                       'gap in account administration.',
                             'example': 'If my electricity provider says the payment did not go through, I '
                                        'would contact Energy Ogre about that notice rather than wait for '
                                        'the manager to act. The provider does not notify the manager of a '
                                        'missing or improperly processed payment. Shopping authority does '
                                        'not give the agent that billing alert. [Energy Ogre — at_V7CE7Lj4 '
                                        '@ 00:01:10]'},
                            {'name': 'commercial_bill_intake',
                             'type': 'textarea',
                             'prompt': 'Specify what the business owner should supply for a pricing '
                                       'request and which details need checking before submission. Explain '
                                       'how you would handle a statement with competing account '
                                       'identifiers instead of copying a prominent number without '
                                       'verifying its purpose.',
                             'example': 'I would ask the owner for the complete utility statement, '
                                        'including every page, and match the service address to the '
                                        'business requesting pricing. If the bill displays different '
                                        'account numbers, I would hold the submission until I can identify '
                                        'the correct number rather than sending whichever appears beside '
                                        'the mailing address. [BidPoint — jvsKBf0GIF0 @ 00:11:05]'},
                            {'name': 'bid_collection',
                             'type': 'textarea',
                             'prompt': 'Describe how you will gather supplier offers for a commercial '
                                       'customer without confusing a timing difference with a supplier '
                                       'advantage. State what you will inspect beyond the quoted price '
                                       'before presenting a preferred supplier to the business owner.',
                             'example': 'I would collect the supplier bids on the same day and read the '
                                        'contract accompanying each offer. If a supplier sends a price '
                                        'from a different market day, I would request comparable pricing '
                                        'rather than declaring a winner. A low figure alone does not '
                                        'settle whether the contract terms suit the buyer. '
                                        '[BetterCostControl — lYVP0CDQFPU @ 00:01:04]'},
                            {'name': 'usage_residual',
                             'type': 'textarea',
                             'prompt': "Record the recruit's compensation formula using the speaker's "
                                       'units. Identify what drives the residual in that formula and '
                                       "distinguish the broker's earnings illustration from a forecast of "
                                       "the customer's bill or the customer's savings on a supply "
                                       'contract.',
                             'example': 'Olson teaches $1,000 in residual income per million kilowatts. I '
                                        'would put that statement on the compensation sheet with the usage '
                                        'basis attached. It describes pay to the broker, not a discount to '
                                        "enter on the customer's pricing analysis, and the formula alone "
                                        "does not establish the account's actual volume. [Kenric Olson — "
                                        'tyfsgKKSAlo @ 00:05:47]'},
                            {'name': 'embedded_margin',
                             'type': 'textarea',
                             'prompt': 'Explain to a business owner what is being split when an advisor '
                                       'describes sharing margin with a supplier. Distinguish the margin '
                                       "in the quoted supply price from the customer's whole bill so the "
                                       "explanation does not overstate the broker's share.",
                             'example': 'Nania describes a split of 50/50 between the broker and the '
                                        'supplier on the margin built into the supply price. I would '
                                        'describe the object of that split explicitly. It is not a '
                                        'division of the entire electricity bill, and the presence of '
                                        'supplier-paid compensation does not remove the embedded margin. '
                                        '[Nania Energy Advisors — CaGQpzthfbQ @ 00:02:49]'},
                            {'name': 'funding_runway',
                             'type': 'textarea',
                             'prompt': 'Describe how the prospective broker will support expenses while '
                                       'developing commercial accounts. Keep the timing of cash available '
                                       'for living costs distinct from the appeal of future residual '
                                       'income and state the condition that would put onboarding on hold.',
                             'example': 'Newbern asks recruits to cover the first six to nine months of '
                                        'self-support. I would check that I can meet expenses during that '
                                        'period without using commissions that have not arrived. If my '
                                        'plan depends on immediate receipts from a prospective account, I '
                                        'would pause onboarding rather than count that prospect as cash. '
                                        '[Saint Clair Newbern IV — aB8hOb5jiJw @ 00:00:32]'}],
                 'completion_gate': 'For household management, confirm the membership price, renewal '
                                    'authority and billing-notice handoff. For brokerage, require a usable '
                                    'bill, comparable bids, clear compensation and a workable runway. Do '
                                    'not accept customer and supplier payment on the same deal.'},
                {'worksheet_id': 'ws-03',
                 'number': 3,
                 'title': 'Carry a commercial prospect through to a budget decision',
                 'purpose': 'Turn contact research and contract discovery into a buying decision the '
                            'customer can authorize. Compare supplier bids on the load actually being '
                            'procured and describe the budget exposure that remains after the proposed '
                            'purchase.',
                 'chapter_ref': 'Q5-Q6',
                 'instructions': ['Choose a business and inspect its named contacts and email validation '
                                  'before adding an opportunity.',
                                  'Open with a relaxed question and capture the incumbent supplier and '
                                  'remaining contract term without dismissing the current arrangement.',
                                  "Agree on the buyer's authority, expected consumption and tolerance for "
                                  'price exposure before relying on a live quote.',
                                  'Separate amounts the supplier quotes from pass-through assumptions and '
                                  'apply competing offers to the same procurement volume.',
                                  'State the budget objective in terms the decision maker can use even '
                                  'when the expiring contract cannot be matched.'],
                 'fields': [{'name': 'contact_selection',
                             'type': 'textarea',
                             'prompt': 'Describe the route from a business-type search to a reachable '
                                       'person at the selected business. Explain what you would inspect in '
                                       'the contact details before treating a search result as an '
                                       'opportunity ready for a conversation about energy supply.',
                             'example': 'For the care-home search I would open the business record and '
                                        'inspect the named contacts rather than assuming the generic '
                                        'contact is the person I need. I would check the email validation '
                                        'before selecting a contact for the pipeline. Finding a business '
                                        'is not the same as having a reachable prospect. [SalesRadar.io — '
                                        'JPO4wv4tInU @ 00:01:27]'},
                            {'name': 'discovery_opener',
                             'type': 'textarea',
                             'prompt': 'Write the opening words you would use to ask for help finding the '
                                       'person who handles the electricity contract. Describe how you '
                                       'would deliver them so the prospect can answer before being asked '
                                       'to evaluate a proposed solution.',
                             'example': "I would ask, 'Could you help me find the person who looks after "
                                        "your electricity contract?' I would keep the request relaxed and "
                                        'let the contact answer instead of rushing into a savings pitch. '
                                        "Miner's warning is about the pressure in the delivery: the "
                                        'prospect can reject that before any discovery happens. [Jeremy '
                                        'Miner — nu6ftMztzfM @ 00:03:49]'},
                            {'name': 'incumbent_discovery',
                             'type': 'textarea',
                             'prompt': 'Record how the caller should respond when the prospect says a '
                                       'supply contract is already in place. Capture the information that '
                                       'makes a later pricing conversation useful without implying that '
                                       'the business ought to break its agreement now.',
                             'example': "At Jack's Machine Shop the prospect reports 3 months remaining. I "
                                        'would note that timing, ask who supplies the shop and acknowledge '
                                        'TXU positively before asking about the current rate. The existing '
                                        'contract gives the conversation a subject and a timetable; it '
                                        'does not require an immediate proposal to switch. '
                                        '[NationalPowerBrokers — jSSKCrSFnK0 @ 00:01:04]'},
                            {'name': 'enrollment_obstacle',
                             'type': 'textarea',
                             'prompt': 'Describe the supplier response that could interrupt a '
                                       'broker-assisted enrollment even after a customer wants the offer. '
                                       'Write the question you would resolve before telling the prospect '
                                       'that the quoted plan is available through the proposed shopping '
                                       'arrangement.',
                             'example': 'I would ask whether the supplier will honor the selected plan '
                                        'with the shopping service acting for the customer. The Rhythm '
                                        'dispute included a threatened move to higher-priced plans. I '
                                        'would keep supplier acceptance open in the opportunity record '
                                        'rather than reporting the quoted price as an enrollment already '
                                        'completed. [KPRC 2 Click2Houston — WuVzGrq1wPc @ 00:01:53]'},
                            {'name': 'decision_authority',
                             'type': 'textarea',
                             'prompt': 'Identify who may approve the purchase and what budget exposure the '
                                       'business will accept. Describe the decision the team needs to '
                                       'settle before a live offer arrives rather than trying to establish '
                                       'authority while the market is moving.',
                             'example': 'I would have the business settle expected volume, acceptable '
                                        'budget exposure and who can act on a price before seeking a '
                                        'decision in a moving market. If nobody on the call has authority '
                                        'to buy, I would return to the approval question rather than '
                                        'treating enthusiasm for the price as authorization. [E&C Group — '
                                        'bd_8vgtGxAc @ 00:01:26]'},
                            {'name': 'purchase_structure',
                             'type': 'textarea',
                             'prompt': 'Compare fixing a unit price with managing purchases over time for '
                                       'this buyer. Explain which requirement remains exposed under the '
                                       'flexible approach and describe what the customer needs to be '
                                       'willing to manage before you recommend that structure.',
                             'example': 'For a buyer who wants a known unit price I would present the '
                                        'fixed option in those terms. A flexible purchase gives the team '
                                        'opportunities to buy over time, but requirements not yet fixed '
                                        'remain exposed. I would ask whether the customer wants that '
                                        'purchasing responsibility rather than treating flexibility itself '
                                        'as savings. [Tritility — wD5ol0xhACk @ 00:02:43]'},
                            {'name': 'procurement_volume',
                             'type': 'textarea',
                             'prompt': 'Define the consumption that belongs in the bid calculation and '
                                       'distinguish it from total facility demand. Explain how you will '
                                       'keep the volume basis consistent when applying competing prices '
                                       'and what will be left out of the modeled purchase.',
                             'example': 'I would mark the portion of facility consumption actually being '
                                        'procured and apply each competing offer to that portion. If the '
                                        'procurement covers less than the full facility requirement, '
                                        'multiplying a quote by total usage would misstate the purchase. '
                                        'My comparison would show the procured volume beside the '
                                        'applicable supplier price. [Ecom-Energy — nd0_kHUHPAE @ '
                                        '00:02:13]'},
                            {'name': 'normalized_bid_sheet',
                             'type': 'textarea',
                             'prompt': 'Describe the format you require from suppliers before ranking '
                                       'their bids. Explain how you will total the components that are not '
                                       'passed through and handle a sheet whose apparent price omits items '
                                       'another supplier has included in its quote.',
                             'example': 'I would return the unlike bid sheets and request the same format '
                                        'from the competing suppliers. I would total the non-pass-through '
                                        'items on each comparable sheet and keep pass-through costs '
                                        'distinct. A lower subtotal on a differently arranged sheet is not '
                                        'enough to show that its supply offer costs less. [Ecom-Energy — '
                                        'nd0_kHUHPAE @ 00:02:51]'},
                            {'name': 'floating_assumptions',
                             'type': 'textarea',
                             'prompt': 'Document the assumptions a decision maker needs to interpret a '
                                       'floating-load comparison. State how usage and the pricing '
                                       'conditions enter the presentation and what you will do if an '
                                       'apparent advantage depends on a trigger that has not been '
                                       'specified.',
                             'example': 'I would label the usage assumption and show the floors, ceilings '
                                        'and triggers used for the floating load. If a proposed result '
                                        'depends on a trigger that the comparison does not identify, I '
                                        'would withhold that result until the condition is clear. '
                                        'Otherwise the buyer cannot tell what the modeled price '
                                        'represents. [Ecom-Energy — nd0_kHUHPAE @ 00:03:37]'},
                            {'name': 'budget_recommendation',
                             'type': 'textarea',
                             'prompt': 'Write the recommendation for a buyer whose expiring supply price '
                                       'is no longer available. Distinguish the effect of selecting a '
                                       'competitive current offer from actual savings against the previous '
                                       'contract and name the budget objective the proposal can support.',
                             'example': 'I would tell the buyer that the recommended bid limits the '
                                        'increase under current conditions but does not beat the expiring '
                                        'contract. The choice is still meaningful: the available offers '
                                        'have different budget consequences. I would present the smaller '
                                        'increase as the reason to select the bid, not describe it as a '
                                        'bill reduction. [Ecom-Energy — nd0_kHUHPAE @ 00:02:34]'}],
                 'completion_gate': 'Present the bid only when the buyer, authority, procurement volume '
                                    'and price basis are clear. Identify unresolved supplier acceptance or '
                                    'floating-price conditions, confirm the offer is still open and '
                                    'describe the expected budget change without recasting an increase as '
                                    'savings.'},
                {'worksheet_id': 'ws-04',
                 'number': 4,
                 'title': 'Community solar: follow the credit from allocation to exit',
                 'purpose': 'Decide whether a subscription fits the account by following the credit '
                            'through the utility bill and the subscription invoice. Distinguish a discount '
                            'on usable credits from a reduction in the entire bill, and identify who bears '
                            'the cost when the allocation exceeds consumption.',
                 'chapter_ref': 'Q7-Q8',
                 'instructions': ['Start with the account that will receive the credit. Check the utility '
                                  'service area and program availability rather than relying on a general '
                                  'description of community solar.',
                                  'Use consumption history to examine the proposed allocation. Keep the '
                                  "utility's valuation of solar credits separate from the developer's "
                                  'charge for those credits.',
                                  'Trace the project from construction through generation to billing. Do '
                                  'not book savings merely because the subscriber has signed an agreement.',
                                  'Compare the price adjustment and exit language with the sales '
                                  'description. Record where the agreement permits a change that the '
                                  'subscriber might not notice on an invoice.',
                                  'Close the review with the credit balance on the utility statement. If '
                                  'it is accumulating, prepare a request to reduce the allocation or '
                                  'cancel rather than treating unused credits as cash.'],
                 'fields': [{'name': 'Account eligibility',
                             'type': 'textarea',
                             'prompt': 'Identify the electricity account intended for enrollment and '
                                       'describe what still needs confirmation about its location. Explain '
                                       'why possession of a utility bill does not, by itself, establish '
                                       'that the household can subscribe to an available project. '
                                       '[EnergySage — S7K0JTQV6NY @ 00:00:51]',
                             'example': 'I have the household electricity bill, but I would not hand it '
                                        'over as proof that a place on a project is available. I would ask '
                                        'whether the address is in an area with virtual net metering and '
                                        'whether a community solar program there is actually open to this '
                                        'subscriber. [EnergySage — S7K0JTQV6NY @ 00:00:51]'},
                            {'name': 'Utility credit and subscription invoice',
                             'type': 'textarea',
                             'prompt': 'Reconcile the Pepco credit with the amount Neighborhood Sun '
                                       'charges the subscriber. Name the document on which each amount '
                                       'belongs and show which difference represents savings rather than '
                                       'treating the face value of the credit as income. [Neighborhood Sun '
                                       '— gkuiTczwcT4 @ 00:02:42]',
                             'example': 'Pepco reduces the utility balance by $100.92; Neighborhood Sun '
                                        'invoices the household for $90.83 for those credits. I enter '
                                        '$10.09 as the saving on this invoice. Keeping the subscription '
                                        'payment beside the credit makes clear why the reduction printed '
                                        'on the utility statement is not the amount the household keeps. '
                                        '[Neighborhood Sun — gkuiTczwcT4 @ 00:02:42]'},
                            {'name': 'Scope of the discount',
                             'type': 'textarea',
                             'prompt': 'Explain the offer to a subscriber who expects the advertised '
                                       'discount to apply to everything on the utility statement. Use the '
                                       'covered electricity and the subscription payment to identify the '
                                       'base to which the discount actually applies. [EnergySage — '
                                       'S7K0JTQV6NY @ 00:01:24]',
                             'example': 'In the EnergySage illustration the utility bill is $120 per '
                                        'month, but the subscriber buys $100 worth of electricity through '
                                        'the project. The $90 payment goes to the community solar '
                                        'provider. I apply the 10% discount to the covered amount and '
                                        'leave the uncovered utility balance out of that discount '
                                        'calculation. [EnergySage — S7K0JTQV6NY @ 00:01:24]'},
                            {'name': 'Consumption evidence and release terms',
                             'type': 'textarea',
                             'prompt': 'Set out the consumption evidence SUNation uses to size a household '
                                       'subscription. Record what the subscriber can do if the arrangement '
                                       'no longer fits, distinguishing the absence of upfront charges from '
                                       'the ability to leave immediately. [SUNation Energy — dGwx_kbLKlM @ '
                                       '00:02:10]',
                             'example': 'I would give SUNation the past 12 months usage so the proposed '
                                        'share reflects what the home has used. My account note would say '
                                        'that SUNation describes no upfront charges, but says I can opt '
                                        'out after one year with 60 days notice. I would not describe that '
                                        'as immediate cancellation. [SUNation Energy — dGwx_kbLKlM @ '
                                        '00:02:10]'},
                            {'name': 'Construction and invoice clock',
                             'type': 'textarea',
                             'prompt': 'Describe the status of the assigned farm and identify the event '
                                       'that starts the invoice clock. Prepare an explanation for a '
                                       'subscriber waiting for credits who has heard a construction '
                                       'estimate but has not heard whether generation has started. '
                                       '[Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]',
                             'example': 'For a Nautilus farm still under construction, I record the stated '
                                        '6 to 9 months wait before power flows. I record the first invoice '
                                        'within 1 to 3 billing cycles separately because that timing '
                                        "follows energization. I would ask about the farm's operating "
                                        'status before interpreting the missing invoice as a billing '
                                        'error. [Nautilus Solar Energy — 3fhxki2OxQo @ 00:01:21]'},
                            {'name': 'Escalator test',
                             'type': 'textarea',
                             'prompt': 'Compare the direction of the subscription price with the direction '
                                       'assumed for the utility price. Explain how an initially favorable '
                                       'spread could reverse, and state which price adjustment provision '
                                       'you would seek before accepting the opening comparison. [Solar '
                                       'Insure — IzrGXQ4W_h0 @ 00:06:02]',
                             'example': 'Solar Insure starts with solar at 16 cents a kilowatt-hour '
                                        'against 18 cents for utility power. With a 3% annual escalator '
                                        'and utility growth of 2%, the comparison turns unfavorable by '
                                        'year 15. I would ask for a 0% escalator rather than carry the '
                                        'attractive opening spread through the contract unchanged. [Solar '
                                        'Insure — IzrGXQ4W_h0 @ 00:06:02]'},
                            {'name': 'Allocation mismatch',
                             'type': 'textarea',
                             'prompt': "Write the subscriber's objection to an allocation that looks "
                                       'attractive at the quoted discount but exceeds the power the '
                                       'household uses. Explain what remains payable to the developer and '
                                       'how that changes the comparison with not subscribing. [Maine '
                                       'Public — 4lGsFUVJv3Q @ 00:02:43]',
                             'example': 'My objection is not that the advertised discount is necessarily '
                                        'wrong. It is that I can owe the developer for solar energy as if '
                                        'I had used it when I did not. I would compare what I actually use '
                                        'with what I must pay for before deciding whether enrollment '
                                        'leaves me better off. [Maine Public — 4lGsFUVJv3Q @ 00:02:43]'},
                            {'name': 'CMP balance review',
                             'type': 'textarea',
                             'prompt': 'Describe where to look for accumulated credits on the CMP '
                                       'statement and what request to make if the balance keeps building. '
                                       'Distinguish the utility document that reveals the problem from the '
                                       'company that can change the subscription. [WMTW-TV — VMB7M5riKuc @ '
                                       '00:03:15]',
                             'example': 'I would open the detailed pages of the CMP bill instead of '
                                        'stopping at the amount due. If the credit position shows that '
                                        'credits are stacking up, I would call the solar company about '
                                        'reducing the subscription or canceling it. The balance I found on '
                                        'the utility statement is the reason for that request. [WMTW-TV — '
                                        'VMB7M5riKuc @ 00:03:15]'},
                            {'name': 'Subscription change authority',
                             'type': 'textarea',
                             'prompt': 'Identify language that could allow a provider to enlarge the '
                                       'subscription without notifying the subscriber. Explain what to '
                                       'check before attributing an unexpected invoice to a larger '
                                       "allocation when the solar company's billing cycle differs from "
                                       "CMP's. [WMTW-TV — VMB7M5riKuc @ 00:03:56]",
                             'example': 'I would lay the subscription invoice beside the CMP statement and '
                                        'check the periods they cover before deciding the allocation has '
                                        'changed. Then I would read the agreement for permission to '
                                        'increase the subscription without notice. Different billing '
                                        'periods can complicate the comparison, but they do not answer the '
                                        "question about the provider's authority. [WMTW-TV — VMB7M5riKuc @ "
                                        '00:03:56]'},
                            {'name': 'Bond beneficiary',
                             'type': 'textarea',
                             'prompt': 'Identify the party the subscription manager bond is designed to '
                                       'protect and the event it addresses. Draft a response to a '
                                       'subscriber who thinks the existence of the bond resolves concerns '
                                       'about whether the subscription will save money. [Rob Freeman | '
                                       'Insuring The Built Environment — e8LktMXjkfQ @ 00:01:33]',
                             'example': 'The bond Freeman describes protects the organization designing '
                                        'the community solar program in the event of default by the '
                                        'developer or the subscription manager. That tells me who the '
                                        'protection is for and what triggers it. It does not establish '
                                        'that my allocation matches my consumption or that my bill will '
                                        'fall. [Rob Freeman | Insuring The Built Environment — e8LktMXjkfQ '
                                        '@ 00:01:33]'}],
                 'completion_gate': 'Proceed only when the subscriber can identify usable credits, the '
                                    'payment due for them, the expected start of billing and the route out '
                                    'of an oversized allocation. Leave the decision open if the spread '
                                    'depends on ignoring a price increase or treating an accumulating '
                                    'credit balance as savings.'},
                {'worksheet_id': 'ws-05',
                 'number': 5,
                 'title': 'Dispatch to settlement: test a participation offer',
                 'purpose': 'Evaluate what an operator may do with a battery or flexible load, what the '
                            'participant pays when the operator acts, and what evidence supports a reward. '
                            'Keep household tariff exposure distinct from the wholesale conditions that '
                            'can make flexibility valuable to the grid.',
                 'chapter_ref': 'Q9-Q10',
                 'instructions': ["Read the participation agreement for the operator's control rights "
                                  'before describing any reward. Record what remains available for the '
                                  "household's own use.",
                                  'Use the battery app to follow grid charging and discharging separately. '
                                  'Look after the charge for evidence of export rather than treating an '
                                  'operator command as a completed sale.',
                                  'Separate joining, staying connected and responding to an event. A '
                                  'credit associated with enrollment is not evidence that a particular '
                                  'dispatch was profitable.',
                                  'For a business, describe which operations can be adjusted and which '
                                  "assets would support participation. Keep an operator's revenue example "
                                  'attached to its qualifying circumstances.',
                                  'Explain dispatch timing, settlement timing and reserve conditions in '
                                  'their market context. Do not transfer a wholesale price directly into a '
                                  'household earnings estimate.'],
                 'fields': [{'name': 'Control granted',
                             'type': 'textarea',
                             'prompt': 'Summarize what the owner grants the operator under the '
                                       'participation agreement without implying that ownership changes '
                                       'hands. Explain how the same battery can supply the household while '
                                       'also responding to coordinated commands alongside batteries at '
                                       'other homes. [Solar Choice — cfa3Po4GejU @ 00:01:09]',
                             'example': 'The owner keeps the battery. What the agreement grants is '
                                        'authority over an agreed portion, which the operator can direct '
                                        'to charge, hold energy or discharge with other participants. I '
                                        "would describe the household's use at sunset separately from the "
                                        'energy the operator is permitted to manage under that agreement. '
                                        '[Solar Choice — cfa3Po4GejU @ 00:01:09]'},
                            {'name': 'Credit eligibility',
                             'type': 'textarea',
                             'prompt': "Separate AGL's reward for bringing an eligible battery from "
                                       'rewards connected with continued participation and operator use. '
                                       'Write a ledger description that would let an owner recognize the '
                                       'reason for a credit without assuming that every credit records an '
                                       'export. [AGL Energy — oNCccLBhfVI @ 00:00:18]',
                             'example': 'I enter the $200 bonus as an eligible battery signup credit, not '
                                        'as proceeds from selling energy during a dispatch. I label '
                                        'rewards for staying connected separately from event credits when '
                                        'AGL uses the battery. That way the signup amount cannot make an '
                                        'otherwise costly event look profitable in the event record. [AGL '
                                        'Energy — oNCccLBhfVI @ 00:00:18]'},
                            {'name': 'Directional app totals',
                             'type': 'textarea',
                             'prompt': "Transcribe Peacock's app totals with their direction and "
                                       'observation period intact. Explain why an owner reviewing '
                                       'participation should retain the import entry alongside the '
                                       'discharge entry instead of presenting the discharge total as the '
                                       'complete record of operator activity. [SolarQuotes — xCYDRlpPITE @ '
                                       '00:00:54]',
                             'example': 'Across four years Peacock records 26.1 kilowatt hours charged '
                                        'from the grid under AGL control and 32.9 kilowatt hours '
                                        'discharged. I keep the app totals in separate columns labeled by '
                                        'direction. The discharge column tells me about energy sent out, '
                                        'but not how much grid energy the operator put into the battery. '
                                        '[SolarQuotes — xCYDRlpPITE @ 00:00:54]'},
                            {'name': 'Pre-sunset event finding',
                             'type': 'textarea',
                             'prompt': 'Prepare a finding on the pre-sunset charge by following the trace '
                                       'into the subsequent discharge period. State who paid for the grid '
                                       'energy and distinguish what the trace shows from what remains '
                                       "unknown about the operator's reason for acting. [SolarQuotes — "
                                       'xCYDRlpPITE @ 00:02:26]',
                             'example': 'Peacock saw AGL charge his battery from the grid before sunset, '
                                        'but the subsequent trace showed little or no export of that '
                                        'energy. He paid for the grid charge. I would record the import as '
                                        'a cost to him and leave the dispatch rationale unresolved rather '
                                        'than invent an explanation AGL did not provide. [SolarQuotes — '
                                        'xCYDRlpPITE @ 00:02:26]'},
                            {'name': 'Tariff durability',
                             'type': 'textarea',
                             'prompt': 'Describe the tariff assumption behind an attractive opening '
                                       'calculation and explain why it may not hold throughout '
                                       'participation. Identify what the owner should reconsider when the '
                                       'prices used to value imports and exports no longer resemble the '
                                       'opening offer. [SolarQuotes — xCYDRlpPITE @ 00:05:06]',
                             'example': 'I would label the calculation based on the offered rates as an '
                                        'opening comparison only. If those rates change, I need to revisit '
                                        'what the household pays for energy and what it receives, rather '
                                        'than rely on the result I obtained at signup. Peacock cautions '
                                        "against extending the initial maths over the plan's life. "
                                        '[SolarQuotes — xCYDRlpPITE @ 00:05:06]'},
                            {'name': 'Changed household load',
                             'type': 'textarea',
                             'prompt': "Describe how a change in the household's transport can alter the "
                                       'value of remaining with the VPP retailer. Identify the competing '
                                       'tariff feature that becomes relevant and the participation '
                                       'constraint that prevents a simple comparison based only on battery '
                                       'rewards. [SolarQuotes — xCYDRlpPITE @ 00:05:46]',
                             'example': 'After buying electric cars, Peacock wanted access to another '
                                        "retailer's overnight charging plan. Remaining tied to AGL "
                                        'mattered because his household now had a reason to value '
                                        'overnight imports differently. I would bring that forgone tariff '
                                        'choice into the decision rather than evaluating continued '
                                        'participation solely from credits associated with the battery. '
                                        '[SolarQuotes — xCYDRlpPITE @ 00:05:46]'},
                            {'name': 'Facility response menu',
                             'type': 'textarea',
                             'prompt': 'Write an operational description of how a facility could respond '
                                       'to a request to reduce demand. Distinguish changing the work being '
                                       'done from shifting demand to distributed generation, so that the '
                                       'proposed response names something the site can actually adjust. '
                                       '[CPower Energy — PPD8Nq2Oxw4 @ 00:01:17]',
                             'example': 'I would ask operations whether lighting could be reduced, HVAC '
                                        'settings adjusted or non-essential work temporarily halted. If '
                                        'distributed generation is available, I would describe shifting '
                                        'demand to that asset separately. The response note should name '
                                        'the equipment or operation involved rather than merely say that '
                                        'the facility will help balance the grid. [CPower Energy — '
                                        'PPD8Nq2Oxw4 @ 00:01:17]'},
                            {'name': 'Manufacturer participation screen',
                             'type': 'textarea',
                             'prompt': "Evaluate whether Caldwell's manufacturer revenue example is "
                                       'relevant to the proposed site. Identify the asset condition '
                                       'attached to the example and write the question that must be '
                                       'answered before the business uses that experience in its '
                                       'participation decision. [Green Energy Futures — Ir2URby8K-8 @ '
                                       '00:01:48]',
                             'example': 'Does this manufacturer actually have an on-site generator or '
                                        "storage available for curtailment participation? Caldwell's "
                                        'example of upwards of about 50,000 a year concerns smaller '
                                        "manufacturers with those assets. I would record the site's answer "
                                        'before carrying the example into a budget; being a manufacturer '
                                        'does not itself establish the same opportunity. [Green Energy '
                                        'Futures — Ir2URby8K-8 @ 00:01:48]'},
                            {'name': 'Dispatch versus settlement',
                             'type': 'textarea',
                             'prompt': 'Explain to the person reviewing a market event why the dispatch '
                                       'record and the settlement record need not use the same interval. '
                                       'Label the time basis of each record before using either to '
                                       'describe when the resource acted or was settled. [Modo Energy — '
                                       'XI_jBuTAtB0 @ 00:25:54]',
                             'example': 'In the ERCOT market description, dispatch occurs every 5 minutes '
                                        'while settlement happens on a 15-minute basis. I mark the '
                                        'operating record as dispatch and the financial record as '
                                        'settlement. I would not interpret the settlement interval as '
                                        'evidence that dispatch waited for the settlement period to finish '
                                        'before the resource could act. [Modo Energy — XI_jBuTAtB0 @ '
                                        '00:25:54]'},
                            {'name': 'Reserve adder assumption',
                             'type': 'textarea',
                             'prompt': 'State how you would treat scarcity adders in a participation '
                                       'estimate prepared under ordinary operating conditions. Distinguish '
                                       'the existence of a mechanism for adding to market prices from '
                                       'evidence that the mechanism typically supplies revenue to a '
                                       'participating asset. [Modo Energy — XI_jBuTAtB0 @ 00:30:15]',
                             'example': 'I leave routine scarcity adder revenue out of the estimate. '
                                        "Modo's market lead reports that the adders have a value of $0 per "
                                        'megawatt hour the majority of the time. Their existence matters '
                                        'for understanding exceptional prices, but does not give the owner '
                                        'a standing payment to include in the ordinary case. [Modo Energy '
                                        '— XI_jBuTAtB0 @ 00:30:15]'}],
                 'completion_gate': 'Release the assessment when control rights, credit triggers, imports, '
                                    'exports and tariff assumptions are identifiable. For a facility, name '
                                    'the adjustable operation or available asset. Hold any earnings claim '
                                    'that depends on unexplained dispatch, unverified equipment or '
                                    'treating exceptional wholesale conditions as normal.'},
                {'worksheet_id': 'ws-06',
                 'number': 6,
                 'title': 'Move-in account file: verify the meter, service and consent',
                 'purpose': 'Build an address-specific account record that answers distinct questions: '
                            'whose responsibility service is, what the meter measured, and what change the '
                            'customer actually authorized. Use the bill, meter photograph, provider '
                            'confirmation and enrollment notice for the questions each can answer.',
                 'chapter_ref': 'Q11-Q12',
                 'instructions': ['Read the lease and ask management which services are included. Confirm '
                                  'arrangements for the exact unit rather than drawing conclusions from '
                                  'working lights during a tour.',
                                  "Keep the provider's confirmation and service start date with the "
                                  'accessible meter photograph. Obtain a readable bill before copying '
                                  'account or meter details.',
                                  'Check the meter identity and reading method before comparing the '
                                  'register with the bill. Use interval records to investigate timing '
                                  'after establishing the period under review.',
                                  'Keep a move or transfer request distinct from consent to replace the '
                                  'supplier. If a caller describes a bill reduction, ask what transaction '
                                  'is actually being proposed.',
                                  'Read unfamiliar enrollment mail and compare the claimed authorization '
                                  "with the customer's record. Keep a disputed signature or incorrect "
                                  'contact detail visible in the account file.'],
                 'fields': [{'name': 'Lease and unit responsibility',
                             'type': 'textarea',
                             'prompt': 'Record how you will determine which utilities the renter must '
                                       'arrange and which the rent covers. Explain why a visible sign of '
                                       'service during the tour is not enough to establish whose name '
                                       'should be on the account. [Real-Life Ready Entertainment — '
                                       'vn4x4zCcIWY @ 00:01:21]',
                             'example': 'The lights worked when I toured the apartment, but that did not '
                                        'tell me whether electricity was included in the rent. I would '
                                        'read the lease, ask management what it covers and confirm service '
                                        'for my exact unit with the company before marking electricity as '
                                        'arranged in my move file. [Real-Life Ready Entertainment — '
                                        'vn4x4zCcIWY @ 00:01:21]'},
                            {'name': 'Transfer inquiry',
                             'type': 'textarea',
                             'prompt': 'Draft the question to ask the existing provider before arranging '
                                       'replacement service at the new address. Identify the condition '
                                       'that makes a transfer worth investigating and state what you want '
                                       'confirmed about continuity rather than assuming that coverage '
                                       'establishes a transfer. [Wolfnest Property Management — '
                                       'qyFmC83-PFg @ 00:01:58]',
                             'example': 'Does my present provider serve the address I am moving to, and if '
                                        'so can my existing account transfer without interruption? I would '
                                        "keep the provider's response with my moving arrangements. Finding "
                                        'that the provider serves the address would prompt the transfer '
                                        'question, not settle whether my account has actually been '
                                        'transferred. [Wolfnest Property Management — qyFmC83-PFg @ '
                                        '00:01:58]'},
                            {'name': 'Opening account record',
                             'type': 'textarea',
                             'prompt': 'Describe the records to keep together when service is arranged for '
                                       'the apartment. Explain how the confirmation and the accessible '
                                       'meter reading serve different purposes if the renter later needs '
                                       'to reconstruct what was arranged and what the meter displayed. '
                                       '[Real-Life Ready Entertainment — vn4x4zCcIWY @ 00:06:44]',
                             'example': 'I would save the confirmation email with the account number and '
                                        'service start date, then keep a photograph of the accessible '
                                        'meter reading with that material. The email records the '
                                        'arrangement with the company. The photograph preserves what I saw '
                                        'on the meter instead of leaving me to reconstruct the display '
                                        'from memory. [Real-Life Ready Entertainment — vn4x4zCcIWY @ '
                                        '00:06:44]'},
                            {'name': 'Meter identity check',
                             'type': 'textarea',
                             'prompt': 'Write the identity check you will perform before treating a '
                                       "reading as the household's usage. Identify the feature in the "
                                       'earlier photograph that should match the meter being read and '
                                       'explain how you will handle a mismatch in the file. [DigiKey — '
                                       'QpQPYTHBMRs @ 00:05:45]',
                             'example': 'I would bring up the photograph I took of my meter and compare '
                                        'its barcode with the barcode on the meter I am reading. If the '
                                        'barcodes do not match, I would leave the reading out of my usage '
                                        'comparison. A clearly legible display still does not identify it '
                                        'as my meter. [DigiKey — QpQPYTHBMRs @ 00:05:45]'},
                            {'name': 'Consumption since billed reading',
                             'type': 'textarea',
                             'prompt': 'Set up the subtraction that answers how much electricity the '
                                       'household has used since the reading on its bill. Name the source '
                                       'of the earlier reading and the later reading, and specify what '
                                       'period the resulting difference actually describes. [BounceEnergy '
                                       '— nmx7g8oKeqY @ 00:01:59]',
                             'example': 'I find the recorded meter reading on the electricity bill and '
                                        'copy the reading now showing on the meter. I subtract the billed '
                                        'reading from the current reading. The result describes use since '
                                        'the reading recorded on the bill, not the consumption during the '
                                        'billing period that ended with that earlier reading. '
                                        '[BounceEnergy — nmx7g8oKeqY @ 00:01:59]'},
                            {'name': 'Elapsed-use average',
                             'type': 'textarea',
                             'prompt': 'Describe how to turn the change between dated readings into a '
                                       'daily average without counting the initial observation as elapsed '
                                       'time. Explain what the starting observation contributes to the '
                                       'calculation even though it does not represent a completed day. '
                                       '[Doug Haskins — 3G9I1unyOqY @ 00:03:04]',
                             'example': 'I use the opening observation as the baseline for the change in '
                                        'meter readings. For the denominator I use the days that elapsed '
                                        'after that observation, not the number of dates written in my '
                                        'notebook. Haskins reports 10 kilowatt hours per day for his '
                                        'example; my result must come from my readings. [Doug Haskins — '
                                        '3G9I1unyOqY @ 00:03:04]'},
                            {'name': 'Interval evidence request',
                             'type': 'textarea',
                             'prompt': 'Identify who collects the Texas interval data and where the retail '
                                       'customer can look for it. Draft a request that distinguishes the '
                                       'company operating the lines from the provider displaying the '
                                       'record when the household wants to inspect the timing of use. '
                                       '[Rhythm Energy — gIx4HBvYwEs @ 00:01:18]',
                             'example': 'I would ask my retail electricity provider where its account '
                                        'portal displays my interval usage. Rhythm explains that the TDU '
                                        'owning the lines collects the interval data and the retailer can '
                                        'access and display it. I would not describe the portal as '
                                        'evidence that the retail provider itself operates the wires or '
                                        'collects the readings. [Rhythm Energy — gIx4HBvYwEs @ 00:01:18]'},
                            {'name': 'Recorded call boundary',
                             'type': 'textarea',
                             'prompt': 'Prepare a response to a caller who asks for a recorded reading of '
                                       'the account number while describing lower rates. State what you '
                                       'decline to supply and how you can challenge the request without '
                                       'turning the account information over to the caller. [TrixieTricks '
                                       '- Scam Fighter — uqEDmGwHgl0 @ 00:13:59]',
                             'example': 'I would not read the number from my light bill into the '
                                        'recording. If the representative says the number is already on '
                                        'file, I can ask the representative to read what is there rather '
                                        'than supply it myself. Interest in a lower bill is not an '
                                        'instruction from me to enroll with another supplier. '
                                        '[TrixieTricks - Scam Fighter — uqEDmGwHgl0 @ 00:13:59]'},
                            {'name': 'Unexpected enrollment notice',
                             'type': 'textarea',
                             'prompt': 'Describe how you will handle an unfamiliar supplier letter that '
                                       'resembles advertising. State what you need to establish about the '
                                       'apparent enrollment before filing the letter away, and explain why '
                                       'its appearance is a poor basis for discarding it. [FOX43 News — '
                                       'kXnLrmP-Wm8 @ 00:00:47]',
                             'example': 'I would open the unfamiliar letter and read whether it says I '
                                        'have been enrolled with the supplier. The York County customer '
                                        "nearly dismissed Indra's letter as junk. I would put the notice "
                                        'with my account records and check it against what I actually '
                                        'requested instead of treating its appearance as evidence about '
                                        'its contents. [FOX43 News — kXnLrmP-Wm8 @ 00:00:47]'},
                            {'name': 'Disputed authorization record',
                             'type': 'textarea',
                             'prompt': 'Compare the identifying details on a disputed enrollment document '
                                       "with the customer's account of consent. Distinguish details that "
                                       'match from details the customer disputes, and explain why accurate '
                                       'address information does not settle whether the customer signed '
                                       'the document. [FOX43 News — kXnLrmP-Wm8 @ 00:01:37]',
                             'example': "In the reported case the document had the customer's real name "
                                        'and address, but the phone number was fake and the signature was '
                                        'disputed. I would list the matching details and the disputed '
                                        "details separately. Someone's knowledge of the service address "
                                        "does not answer the customer's objection that the enrollment was "
                                        'not authorized. [FOX43 News — kXnLrmP-Wm8 @ 00:01:37]'}],
                 'completion_gate': 'Close the move-in file only when the service arrangement for the unit '
                                    'can be distinguished from any supplier change, and the usage '
                                    'comparison can be traced to the correct meter and reading period. '
                                    'Keep an unexpected enrollment open as disputed rather than accepting '
                                    'a matching name and address as consent.'}]}
