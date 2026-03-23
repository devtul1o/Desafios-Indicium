import pandas as pd

df = pd.read_csv("vendas_2023_2024.csv")

'''print(df.head())
print(df.dtypes)'''

df = df[df['id_product'] == 54]
df['sale_date'] = pd.to_datetime(df['sale_date'], format='mixed', dayfirst=True)
'''print(df.head(5))
print(df.dtypes)'''

vendas_diarias = df.groupby('sale_date')['qtd'].sum()
#print(vendas_diarias)

'''cria um índice com todas as vendas
do período e coloca 0 nos dias sem vendas'''
todas_as_datas = pd.date_range(start=vendas_diarias.index.min(), end=vendas_diarias.index.max())
vendas_diarias = vendas_diarias.reindex(todas_as_datas, fill_value=0)
print(vendas_diarias)

#período de treino
treino = vendas_diarias[vendas_diarias.index <= '2023-12-31']
teste = vendas_diarias[(vendas_diarias.index >= '2024-01-01') & (vendas_diarias.index <= '2024-02-01')]

# pega os 7 dias anterioes ao teste
previsoes = []
for data in teste.index:
    dias_anteriores = vendas_diarias[vendas_diarias.index < data].tail(7)
    media = dias_anteriores.mean()
    previsoes.append(media)

previsoes = pd.Series(previsoes, index=teste.index)
mae = (abs(teste - previsoes)).mean()
print(f"MAE: {mae}")
print(f"\nSoma total da previsão: {round(sum(previsoes))}")