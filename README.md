# DataPilot

Painel interativo de vendas em Python com **Streamlit** e **Plotly**, integrado a um assistente de IA via **OpenRouter** com chamada de ferramentas (*tool calling*).

A regra central do projeto é simples: **o Python calcula todas as métricas e a IA apenas interpreta e responde em português**, evitando números inventados.

## O que o projeto faz

A aplicação possui dois menus na barra lateral:

1. **Painel de Vendas:** exibe os indicadores principais sobre pedidos concluídos (**Receita Total**, **Pedidos** e **Ticket Médio**), filtro interativo por categoria e gráfico de receita mensal com **Plotly**.
2. **Converse com os Dados:** chat em linguagem natural onde o modelo escolhe automaticamente qual função Python chamar para buscar os números reais antes de responder.

### Origem dos dados

Os dados brutos ficam em `data/sales.csv` (500 registros de vendas fictícias contendo `pedido_id`, `data`, `produto`, `categoria`, `cliente_id`, `cidade`, `canal`, `quantidade`, `preco_unitario` e `status`).

O script `src/preprocess.py` realiza a limpeza (conversão de datas, criação da coluna `mes`, padronização do `status` para minúsculas, cálculo de `receita` e remoção de duplicados) e gera o arquivo tratado em `data_processed/sales_clean.csv` (separado por `;` e com `,` como separador decimal).

## Prints do projeto

### Painel de Vendas (visão superior)
![Painel de Vendas - Topo](prints/dashboardtop.png)

### Painel de Vendas (gráfico mensal)
![Painel de Vendas - Receita por Mês](prints/dashboardbotton.png)

### Converse com os Dados (chat com ferramentas)
![Converse com os Dados](prints/chat.png)

## Estrutura do projeto

```text
.
├── .streamlit/
│   └── config.toml          # Tema escuro customizado do Streamlit
├── data/
│   └── sales.csv            # Base de vendas bruta
├── data_processed/
│   └── sales_clean.csv      # Base tratada pelo preprocessamento
├── prints/
│   ├── chat.png
│   ├── dashboardbotton.png
│   └── dashboardtop.png
├── src/
│   ├── app.py               # Interface Streamlit (Painel + Chat)
│   ├── llm.py               # Integração OpenRouter, TOOLS e agente
│   ├── metrics.py           # Funções de cálculo das métricas de negócio
│   └── preprocess.py        # Limpeza e preparação dos dados
├── .env.example             # Modelo de variáveis de ambiente
├── .gitignore
├── main.py                  # Ponto de entrada da aplicação
└── pyproject.toml           # Dependências do projeto (Python >= 3.13)
```

## Como instalar, configurar e rodar

### 1. Pré-requisitos
- Python **3.13** ou superior
- Uma conta gratuita no [OpenRouter](https://openrouter.ai/) para gerar sua chave de API

### 2. Instalação das dependências
Clone o repositório e instale as dependências listadas em `pyproject.toml`:

```bash
pip install pandas plotly streamlit python-dotenv openrouter
```

*(Caso utilize `uv`, basta rodar `uv sync`.)*

### 3. Configuração das variáveis de ambiente
Copie o arquivo `.env.example` para `.env` na raiz do projeto e preencha com a sua chave do OpenRouter:

```env
OPENROUTER_API_KEY=sk-or-v1-sua-chave-aqui
OPENROUTER_MODEL=openrouter/free
```

### 4. Preparação dos dados e execução
1. Gere a base tratada:
   ```bash
   python src/preprocess.py
   ```
2. Inicie a aplicação com o Streamlit:
   ```bash
   streamlit run main.py
   ```

## Ferramentas disponíveis para o agente (`src/llm.py`)

O modelo recebe a lista `TOOLS` e decide qual função executar via `execute_tool`:

- `sales_summary`: retorna os indicadores consolidados de pedidos concluídos (`completed_orders`, `total_revenue`, `total_orders`, `products_sold`, `unique_clients`, `average_ticket_value`).
- `monthly_revenue`: retorna a receita de pedidos concluídos agrupada por mês.
- `cancellation_rate`: retorna a taxa de cancelamento dos pedidos em percentual.
- `average_custumer_revenue`: retorna a receita média por cliente (`cliente_id`) em pedidos concluídos.

## Melhoria implementada

Além da estrutura base e da customização visual via `.streamlit/config.toml`, foi adicionada a métrica **`average_custumer_revenue`** em `src/metrics.py` e sua respectiva ferramenta em `src/llm.py`, permitindo consultar no chat a receita média por cliente calculada diretamente em Python.
