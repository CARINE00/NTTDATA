# PARTE 1 – ANÁLISE CRÍTICA DE REQUISITOS  1 
 ## - 5 perguntas

 ### 1 - Quais status permitem cancelamento?
 - Exemplo: aguardando cancelamento, pago, em separação, em transporte…
 - Suposição: vou considerar que pode ser até em transporte”
 ### 2 - Caso a cliente tenha pago o produto e já tenha gerado nota fiscal, quantos dias são para o estorno?
 - Suposição: Status de reembolso será tratada em outra história.
 ### 3 - Qual mensagem deve retornar caso dê erro no cancelamento do produto?
 - Suposição: Ocorreu um erro. Tente novamente mais tarde.
 ### 4 - Em entregas físicas o cliente pode cancelar?
 - Exemplo: estou dentro da loja, sei que o produto fica livre para retirada em 30 min. Faço a compra, mas faltando 1 min para a retirada eu cancelo, em quanto tempo o sistema vai validar o cancelamento antes que o cliente consiga retirar o produto?
 - Suposição: O status deve ser real-time para não haver conflitos e perdas financeiras.
 ### 5 - Terá uma confirmação de cancelamento?
 - Exemplo: cliente tem o “dedo nervoso” clicou em cancelar e não viu, e agora? Terá como reverter a situação
 - Suposição: Existe uma mensagem: Deseja realmente cancelar esse produto? 
 ### 6 - Se o pedido já foi entregue o sistema não foi atualizado, o cliente poderá clicar em cancelar?
 - Suposição: Bloquear ação e ter a informação: Esse pedido não pode ser mais cancelado pois já foi entregue.
# 2 - Impactos Gerais:
 - Entender o fluxo navegável e garantir que front e back estejam com o mesmo fluxo
 ## Manual 
   - Regras do botão cancelar, ele se apresentará em todos os status ou em um status especifico?
   - Caminho feliz, não tenho muita informação de como funciona o fluxo feliz até chegar no botão
   - Fluxo alternativo: usuário acessando url de cancelamento via link direto ou mudando o status e clicando em cancelar
  - Verificar se botão aparece quando o status está como “Entregue”
 ## Automação
   - Verificar retornos em cenários positivos
   - Verificar mensagem de erro em cenários negativos  - Verificar status de resposta em API   ``` 