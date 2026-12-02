# Arquitetura MVP

## Princípio
Construir primeiro uma esteira pequena, auditável e reaproveitável. Não assumir que um repositório de terceiros está pronto para produção.

## Componentes

| Camada | MVP | Observação |
|---|---|---|
| Gestão | GitHub + YAML/Markdown | Configuração e histórico versionados |
| Pesquisa | Navegador + fontes primárias | Guardar URL, data e afirmação sustentada |
| Roteiro | LLM disponível + modelo editorial | Rascunho, crítica e revisão humana |
| Voz | TTS open source ou gratuito com licença comercial compatível | Verificar termos e direitos da voz |
| Visuais | Wikimedia Commons, Pexels/Pixabay quando permitido, assets próprios | Registrar licença e atribuição |
| Legendas | Whisper/faster-whisper ou equivalente | Conferir nomes, números e sincronização |
| Render | FFmpeg | CPU cloud suficiente para primeiro piloto simples |
| Orquestração | GitHub Actions manual (workflow_dispatch) | Não usar como servidor permanente |
| Distribuição | YouTube Studio manual no piloto | Automatizar somente após OAuth e revisão |
| Métricas | YouTube Studio + planilha/CSV | CTR, retenção, inscritos, cliques e receita |

## Cloud-first com custo controlado
- GitHub Actions pode executar tarefas pontuais em runners hospedados; minutos e limites dependem do plano e da visibilidade do repositório.
- Não renderizar continuamente nem tratar Actions como VPS.
- Primeiro teste: gerar roteiro, áudio, legendas e um vídeo curto; guardar o resultado como artefato temporário.
- Não usar GPU paga no MVP.
- Google Colab gratuito pode servir para experiências manuais, mas não é infraestrutura de produção garantida.
- Evitar colocar arquivos de vídeo grandes no Git; usar artefatos temporários e apagar após validação.

## Repositórios avaliados

### JEMA-Software-Ltd/faceless-video-pipeline
Uso possível: referência ou base de renderização depois de auditoria.
- Pipeline dividido em etapas e inclui checagem técnica de áudio/vídeo.
- Licença MIT indicada no GitHub.
- Não gera roteiros; TTS padrão é pago.
- O autor recomenda revisão manual e alerta sobre conteúdo repetitivo.
- Documentação relata testes principalmente em Windows.

### surajbhadani/faceless-video-engine
Uso possível: estudar orquestração, configuração por canal e feedback de analytics.
- Repositório recente, com histórico público curto.
- Depende de serviços externos para texto e imagens.
- Cada canal precisa de credenciais e configuração próprias.
- Auditar segurança, termos dos serviços e custos antes de reutilizar.

### gustav0thethird/youtube-pipeline
Uso possível: referência simples para TTS Kokoro, imagens de banco, Whisper e FFmpeg.
- Experimental e projetado para execução local, não cloud.
- Depende de chave Pexels para stock footage.

## Segurança
- Nunca versionar arquivos .env, tokens OAuth, client_secret.json, token.json ou chaves de API.
- Usar GitHub Secrets apenas depois de validar o workflow.
- Upload deve permanecer manual no piloto.
- Não automatizar comentários, likes ou interações artificiais.
- Confirmar licenças comerciais de voz, música, imagem e vídeo.

## Fluxo de dados
1. ideas/ guarda pautas candidatas.
2. research/ guarda fontes e notas.
3. scripts/ guarda roteiro aprovado e metadados.
4. assets/ guarda referências e comprovantes de licença, não cópias desnecessárias.
5. renders/ é temporário e não deve ser versionado.
6. analytics/ guarda resultados agregados e decisões.
