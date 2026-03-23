# LH Nautical: Data Analytics & Intelligence 

Bem-vindo(a) ao repositório do projeto **LH Nautical**! Este projeto é um verdadeiro mergulho profundo nos dados de uma loja náutica, combinando engenharia de dados (ETL), análises financeiras complexas com SQL, visualização de dados e até **Machine Learning** para sistemas de recomendação. Tudo isso construído com Python e SQLite! 💅📊

---

## 🛠️ Stack Tecnológica e Ferramentas

Para dar vida a essas análises, utilizamos um arsenal de respeito:
* **Python 3.10+**: A linguagem principal do projeto.
* **Pandas & NumPy**: Para manipulação de dados pesados, cálculo de similaridade vetorial e preenchimento de séries temporais.
* **Matplotlib**: Para renderizar gráficos lindíssimos e extrair insights visuais.
* **SQLite3**: Banco de dados relacional (direto no arquivo) usando queries avançadíssimas (CTEs, subqueries, agregações).
* **JSON & CSV**: Formatos de origem dos nossos dados brutos.

---

## ⚙️ Como rodar o projeto (Setup Inicial)

Para a mágica acontecer sem conflitos no seu computador, é **essencial** criar um ambiente virtual (a famosa *venv*). Siga o passo a passo:

**1. Clone o repositório e entre na pasta:**
```bash
git clone [https://github.com/seu-usuario/lh-nautical-analytics.git](https://github.com/seu-usuario/lh-nautical-analytics.git)
cd lh-nautical-analytics
```

**2. Crie a venv:**
```bash
python -m venv .venv
```

**3. Ative a venv:**
* No Windows: `.venv\Scripts\activate`
* No Mac/Linux: `source .venv/bin/activate`

**4. Instale as dependências:**
```bash
pip install pandas numpy matplotlib
```

---

## 🗄️ O Coração do Projeto: O Banco de Dados (`analise.db`)

Para não depender de arquivos espalhados, o projeto conta com o **`analise.db`**, um banco de dados SQLite robusto que já vem no "bolo". Ele concentra todas as informações cruzadas:
* **Tabela `vendas`:** Todo o histórico de 2023 e 2024.
* **Tabela `cotacao`:** Câmbio diário (BRL/USD) consumido do Banco Central.
* **Tabela `custos`:** Histórico de preço em dólar de cada fornecedor.
* **Tabela `produtos_normalized`:** Catálogo de produtos limpo e padronizado.

Basta conectar via Python (`sqlite3.connect('analise.db')`) e fazer a festa nas queries! 🎉

---

## 🧠 Arquitetura dos Scripts: Do ETL ao Machine Learning

O projeto foi dividido em módulos inteligentíssimos para tratar problemas de negócios reais:

### 1. Engenharia e Limpeza de Dados (ETL)
* **`main_02.py` (Data Cleaning):** Pega o `produtos_raw.csv` cheio de erros de digitação (*AncorajeM*, *eLeTrÔnIcOs*) e padroniza tudo, classificando os produtos por faixas de ID e gerando o `produtos_normalized.csv`.
* **`main_03.py` (JSON Flattening):** Lê o arquivo aninhado `custos_importacao.json` e "achata" a estrutura de histórico de preços para gerar um CSV relacional limpo (`custos_importacao.csv`).

###  2. Machine Learning & Forecasting
* **`main_08.py` (Sistema de Recomendação):** Um luxo! Cria uma matriz de interação cliente-produto usando `pd.crosstab`. Depois, aplica **Álgebra Linear** pura via NumPy (Produto Escalar / Norma Vetorial) para calcular a **Similaridade de Cosseno** e recomendar produtos similares.
* **`main_07.py` (Previsão de Demanda):** Isola um produto (ID 54), reconstrói o índice de datas (preenchendo os dias sem vendas com `0`) e calcula a Média Móvel (Rolling Average) de 7 dias para tentar prever vendas em um período de teste no início de 2024.

###  3. Business Intelligence & SQL Avançado
* **`grafico_q4.py` (O Desafio Financeiro):** Abre a "caixa preta" para descobrir o prejuízo real. Cruza o valor da venda em Reais com o custo em Dólar convertido usando o câmbio *exato* do dia da transação!
* **`grafico_q6.py` (A Pegadinha do Estagiário):** Usa uma **CTE Recursiva** no SQL para criar um calendário dinâmico, garantindo que os dias que a loja abriu e não vendeu nada sejam contados (com valor 0) na hora de calcular a média real de vendas por dia da semana.
* **`grafico_ticket_medio_15.py` (Clientes Elite):** Filtra apenas os "Clientes de Elite" (que compraram em 3 ou mais categorias distintas) e calcula o ticket médio de cada um, lidando com desempates pelo ID do cliente.

---

## 📸 Galeria de Insights (As Imagens do Sucesso!)

As análises não ficaram só nos números, nós plotamos gráficos esteticamente perfeitos para apresentar à diretoria. Aqui estão as evidências (certifique-se de que as imagens estejam na mesma pasta que este README ou ajuste os caminhos):

### O Pior Dia da Semana (`grafico_pior_dia.png`)
Provamos que o cálculo ingênuo do estagiário estava errado. Com a tabela de datas recursiva, o gráfico mostra claramente qual dia a média de vendas despenca (contabilizando os zeros), destacando em vermelho o dia que o Sr. Almir deveria considerar fechar a loja.

![Pior Dia da Semana](grafico_pior_dia.png)

###  O Perfil da Elite (`grafico_clientes_elite.png`)
Este gráfico de barras revela o Ticket Médio brutal dos Top 10 Clientes de Elite (aqueles que compram de tudo um pouco, em mais de 3 categorias). A visualização em azul passa confiança e a formatação já entrega os valores em reais!

![Categorias Elite](grafico_clientes_elite.png)

### Ticket Médio da Elite (`grafico_ticket_medio.png`)
Um detalhamento visual para acompanhar a performance dos melhores consumidores do CRM (`clientes_crm.json`), fundamental para campanhas de marketing ultra-direcionadas.

![Ticket Medio Elite](grafico_ticket_medio.png)

---

### 💡 Lições Aprendidas
Este projeto prova que a análise de dados vai muito além de dar um `SELECT *`. Envolve tratar moedas diferentes, limpar bases sujas do mundo real, construir calendários dinâmicos com CTEs e usar matemática avançada para entender o comportamento do consumidor.
