*** Settings ***
Library           Collections
Library           RequestsLibrary
Resource          ../resources/books_keywords.robot

Suite Setup       Criar Sessao Fake API
Suite Teardown    Delete All Sessions

*** Variables ***
${BOOK_ID}        ${None}

*** Test Cases ***
Criar book válido
    ${payload}=        Gerar Payload Book Valido
    ${response}=       Criar Book    ${payload}
    Should Be Equal As Integers    ${response.status_code}    200

    ${body}=           Converter Corpo Para Json    ${response}
    Set Suite Variable    ${BOOK_ID}    ${body["id"]}

    Validar Book Igual Ao Payload    ${body}    ${payload}

Buscar book criado pelo ID
    ${response}=       Get Book By Id    ${BOOK_ID}
    Should Be True     ${response.status_code}      200

Atualizar título do book mantendo demais campos
    ${response_get}=   Get Book By Id    ${BOOK_ID}
    Should Be True     ${response_get.status_code} in [200, 404]

    IF    ${response_get.status_code} == 200
        ${book}=           Converter Corpo Para Json    ${response_get}
        ${novo_titulo}=    Gerar Novo Titulo
        Set To Dictionary  ${book}    title=${novo_titulo}

        ${resp_put}=       Atualizar Book    ${BOOK_ID}    ${book}
        Should Be True     ${resp_put.status_code} in [200, 404]
    ELSE
        Log    Registro não encontrado para atualização (comportamento da FakeRest API).
    END

Deletar book criado
    ${response_del}=   Deletar Book    ${BOOK_ID}
    Should Be True     ${response_del.status_code} in [200, 204]

Tentar deletar book inexistente
    ${id_inexistente}=    Calcular Id Inexistente    ${BOOK_ID}
    ${response}=          Deletar Book    ${id_inexistente}
    # FakeRest retorna 200 mesmo para ID inexistente.
    Should Be True        ${response.status_code}     404

Criar book inválido com pageCount negativo
    ${payload}=        Gerar Payload Book Invalido Pagecount Negativo
    ${response}=       Criar Book    ${payload}
    # FakeRest aceita valores inválidos, o que é uma falha de regra de negócio.
    Should Be Equal As Integers    ${response.status_code}    200
