*** Settings ***
Library           Browser
Test Setup        Open SauceDemo
Test Teardown     Close Browser

*** Variables ***
${URL}                 https://www.saucedemo.com/
${VALID_USER}          standard_user
${PASSWORD}            secret_sauce
${INVALID_USER}        invalid_user
${INVALID_PASSWORD}    wrong_password

*** Test Cases ***
Login With Valid Credentials
    [Documentation]    Valid login reaches the products page.
    Login    ${VALID_USER}    ${PASSWORD}
    Wait For Elements State    text=Products    visible    timeout=15s
    ${products}=    Get Text    css=.inventory_list
    Should Contain    ${products}    Sauce Labs Backpack

Login With Invalid Credentials
    [Documentation]    Invalid login displays an appropriate error.
    Login    ${INVALID_USER}    ${INVALID_PASSWORD}
    Wait For Elements State    css=[data-test="error"]    visible    timeout=10s
    ${error}=    Get Text    css=[data-test="error"]
    Should Contain    ${error}    Username and password do not match

Add Product To Cart
    [Documentation]    A selected product is listed in the cart.
    Login    ${VALID_USER}    ${PASSWORD}
    Click    css=[data-test="add-to-cart-sauce-labs-backpack"]
    Click    css=.shopping_cart_link
    Wait For Elements State    text=Sauce Labs Backpack    visible    timeout=10s
    Wait For Elements State    css=.cart_quantity    visible
    ${quantity}=    Get Text    css=.cart_quantity
    Should Be Equal    ${quantity}    1

Checkout With Multiple Products
    [Documentation]    Checkout summary lists the selected products and quantities.
    Login    ${VALID_USER}    ${PASSWORD}
    Click    css=[data-test="add-to-cart-sauce-labs-backpack"]
    Click    css=[data-test="add-to-cart-sauce-labs-bike-light"]
    Click    css=.shopping_cart_link
    Wait For Elements State    text=Sauce Labs Backpack    visible
    Wait For Elements State    text=Sauce Labs Bike Light    visible
    ${cart_items}=    Get Elements    css=.cart_item
    ${cart_count}=    Get Length    ${cart_items}
    Should Be Equal As Integers    ${cart_count}    2
    Click    css=[data-test="checkout"]
    Fill Text    css=[data-test="firstName"]    Pat
    Fill Text    css=[data-test="lastName"]    Tester
    Fill Text    css=[data-test="postalCode"]    600001
    Click    css=[data-test="continue"]
    Wait For Elements State    text=Checkout: Overview    visible
    Wait For Elements State    text=Sauce Labs Backpack    visible
    Wait For Elements State    text=Sauce Labs Bike Light    visible
    ${summary_items}=    Get Elements    css=.cart_item
    ${summary_count}=    Get Length    ${summary_items}
    Should Be Equal As Integers    ${summary_count}    2
    ${quantities}=    Get Elements    css=.cart_quantity
    ${quantity_count}=    Get Length    ${quantities}
    Should Be Equal As Integers    ${quantity_count}    2

*** Keywords ***
Open SauceDemo
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}
    Set Viewport Size    1440    900
    Wait For Elements State    css=[data-test="username"]    visible    timeout=20s

Login
    [Arguments]    ${username}    ${password}
    Fill Text    css=[data-test="username"]    ${username}
    Fill Text    css=[data-test="password"]    ${password}
    Click    css=[data-test="login-button"]
