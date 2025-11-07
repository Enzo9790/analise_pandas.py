
import pandas as pd

df = pd.read_csv("informacoes.csv")


print(df)


media_idade = df["Idade"].mean()
print("Média de idade:", media_idade)


mediana_idade = df["Idade"].median()
print("Mediana de idade:", mediana_idade)


dados_maria = df[df["Nome"] == "Maria"]
print("Dados da Maria:")
print(dados_maria)


print("\nInformações do DataFrame:")
print(df.info())


print("\nDescrição estatística:")
print(df.describe())


agrupado = df.groupby("Cidade")["Idade"].agg(["count", "mean"])
print("\nAgregação por Cidade:")
print(agrupado)
