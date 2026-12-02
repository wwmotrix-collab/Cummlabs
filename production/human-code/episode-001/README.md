# Human Code — Episódio 001

**Título:** Por que R$ 99,99 parece mais barato que R$ 100?
**Formato:** documentário híbrido (narração + motion graphics originais)
**Idioma:** pt-BR
**Duração-alvo:** 5–7 minutos
**Status:** roteiro para revisão humana; não publicar sem checagem final.

## Tese editorial
Preços logo abaixo de um número redondo podem melhorar a imagem de preço e, em média, elevar ligeiramente decisões de compra. O efeito é pequeno, heterogêneo e dependente do contexto. A evidência sobre memória de preço não equivale a provar que todo consumidor "lê só o primeiro dígito".

## Precisão científica obrigatória
- Meta-análise preregistrada de 69 estudos, 362 tamanhos de efeito e 40.541 participantes: efeito médio pequeno sobre decisões de compra (g=0,13), imagem de preço (g=0,28), efeito agregado praticamente nulo sobre imagem de qualidade (g≈0). Os autores relatam heterogeneidade elevada e possíveis vieses de publicação.
- Estudo brasileiro publicado em 2025, com anúncio de vídeo de supermercado: preços terminados em 00 e 99 foram lembrados com maior precisão do que finais com dígitos não repetidos. Não dizer que 99 sempre é lembrado como mais barato.
- Estudo de 2026: quatro experimentos laboratoriais preregistrados com medidas implícitas (IAT/GNAT) encontraram associações de preços terminados em 9 com imagem de preço mais favorável e percepção implícita de qualidade inferior. Não generalizar para toda compra real; diferenciar medida implícita de comportamento observado.

## Produção
- Voz: pt-BR-FranciscaNeural via Edge TTS para protótipo. É uma dependência externa sem SLA; revisar pronúncia e qualidade. Substituir por voz licenciada se o uso comercial/termos não forem adequados.
- Visuais: gráficos e cards originais gerados por scripts/render_episode.py; sem footage de terceiros na versão inicial.
- Música: nenhuma na primeira renderização. Não usar música aleatória ou extraída de vídeos.
- Legendas: VTT gerado pelo Edge TTS e queimado no vídeo.
- Aprovação humana obrigatória antes da publicação.

## Arquivos
- narration.txt: texto integral da locução.
- storyboard.csv: plano visual e temporização relativa.
- shorts.md: três recortes com roteiros autônomos.
- sources.md: referências e afirmações sustentadas.
- assets-register.csv: registro de ativos/licenças.
- scripts/render_episode.py: geração de cenas e thumbnail.
- .github/workflows/render-human-code.yml: renderização na nuvem.
