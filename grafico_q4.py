import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('analise.db')

query = """
SELECT
	id_product,
	SUM(total) AS receita_total,
	SUM(prejuizo) AS prejuizo_total,
	SUM(prejuizo) / SUM(total) AS percentual_perda
FROM (
	SELECT 
    v.id,
    v.id_product,
    v.qtd,
    v.total,
    c.cotacaoVenda,
    cu.usd_price,
    cu.usd_price * CAST(REPLACE(c.cotacaoVenda, ',', '.') AS REAL) * v.qtd AS custo_brl,
    CASE
    		WHEN v.total < cu.usd_price * CAST(REPLACE(c.cotacaoVenda, ',', '.') AS REAL) * v.qtd
    		THEN v.total - cu.usd_price * CAST(REPLACE(c.cotacaoVenda, ',', '.') AS REAL) * v.qtd
    		ELSE 0
    END AS prejuizo
FROM vendas v
JOIN cotacao c
    ON DATE(c.dataHoraCotacao) = CASE
        WHEN v.sale_date LIKE '____-__-__' THEN v.sale_date
        ELSE SUBSTR(v.sale_date, 7, 4) || '-' || SUBSTR(v.sale_date, 4, 2) || '-' || SUBSTR(v.sale_date, 1, 2)
    END
JOIN custos cu
    ON cu.product_id = v.id_product
    AND SUBSTR(TRIM(cu.start_date), 7, 4) || '-' || SUBSTR(TRIM(cu.start_date), 4, 2) || '-' || SUBSTR(TRIM(cu.start_date), 1, 2) = (
        SELECT MAX(SUBSTR(TRIM(cu2.start_date), 7, 4) || '-' || SUBSTR(TRIM(cu2.start_date), 4, 2) || '-' || SUBSTR(TRIM(cu2.start_date), 1, 2))
        FROM custos cu2
        WHERE cu2.product_id = v.id_product
        AND SUBSTR(TRIM(cu2.start_date), 7, 4) || '-' || SUBSTR(TRIM(cu2.start_date), 4, 2) || '-' || SUBSTR(TRIM(cu2.start_date), 1, 2) <= CASE
            WHEN v.sale_date LIKE '____-__-__' THEN v.sale_date
            ELSE SUBSTR(v.sale_date, 7, 4) || '-' || SUBSTR(v.sale_date, 4, 2) || '-' || SUBSTR(v.sale_date, 1, 2)
        END
    )
) GROUP BY id_product HAVING prejuizo_total < 0
ORDER BY percentual_perda ASC;
"""

df = pd.read_sql_query(query, conn)
conn.close()

if not df.empty:
    # Ordenar pelos maiores prejuízos (valores mais negativos primeiro)
    df = df.sort_values(by='prejuizo_total', ascending=True)

    # Selecionar apenas os 30 produtos com maior prejuízo para limpar a visualização
    df_top30 = df.head(30)

    # Aumentar o tamanho da figura para dar mais espaço
    plt.figure(figsize=(14, 7))

    # Garantir que o id_product seja tratado como texto/categoria
    bars = plt.bar(df_top30['id_product'].astype(str), df_top30['prejuizo_total'], color='#e74c3c')

    plt.title('Top 30 Produtos com Maior Prejuízo (BRL)', fontsize=16, pad=20)
    plt.xlabel('ID do Produto', fontsize=12)
    plt.ylabel('Prejuízo Total (R$)', fontsize=12)

    # Rotacionar os IDs no eixo X para não ficarem sobrepostos
    plt.xticks(rotation=45, ha='right', fontsize=9)

    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.axhline(0, color='black', linewidth=1.2)

    # Adicionar os valores APENAS nas 5 piores barras (as 5 primeiras do Top 30)
    for bar in bars[:5]:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval - (abs(yval) * 0.03), f'R$ {yval:,.2f}',
                 ha='center', va='top', fontsize=10, color='black', fontweight='bold')

    plt.tight_layout()
    plt.savefig('grafico_q4_limpo.png')  # Salvará uma imagem nova e bonita na sua pasta
    plt.show()
else:
    print("Nenhum dado retornado.")