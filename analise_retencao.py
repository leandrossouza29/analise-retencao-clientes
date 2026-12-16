import pandas as pd
import matplotlib.pyplot as plt

# Lê o arquivo CSV utilizando o pandas.
df = pd.read_csv("base_clientes_bigdata.csv", sep=",", encoding="utf-8-sig")

# Exibe as cinco primeiras linhas do arquivo CSV.
print("PRIMEIRAS 5 LINHAS:")
print(df.head())

# Exibe a quantidade de linhas e colunas.
print("\nDIMENSÕES DO ARQUIVO:")
print("Quantidade de linhas:", df.shape[0])
print("Quantidade de colunas:", df.shape[1])

# Classifica os clientes com os dias de atraso.
df["Situacao"] = df["Atraso_Dias"].apply(lambda atraso: "Risco de Cancelamento" if atraso > 15 else "Ativo")

# Exibe as primeiras linhas com a nova coluna.
print("\nCLASSIFICACAO DOS CLIENTES:")
print(df[["ID_Cliente", "Atraso_Dias", "Situacao"]].head())

# Conta a quantidade de clientes em cada situação.
quantidade = df["Situacao"].value_counts()

# Calcula o percentual de cada situação.
percentual = (quantidade / len(df)) * 100

# Exibe a quantidade de clientes.
print("\nQUANTIDADE DE CLIENTES:")
print(quantidade)

# Exibe o percentual de cada grupo.
print("\nPERCENTUAL DE CLIENTES:")
print(percentual.round(2))

# Cria um gráfico de barras com a quantidade de clientes.
quantidade.plot(kind="bar", color=["green", "red"], rot=0)

# Adiciona um título e identifica os eixos do gráfico.
plt.title("Análise de Retenção de Clientes")
plt.xlabel("Situação dos Clientes")
plt.ylabel("Quantidade de Clientes")

# Salva o gráfico como imagem.
plt.savefig("grafico_retencao.png")

# Salva o DataFrame completo em um novo arquivo CSV.
df.to_csv("clientes_processados.csv", index=False, encoding="utf-8")

print("\nARQUIVO EXPORTADO COM SUCESSO!")

# Exibe o gráfico na tela
plt.show()
