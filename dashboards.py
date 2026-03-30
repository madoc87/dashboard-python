import streamlit as st #Biblioteca para criar dashboards interativos
import pandas as pd #Biblioteca para manipulação de dados (ler arquivos CSV e tratar os dados)
import plotly.express as px #Biblioteca para criar gráficos interativos

st.set_page_config(layout='wide') #Configura a página do Streamlit para layout amplo

df = pd.read_csv('supermarket_sales.csv', sep=';', decimal=',') #Lê o arquivo CSV e armazena os dados em um DataFrame do Pandas

df['Date'] = pd.to_datetime(df['Date']) #Converte a coluna 'Date' para o formato de data, considerando o dia como o primeiro elemento

df=df.sort_values('Date') #Ordena o DataFrame pela coluna 'Date' para garantir que os dados estejam em ordem cronológica

df['Month'] = df['Date'].apply(lambda x: str(x.year) + '-' + str(x.month))
month = st.sidebar.selectbox('Mês', df['Month'].unique()) #Cria um seletor de mês na barra lateral do Streamlit, permitindo ao usuário escolher um mês específico

df_filtred = df[df['Month'] == month] #Filtra o DataFrame com base no mês selecionado pelo usuário
# df_filtred

col1, col2 = st.columns(2) #Cria duas colunas no layout do Streamlit para exibir os gráficos lado a lado
col3, col4, col5 = st.columns(3) #Cria três colunas no layout do Streamlit para exibir os gráficos lado a lado

# 1. Faturamento por mês e por unidade
fig_date = px.bar(
    df_filtred, 
    x='Date', 
    y='Total', 
    color='City', 
    title='Faturamento por dia'
) #Cria um gráfico de barras usando Plotly Express para mostrar o faturamento por dia
col1.plotly_chart(fig_date, use_container_width=True) #Exibe o gráfico de faturamento por dia na primeira coluna do layout do Streamlit

# 2. Tipo de produto mais vendido
fig_product = px.bar(
    df_filtred, 
    x='Date', 
    y='Product line', 
    color='City', 
    title='Tipo de produto mais vendido',
    orientation='h'
) #Cria um gráfico de barras usando Plotly Express para mostrar o tipo de produto mais vendido por dia
col2.plotly_chart(fig_product, use_container_width=True) #Exibe o gráfico de tipo de produto mais vendido na segunda coluna do layout do Streamlit

# 3. contribuição de cada filial
city_total = df_filtred.groupby('City')['Total'].sum().reset_index() #Agrupa os dados por cidade e calcula a soma total para cada cidade
fig_city = px.bar(
    city_total, 
    x='City', 
    y='Total', 
    title='Faturamento por filital',
) #Cria um gráfico de barras usando Plotly Express para mostrar o faturamento por filial
col3.plotly_chart(fig_city, use_container_width=True) #Exibe o gráfico de faturamento por filial na terceira coluna do layout do Streamlit


# 4. Desempenho das formas de pagamento (tipo de pagamento predominante)
fig_kind = px.pie(
    df_filtred, 
    values='Total', 
    names='Payment', 
    title='Faturamento por forma de pagamento',

) #Cria um gráfico de pizza usando Plotly Express para mostrar o faturamento por forma de pagamento
col4.plotly_chart(fig_kind, use_container_width=True) #Exibe o gráfico de faturamento por forma de pagamento na quarta coluna do layout do Streamlit


# 5. Avaliação média por filial
city_total = df_filtred.groupby('City')['Rating'].mean().reset_index() #Agrupa os dados por cidade e calcula a média da avaliação para cada cidade
fig_rating = px.bar(
    city_total, 
    y='Rating', 
    x='City', 
    title='Avaliação média por filial',
) #Cria um gráfico de barras usando Plotly Express para mostrar a avaliação média por filial
col5.plotly_chart(fig_rating, use_container_width=True) #Exibe o gráfico de avaliação média por filial na quarta coluna do layout do Streamlit