import pandas as pd
import numpy as np

df = pd.read_csv('vendas_2023_2024.csv')

# tabela de quantas vezes o cliente comprou um produto
matriz_interacao = pd.crosstab(index=df['id_client'], columns=df['id_product'])
matriz_interacao = (matriz_interacao > 0).astype(int) #converte True em 1 e False em 0

# converte para um array do numpy
matriz_np = matriz_interacao.to_numpy()

produto_escalar = np.dot(matriz_np.T, matriz_np) # gera a matriz transposta
normas = np.linalg.norm(matriz_np, axis=0) # comprimento vetorial de cada produto
denominador = np.outer(normas, normas) + 1e-9
matriz_similaridade = produto_escalar / denominador

# devolve o formato matemático para o pandas
df_similaridade = pd.DataFrame(
    matriz_similaridade,
    index=matriz_interacao.columns,
    columns=matriz_interacao.columns
)

def recomendar_similares(id_produto_referencia, df_sim, top_n=5):
    if id_produto_referencia not in df_sim.columns:
        return "ID do produto não encontrado."

    similaridades = df_sim[id_produto_referencia]
    similaridades = similaridades.drop(id_produto_referencia)

    return similaridades.sort_values(ascending=False).head(top_n)

id_gps = 105

print(f"Top 5 produtos para recomendar junto com o GPS (ID: {id_gps}):")
print(recomendar_similares(id_gps, df_similaridade))