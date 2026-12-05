
import pandas as pd
import streamlit as stm
from pathlib import Path 
import os 
import requests 
import logging


# 1. Caminho do arquivo
caminho_dados = r"dados_tratados.xlsx"

# 2. Carregando os dados
dados = pd.read_excel(caminho_dados)

# Visualizando os dados
print(dados.head())
print(dados.columns)

# renomeando colunas e ajustando 

dados.rename(columns={"categoria_suja":"categoria_produto"},inplace=True)

dados["status_pagamento"] = dados["status_pagamento"].str.strip().str.lower()

# Visualizando os dados
print(dados.head())
print(dados.columns)

# 3. Criando os filtros
stm.sidebar.title("Filtros")

categoria = stm.sidebar.multiselect("Selecione a categoria",options=dados["categoria_cliente"].unique())

canal = stm.sidebar.multiselect("Selecione o canal",options=dados["canal"].unique())

# 4. Criando uma cópia do DataFrame
dados_filtrados = dados.copy()

# 5. Aplicando os filtros
if categoria:
    dados_filtrados = dados_filtrados[dados_filtrados["categoria_cliente"].isin(categoria)]

if canal:
    dados_filtrados = dados_filtrados[dados_filtrados["canal"].isin(canal)]

# 6. Processando os dados filtrados

# Agrupamento por categoria e canal
dataframe_valor_total = dados_filtrados.groupby(["categoria_cliente", "canal"])[["valor_venda"]].sum().reset_index()

# Faturamento por canal
valor_total_canal = dados_filtrados.groupby("canal")[["valor_venda"]].sum().reset_index()

# Indicadores
quantidade_vendas = dados_filtrados.shape[0]

valor_total_faturamento = dados_filtrados["valor_venda"].sum()

quantidade_clientes = dados_filtrados["cliente"].nunique()

# 7. Construindo o dashboard

stm.title("📊 Dashboard Executivo")
stm.write("Dashboard com visão executiva")

# Cartões de indicadores
col1, col2 , col3 = stm.columns(3)

with col1:
    stm.metric(label="Quantidade de Vendas",value=quantidade_vendas)

with col2:
    stm.metric(label="Faturamento Total",value=f"R$ {valor_total_faturamento:,.2f}"
    )

with col3:
    stm.metric(label="Quantidade de Clientes",value=quantidade_clientes)

# Gráfico
stm.header("Gráfico de Barras - Total por Canal")

stm.bar_chart(
    valor_total_canal,
    x="canal",
    y="valor_venda"
)

# Tabela
stm.subheader("Tabela Descritiva")
stm.dataframe(dataframe_valor_total)

