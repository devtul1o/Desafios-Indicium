import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('analise.db')

# Usando apenas a query principal que gera o resultado final
query = """
WITH RECURSIVE calendario AS (
    SELECT '2023-01-01' AS data
    UNION ALL
    SELECT DATE(data, '+1 day')
    FROM calendario
    WHERE data < '2024-12-31'
)
SELECT 
CASE STRFTIME('%w', data)
    WHEN '0' THEN 'Domingo'
    WHEN '1' THEN 'Segunda-feira'
    WHEN '2' THEN 'Terça-feira'
    WHEN '3' THEN 'Quarta-feira'
    WHEN '4' THEN 'Quinta-feira'
    WHEN '5' THEN 'Sexta-feira'
    WHEN '6' THEN 'Sábado'
END AS dia_semana,
AVG(vendas_dia) AS media_diaria
FROM (
	SELECT
		c.data,
		COALESCE(SUM(v.total), 0) AS vendas_dia
	FROM calendario c
	LEFT JOIN vendas v ON c.data = CASE
	    WHEN v.sale_date LIKE '____-__-__' THEN v.sale_date
	    ELSE SUBSTR(v.sale_date, 7, 4) || '-' || SUBSTR(v.sale_date, 4, 2) || '-' || SUBSTR(v.sale_date, 1, 2)
	END
	GROUP BY c.data
)
GROUP BY dia_semana 
ORDER BY media_diaria ASC;
"""

df = pd.read_sql_query(query, conn)
conn.close()

if not df.empty:
    plt.figure(figsize=(10, 6))

    # A query já ordena do menor pro maior.
    # Então, a cor da primeira barra (pior dia) será vermelha, e as outras azuis.
    cores = ['#e74c3c'] + ['#3498db'] * (len(df) - 1)

    bars = plt.bar(df['dia_semana'], df['media_diaria'], color=cores)

    plt.title('Média Real de Vendas por Dia da Semana', fontsize=16, pad=20)
    plt.xlabel('Dia da Semana', fontsize=12)
    plt.ylabel('Média Diária (R$)', fontsize=12)

    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Rótulos de dados em cima de cada barra
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + (max(df['media_diaria']) * 0.02),
                 f'R$ {yval:,.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

    plt.tight_layout()
    plt.savefig('grafico_pior_dia.png')
    print("Gráfico gerado com sucesso! Salvo como 'grafico_pior_dia.png'")
    plt.show()
else:
    print("Aviso: A query rodou, mas nenhum dado foi retornado.")