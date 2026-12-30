from decimal import Decimal
import pandas as pd

#pega todos os concluidos e faz uma copia do csv devolvendo somente os concluidos
def pedidos_concluidos(df):
    return df[df['status'] == 'concluido'].copy() 

def receita_total(df):
    validos = pedidos_concluidos(df)#todos os pedidos validos (concluidos)
    return float(validos['receita'].sum())#soma a coluna receita

def total_pedidos(df):
    return pedidos_concluidos(df)['pedido_id'].nunique() #pegar as informações  de forma unica (concluidos)

def produtos_vendidos(df):
    return int(pedidos_concluidos(df)['quantidade'].sum()) #Soma da quantidade de produtos vendidos (concluidos)

def clientes_unicos(df):
    return int(pedidos_concluidos(df)['cliente_id'].nunique())#pegar as informações  de forma unica (concluidos

def ticket_medio(df): #media de receita por pedido
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return 0.0

    return receita_total(df) / pedidos

def taxa_cancelamento(df):
    total = df['pedido_id'].nunique() #total de pedidos unico
    cancelados = df.loc[df['status'] == 'cancelado', 'pedido_id'].nunique()#total de pedidos cancelados unicos

#se tiver algo na variavel total divide os cancelados por total vezes 100 para obter a porcentagem, senao retorna 0.0
    return (cancelados / total * 100) if total else 0.0 

def receita_por_mes(df):
    validos = pedidos_concluidos(df) #concluidos
    return (
        validos.groupby('mes', as_index=False)['receita'] #agrupa por mes 
        .sum()#com a soma da receita
        .sort_values('mes')#ordena por mes
    )

def receita_media_por_cliente(df: pd.DataFrame) -> float:
    clientes = clientes_unicos(df)
    return receita_total(df) / clientes if clientes else 0.0

def vendas_por_produto(df: pd.DataFrame) -> pd.DataFrame:
    validos = pedidos_concluidos(df)
    return (
        validos.groupby("produto", as_index=False)
        .agg(
            quantidade_vendida=("quantidade", "sum"),
            receita_total=("receita", "sum"),
        )
        .sort_values("quantidade_vendida", ascending=False)
    )