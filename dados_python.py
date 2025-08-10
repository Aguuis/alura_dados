#Imersão dados_python (Alura)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv('https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv')

# Tradução das colunas para português
df = df.rename(columns={
    'work_year': 'ano',
    'experience_level': 'senioridade',
    'employment_type': 'contrato',
    'job_title': 'cargo',
    'salary': 'salario',
    'salary_currency': 'moeda',
    'salary_in_usd': 'usd',
    'employee_residence': 'residencia',
    'remote_ratio': 'remoto',
    'company_location': 'empresa',
    'company_size': 'tamanho_empresa'
})

# Tradução das categorias da coluna 'senioridade'
df['senioridade'] = df['senioridade'].replace({
    'EN': 'Junior',
    'MI': 'Pleno',
    'SE': 'Senior',
    'EX': 'Executivo'
})

# Tradução das categorias da coluna 'tamanho_empresa'
df['tamanho_empresa'] = df['tamanho_empresa'].replace({
    'S': 'Pequena',
    'M': 'Media',
    'L': 'Grande'
})

# Tradução das categorias da coluna 'remoto'
df['remoto'] = df['remoto'].replace({
    0: 'Presencial',
    50: 'Hibrido',
    100: 'Remoto'
})
 
# Tradução das categorias da coluna 'contrato'
df['contrato'] = df['contrato'].replace({
    'FT': 'Tempo Integral',
    'PT': 'Tempo Parcial',
    'CT': 'Contrato',
    'FL': 'Freelance'
})

#print(df['senioridade'].value_counts())

#print(df["contrato"].value_counts())

#print(df.describe(include="object"))

#print(df.isnull().sum())

#print(df['ano'].unique())

#print(df[df.isnull().any(axis=1)])

#Criação de um dataframe de teste para usar de exemplo
df_salarios = pd.DataFrame({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Daniele', 'val'],
    'salario': [4000, np.nan, 5000, np.nan, 100000]
})

#Calcula mediana e substitui os valores nulos pela mediana
df_salarios['salario_media'] = df_salarios['salario'].fillna(df_salarios['salario'].mean().round(2))

#print(df_salarios)

df_temperaturas = pd.DataFrame({
    'Dia': ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta'],
    'Temperatura': [30, np.nan, np.nan, 28, 27]
})

df_temperaturas["preenchido_ffill"] = df_temperaturas["Temperatura"].ffill()

#print(df_temperaturas)

df_cidades = pd.DataFrame({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Daniele', 'val'],
    'cidade': ['São Paulo', np.nan, 'Curitiba', np.nan, 'Belém']
})

df_cidades['cidade_preenchida'] = df_cidades['cidade'].fillna("Não informado")

#print(df_cidades) 

# Exemplo de remoção de linhas com valores nulos
df_limpo = df.dropna()

#print(df_limpo.isnull().sum())

# Exemplo de remoção de colunas com valores nulos
df_limpo = df_limpo.assign(ano = df_limpo['ano'].astype('int64'))

#print(df_limpo.head())

df_limpo['senioridade'].value_counts().plot(kind='bar', title='Senioridade dos Profissionais')
#plt.show()

#sns.barplot(data=df_limpo, x='senioridade', y='usd')
#plt.show()

df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending=False)
#print(df_limpo)

ordem = df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending=False).index
#print(ordem)

# Plotando o gráfico de barras com a ordem definida

#plt.figure(figsize=(8,5))
#sns.barplot(data=df_limpo, x='senioridade', y='usd', order=ordem)
#plt.title('Salário Médio por Senioridade')
#plt.xlabel('Senioridade')
#plt.ylabel('Salário em USD')
#plt.show()

plt.figure(figsize=(8,4))
sns.histplot(df_limpo['usd'],bins = 50, kde=True)
plt.title('Distribuição dos salários anuais')
plt.xlabel('Salário em USD')
plt.ylabel('Frequência')
#plt.show()

# Boxplot
#plt.figure(figsize=(10,6))
#sns.boxplot(df_limpo['usd'])
#plt.title('Boxplot dos salários anuais')
#plt.xlabel('Salário em USD')

ordem_senioridade = ['Junior', 'Pleno', 'Senior', 'Executivo']

#plt.figure(figsize=(10,6))
#sns.boxplot(x='senioridade', y='usd', data=df_limpo, order=ordem_senioridade)
#plt.title('Boxplot de distribuição por senoridade')
#plt.xlabel('Salário em USD')

# Criação de gráfico de pizza
remoto_contagem = df_limpo['remoto'].value_counts().reset_index()
remoto_contagem.columns = ['tipo_trabalho', 'quantidade']

# Exibição do gráfico
fig = px.pie(remoto_contagem,
             names='tipo_trabalho',
             values='quantidade',
             title='Proporção dos tipos de trabalho')
fig.show()


