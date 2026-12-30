#PROCESSANDO o ARQUIVO ANTIGO E CRIANDO UM NOVO

import pandas as pd
import os

# ==================
# 1 - Extraindo
# ==================

df = pd.read_csv('Construindo um assistente inteligente de vendas/data_preprocessed/sales.csv')

print(df.head())
print(df.shape) #como estão distribuidos os dados
print(df.dtypes) #tipos de dados

# ==================
#2 - Transformando
# ==================

df['data'] = pd.to_datetime(df['data'], errors='coerce') #converte o campo data
df['mes'] = df['data'].dt.to_period('M').astype(str) #Pega somente o mes e joga em mes
df['status'] = df['status'].str.strip().str.lower() #normalizando o status para tudo minusculo
df = df.drop_duplicates() #remove itens que tem as colunas totalmente iguais


df['receita'] = df['quantidade'] * df['preco_unitario'] #Faturamento total linha por linha
# ==================
#3 - Criando
# ==================

os.makedirs("Construindo um assistente inteligente de vendas/data_processed",exist_ok=True) #cria a pasta caso ela nao exista

#Salva um documento csv limpo com os numeros decimais separados por , e as informaçõe seperadas por ;
df.to_csv("Construindo um assistente inteligente de vendas/data_processed/sales_clean.csv", index=False, decimal=",", sep=";")


