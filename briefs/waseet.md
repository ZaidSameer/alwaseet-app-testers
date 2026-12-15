# Brief: Al-Waseet Al-Tibbi (الوسيط الطبي), the patient app, sales demo build

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
This file only adds what is specific to this app.

## The app

An Arabic, right-to-left app for patients in Iraq: find a doctor by governorate,
specialty or name, book a time, pay a small fee, and keep the booking ticket.
This is the **demo build** («الوسيط تجريبي»; a golden «تجريبي» ribbon in the corner
is expected, not a bug). It talks to a test server; the doctors and clinics on it
are sample data.

## Signing in

- Phone number: `7700000000` (type it as the field asks, without +964 or a leading 0).
- The code (OTP): `123456`. No SMS is sent; type the code by hand.
- If asked for a name, use your persona's first name. Any gender and birth date.
- If an «I'm not a robot» / reCAPTCHA check or any other bot check appears, **do not
  try to solve it**: screenshot it, report it as a blocker, and stop the sign-in.

## Hard rules for this app

- **Never pay by card, unless your persona has `"pays": true` in personas.json.**
  Without it: never type any card number, expiry or CVV, and never open the
  القاصة (Al-Qaseh) card page: do not tap «ادفع … بالبطاقة» or any button that
  opens it. You may open the payment screen and read it; that is the end of the
  booking path. Leaving it unpaid is fine: the hold ends by itself.

## Paying personas only (`"pays": true`)

- Pay only on the القاصة **test** page: its address must contain
  `pay-test.alqaseh.com` (or another `-test.alqaseh.com` host). Check the address
  bar on a screenshot first. Any other address: do not type anything, screenshot
  it, report it as a blocker and stop paying.
- **Never type card digits yourself.** Focus each field, then run
  `python3 scripts/android/type_card.py <part>` with `number`, `expiry` (MM/YY),
  `month`, `year` (YY), `year4` or `cvv`, whichever the field asks for. Do not
  copy the digits from a screenshot into your report or any file; write
  «the test card» instead.
- Never save the card, never tick «remember this card», never use Google Pay or
  any autofill, and never use another card.
- At most two payment attempts per persona. Report every refusal with its exact
  message (on the card page and back in the app) and whether the app says the
  money was taken.
- After paying, check the ticket, «مواعيدي» and the notifications. Do not cancel
  a paid booking and do not ask for a refund.
- Never use another phone number than the one above.
- Never contact a clinic or support (WhatsApp, call or e-mail buttons):
  screenshot the button and go back.
- Do not request refunds.
- Add a family member («+ فرد آخر») only when your goal says so, and only with the
  name your goal gives. Do not delete or edit existing family members.

## Sample doctors

Najaf has most of the sample doctors. Baghdad (هدى ستار الطائي), Basra
(محمد سعيد الحمامي) and Karbala (صفاء العبيدي) have one each. Other governorates
show «قريباً» on purpose. Bookings left unpaid by earlier testers may already be on
the shared account: ignore holds you did not make, and do not pay them.

## What to check (most important first)

1. Sign in, then the doctor list: governorate choice, specialty tiles, search by
   name, the filter sheet (sort «من الألف إلى الياء» / «من الياء إلى الألف»,
   «متاح اليوم»), the empty state, pull to refresh.
2. A doctor's page and booking: pick a day and a time (or a queue place), the
   summary, the 10-minute hold countdown on the payment screen.
3. «مواعيدي»: the booking you just made shows, with the right doctor, day and status.
4. Help and FAQ: questions open, videos open or play.
5. Notifications: refusing the notification permission must not break anything.
6. Right to left: text aligned right, back arrows and chevrons mirrored, numbers
   and phone numbers readable, nothing cut or overlapping at your font size.

Write the report in English, but quote Arabic labels exactly as shown on screen.
