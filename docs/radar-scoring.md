# RADAR — protocolo de pontuação

## Objetivo
Priorizar pautas com sinais verificáveis de audiência e caminhos de monetização coerentes. A nota é uma ferramenta de triagem, não previsão de views, RPM ou receita.

## Dimensões e pesos

| Dimensão | Peso | Como pontuar de 0 a 5 |
|---|---:|---|
| Demanda | 20% | Sinais de procura, recorrência de perguntas, tendências e interesse em vídeos comparáveis |
| Adequação comercial | 25% | Produto/serviço relevante, programa de afiliados legítimo, patrocinadores plausíveis ou produto próprio |
| Lacuna editorial | 15% | Perguntas sem boa resposta, explicações incompletas ou ângulo pouco explorado |
| Adequação ao canal | 15% | Coerência com promessa, público, idioma e identidade da marca |
| Viabilidade de produção | 10% | Fontes acessíveis, visuais licenciáveis, complexidade e tempo |
| Qualidade das evidências | 15% | Fontes primárias, dados verificáveis, amostra e contrapontos |

## Fórmula
Cada dimensão recebe nota de 0 a 5. A nota final é a soma de `(nota / 5) * peso` para cada dimensão, em escala 0–100.

## Portão de evidência
- Não calcular nota para itens com status diferente de `validated`.
- Exigir pelo menos três evidências independentes e registrar URLs, data de acesso e o que cada fonte sustenta.
- Evidência não é contagem de resultados de busca: duplicatas, cópias e fontes sem relação direta não contam.
- Para fatos científicos, históricos e financeiros, buscar fonte primária ou instituição reconhecida.
- Separar observação, inferência e hipótese.
- Registrar evidências contrárias e limitações da amostra.

## Interpretação operacional
- 80–100: candidato prioritário para roteiro-piloto, sujeito a revisão.
- 65–79: investigar ou ajustar o ângulo.
- Abaixo de 65: manter em backlog ou descartar.
- Sem evidências suficientes: `NEEDS_RESEARCH`, sem nota.

## Regra comercial
Não recomendar produto apenas por comissão. A oferta deve resolver um problema apresentado no vídeo, com divulgação clara de vínculo de afiliado ou patrocínio. Não inventar preços, resultados, depoimentos ou escassez.

## Arquivo de entrada
`data/ideas.csv`. Campos numéricos devem ser inteiros de 0 a 5. O estado `validated` só deve ser usado após revisão humana das evidências.