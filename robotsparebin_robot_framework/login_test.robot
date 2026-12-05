
*** Settings ***
Library           Browser
Suite Setup       Open RobotSpareBin Login Page
Suite Teardown    Close Browser

*** Variables ***
${URL}                 https://robotsparebinindustries.com/
${BROWSER}             chromium

${USERNAME}            maria
${PASSWORD}            thoushallnotpass

${USERNAME_FIELD}      id=username
${PASSWORD_FIELD}      id=password
${LOGIN_BUTTON}        xpath=//button[normalize-space()='Log in']
${LOGOUT_LINK}         text=Log out

*** Test Cases ***
Valid Login And Logout
    [Documentation]    Verify successful login and logout using valid credentials.

    Wait For Elements State    ${USERNAME_FIELD}    visible    timeout=20s

    Fill Text    ${USERNAME_FIELD}    ${USERNAME}
    Fill Text    ${PASSWORD_FIELD}    ${PASSWORD}

    Click    ${LOGIN_BUTTON}

    Wait For Elements State    ${LOGOUT_LINK}    visible    timeout=20s

    ${landing_text}=    Get Text    body
    Should Contain    ${landing_text}    Sales

    Wait For Elements State    ${LOGOUT_LINK}    visible    timeout=20s

    Click    ${LOGOUT_LINK}

    Wait For Elements State    ${USERNAME_FIELD}    visible    timeout=20s
    Wait For Elements State    ${PASSWORD_FIELD}    visible    timeout=20s

    Log    Login and logout successfully verified.

*** Keywords ***
Open RobotSpareBin Login Page
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}

    Set Viewport Size    1920    1080

    Wait For Elements State    ${USERNAME_FIELD}    visible    timeout=20s
