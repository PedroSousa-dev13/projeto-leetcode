"""Portugues para o texto que estava escrito em portugues nos ficheiros ingleses.

As descricoes dos niveis 13 e 21 e o projeto de SQL do framework-exercises.json
estavam em pt-PT dentro dos ficheiros de origem (ingles). Passaram a ingles; aqui
fica a versao portuguesa que a app mostra em pt-PT.
"""

STRINGS = {
    "Estimate the cost before you write the code. Count the steps, recognise the shapes that grow fast, and know why O(n log n) beats O(n^2) from a certain n.":
        "Estimar o custo antes de escrever o código. Contar passos, reconhecer as formas que crescem depressa e saber porque O(n log n) vence O(n^2) a partir de um certo n.",
    "A pilot module in the \"which of these does not belong...\" format: in each question three options belong to the same group and one does not. Read the four choices and the exercise.":
        "Um módulo piloto do formato «qual destas não é...»: em cada pergunta três opções pertencem ao mesmo grupo e uma não. Lê as quatro alternativas e o exercício.",

    # ---- projeto de SQL (framework-exercises.json) ----
    "Guided project — sales report": "Projeto guiado — relatório de vendas",
    "Eight queries that build, step by step, a sales report over the synthetic dataset: totals per customer, filter by city, comparison with the average, count per status, inactive customers, revenue per category, a slice in time and products never sold. Each step runs against the database and has a checkable output.":
        "Oito consultas que constroem, passo a passo, um relatório de vendas sobre o dataset sintético: totais por cliente, filtro por cidade, comparação com a média, contagem por estado, clientes inativos, receita por categoria, recorte por data e produtos sem saída. Cada passo corre contra a base e tem saída verificável.",
    "Totals per customer": "Totais por cliente",
    "Aggregate the orders per customer: the base of the report.":
        "Agregar os pedidos por cliente: a base do relatório.",
    "Filter by city": "Filtrar por cidade",
    "Restrict the report to one city with WHERE.":
        "Restringir o relatório a uma cidade com WHERE.",
    "Compare with the average": "Comparar com a média",
    "Use a subquery to separate what is above normal.":
        "Usar uma subconsulta para separar o que está acima do normal.",
    "Count by status": "Contar por estado",
    "Group by a status column and count rows.":
        "Agrupar por uma coluna de estado e contar linhas.",
    "Find who never bought": "Encontrar quem não comprou",
    "A LEFT JOIN that finds the absence: the case the report forgets.":
        "Um LEFT JOIN que encontra a ausência: o caso que o relatório esquece.",
    "Revenue per category": "Receita por categoria",
    "Link categories, products and items: the real revenue instead of the order value.":
        "Ligar categorias, produtos e itens: a receita real em vez do valor dos pedidos.",
    "Orders in a period": "Pedidos de um período",
    "Slice the report in time: the date arrives through the case :input.":
        "Recortar o relatório no tempo: a data chega pelo :input do caso.",
    "Products never ordered": "Produtos nunca encomendados",
    "Close the report from the other side: what never left the stock.":
        "Fechar o relatório pelo outro lado: o que nunca saiu do stock.",
}
