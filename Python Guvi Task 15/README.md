# Python Guvi Task 15

This folder contains an Excel-driven pytest suite for the OrangeHRM demo login. The page object uses Selenium explicit waits, and the test writes each case's date, time, tester name, and PASS/FAIL result back to `login_test_data.xlsx`.

## Run

```bash
python -m pip install -r requirements.txt
python -m pytest --html=pytest_report.html --self-contained-html
```

Set `TESTER_NAME` before running if you want a name other than `GUVI Student` in Excel. The workbook includes one public demo login and four invalid or empty login cases.
