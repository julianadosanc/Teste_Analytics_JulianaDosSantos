-- Projeto: Análise de Dados de Vendas
-- Autor: Juliana
-- Descrição: Consultas SQL para análise de vendas
-- =====================================================
-- Consulta 1
-- Listar produto, categoria e total de vendas por produto
-- =====================================================

SELECT
    Produto,
    Categoria,
    SUM(Quantidade * Preco) AS Total_Vendas
FROM vendas
GROUP BY Produto, Categoria
ORDER BY Total_Vendas DESC;

-- Lógica:
-- 1. Multiplica quantidade pelo preço para obter o valor da venda
-- 2. Soma todas as vendas por produto
-- 3. Agrupa por produto e categoria
-- 4. Ordena do maior para o menor valor total
-- =====================================================
-- Consulta 2
-- Produtos com menor volume de vendas em Junho de 2024
-- =====================================================

SELECT
    Produto,
    SUM(Quantidade * Preco) AS Total_Vendas
FROM vendas
WHERE Data BETWEEN '2024-06-01' AND '2024-06-30'
GROUP BY Produto
ORDER BY Total_Vendas ASC;

-- Lógica:
-- 1. Filtra apenas vendas realizadas em junho de 2024
-- 2. Calcula o total vendido por produto
-- 3. Ordena em ordem crescente para identificar os que menos venderam
-- Observação:
-- Caso não existam dados em 2024, a consulta retornará vazio.