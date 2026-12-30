# Análise Financeira com Python: ClearBank

Trabalho da Pós Graduação `Rocketseat`
Desenvolvido por: `Mosiah da Silva Martins`

Notebook que lê e valida um CSV de transações bancárias, calcula métricas
mensais, sinaliza transações acima de R$ 10.000,00 e exporta o resultado em JSON.

## Como executar
Abra `desafio-final.ipynb` no Google Colab ou Jupyter (Python 3.10+) e rode
todas as células em ordem. Localmente: `pip install pandas matplotlib`.

## O que é gerado
- Relatório mensal e lista de transações suspeitas na tela
- `transacoes.csv`: dados de teste
- `relatorio.json`: resultado da análise
- `analise_pandas.py`: versão alternativa com pandas
- `grafico.png`: saldo mensal
