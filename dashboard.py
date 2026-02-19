import streamlit as st
import pandas as pd

# Carregando o arquivo Excel
df = pd.read_excel('Fato_Vendas_Transformado_Alexandre.xlsx')

# Dicionário de imagens para cada Grupo (.png)
imagens = {
    'Fleury S.A': 'fleury.png',
    'Rede D\'Or': 'rededor.png',
    'Santa Joana': 'santajoana.png'
    # Adicione outros grupos e imagens conforme necessário
}

st.title('Dashboard Interativo com Filtros e Imagens')

# Filtros dinâmicos para todas as colunas (exceto Valor e Qtd)
filtros = {}
colunas_filtro = [col for col in df.columns if col not in ['Valor', 'Qtd']]
for col in colunas_filtro:
    valores = df[col].unique().tolist()
    selecionados = st.multiselect(f'Selecione {col}:', valores, default=valores)
    filtros[col] = selecionados

# Filtrando o dataframe conforme os filtros
df_filtrado = df.copy()
for col, selecionados in filtros.items():
    df_filtrado = df_filtrado[df_filtrado[col].isin(selecionados)]

# Mostra imagem do Grupo se apenas um grupo for selecionado
grupo_selecionado = filtros.get('Grupo', [])
if len(grupo_selecionado) == 1 and grupo_selecionado[0] in imagens:
    st.image(imagens[grupo_selecionado[0]], caption=grupo_selecionado[0], width=200)

# Gráfico de barras mensal
grafico = df_filtrado.groupby('Mes')['Qtd'].sum()
st.bar_chart(grafico)
st.write('Dados filtrados:', df_filtrado)