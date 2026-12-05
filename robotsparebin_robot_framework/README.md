# RobotSpareBin Industries - Robot Framework Login Test

## What the test does
1. Opens Chrome and navigates to https://robotsparebinindustries.com/
2. Enters the demo username and password.
3. Clicks Log in.
4. Verifies the authenticated landing page by checking the Sales text and Log out link.
5. Logs out and verifies that the login fields are displayed again.

## Demo credentials
Username: maria
Password: thoushallnotpass

These are public demo-site credentials. Do not reuse them on another application.

## Prerequisites
- Python installed
- Google Chrome installed

## Install dependencies
```bash
python -m pip install robotframework robotframework-seleniumlibrary
```

## Run
From this folder:
```bash
robot -d results login_test.robot
```

Robot Framework generates:
- results/output.xml
- results/log.html
- results/report.html

## Notes
If the site changes its UI, inspect the current page and update the relevant locators. The landing-page assertion uses the visible Sales content and Log out link as evidence of successful authentication.
