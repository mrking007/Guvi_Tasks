# GUVI PAT Task 20 – SauceDemo Tests

This folder contains Robot Framework cases for the four scenarios in PAT Task 20:

1. Valid login reaches the products page.
2. Invalid login shows an error message.
3. One product can be added and verified in the cart.
4. Multiple products can be checked out and verified in the order summary.

The suite uses the public SauceDemo test account (`standard_user` / `secret_sauce`) and the Browser library.

## Run

From this folder, run:

```bash
robot -d results saucedemo_tests.robot
```

Install prerequisites if needed:

```bash
python -m pip install robotframework robotframework-browser
rfbrowser init
```
