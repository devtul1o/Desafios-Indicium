import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Conecta ao banco de dados
conn = sqlite3.connect('analise.db')

# Query baseada no seu primeiro select para pegar o ticket médio dos top 10
query = """
SELECT
	v.id_client AS cliente,
	SUM(v.total) / COUNT(v.id) AS ticket_medio
FROM vendas v
JOIN produtos_normalized pn ON v.id_product = pn.code
GROUP BY v.id_client
HAVING COUNT(DISTINCT pn.actual_category) >= 3
ORDER BY ticket_medio DESC, v.id_client ASC
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)
conn.close()

if not df.empty:
    # Transformar o ID do cliente em texto para o gráfico não tratar como número contínuo
    df['cliente'] = df['cliente'].astype(str)

    # Configuração do gráfico
    plt.figure(figsize=(12, 6))

    # Criando as barras verticais (usando uma cor azul para diferenciar do outro gráfico)
    bars = plt.bar(df['cliente'], df['ticket_medio'], color='#3498db')

    # Títulos e rótulos
    plt.title('Ticket Médio dos Clientes de Elite (Top 10)', fontsize=16, pad=20)
    plt.xlabel('ID do Cliente', fontsize=12)
    plt.ylabel('Ticket Médio por Transação (R$)', fontsize=12)

    # Adicionando uma grade leve no fundo para facilitar a leitura
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Colocando os valores de R$ exatos em cima de cada barra
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + (max(df['ticket_medio']) * 0.02),
                 f'R$ {yval:,.2f}', ha='center', va='bottom', fontsize=10, color='black', fontweight='bold')

    # Ajusta o layout e salva a imagem
    plt.tight_layout()
    plt.savefig('grafico_ticket_medio.png')
    print("Gráfico gerado com sucesso! Arquivo salvo como 'grafico_ticket_medio.png'")
    plt.show()
else:
    print("Aviso: A query rodou, mas nenhum dado foi retornado.")