import pandas as pd



dados  =  pd.read_csv('dados_vendas.csv')
df = pd.DataFrame(dados)


print(df.head(10))


print(df.describe())


media_vendas_ano =  df.groupby('ano')['vendas'].mean()
print('MEDIA DE VENDAS POR ANO:', media_vendas_ano)


media_vendas_produto =  df.groupby('produto')['vendas'].mean()
print('MEDIA DE VENDAS POR PRODUTO',media_vendas_produto)


media_lucro_produto = df.groupby('produto')['lucro'].mean()
print('MEDIA DE LUCRO POR PRODUTO',media_lucro_produto)


vendas_maiores_2000 =  df[df['vendas'] == 1000]
print(vendas_maiores_2000)



