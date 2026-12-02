# DARK FACTORY

Operação editorial para cinco canais sem rosto, com produção assistida por IA, dois idiomas e uma infraestrutura compartilhada.

> Objetivo: construir ativos de mídia originais e monetizáveis. Não existe garantia de visualizações, aprovação no YPP ou faturamento.

## Estado do projeto

- [x] Definição das cinco marcas e idiomas
- [x] Arquitetura MVP documentada
- [x] Criar pacote editorial do piloto Human Code (roteiro, storyboard, Shorts e fontes)
- [x] Configurar pipeline de renderização em nuvem (primeira versão)
- [ ] Validar renderização real e revisar MP4 antes de publicar
- [ ] Criar primeiro roteiro e vídeo piloto
- [ ] Aprovar manualmente e publicar
- [ ] Medir retenção, CTR, inscritos e cliques comerciais
- [ ] Expandir a cadência apenas após validação

## Canais

| Marca | Idioma | Tema | Monetização prioritária |
|---|---|---|---|
| Future Signal | en | IA, software, robótica e futuro do trabalho | Afiliados de software e patrocínios |
| Money Mechanics | en | Negócios, modelos de receita e economia | Ferramentas empresariais e patrocínios |
| Lost Archives | en | História, arqueologia e civilizações | Livros e produtos educativos |
| Human Code | pt-BR | Psicologia cotidiana e comportamento | Produtos educativos e livros |
| Beyond the Known | pt-BR | Ciência, espaço e fenômenos naturais | Educação e publicidade |

## Arquitetura MVP

1. **Radar:** pesquisa de temas, fontes primárias e oportunidade comercial.
2. **Brain:** roteiro original, checagem de fatos e adaptação cultural por idioma.
3. **Studio:** narração, imagens licenciadas, legendas e renderização.
4. **Quality gate:** revisão humana de fatos, direitos, áudio, vídeo e adequação editorial.
5. **Publisher:** metadados, upload inicialmente manual/assistido e calendário.
6. **Growth:** analytics, testes de títulos/thumbnails e experimentos de monetização.

## Estratégia de lançamento

Não lançar os cinco canais em escala simultaneamente.

- **Onda 1:** Future Signal (EN), Money Mechanics (EN) e Human Code (PT-BR).
- **Onda 2:** Lost Archives e Beyond the Known, após validar a esteira.
- Cada canal mantém identidade editorial, exemplos, fontes, voz, visual e CTA próprios.
- Shorts devem ser recortes com contexto e edição próprios, não cópias automáticas sem valor adicional.

## Regra editorial

IA pode acelerar pesquisa, rascunho, narração e edição. Cada publicação precisa ter contribuição editorial original, fontes verificáveis, direitos de uso dos ativos e revisão humana. Não publicar conteúdo genérico em massa, compilações sem transformação ou roteiros com fatos inventados.

## Custo

A meta inicial é custo monetário próximo de zero, não custo zero garantido. Serviços gratuitos têm cotas, limites, disponibilidade variável e termos próprios. Nunca colocar chaves, tokens OAuth ou arquivos de credenciais no repositório.

## Começar

- Leia [a arquitetura](docs/architecture.md).
- Consulte [o plano de operação](docs/operating-plan.md).
- Edite [a configuração dos canais](config/channels.yaml).

## RADAR + BRAIN

- `data/ideas.csv` — backlog inicial de hipóteses, ainda não validadas.
- `docs/radar-scoring.md` — pontuação transparente com portão de evidências.
- `scripts/radar.py` — classifica ideias e não atribui nota sem validação e três evidências independentes.
- `prompts/radar-research.md` — pesquisa de demanda, concorrência, lacunas e monetização.
- `prompts/brain-script.md` — geração de roteiros originais em inglês ou português brasileiro.

Executar localmente: `python scripts/radar.py`. O workflow do GitHub Actions também executa esse teste.

## Repositórios de referência

- [JEMA-Software-Ltd/faceless-video-pipeline](https://github.com/JEMA-Software-Ltd/faceless-video-pipeline) — pipeline modular de narração, imagens, renderização e QC; não escreve roteiros e seu TTS padrão é pago.
- [surajbhadani/faceless-video-engine](https://github.com/surajbhadani/faceless-video-engine) — referência de orquestração por configuração; ainda muito recente e deve passar por auditoria antes de uso.
- [gustav0thethird/youtube-pipeline](https://github.com/gustav0thethird/youtube-pipeline) — referência simples de TTS, stock, legendas e FFmpeg; experimental e voltado à execução local.

Nenhum desses projetos deve ser executado com credenciais reais antes de revisar código, dependências, licenças e fluxo de autenticação.


## Primeiro pacote audiovisual — Human Code

- Pacote editorial: production/human-code/episode-001/
- Roteiro e locução: narration.txt
- Storyboard: storyboard.csv
- Shorts: shorts.md
- Fontes e checagem: sources.md
- Registro de direitos: assets-register.csv
- Renderer de motion graphics: scripts/render_episode.py
- Montagem FFmpeg: scripts/assemble_episode.py
- Workflow: .github/workflows/render-human-code.yml
- Guia de execução pelo smartphone: docs/studio-human-code-mvp.md

A primeira versão usa motion graphics originais gerados em Python/Pillow, voz protótipo via Edge TTS e montagem FFmpeg. Revisão humana obrigatória; não há publicação automática.
