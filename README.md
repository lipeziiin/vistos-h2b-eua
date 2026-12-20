# vistos-h2b-eua
Análise em Python (pandas) de 183 mil pedidos de visto H-2B nos EUA, 2008-2026.
# Vistos H-2B nos EUA (2008-2026)

Análise em Python (pandas e matplotlib) de 183.837 pedidos de visto H-2B, para trabalhadores temporários não agrícolas nos Estados Unidos.

## Perguntas
1. Quantos pedidos são feitos por ano e como isso mudou?
2. Qual a taxa de aprovação ao longo do tempo?
3. Quais estados e ocupações mais pedem trabalhadores?

## Base de dados
- 183.837 linhas e 57 colunas; cada linha é um pedido de visto de uma empresa
- Período: 2008 a 2026 (2026 está incompleto e foi excluído dos gráficos anuais)
- Fonte: Departamento de Trabalho dos EUA (OFLC) - [https://basedosdados.org/dataset/ade90775-fe0d-4a79-8aed-e357e0a01819?table=12206d01-60cd-4873-be73-13e319226b3e]
- O arquivo CSV não está no repositório por causa do tamanho

## Limpeza dos dados
- O resultado do pedido (`case_status`) aparecia escrito de 20 formas diferentes, como "CERTIFIED", "Certified" e "Determination Issued - Certification". Padronizei em 6 grupos: Aprovado, Parcialmente aprovado, Negado, Retirado, Rejeitado e Outro. A soma dos grupos confere com o total de 183.837 linhas.
- Pedidos "Certification Expired" e "(Returned)" foram contados como aprovados.
- 22.935 pedidos (12,5%) não têm ocupação informada e ficaram fora do gráfico de ocupações.

## Principais resultados

**1. Os pedidos mais que quadruplicaram.** Foram de 4.211 em 2012 para 17.674 em 2024.

![Pedidos por ano](pedidos_por_ano.png)

**2. A aprovação plena subiu, mas a parcial caiu.** A aprovação plena foi de 53,9% (2010) para 84,0% (2021), enquanto a parcial caiu de 28,2% (2010) para 1,4% (2024). Somando as duas, a taxa fica entre cerca de 78% e 87% na maior parte dos anos, o que sugere que parte da alta vem de pedidos que antes saíam parciais. É uma hipótese, não uma conclusão.

![Taxa de aprovação](taxa_aprovacao.png)

**3. A demanda é concentrada.** Os 10 maiores estados somam cerca de metade dos pedidos. O Texas lidera com 19.640, seguido de Flórida (13.292) e Nova York (10.901).

![Top estados](top_estados.png)

**4. Paisagismo domina.** "Landscaping and Groundskeeping Workers" tem 60.134 pedidos, cerca de 37% dos pedidos com ocupação informada.

![Top ocupações](top_ocupacoes.png)

## Ressalvas
- As categorias "Retirado" (a partir de 2013) e "Rejeitado" (a partir de 2018) só aparecem em anos recentes. Provavelmente o registro mudou, então comparar esses grupos entre anos antigos e recentes pode enganar.
- O estado analisado é o da empresa (`employer_state`), que nem sempre é o local de trabalho.

## Como reproduzir
1. Baixe o CSV da fonte e salve na mesma pasta do código
2. Instale as bibliotecas: `pip install pandas matplotlib`
3. Rode `python analise_h2b.py`

## Ferramentas
Python, pandas, matplotlib
