# Estrangeiros e jovens brasileiros na Série A

MVP da disciplina de Análise de Dados e Boas Práticas. O trabalho parte da evolução da participação nos minutos entre 2014 e 2025 e compara a presença de estrangeiros e de brasileiros de até 23 anos na lista de relacionados e nos minutos jogados em cada partida da Série A de 2025.

**Autor:** João Decotelli

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BallesterosJD/mvp-analise-estrangeiros-serie-a/blob/main/MVP_Analise_Estrangeiros.ipynb)

## Perguntas

- **H1:** Entre 2014 e 2025, a parcela dos minutos de estrangeiros aumentou e a de brasileiros de até 23 anos diminuiu.
- **H2:** Em 2025, os clubes relacionam estrangeiros em número próximo ao limite de 9 por partida. Próximo significa 7 ou mais, em mais da metade das listas.
- **H3:** Em 2025, entre os relacionados, estrangeiros recebem mais minutos por partida que brasileiros de até 23 anos, inclusive dentro da mesma posição.
- **H4:** Em 2025, clubes que dão maior parcela dos minutos a estrangeiros dão menor parcela a brasileiros de até 23 anos.

As respostas, com evidências e limitações, estão na seção 6 do notebook.

## Como executar

Abra o notebook pelo botão acima e execute todas as células na ordem. Os dados são lidos deste repositório, sem login nem upload. São usados apenas `pandas`, `numpy` e `matplotlib`, já disponíveis no Colab.

## Conteúdo

| Caminho | Descrição |
|---|---|
| `MVP_Analise_Estrangeiros.ipynb` | Relatório completo: código, resultados, decisões e conclusões |
| `dados/jogos_serie_a.csv` | 557 partidas (380 de 2025 e 177 de 2026) |
| `dados/escalacoes_serie_a.csv` | 25.501 registros de titulares e reservas |
| `dados/eventos_serie_a.csv` | 9.602 gols, cartões e substituições |
| `dados/jogadores.csv` | 1.066 perfis com cidadania, nascimento e posição |
| `dados/serie_historica_mvp1.csv` | Participação anual nos minutos, 2014 a 2026 (resultado agregado do MVP anterior) |
| `dados/ORIGEM.txt` | Fonte, data e filtro da extração |
| `scripts/extrair_recorte.py` | Refaz o recorte a partir da fonte |

## Fonte e condições de uso

Recorte do projeto [transfermarkt-datasets](https://github.com/dcaribou/transfermarkt-datasets), que declara licença CC0-1.0, com dados originados no [Transfermarkt](https://www.transfermarkt.com). Obtido em 20/12/2026. O recorte seleciona linhas e colunas, sem alterar valores.

## Relação com o trabalho anterior

O tema dá continuidade ao [MVP de Engenharia de Dados](https://github.com/BallesterosJD/Estudo-estrangeiros), que estudou a evolução de 2014 a 2026 com dados do FBref. A série anual usada em H1 vem dos percentuais publicados lá. Como os dados brutos do FBref não podem ser redistribuídos, a análise por partida usa uma base pública, restrita à temporada completa de 2025.
