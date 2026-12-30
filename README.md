# Assistente-inteligente-de-vendas
# 🚀 DataPilot – Assistente Inteligente de Vendas

## 📌 Sobre o Projeto

O **DataPilot** é um assistente inteligente de análise de vendas desenvolvido em Python, com o objetivo de transformar dados comerciais em informações estratégicas para apoiar a tomada de decisões.

A aplicação combina indicadores de desempenho, visualizações interativas e Inteligência Artificial para permitir que o usuário acompanhe os resultados das vendas e realize consultas em linguagem natural.

O projeto utiliza uma interface interativa desenvolvida com Streamlit e integração com modelos de linguagem através da API OpenRouter.

## 🎯 Objetivos

- Automatizar a análise de dados comerciais.
- Apresentar indicadores de desempenho das vendas.
- Facilitar a identificação de tendências de faturamento.
- Analisar o desempenho dos produtos comercializados.
- Permitir consultas inteligentes sobre os dados.
- Apoiar decisões estratégicas por meio de informações consolidadas.

## ⚙️ Funcionalidades

### 📊 1. Dashboard de Vendas

Painel interativo com apresentação dos principais indicadores comerciais:

- **Receita Total:** faturamento dos pedidos concluídos.
- **Total de Pedidos:** quantidade de pedidos concluídos.
- **Ticket Médio:** receita média por pedido.
- **Receita por Mês:** evolução mensal do faturamento.
- **Filtro por Categoria:** permite personalizar a visualização dos indicadores conforme as categorias selecionadas.

### 📦 2. Análise de Receita por Produto

Foi incorporada uma melhoria na análise de desempenho comercial, permitindo consolidar as informações de vendas por produto.

A análise contempla:

- Receita total gerada por produto.
- Quantidade de unidades vendidas.
- Comparação do desempenho entre produtos.
- Identificação dos produtos com maior volume de vendas.

Essa melhoria amplia a capacidade de análise do negócio, permitindo compreender quais produtos possuem maior participação no faturamento.

### 🤖 3. Assistente Inteligente de Vendas

Integração com Inteligência Artificial para consultas em linguagem natural.

O usuário pode realizar perguntas sobre os indicadores comerciais e receber respostas baseadas nos dados disponíveis.

O assistente utiliza informações calculadas pelo sistema, evitando respostas baseadas em dados comerciais não fornecidos.

### 📈 4. Métricas e Indicadores

O projeto possui funções específicas para calcular:

- Receita total.
- Total de pedidos.
- Produtos vendidos.
- Clientes únicos.
- Ticket médio.
- Taxa de cancelamento.
- Receita por mês.
- Receita média por cliente.
- Vendas e receita por produto.

## 🏗️ Estrutura do Projeto

```text
DataPilot/
│
├── .env
│
├── main.py
├── app.py
├── llm.py
├── metrics.py
├── preprocess.py
│
├── data_preprocessed/
│   └── sales.csv
│
├── data_processed/
│   └── sales_clean.csv
│
└── README.md
```

### Descrição dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Inicialização e navegação da aplicação. |
| `app.py` | Interface, dashboard e interação com o usuário. |
| `llm.py` | Integração com Inteligência Artificial e consultas aos dados. |
| `metrics.py` | Cálculo dos indicadores e métricas comerciais. |
| `preprocess.py` | Limpeza, transformação e preparação dos dados. |
| `.env` | Armazenamento das variáveis de ambiente e chave de API. |
| `data_preprocessed/` | Armazenamento dos dados originais. |
| `data_processed/` | Armazenamento dos dados tratados. |

## 🔄 Processamento dos Dados

O tratamento dos dados é realizado por meio de um processo de ETL:

1. **Extração:** leitura da base de vendas original em CSV.
2. **Transformação:** conversão de datas, padronização dos status, remoção de duplicidades e cálculo da receita.
3. **Carga:** geração de uma nova base de dados tratada para utilização no dashboard e nas análises inteligentes.

A receita é calculada considerando:

`Receita = Quantidade × Preço Unitário`

Os indicadores financeiros consideram os pedidos concluídos, enquanto a taxa de cancelamento utiliza o total de pedidos e os pedidos cancelados.

## 🛠️ Tecnologias Utilizadas

- **Python:** linguagem principal do projeto.
- **Streamlit:** desenvolvimento da interface interativa.
- **Pandas:** manipulação e tratamento dos dados.
- **Plotly:** construção de gráficos e visualizações.
- **OpenRouter:** integração com modelos de Inteligência Artificial.
- **Python Dotenv:** gerenciamento de variáveis de ambiente.

## ▶️ Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar a pasta do projeto

```bash
cd DataPilot
```

### 3. Instalar as dependências

```bash
pip install streamlit pandas plotly python-dotenv openrouter
```

### 4. Configurar as variáveis de ambiente

Criar ou configurar o arquivo `.env`:

```env
OPENROUTER_API_KEY=sua_chave_api
OPENROUTER_MODEL=openrouter/free
```

### 5. Executar a aplicação

```bash
python -m streamlit run main.py
```

## 📌 Melhorias Implementadas

Durante a evolução do projeto, foram incorporadas melhorias para ampliar a capacidade de análise e visualização dos dados comerciais:

- Desenvolvimento de dashboard com indicadores de vendas.
- Implementação de filtros dinâmicos por categoria.
- Visualização da evolução mensal da receita.
- Integração com Inteligência Artificial para consultas em linguagem natural.
- Criação de métricas de desempenho comercial.
- **Melhoria na análise e visualização da receita por produto**, permitindo identificar o faturamento e a quantidade comercializada de cada item.

## 🚀 Resultados Esperados

O DataPilot busca proporcionar uma experiência mais eficiente na análise de vendas, permitindo:

- Acompanhamento do desempenho comercial.
- Identificação dos produtos mais relevantes para o faturamento.
- Análise de tendências de receita.
- Redução do tempo necessário para consultar indicadores.
- Apoio à tomada de decisões orientadas por dados.

## 👨‍💻 Projeto

**DataPilot – Assistente Inteligente de Vendas**

Projeto desenvolvido utilizando Python, análise de dados, visualização interativa e Inteligência Artificial.

---
