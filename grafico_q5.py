import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('analise.db')

query = """
SELECT
	SUM(v.qtd) AS quantidade_total,
	pn.actual_category AS categorias
FROM vendas v 
JOIN produtos_normalized pn ON v.id_product = pn.code
WHERE
	v.id_client IN (
		SELECT v.id_client 
		FROM vendas v
		JOIN produtos_normalized pn ON v.id_product = pn.code
		GROUP BY v.id_client
		HAVING COUNT(DISTINCT pn.actual_category) >= 3
		ORDER BY SUM(v.total) / COUNT(v.id) DESC, v.id_client ASC
		LIMIT 10
	)
GROUP BY pn.actual_category 
ORDER BY quantidade_total ASC;
"""

df = pd.read_sql_query(query, conn)
conn.close()

if not df.empty:
    plt.figure(figsize=(12, 7))

    bars = plt.barh(df['categorias'], df['quantidade_total'], color='#2ecc71')

    plt.title('Categorias Mais Compradas pelos Clientes de Elite (Top 10)', fontsize=16, pad=20)
    plt.xlabel('Quantidade Total de Itens Comprados', fontsize=12)
    plt.ylabel('Categoria de Produto', fontsize=12)

    plt.grid(axis='x', linestyle='--', alpha=0.7)

    for bar in bars:
        xval = bar.get_width()
        plt.text(xval + (max(df['quantidade_total']) * 0.01), bar.get_y() + bar.get_height() / 2, f'{int(xval)}',
                 ha='left', va='center', fontsize=10, color='black', fontweight='bold')

    plt.tight_layout()
    plt.savefig('grafico_clientes_elite.png')
    plt.show()
else:
    print("Aviso: A query rodou, mas nenhum dado foi retornado.")