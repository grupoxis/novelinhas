# NOVELAS GRECIA — regras para o Claude

Canal de novelinhas em grego (el-GR) para o público da Grécia. Conversa com o usuário em PT-BR; falas e títulos em grego.

## Sempre, antes de escrever ou gerar
1. `C:/Users/italo/.claude-conta-2/skills/cenas-novelinha/HISTORIAS_JA_USADAS.md`: nunca repetir nomes, segredo, vilão, desfecho, objetos ou frases.
2. Skills `cenas-novelinha`, `roteiro-seguro-novela` e `enquadramento-low-priority`.

## Geração (Dark Planner)
- Vídeo SOMENTE Low Priority. Fichas e cenários: Nano Banana 3. Cenas: Nano Banana 2.
- Chave em `dp_key` (fora do git); nunca mostrar.
- `ferramentas/novela.py <pasta do roteiro> comando`: lê `cenas.txt` e `config.json`. `motor.py` = fila, download e conferência de som.
- Adultos sempre claramente adultos; nada sensual, sem cama, sem toque.

## Trilha sonora (Flow Music)
- Só as 3 contas habilitadas. **NUNCA a conta 4.**

## Final
- Vídeos prontos e falas conferidas → skill `capcut-novela`. Depois título, descrição e 3 thumbs.

## Vídeos: Omni Flash nos 5 primeiros, resto Low Priority (regra do usuário, 15/12/2026)
- Vale para TODA novelinha, normal (16:9) e Reels (9:16).
- Os **5 primeiros vídeos** da novelinha usam o **Omni Flash**, nas contas que NÃO são Ultra (50 créditos por dia cada).
- A **conta 4 (Ultra) NUNCA** usa Omni Flash: nela o vídeo é **sempre Low Priority** (`quality:"relaxed"`).
- Todos os demais vídeos: Low Priority, como antes.
- A API não mostra a conta de cada job nem lista os modelos de vídeo; antes de gerar, conferir no painel qual conta está ativa e o id do modelo Omni Flash. Se a conta 4 estiver ativa, não usar Omni Flash.

## Gancho primeiro e junto (regra do usuário, 16/12/2026)
- Sempre gerar o gancho (clipes de abertura, 1 a 5) PRIMEIRO e junto com todos os demais clipes. Nunca montar o CapCut sem eles. Ao gerar, informar os números dos clipes em ordem.

## REGRA DE OURO: correção e coerência (usuário, 16/12/2026)
- Ao escrever as falas, verificar a coerência das cenas. Ao gerar os vídeos, SEMPRE conferir que a fala de cada clipe está correta (transcrever e comparar com o roteiro) e a ordem/numeração está certa (001..N completa) antes de dar como pronto ou montar o CapCut. Vale também para clipes do gancho/Omni Flash.
