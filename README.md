# Segmentação de Clientes (RFM) — Online Retail II

Análise de carteira de clientes utilizando a metodologia **RFM (Recência, Frequência e Valor Monetário)** para identificar concentração de receita, clientes em risco de churn e oportunidades de retenção. O projeto une tratamento de dados em **Python** com um dashboard executivo interativo no **Power BI**.

---

## 🎯 Problema de Negócio
Em bases de e-commerce atacadista, tratar todos os clientes da mesma forma gera desperdício de verba de marketing. O objetivo deste projeto é responder a duas perguntas principais:
1. **Quem realmente sustenta o faturamento da empresa?**
2. **Qual parcela da base exige ações de reativação ou retenção defensiva?**

---

## 📊 Principais Resultados (KPIs)
* **Receita Total analisada:** ~£ 8,91 milhões
* **Clientes Ativos:** 4.338
* **Ticket Médio por Cliente:** ~£ 2,04 mil
* **Concentração de Receita:** **71,29%** do faturamento vem exclusivamente do segmento **Campeão**.

---

## 🛠️ Arquitetura e Metodologia

### 1. Limpeza e Preparação (Python / pandas)
* **Dataset:** Online Retail II (transações de e-commerce do Reino Unido, 2009–2011).
* **Colunas utilizadas:** `CustomerID`, `InvoiceDate`, `InvoiceNo`, `Quantity` e `UnitPrice`.
* **Regras de limpeza:** remoção de registros sem `CustomerID`, exclusão de cancelamentos/devoluções (`Quantity <= 0`) e preços inválidos (`UnitPrice <= 0`).
* **Cálculo base:** criação da coluna `Total = Quantity * UnitPrice`.

### 2. Modelagem RFM e Segmentação
A partir da data de referência (`data máxima da base + 1 dia`), foram calculadas por `CustomerID`:
* **Recência (R):** dias desde a última compra.
* **Frequência (F):** quantidade de pedidos únicos (`InvoiceNo`).
* **Valor (M):** soma do valor gasto (`Total`).

Com base em faixas de RFM (regra de negócio explicável, sem caixa-preta), os clientes foram classificados em **4 segmentos**:
| Segmento | Perfil | Clientes |
| :--- | :--- | :---: |
| **Campeão** | Alta frequência, alto valor e compra recente | 1.056 |
| **Promissor** | Bom potencial de crescimento e recorrência | 1.451 |
| **Regular** | Comportamento intermediário na base | 622 |
| **Hibernando** | Há muito tempo sem comprar e baixo engajamento | 1.209 |

### 3. Visualização (Power BI)
* **Cartões de KPI:** Receita Total, Clientes, Ticket Médio e % Receita em Campeões.
* **Gráfico de Dispersão (`Frequência × Valor`):** validação visual da distribuição dos segmentos e identificação de outliers.
* **Barras Horizontais:** comparação direta entre *Receita Total por segmento* e *Volume de Clientes por segmento*.
* **Filtros cruzados:** segmentação interativa por `segmento`, `Country` e período.



<img width="607" height="340" alt="Captura de tela 2026-12-22 150622" src="https://github.com/user-attachments/assets/7efd7ad5-88c6-4741-a51a-4558023f67b3" />



## 💡 Recomendações de Negócio
* **Retenção defensiva (`Campeão`):** priorizar atendimento diferenciado, monitoramento de queda de frequência e proteção de contas-chave, já que concentram mais de 70% da receita.
* **Desenvolvimento (`Promissor`):** incentivar recompra e cross-sell para migrar parte desse volume para o grupo de maior valor.
* **Reativação controlada (`Hibernando`):** rodar campanhas de baixo custo e testes A/B antes de escalar orçamento.

