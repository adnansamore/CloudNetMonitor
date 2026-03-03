*** Settings ***
Library    RequestsLibrary

*** Variables ***
${API_URL}    http://localhost:8000

*** Test Cases ***
Post Metrics To API
    [Documentation]    Send metrics to /metrics endpoint
    Create Session    api    ${API_URL}
    ${metric}=    Create Dictionary    node=server-1    cpu=45    memory=60    network=100
    ${response}=    POST On Session    api    /metrics    json=${metric}
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    alerts

Get Nodes From API
    [Documentation]    Get list of nodes from /nodes endpoint
    Create Session    api    ${API_URL}
    ${response}=    GET On Session    api    /nodes
    Should Be Equal As Integers    ${response.status_code}    200
    Log    Nodes retrieved: ${response.json()}

Get Node History From API
    [Documentation]    Get history for a specific node from /history/{node}
    Create Session    api    ${API_URL}
    ${response}=    GET On Session    api    /history/server-1
    Should Be Equal As Integers    ${response.status_code}    200
    Log    History retrieved: ${response.json()}

Get Alerts From API
    [Documentation]    Get alerts from /alerts endpoint
    Create Session    api    ${API_URL}
    ${response}=    GET On Session    api    /alerts
    Should Be Equal As Integers    ${response.status_code}    200
    Log    Alerts retrieved: ${response.json()}
