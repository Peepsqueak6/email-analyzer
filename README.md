# Email Risk Analyzer

Flags emails that look like phishing and explains why.
All 10 sample emails were written for this project and
contain no real personal data.

## Rules
- Urgent language ("immediately", "account suspended"): +2
- Requests for passwords, OTPs, or bank details: +3
- Attachment mentioned: +2
- Link found with a regular expression: +1
- Shortened link (bit.ly, tinyurl.com): +3
- Link to a raw IP address: +3
- Domain imitating a brand (paypa1.com, micros0ft.com): +3

Score 0-2 = Low, 3-5 = Medium, 6+ = High

## How to run
python email_analyzer.py

## Results
| # | Subject | Expected | Risk |
|---|---|---|---|
| 1 | Team meeting tomorrow | Safe | Low |
| 2 | Your receipt | Safe | Low |
| 3 | Class reminder | Safe | Low |
| 4 | Weekend sale ends soon | Safe | Medium |
| 5 | Project update | Safe | Low |
| 6 | Account suspended | Suspicious | High |
| 7 | Bank alert | Suspicious | High |
| 8 | You won a prize | Suspicious | High |
| 9 | Microsoft security notice | Suspicious | High |
| 10 | Delivery problem | Suspicious | High |

## False alarm
Email 4 was safe but scored Medium. It used the urgent word
"immediately" and contained a link, which are also common in
real marketing emails. This shows keyword rules alone can
flag legitimate messages.
