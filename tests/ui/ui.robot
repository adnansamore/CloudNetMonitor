*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${FRONTEND_URL}    http://localhost:5173
${TIMEOUT}         10s

*** Test Cases ***
Dashboard Login And Display
    [Documentation]    Test dashboard login page displays
    Open Browser    ${FRONTEND_URL}    chrome
    Wait Until Page Contains    CloudNetMonitor    ${TIMEOUT}
    Page Should Contain    Login
    Close Browser

Dashboard Navigate To Main Page
    [Documentation]    Test login and navigate to dashboard
    Open Browser    ${FRONTEND_URL}    chrome
    Wait Until Page Contains    CloudNetMonitor    ${TIMEOUT}
    Click Button    xpath=//button[contains(text(), 'Login')]
    Wait Until Page Contains    Cluster overview    ${TIMEOUT}
    Close Browser

Dashboard Display Nodes List
    [Documentation]    Test that dashboard displays nodes list
    Open Browser    ${FRONTEND_URL}    chrome
    Click Button    xpath=//button[contains(text(), 'Login')]
    Wait Until Element Is Visible    xpath=//div[contains(@class, 'node')]    ${TIMEOUT}
    Page Should Contain    online
    Close Browser
