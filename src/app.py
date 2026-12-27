import pandas as pd
import plotly.express as px
import streamlit as st
from src.metrics import (
    average_ticket_value,
    monthly_revenue,
    total_orders,
    total_revenue,
)
from src.llm import ask_openrouter

def format_brl(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

@st.cache_data
def load_data():
    return pd.read_csv("data_processed/sales_clean.csv", sep=";", decimal=",")
    
def main():
    st.set_page_config(
        page_title="DataPilot - Dashboard de Vendas",
        page_icon=":material/analytics:",
        layout="wide",
    )
    
    with st.sidebar:
        page = st.radio(
            "Navegação",
            ["Painel de Vendas", "Converse com os Dados"],
        )
        
        st.divider()
            
    if page == "Painel de Vendas":
        df =load_data()
        sales_dashboard(df)   
    else:
        data_chat()            
    

def sales_dashboard(df: pd.DataFrame):
    with st.sidebar:
        st.subheader(":material/tune: Controle")
        st.caption("Filtre sua Visualização")
        categorias = st.pills(
            "Categorias",
            sorted(df['categoria'].unique()),
            selection_mode="multi",
            width="stretch",
            key="categories",
        )
    
    filtered_df = df[df['categoria'].isin(categorias)] if categorias else df
    
    data = monthly_revenue(filtered_df) 
    
    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        with st.container(gap="xxsmall"):
            st.title(":material/space_dashboard: :violet[DataPilot]", anchor=False)
            st.caption("Visão consolidada das vendas por categoria e período.")
        st.badge("Painel de Vendas", icon=":material/space_dashboard:", color="violet")
        
    st.space("small")
    
    revenue_panel, secondary_panel = st.columns([1.3, 1])
    revenue_panel.metric(
        ":violet-badge[:material/paid: Receita Total]",
        format_brl(total_revenue(filtered_df)),
        border=True,
        height=280,
        chart_data=data["receita"],
        chart_type="area",
        delta_color="violet",
    )
    
    with secondary_panel:
        st.metric(
            ":blue-badge[:material/receipt_long: Pedidos]",
            total_orders(filtered_df),
            border=True,
            height=132,
            chart_type="area",
        )
        
        st.metric(
            ":green-badge[:material/analytics: Ticket Médio]",
            format_brl(average_ticket_value(filtered_df))  ,
            border=True,
            height=132,
        )
        
    st.space("small")
    
    fig = px.line(data, x="mes", y="receita", markers=True, title="Receita Mensal")
    fig.update_traces(
        line={"color": "#cba6f7", "width": 3},
        marker={"color": "#b4befe", "size": 7},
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
            st.space("small")
            st.subheader(":material/show_chart: Receita por Mês")
            st.badge("Mensal", color="blue")
        st.plotly_chart(
            fig, 
            width="stretch", 
            config={"displayModeBar": False, "scrollZoom": False},
        )            

def data_chat():
    st.markdown(
        """
        <style>
        [data-testid="stChatMessage"] p {font-size: 1.15rem; line-height: 1.7rem;}
        [data-testid="stChatInput"] textarea {font-size: 1.1rem;}
        </style>
        
        """,
        unsafe_allow_html=True,
    )
     
    st.title(":material/forum: :violet[Converse com os Dados]", anchor=False)
    st.caption("Pergunte sobre os indicadores calculados no painel.")
    
    messages = st.session_state.setdefault("data_chat_messages", [])
    for message in messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])
            
    if question := st.chat_input("Faça uma pergunta sobre os dados...", submit_mode="disable"):
        messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)
            
        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("Consultando os dados..."):
                answer = ask_openrouter(question, load_data())
            st.write(answer)
        messages.append({"role": "assistant", "content": answer, "avatar": ":material/robot_2:"})    
        
                
                
        
if __name__ == "__main__":
    main()
    
    