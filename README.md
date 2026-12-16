# Análise de Retenção de Clientes – Big Data

## Sobre o projeto

Este projeto foi desenvolvido como atividade acadêmica da disciplina de **Análise de Negócios com Uso de Big Data**.

A aplicação utiliza Python para realizar uma análise de dados de uma base contendo 100.000 registros de clientes de uma empresa de serviços por assinatura.

O objetivo é identificar clientes que apresentam risco de cancelamento com base na quantidade de dias de atraso no pagamento, utilizando técnicas de manipulação, classificação e visualização de dados.

## Tecnologias utilizadas

- **Python 3.14**
- **Pandas:** manipulação e análise dos dados.
- **Matplotlib:** geração de gráficos para visualização dos resultados.

## Critério de classificação

Os clientes são classificados em duas categorias, de acordo com a quantidade de dias de atraso:

- **Ativo:** clientes com até 15 dias de atraso.
- **Risco de Cancelamento:** clientes com mais de 15 dias de atraso.

## Resultados

Na análise realizada, foram obtidos os seguintes resultados:

- **81,27%** dos clientes foram classificados como Ativos.
- **18,73%** dos clientes foram classificados como Risco de Cancelamento.

## Visualização dos resultados

![Gráfico de retenção de clientes](grafico_retencao.png)

## Arquivos do projeto

| Arquivo | Descrição |
|---|---|
| `analise_retencao.py` | Código-fonte responsável pela análise. |
| `base_clientes_bigdata.csv` | Base de dados utilizada como entrada. |

Durante a execução, o programa também gera automaticamente:

- `clientes_processados.csv`: arquivo com os dados após a classificação.
- `grafico_retencao.png`: gráfico com a distribuição das categorias de clientes.

## Como executar

1. Instale o Python.
2. Instale as bibliotecas necessárias:

```bash
pip install pandas matplotlib
```

3. Coloque o arquivo `analise_retencao.py` e a base `base_clientes_bigdata.csv` na mesma pasta.
4. Execute o programa:

```bash
python analise_retencao.py
```

Os arquivos processados e o gráfico serão gerados após a execução.

## Objetivo acadêmico

O projeto tem como finalidade aplicar conceitos de análise de dados, manipulação de grandes conjuntos de registros e visualização de informações utilizando bibliotecas da linguagem Python.
