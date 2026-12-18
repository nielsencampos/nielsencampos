---
topic: Data Quality
links:
  - {title: "Qualidade de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_quality"}
---
Qualidade de dados descreve o quanto os dados atendem ao uso pretendido e costuma ser medida por dimensões como acurácia, completude, consistência, atualidade, validade e unicidade. A baixa qualidade aparece como valores ausentes, duplicatas, referências quebradas, tabelas desatualizadas ou números que divergem entre relatórios, e isso corrói a confiança nas análises, quebra sistemas a jusante e leva a decisões erradas. Como os dados passam por muitos sistemas antes de serem consumidos, os problemas de qualidade saem mais baratos quando são detectados perto de onde foram introduzidos.

Em pipelines de dados, a qualidade é garantida com checagens automatizadas: validação de schema e de tipos na ingestão, restrições como not-null, unicidade e integridade referencial, testes de faixa e de distribuição, reconciliação de contagem de linhas com as fontes e monitoramento de atualização. Ferramentas como testes do dbt, Great Expectations e Soda codificam essas regras, enquanto plataformas de observabilidade de dados acompanham anomalias ao longo do tempo. Contratos de dados entre produtores e consumidores levam a responsabilidade para a origem. Uma decisão de design importante é se uma checagem com falha bloqueia o pipeline, coloca os registros ruins em quarentena ou apenas dispara um alerta, o que equilibra correção e disponibilidade.
