# Chapter 11: Smart Meters, Interval Data, and Usage Verification

*Reading digital and time-of-use meters, Smart Meter Texas registration, in-home displays and monitors, Green Button downloads, meter data security, and plug-level power monitoring*

> THE BIG MONEY PLAYBOOKS · THE FUCK YOU MONEY CLUB

## Executive Summary

A high Texas bill raises a question the customer can check at the meter: how much electricity has been used since the reading on the bill? BounceEnergy takes the difference between the readings. Rhythm Energy looks inside the period instead. The wires utility collects interval data, and the retail provider can display it in the customer's account. That view shows when consumption peaks and what remains overnight. Rhythm recommends moving flexible loads away from peak hours on its time-of-use plan. Mike Gray finds a different reason time-of-use billing works at his DTE meter: his grid-tied solar already covers most daytime needs. His consumption from the grid rises as solar production falls, even when little has changed inside the house. [BounceEnergy — nmx7g8oKeqY @ 00:01:59] [Rhythm Energy — gIx4HBvYwEs @ 00:01:55] [Mike Gray Engineering — JYLyjhMR4II @ 00:05:06]

### Key Metrics

| Metric | Value | Confidence | Source |
| --- | --- | --- | --- |
| Texas interval observations | 96 data points per day | 🏷️ ATTRIBUTED_PRACTITIONER_CLAIM | [Rhythm Energy — gIx4HBvYwEs @ 00:00:57] |
| Southern California Edison usage history | 36 months | 🏷️ ATTRIBUTED_PRACTITIONER_CLAIM | [GardenShop.Pro — 9tesO03gPVg @ 00:02:59] |
| Worked daily consumption average | 10 kilowatt hours per day | 🏷️ ATTRIBUTED_PRACTITIONER_CLAIM | [Doug Haskins — 3G9I1unyOqY @ 00:03:04] |

## The Practitioner Consensus

When the weather changes in Texas and a bill comes in higher than usual, BounceEnergy hears from customers who suspect the meter was misread or has stopped working properly. BounceEnergy identifies who actually took the reading: the local utility reads the meter and sends the information to BounceEnergy for the bill. The customer can request a reread from the utility, but BounceEnergy says a charge of up to $80 may follow if the meter is functioning normally. [BounceEnergy — nmx7g8oKeqY @ 00:00:35] Rhythm Energy describes what happens between bills. The digital meter transmits consumption electronically to the utility rather than requiring a technician to come out and read a spinning dial. In deregulated Texas the TDU owns the lines and collects the interval readings; the retail electricity provider can access them and display them in its account portal. Look for energy usage or an interval data view rather than just the bill total. The 15-minute intervals show when the household uses the most electricity and what its overnight baseline looks like. [Rhythm Energy — gIx4HBvYwEs @ 00:01:18] AEP Texas describes the same practical advantage for a home or business: inspect consumption day by day and hour by hour rather than waiting for the monthly bill to arrive. [AEPTexas — S9iabHX9tmU @ 00:00:18]

At a CenterPoint meter, Dennis waits for the label at the upper left of the display before taking down a number. The register marked 01H is the kilowatt hour reading. Read it at the start of the period of interest, come back at the end, and subtract the earlier reading from the later one. The period can be a day, a week or a month; the difference belongs to the period the customer actually measured. The display also cycles to KVA demand, which Dennis identifies with general or commercial accounts rather than the reading a residential customer normally wants. [CenterPoint Energy — u21YAMOIV1k @ 00:00:49] BounceEnergy uses the reading already recorded on the last bill as the starting point. Read the digital usage register from left to right and subtract that billed reading from the number now on the meter to find kilowatt hours used since the last read. [BounceEnergy — nmx7g8oKeqY @ 00:01:59] Los Angeles Department of Water and Power adds a meter-specific check: some meters have a constant marked on the face. Where it applies, multiply the difference by that constant to get the kilowatt hours used and billed for the period. Its digital displays can be programmed for different combinations of readings. [Los Angeles Department of Water and Power — b-1hJKHmkWA @ 00:00:47]

An hourly spike has a time attached to it; the customer can supply the account of what was running. GardenShop.Pro describes a Southern California Edison user who remembered starting laundry and using a hair dryer between 8:00 and 9:00 a.m. The spike on the usage chart corresponded to that activity. Looking at the bars for the surrounding hours let the user see when demand was high relative to the rest of the morning. [GardenShop.Pro — 9tesO03gPVg @ 00:03:47] Matt at Goose Reviews takes a narrower measurement when he wants to know what a particular appliance uses. He plugs a power monitor into the outlet, selects kilowatt hours and plugs a space heater into the monitor. With the heater on high, he can watch the elapsed time and the kilowatt hour count; he can reset the count when he wants to begin again. [Goose Reviews — rvwlhesFJ9A @ 00:00:35] Zach at DigiKey draws the distinction explicitly. Reading his home's meter gives him total household consumption, with updates dependent on how often his meter transmits. His current transformers let him measure individual branch circuits and see changes second by second, but took more effort to build and install. [DigiKey — QpQPYTHBMRs @ 00:10:32]

**What to read depends on which usage question needs an answer. [CenterPoint Energy — u21YAMOIV1k @ 00:00:49]**

| Usage question | Reading or observation | Expert Source |
| --- | --- | --- |
| Who collects interval readings before they appear in a Texas retail account? | The utility that owns the lines collects the interval data. | [Rhythm Energy — gIx4HBvYwEs @ 00:01:18] |
| How much electricity has been used since the billed reading? | Subtract the reading on the bill from the current usage reading. | [BounceEnergy — nmx7g8oKeqY @ 00:01:59] |
| Which register measures usage over a chosen period at CenterPoint? | Take the difference between successive observations of the 01H register. | [CenterPoint Energy — u21YAMOIV1k @ 00:00:49] |
| What changes when the meter face specifies a constant? | Multiply the difference in readings by that particular meter's constant. | [Los Angeles Department of Water and Power — b-1hJKHmkWA @ 00:00:47] |
| What household activity corresponded to the morning spike at SCE? | The user remembered starting laundry and using a hair dryer. | [GardenShop.Pro — 9tesO03gPVg @ 00:03:47] |
| How can a customer measure the space heater by itself? | Plug the heater into the outlet monitor and watch its kilowatt hour count. | [Goose Reviews — rvwlhesFJ9A @ 00:00:35] |

## Exact Street Mechanics, Tools & Numbers

For Smart Meter Texas, AEP Texas starts with an installed smart meter and an electric bill. Use the meter number and ESI ID from the bill, select Register Now and create the account. Once registered, the customer can analyze and print reports of daily and monthly electricity use. [AEPTexas — S9iabHX9tmU @ 00:00:56] Diego Rodriguez of EG Solar Pro Club wants a legible bill because the identifying numbers are in small print. In his Texas example he searches for Amigo Energy, selects the provider and creates a user ID. His own signup did not go smoothly: he had to call for his account details rather than simply following a password link. [EG Solar Pro Club — qrkahJqfmYc @ 00:02:56] Once inside, he opens Smart Meters, chooses Add a Smart Meter and gives the entry a description he will remember. He uses the full service identifier, selects the provider and enters the meter number from the bill. [EG Solar Pro Club — qrkahJqfmYc @ 00:04:52] For a proposal he selects the added meter, opens its energy data and requests monthly billing information for the last 12 months. He submits the date range, saves a screenshot for use when designing the proposal, then returns to Smart Meters and confirms removal of the meter. [EG Solar Pro Club — qrkahJqfmYc @ 00:06:44]

At Southern California Edison, GardenShop.Pro logs in with the current email address and password. For a new registration, have the 12-digit SCE account number from the paper bill and the billing address zip code ready. The verification email contains a link that must be clicked within 24 hours to activate the account. [GardenShop.Pro — 9tesO03gPVg @ 00:01:37] From My Account, open Usage in the main menu and select Usage Details for the historical view. GardenShop.Pro reports history going back 36 months, with CSV or XML downloads through the Green Button tool. Keep the account number handy in case the portal asks for verification during access. [GardenShop.Pro — 9tesO03gPVg @ 00:02:59] Rhythm Energy uses the Texas retail account's interval view to select something the customer can actually move: a dishwasher run, laundry or an EV charge. Find the hours when use spikes, then shift the activity into off-peak hours. Rhythm distinguishes moving a load from making it disappear. On its Power Shift time-of-use plan the retail energy price varies with actual grid demand, going up with higher demand and down with lower demand. The interval readings are what let the provider price usage according to when it occurred. [Rhythm Energy — gIx4HBvYwEs @ 00:02:15]

Doug Haskins works from a series of meter readings to a daily average. In his sample, the change in the meter reading is 20 kilowatt hours. The initial observation starts the clock; it does not represent an elapsed day. Two days pass between the initial and final observations, so his average is 10 kilowatt hours per day. Dividing by the number of readings instead would count time that never passed. [Doug Haskins — 3G9I1unyOqY @ 00:02:40] For cost, Haskins multiplies energy used by cost per kilowatt hour. His fictitious example uses 10 cents per kilowatt hour and comes to $1 per day, not a measured household bill. [Doug Haskins — 3G9I1unyOqY @ 00:04:38] Mike Gray's DTE meter needs a different reading for each part of his grid-tied solar account. He finds 19 kilowatt hours consumed off peak and two kilowatt hours consumed at peak. The 42 kilowatt hours contributed to the grid appear on a separate screen; he pays retail for purchases and sells to the utility at wholesale. [Mike Gray Engineering — JYLyjhMR4II @ 00:03:18] His chart shows why the timing matters: solar usually covers his needs during the peak period, but his consumption from the grid goes back up as solar fades. He favors time-of-use billing for his installation, not necessarily for everybody. [Mike Gray Engineering — JYLyjhMR4II @ 00:05:27]

**Tools for selecting a period and keeping its consumption record. [AEPTexas — S9iabHX9tmU @ 00:00:37]**

| Task | Execution | Expert Source |
| --- | --- | --- |
| Collect monthly usage for the property in a Texas proposal. | Select the added meter and request monthly billing information for the last 12 months. | [EG Solar Pro Club — qrkahJqfmYc @ 00:06:01] |
| Retain the Texas usage view for later proposal design. | Save a screenshot before returning to the meter list and confirming removal. | [EG Solar Pro Club — qrkahJqfmYc @ 00:06:44] |
| Download usage history from the Southern California Edison account. | Open Usage Details and use Green Button for CSV or XML. | [GardenShop.Pro — 9tesO03gPVg @ 00:03:16] |
| See average usage on the Oncor in-home monitor. | Use the slash button rather than the plus button to select average usage. | [Oncor — XIBXsKjE53k @ 00:01:26] |
| Inspect electricity history separately from gas on the in-home display. | Select the electricity mode and use the arrows to review previous weeks. | [Ultra Value Tech — cW3jlJrk0GE @ 00:00:20] |
| Measure daily average energy from a sequence of meter readings. | Divide the change in kilowatt hours by the days that actually elapsed. | [Doug Haskins — 3G9I1unyOqY @ 00:03:04] |

**SOP — Standard Operating Procedure**

1. Register at Smart Meter Texas
   - Start with the electric bill.
   - After meter installation, use the meter number and ESI ID from the bill to register the account. [AEPTexas — S9iabHX9tmU @ 00:00:56]
2. Add the property meter
   - Open Smart Meters and select Add a Smart Meter.
   - Enter a memorable description and the full service identifier, select the provider and copy the meter number from the bill. [EG Solar Pro Club — qrkahJqfmYc @ 00:04:52]
3. Request the billing history
   - Select the new meter and open its energy data.
   - Choose monthly billing information, set the range for the last 12 months and submit the update. [EG Solar Pro Club — qrkahJqfmYc @ 00:06:01]
4. Keep the proposal record
   - Save the usage view before removing the meter.
   - Rodriguez saves a screenshot in his photos for proposal design, returns to Smart Meters, selects Remove and confirms. [EG Solar Pro Club — qrkahJqfmYc @ 00:06:44]

> **INSIDER PRO-TIPS — Check the property, the register and the period**
> 
> When managing several properties at Southern California Edison, verify the selection in the account drop-down before exploring usage. [GardenShop.Pro — 9tesO03gPVg @ 00:05:33]
> - Use a legible PDF or photograph of the Texas bill so the small service and meter identifiers can be read. [EG Solar Pro Club — qrkahJqfmYc @ 00:04:52]
> - At CenterPoint, all eights indicate a display segment check; the flashing between registers is normal. [CenterPoint Energy — u21YAMOIV1k @ 00:03:24]
> - Check whether the particular digital meter requires a multiplier rather than assuming that it does. [Doug Haskins — 3G9I1unyOqY @ 00:00:37]
> - For SCE alerts, complete the final confirmation code or link; selecting the notification alone does not activate it. [GardenShop.Pro — 9tesO03gPVg @ 00:04:48]

## Where Practitioners Disagree & Alternative Playbooks

BounceEnergy and the Los Angeles Department of Water and Power give opposite directions for working across an analog meter face. In Texas, BounceEnergy starts on the left and moves right, writing down the number each hand has just passed. The direction of travel changes from dial to dial. When a hand looks as though it sits directly on a number, BounceEnergy checks the dial immediately to its right. If that hand has just passed zero, record the number the left hand points to; if it has not passed zero, use the number the left hand last passed. That distinction matters even when the pointer appears to leave little room for doubt. [BounceEnergy — nmx7g8oKeqY @ 00:01:06] The Los Angeles utility begins on the right, records the number the pointer is on or has last passed, and continues to the left. It writes the digits from right to left as well. Its billing check continues beyond copying the digits: subtract the previous reading from the current reading, then look on the meter face for a constant. Where a constant appears, multiply the difference by that meter's constant to obtain the kilowatt hours used for the period. [Los Angeles Department of Water and Power — b-1hJKHmkWA @ 00:00:29]

Diego Rodriguez wants a usage history he can put to work later, when he sits down to design a proposal. In Smart Meter Texas he selects the meter he has added, opens its energy data and changes the settings to monthly billing information. For his example he requests the last 12 months, submits the date range and inspects the result. He saves a screenshot in his photos for the proposal, then returns to the meter list, selects remove and confirms. His working record is the saved history for that property. [EG Solar Pro Club — qrkahJqfmYc @ 00:06:44] GardenShop.Pro uses Southern California Edison's Usage Details to answer a different question: what was happening at home when a bar rose above the surrounding hours? The example comes from a user who remembered starting laundry and using a hair dryer and could see a spike over the corresponding period. The SCE view also offers historical data going back 36 months and a Green Button download in CSV or XML. Rodriguez retains the monthly view for proposal design; the SCE user brings knowledge of the morning's activities to the hourly view rather than trying to explain the spike from the monthly bill. [GardenShop.Pro — 9tesO03gPVg @ 00:03:16]

Rhythm Energy's Texas playbook starts with when a household draws power. The TDU that owns the lines collects the interval data; the retail electricity provider can display those readings in the customer's account. Rhythm directs customers to the energy usage section to find the hours when consumption spikes. [Rhythm Energy — gIx4HBvYwEs @ 00:01:18] Its suggested changes are specific: run the dishwasher, do laundry or charge the EV during off-peak hours. The customer still does the work and still uses electricity. What changes under Rhythm's Power Shift supply plan is the price associated with the timing of that use. [Rhythm Energy — gIx4HBvYwEs @ 00:02:15] Mike Gray's DTE example turns on what his grid-tied solar supplies while the household continues using electricity. On his chart, solar production starts before the peak period. Consumption from the grid rises a little around dinner and rises again after the peak period ends. Gray says his household consumption has not really changed at that point; he is losing the solar production that had been covering it. He favors time-of-use billing for his own situation, specifically because his system handles most of his daytime needs, rather than recommending it for everybody. [Mike Gray Engineering — JYLyjhMR4II @ 00:05:06]

**Different ways to establish what was used, when, and by what**

| Question | Practitioner's method | Expert Source |
| --- | --- | --- |
| Which digit belongs in a doubtful Texas dial reading? | Inspect the neighboring dial to see whether its hand has passed zero. | [BounceEnergy — nmx7g8oKeqY @ 00:01:24] |
| How does the Los Angeles utility assemble the reading? | Begin at the right and record each digit from right to left. | [Los Angeles Department of Water and Power — b-1hJKHmkWA @ 00:00:29] |
| What record does Rodriguez keep for designing the proposal? | Save the monthly history as a screenshot before removing the selected meter. | [EG Solar Pro Club — qrkahJqfmYc @ 00:06:44] |
| What helps explain a morning spike on the SCE chart? | Compare the hour with the user's recollection of laundry and hair dryer use. | [GardenShop.Pro — 9tesO03gPVg @ 00:03:47] |
| How does Zach distinguish whole-home demand from branch loads? | His meter reports the household total; current transformers let him measure individual branch circuits. | [DigiKey — QpQPYTHBMRs @ 00:10:32] |
| How does Matt measure the space heater itself? | Select kilowatt hours on the plug-in monitor and run the heater through it. | [Goose Reviews — rvwlhesFJ9A @ 00:00:18] |

## Firsthand Failure Modes, Traps & Economics Checks

Rodriguez encountered trouble before he could see any consumption at all. He had selected the retail provider in the Smart Meter Texas search, created a user ID and submitted the signup. He expected an email but could not say from his own experience exactly what the usual password message looked like: he had to call to get his account details sent directly. He shows the temporary password he received and points to Contact Us for the help desk number. [EG Solar Pro Club — qrkahJqfmYc @ 00:03:17] Getting into the account did not mean a meter was already there. His meter list was empty. To add the customer's meter he went back to the bill for the full service identifier, the provider and the meter number. The print was small enough that he specifically wanted a legible photo or PDF. [EG Solar Pro Club — qrkahJqfmYc @ 00:04:52] GardenShop.Pro identifies a different snag for someone who can already log in to Southern California Edison's dashboard: when managing several properties, check which account is selected in the drop-down. Even with the correct property on screen, a session timeout can interrupt a download; GardenShop.Pro calls for a stable connection while working in Usage Details. [GardenShop.Pro — 9tesO03gPVg @ 00:05:33]

A high Texas bill prompts calls to BounceEnergy from customers who suspect the meter is malfunctioning or the reading is wrong. The local utility reads the meter and sends the information to BounceEnergy for the bill. A customer can ask the utility to read it again, but BounceEnergy says the customer may be billed up to $80 for that reread if the meter is functioning normally. That is a possible charge for the reread, not the retail price of the electricity consumed. [BounceEnergy — nmx7g8oKeqY @ 00:00:35] BounceEnergy's own check starts with the recorded reading on the last bill. Subtract it from the current reading to get kilowatt hours used since that bill; call customer service if the question remains. [BounceEnergy — nmx7g8oKeqY @ 00:02:15] Doug Haskins shows how a correct difference can still produce a wrong daily average. In his example the difference is 20 kilowatt hours. The initial reading marks the start, not a completed day. Only two days elapse, so the average is 10 kilowatt hours per day. Counting the initial observation as another day puts three days in the denominator even though no such additional period of use was measured. [Doug Haskins — 3G9I1unyOqY @ 00:03:04]

Gray called the utility about the unfamiliar sequence on his DTE time-of-use meter and got no explanation of how to read it. The early screens that puzzled him included the date and time, not just records of energy consumption. [Mike Gray Engineering — JYLyjhMR4II @ 00:01:08] Once he distinguished the registers, he read 19 kilowatt hours of off-peak consumption and two kilowatt hours of peak consumption. He reported 21 kilowatt hours consumed against 42 kilowatt hours contributed to the grid. His economic distinction was explicit: he paid retail for purchases and sold to the utility at wholesale. Cloudy days and ovens running could take his load above what his solar system could supply. The contributed energy and the purchased energy were separate readings, with different prices attached to them. [Mike Gray Engineering — JYLyjhMR4II @ 00:03:18] CenterPoint's Dennis explains why the arrow on a meter at a solar-equipped house can still point right on a sunny day. The panels can be generating while the house uses more than they produce. Generation then offsets some use, but power is still coming in. A leftward arrow indicates the reverse condition: the system is generating more than the house is using. [CenterPoint Energy — u21YAMOIV1k @ 00:02:45]

**Checks before treating a display or a download as evidence**

| Potential misread | Verification | Expert Source |
| --- | --- | --- |
| A successful Texas login appears to complete meter setup. | Open the meter list and check that the intended meter was actually added. | [EG Solar Pro Club — qrkahJqfmYc @ 00:04:04] |
| The chart opens but belongs to a different property. | Check the selected Southern California Edison account in the drop-down menu. | [GardenShop.Pro — 9tesO03gPVg @ 00:05:33] |
| A row of eights looks like a consumption reading. | On CenterPoint's display the eights check the segments for a manual read. | [CenterPoint Energy — u21YAMOIV1k @ 00:03:24] |
| The average uses the number of observations as elapsed days. | Count only the periods that passed after the initial meter reading. | [Doug Haskins — 3G9I1unyOqY @ 00:03:04] |
| The raw sensor value looks inconsistent with the outdoor meter. | Zach checks decimal placement because the broadcast carries more precision than the display. | [DigiKey — QpQPYTHBMRs @ 00:07:34] |
| Exported energy looks directly comparable to the cost of purchases. | Gray distinguishes retail purchases from wholesale sales when interpreting his DTE readings. | [Mike Gray Engineering — JYLyjhMR4II @ 00:03:18] |

> **OPERATOR GATE — Verify the property, register and elapsed period**
> 
> For a Texas bill check, use the reading recorded on the previous bill and the current usage reading, not the current display alone. [BounceEnergy — nmx7g8oKeqY @ 00:01:59]
> - Do not copy a service identifier from an illegible bill image; Rodriguez asks for a clear PDF or picture. [EG Solar Pro Club — qrkahJqfmYc @ 00:04:52]
> - Do not stop at selecting SCE alerts; complete the text or email confirmation that activates them. [GardenShop.Pro — 9tesO03gPVg @ 00:04:33]
> - Do not count the initial meter reading as an elapsed day when calculating average use. [Doug Haskins — 3G9I1unyOqY @ 00:03:04]
> - Do not read a rightward CenterPoint arrow as evidence that the panels have stopped producing; household use can exceed generation. [CenterPoint Energy — u21YAMOIV1k @ 00:03:01]

---

> ### “The load does not disappear. You just move it to when power costs less to produce.” [Rhythm Energy — gIx4HBvYwEs @ 00:01:55]”

## Action Checklist

- [ ] Locate the meter number and service identifier on the electric bill before registering at Smart Meter Texas. [AEPTexas — S9iabHX9tmU @ 00:00:56]
- [ ] Select the added Texas meter, open its energy data and request monthly billing information for the last 12 months. [EG Solar Pro Club — qrkahJqfmYc @ 00:06:01]
- [ ] Check the SCE property in the account drop-down before examining its usage details. [GardenShop.Pro — 9tesO03gPVg @ 00:05:33]
- [ ] Read CenterPoint's 01H usage register at the beginning and end of the chosen period and subtract the earlier reading. [CenterPoint Energy — u21YAMOIV1k @ 00:00:49]
- [ ] Use the slash button on Oncor's in-home monitor to inspect average use for the selected period. [Oncor — XIBXsKjE53k @ 00:01:26]
- [ ] Compare DTE's peak and off-peak consumption registers separately from the register for energy contributed to the grid. [Mike Gray Engineering — JYLyjhMR4II @ 00:03:00]

## Statutory & Primary Authorities

1. Rhythm Energy - How Smart Meters Work in Texas (And What to Do With the Data) [00:01:18]: Primary practitioner testimony on the TDU collecting interval data and the retail electricity provider displaying it in the customer portal. [Rhythm Energy — gIx4HBvYwEs @ 00:01:18] — <https://www.youtube.com/watch?v=gIx4HBvYwEs&t=78s>
2. CenterPoint Energy - How to read a CenterPoint Energy smart meter [00:00:49]: Primary practitioner testimony on locating the usage register and subtracting its readings to measure usage over a chosen period. [CenterPoint Energy — u21YAMOIV1k @ 00:00:49] — <https://www.youtube.com/watch?v=u21YAMOIV1k&t=49s>
3. GardenShop.Pro - How to view your Southern California Edison smart meter usage online [00:02:59]: Primary practitioner testimony on viewing usage history in Southern California Edison's usage details and downloading the data through the green button tool. [GardenShop.Pro — 9tesO03gPVg @ 00:02:59] — <https://www.youtube.com/watch?v=9tesO03gPVg&t=179s>
4. Los Angeles Department of Water and Power - How to Read Your Electric Meter [00:00:47]: Primary practitioner testimony on locating a meter's constant and applying it to the difference between readings. [Los Angeles Department of Water and Power — b-1hJKHmkWA @ 00:00:47] — <https://www.youtube.com/watch?v=b-1hJKHmkWA&t=47s>

## Sources

1. How Smart Meters Work in Texas (And What to Do With the Data) — Rhythm Energy @ [00:01:18]: Your TDU, the utility that owns the lines, collects the interval data. Your retail electricity provider can access it and display it in your account portal. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=gIx4HBvYwEs&t=78s>
2. How to Read your Texas Electricity Meter — BounceEnergy @ [00:01:59]: First look at last month's electricity bill to find the recorded reading then subtract last month's reading from the number you just took off your meter. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=nmx7g8oKeqY&t=119s>
3. Smart Meter Texas ENGLISH — EG Solar Pro Club @ [00:06:44]: Take a picture, a screen shot if you will. Each time I save it my photos for later use when I'm designing a proposal. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=qrkahJqfmYc&t=404s>
4. How to view your Southern California Edison smart meter usage online — GardenShop.Pro @ [00:02:59]: You can track your usage in incredibly granular 15, 30, hourly, or daily increments with historical access going back 36 months. You can even download this data in CSV or XML formats via the green button tool. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=9tesO03gPVg&t=179s>
5. How to Read a Time-of-Use Smart Meter (DTE) — Mike Gray Engineering @ [00:02:35]: Screen five is the energy consumed in kilowatt hours during the peak period. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=JYLyjhMR4II&t=155s>
6. How to read a CenterPoint Energy smart meter — CenterPoint Energy @ [00:00:49]: If at any time you want to get your usage for any given time period, for the day, the week, the month, just read that oh 1 H register right left or right then come back out read it again and then you subtract those two readings. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=u21YAMOIV1k&t=49s>
7. Reading a Smart Meter with a Software Defined Radio - The Byte Sized Engineer | DigiKey — DigiKey @ [00:05:45]: I want to make sure that the barcode in the picture that I took earlier on my meter matches the meter that I'm reading. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=QpQPYTHBMRs&t=345s>
8. [E:58-1] Hacking Smart Electrical Meters with Hash — Create Invent Podcast @ [00:05:27]: If you park your car in the driveway right in front of the meter it might block its transmission path and so it has to figure out how to get the data somewhere else. It might log it internally for a while before it sends it back. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=COfHYQrOCXM&t=327s>
9. Reading a Digital Electric Meter & Calculate Usage and Cost — Doug Haskins @ [00:00:37]: Some of these new digital meters do not require a multiplier so you want to make sure you double check on your meter if you need a multiplier. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=3G9I1unyOqY&t=37s>
10. How To Connect Smart Meters To Phone (New 2025) — The Slop Temple @ [00:01:05]: You will then be prompted to enter your smart meter's unique identification number, often found on the meter itself or your utility bill. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=wguGXv8YLe0&t=65s>
11. Step Four: How to use data from your In-Home Monitor (IHM) — Oncor @ [00:00:36]: The monitor displays your total and average electric use for specific time periods. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=XIBXsKjE53k&t=36s>
12. Digital Power Monitor Meter Usage Energy Watt Amp Volt KWh Electricity - Review — Goose Reviews @ [00:01:32]: You just plug it into the outlet and plug your device into the meter. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=rvwlhesFJ9A&t=92s>
13. Register Your Smart Meter at SmartMeterTexas.com — AEPTexas @ [00:00:18]: Once your smart meter has been installed you can register it at smartmetertexas.com. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=S9iabHX9tmU&t=18s>
14. How To Read A Digital Electric Meter: The Basics — O-Town Inspections @ [00:03:14]: The next screen that you're going to see on my particular meter is the voltage screen. Now this simply displays the voltage at which your meter is operating. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=mTsm6epGsiA&t=194s>
15. How to Read Your Electric Meter — Los Angeles Department of Water and Power @ [00:00:47]: If your meter needs to be multiplied by a constant, the amount of the constant will appear on your meter here. The difference is multiplied by the constant for that particular meter, and the result is the number of kilowatt hours used and billed for that period. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=b-1hJKHmkWA&t=47s>
16. How to See Electricity / Gas Usage & History on Smart Meter In-Home Display (Chameleon 3) — Ultra Value Tech @ [00:01:15]: If you press the calendar button once more, you can also see the usage for the year as well in total. — Verbatim practitioner testimony. — <https://www.youtube.com/watch?v=cW3jlJrk0GE&t=75s>
