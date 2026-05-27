
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Painel de Criminalidade 2024-2026",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# ESTILO
# =========================
st.markdown(
    '''
    <style>
        :root {
            --bg: #0b0b0b;
            --surface: #141414;
            --surface-2: #1d1d1d;
            --primary: #c1121f;
            --primary-soft: #e5383b;
            --text: #f5f5f5;
            --muted: #bdbdbd;
            --border: #2b2b2b;
        }

        .stApp {
            background: linear-gradient(180deg, #090909 0%, #111111 100%);
            color: var(--text);
        }

        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1250px;
        }

        h1, h2, h3, h4, h5, h6, p, label, div, span {
            color: var(--text) !important;
        }

        section[data-testid="stSidebar"] {
            background: #080808;
            border-right: 1px solid var(--border);
        }

        .hero-card {
            background: linear-gradient(135deg, #1a1a1a 0%, #111111 100%);
            border: 1px solid #2a2a2a;
            border-left: 5px solid var(--primary);
            padding: 1.4rem 1.5rem;
            border-radius: 20px;
            margin-bottom: 1rem;
            box-shadow: 0 6px 24px rgba(0,0,0,0.35);
        }

        .section-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 1rem 1rem 0.5rem 1rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 18px rgba(0,0,0,0.22);
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(180deg, #181818 0%, #111111 100%);
            border: 1px solid #2e2e2e;
            padding: 1rem;
            border-radius: 18px;
            box-shadow: 0 4px 18px rgba(0,0,0,0.22);
        }

        div[data-testid="stMetric"] label {
            color: var(--muted) !important;
            font-weight: 600;
        }

        div[data-testid="stMetricValue"] {
            color: var(--primary-soft) !important;
        }

        .small-note {
            color: var(--muted) !important;
            font-size: 0.95rem;
        }

        .stDataFrame, div[data-testid="stTable"] {
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid var(--border);
        }

        .stSelectbox > div > div,
        .stMultiSelect > div > div {
            background-color: #171717 !important;
            color: white !important;
            border: 1px solid #313131 !important;
            border-radius: 12px !important;
        }

        div[data-baseweb="select"] > div {
            background-color: #111111 !important;
            color: #ffffff !important;
        }

        div[data-baseweb="popover"] {
            background-color: #000000 !important;
        }

        div[data-baseweb="menu"] {
            background-color: #000000 !important;
            border: 1px solid #2a2a2a !important;
        }

        div[role="listbox"] {
            background-color: #000000 !important;
            color: #ffffff !important;
        }

        div[role="option"] {
            background-color: #000000 !important;
            color: #ffffff !important;
        }

        div[role="option"]:hover {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
        }

        .stMarkdown hr {
            border-color: #2d2d2d;
        }
    </style>
    ''',
    unsafe_allow_html=True
)

# =========================
# DADOS
# =========================
df = pd.read_csv("data/raw/criminalidade.csv")
df["data"] = pd.to_datetime(df["data"])
df["ano"] = df["data"].dt.year
df["mes"] = df["data"].dt.month
df["mes_nome"] = df["data"].dt.month_name()
ordem_meses = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

# =========================
# SIDEBAR
# =========================
st.sidebar.markdown("## 🚨 Filtros")
anos = sorted(df["ano"].unique())
ano = st.sidebar.selectbox("Ano", anos, index=len(anos)-1)

tipos_disponiveis = sorted(df["tipo_crime"].dropna().unique())
bairros_disponiveis = sorted(df["bairro"].dropna().unique())

tipos = st.sidebar.multiselect("Tipo de crime", tipos_disponiveis, default=tipos_disponiveis)
bairros = st.sidebar.multiselect("Bairro", bairros_disponiveis, default=bairros_disponiveis)

df_filtrado = df[
    (df["ano"] == ano) &
    (df["tipo_crime"].isin(tipos)) &
    (df["bairro"].isin(bairros))
].copy()

# =========================
# CABEÇALHO
# =========================
st.markdown(
    f'''
    <div class="hero-card">
        <h1 style="margin-bottom:0.3rem;">Painel de Análise de Criminalidade</h1>
        <p style="font-size:1.08rem; margin-bottom:0.4rem;">
            Visualização interativa das ocorrências registradas entre <b>2024 e 2026</b>,
            com foco em distribuição temporal, bairros e tipos de crime.
        </p>
        <p class="small-note">Tema visual: vermelho e preto, com alto contraste e organização para apresentação acadêmica.</p>
    </div>
    ''',
    unsafe_allow_html=True
)

# =========================
# MÉTRICAS
# =========================
total_crimes = len(df_filtrado)
tipos_qtd = df_filtrado["tipo_crime"].nunique()
bairros_qtd = df_filtrado["bairro"].nunique()

bairro_top = df_filtrado["bairro"].value_counts().idxmax() if total_crimes else "-"
crime_top = df_filtrado["tipo_crime"].value_counts().idxmax() if total_crimes else "-"

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total de ocorrências", f"{total_crimes:,}".replace(",", "."))
c2.metric("Tipos de crime", tipos_qtd)
c3.metric("Bairros analisados", bairros_qtd)
c4.metric("Crime mais frequente", crime_top)

c5, c6 = st.columns(2)
c5.metric("Bairro com mais registros", bairro_top)
c6.markdown(
    '<div class="section-card"><h3 style="margin-top:0;">Resumo do filtro</h3>'
    f'<p style="margin-bottom:0.35rem;"><b>Ano:</b> {ano}</p>'
    f'<p style="margin-bottom:0.35rem;"><b>Tipos selecionados:</b> {len(tipos)}</p>'
    f'<p style="margin-bottom:0;"><b>Bairros selecionados:</b> {len(bairros)}</p></div>',
    unsafe_allow_html=True
)

# =========================
# GRÁFICOS
# =========================
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Ocorrências por tipo de crime")
    serie_tipo = df_filtrado["tipo_crime"].value_counts().reset_index()
    serie_tipo.columns = ["tipo_crime", "quantidade"]
    fig_tipo = px.bar(
        serie_tipo,
        x="tipo_crime",
        y="quantidade",
        text="quantidade",
        color="quantidade",
        color_continuous_scale=["#3a0a0a", "#8b0000", "#c1121f", "#ff4d4f"]
    )
    fig_tipo.update_layout(
        plot_bgcolor="#141414",
        paper_bgcolor="#141414",
        font_color="#f5f5f5",
        margin=dict(l=10, r=10, t=20, b=10),
        coloraxis_showscale=False
    )
    st.plotly_chart(fig_tipo, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Ocorrências por bairro")
    serie_bairro = df_filtrado["bairro"].value_counts().reset_index()
    serie_bairro.columns = ["bairro", "quantidade"]
    fig_bairro = px.bar(
        serie_bairro,
        x="bairro",
        y="quantidade",
        text="quantidade",
        color="quantidade",
        color_continuous_scale=["#2b0b0b", "#6e0f1a", "#c1121f", "#ff6b6b"]
    )
    fig_bairro.update_layout(
        plot_bgcolor="#141414",
        paper_bgcolor="#141414",
        font_color="#f5f5f5",
        margin=dict(l=10, r=10, t=20, b=10),
        coloraxis_showscale=False
    )
    st.plotly_chart(fig_bairro, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Tendência mensal
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("Tendência mensal de ocorrências")
mensal = df_filtrado.groupby("mes").size().reindex(range(1, 13), fill_value=0).reset_index()
mensal.columns = ["mes", "quantidade"]
mensal["mes_nome"] = [ordem_meses[i-1] for i in mensal["mes"]]

fig_mensal = px.line(
    mensal,
    x="mes_nome",
    y="quantidade",
    markers=True
)
fig_mensal.update_traces(line=dict(color="#e5383b", width=4), marker=dict(size=9, color="#c1121f"))
fig_mensal.update_layout(
    plot_bgcolor="#141414",
    paper_bgcolor="#141414",
    font_color="#f5f5f5",
    margin=dict(l=10, r=10, t=20, b=10),
    xaxis_title="Mês",
    yaxis_title="Quantidade"
)
st.plotly_chart(fig_mensal, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# =========================
# TABELA
# =========================
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("Base filtrada")
st.caption("A tabela abaixo exibe uma amostra dos registros após a aplicação dos filtros.")
colunas_exibir = [c for c in ["data", "tipo_crime", "bairro", "lat", "lon"] if c in df_filtrado.columns]
st.dataframe(
    df_filtrado[colunas_exibir].sort_values("data", ascending=False).head(200),
    use_container_width=True,
    height=420
)
st.markdown('</div>', unsafe_allow_html=True)
