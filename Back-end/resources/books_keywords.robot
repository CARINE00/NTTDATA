*** Settings ***
Library           RequestsLibrary
Library           Collections
Library           ../libs/data_factory.py

*** Variables ***
${BASE_URL}       https://fakerestapi.azurewebsites.net
${BOOKS_PATH}     /api/v1/Books

*** Keywords ***
Criar Sessao Fake API
    Create Session    fakeapi    ${BASE_URL}

Criar Book
    [Arguments]    ${payload}
    ${response}=   Post Request    fakeapi    ${BOOKS_PATH}    json=${payload}
    RETURN         ${response}

Get Book By Id
    [Arguments]    ${id}
    ${response}=   Get Request    fakeapi    ${BOOKS_PATH}/${id}
    RETURN         ${response}

Atualizar Book
    [Arguments]    ${id}    ${payload}
    ${response}=   Put Request    fakeapi    ${BOOKS_PATH}/${id}    json=${payload}
    RETURN         ${response}

Deletar Book
    [Arguments]    ${id}
    ${response}=   Delete Request    fakeapi    ${BOOKS_PATH}/${id}
    RETURN         ${response}

Converter Corpo Para Json
    [Arguments]    ${response}
    ${body}=       To Json    ${response.content}
    RETURN         ${body}

Validar Book Igual Ao Payload
    [Arguments]    ${body}    ${payload}
    Should Be Equal As Integers    ${body["pageCount"]}    ${payload["pageCount"]}
    Should Be True    '${body["title"]}' == '${payload["title"]}'
    Should Be True    '${body["description"]}' == '${payload["description"]}'
    Should Contain    ${body["publishDate"]}    T

Calcular Id Inexistente
    [Arguments]    ${id_existente}
    ${id_inexistente}=    Evaluate    ${id_existente} + 9999
    RETURN    ${id_inexistente}
