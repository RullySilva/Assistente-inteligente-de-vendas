import pandas as pd
import plotly.express as px
import streamlit as st
from llm import ask_openrouter


from metrics import (
    ticket_medio,
    receita_por_mes,
    total_pedidos,
    receita_total,
)

def load_data():
    return pd.read_csv("Construindo um assistente inteligente de vendas/data_processed/sales_clean.csv", sep=";", decimal=",")

def main():
    df = load_data()

#python -m streamlit run "Construindo um assistente inteligente de vendas\main.py"
#==========================
#      MENU LATERAL
#==========================

    with st.sidebar:#menu lateral
        st.subheader(":material/tune: Controle")
        st.caption("Filtre a Visualização")
        categorias = st.pills(#filtro das categorias unicas do csv e ordena em ordem alfabetica
            "Categorias",
            sorted(df["categoria"].unique()),
            selection_mode="multi",
            width="stretch",
            key="categorias",
        ) 
    df_filtrado = df[df["categoria"].isin(categorias)] if categorias else df #filtra pelas categorias selecionadas

    data = receita_por_mes (df_filtrado) #Calcula a receita total de acordo com a categoria selecionada
#==========================
#      TOPO - APRESENTAÇÂO
#==========================
    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        with st.container(gap="xxsmall"):
            st.title(":material/space_dashboard: :violet[DataPilot]", anchor=False)
            st.caption("Visão consolidada das vendas por categoria e periodo.")
        st.badge("Painel de Vendas", icon=":material/space_dashboard:", color="violet")
    st.space("small")

#=============================
#      PAINEL RECEITA TOTAL
#=============================
    #Primeira coluna (1.65): Ocupará 1,65 vezes a largura da segunda coluna (cerca de 62,3% do espaço horizontal disponível).
    #Segunda coluna (1): Ocupará a proporção base de 1 (cerca de 37,7% do espaço restante).
    painel_receita, painel_secundario = st.columns([1.65, 1])
    painel_receita.metric(
        ":violet-badge[:material/paid: Receita total]",
        f"R$ {receita_total(df_filtrado): ,.2f}", #Chama a função de acordo com a categoria que foi escolhida
        border=True,
        height=280,
        chart_data=data["receita"],
        chart_type="area",
        delta_color="violet"
    )
#=============================
#      PAINEL PEDIDOS
#=============================
    with painel_secundario:
        st.metric(
            ":blue-badge[:material/receipt_long: Pedidos]",
            total_pedidos(df_filtrado),
            border=True,
            height=132,
        )
#=============================
#      PAINEL TICKET MEDIO
#=============================
        st.metric(
            ":green-badge[:material/receipt_long: Ticket Médio]",
            f"R${ticket_medio(df_filtrado): ,.2f}",
            border=True,
            height=132,
        )
    st.space("small")

#=============================
#      PAINEL RECEITA MES
#=============================

    fig = px.line(data, x="mes", y="receita", markers=True)
    fig.update_traces(
        line={"color": "#e6c719", "width": 3},
        marker={"color": "#682b0f", "size": 3},
        fill="tozeroy",
        fillcolor="rgba(203, 166, 247, 0.08)",
    )
    fig.update_layout(
        height=380,
        margin={"l": 20, "r": 20, "t": 20, "b": 16},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title=None,
    )
    fig.update_yaxes(tickprefix="R$ ", tickformat="~s")

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.subheader(":material/show_chart: Receita por mês")
            st.badge("Mensal", color="blue")
        st.plotly_chart(
            fig,
            width="stretch",
            config={"displayModeBar":False, "scrollZoom": False},
        )

def data_chat():
    st.markdown(
        """
        <style>
        [data-testid="stChatMessage"] p { font-size: 1.15rem; line-height: 1.7; }
        [data-testid="stChatInput"] textarea { font-size: 1.1rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title(":material/forum: :violet[Converse com os dados]", anchor=False)
    st.caption("Pergunte sobre os indicadores calculados no painel.")

    messages = st.session_state.setdefault("data_chat_messages", [])
    for message in messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])

    if question := st.chat_input("Faça uma pergunta sobre os dados"):
        messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("Consultando os dados..."):
                answer = ask_openrouter(question, load_data())
            st.write(answer)
        messages.append({"role": "assistant", "content": answer, "avatar": ":material/robot_2:"})



        