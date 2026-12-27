# Python Guvi Task 18

This folder contains a small Behave and Selenium project for Zen Portal login and logout. It uses Page Object Model and records Allure results in JSON, with an HTML report generated from those results.

## Set your Zen Portal details

In PowerShell, set your own account values before running the scenarios:

```powershell
$env:ZEN_PORTAL_URL = "https://www.zenclass.in/login"
$env:ZEN_USERNAME = "your-email@example.com"
$env:ZEN_PASSWORD = "your-password"
```

The valid credentials are read from environment variables and are not stored in this folder.

## Install and run

```bash
python -m pip install -r requirements.txt
behave -f allure_behave.formatter:AllureFormatter -o allure-results
allure generate allure-results --clean -o allure-report
```

The JSON results are written to `allure-results`. The HTML report is written to `allure-report/index.html`. The Allure command line tool and Java are required for HTML report generation.
