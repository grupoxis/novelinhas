# NOVELAS CROACIA — regras para o Claude

Canal de novelinhas em croata (hr-HR) para o público croata. Variáveis em `canal.json`. Conversa com o usuário em PT-BR; falas e título em croata.

## Antes de escrever ou gerar
1. skill `roteiro-seguro-novela`
2. skill `enquadramento-low-priority` (quem fala SEMPRE de frente; câmera muda a cada plano)
3. `roteiros/REGISTRO_ANTI_REPETICAO.txt`

## Geração (Dark Planner)
- Vídeo SOMENTE Low Priority (`quality:"relaxed"`). Fichas e cenários: Nano Banana 3. Cenas: Nano Banana 2.
- Chave em `dp_key` (fora do git); nunca mostrar.
- Gerar tudo em sequência, sem parar para pedir confirmação.
- Flow Music: só as 3 contas habilitadas; NUNCA a conta 4.

## Ambientação
- Tudo croata: nomes, comida, lugares, leis, expressões. Nada de elementos mexicanos herdados da versão espanhola.

## Final de toda novelinha (padrão)
- Vídeos prontos e falas conferidas → usar a skill `capcut-novela` sem esperar pedido: monta o projeto com os clipes em ordem e abre no CapCut para o usuário editar. Nunca fechar o CapCut à força.

## Cenas (padrão aprovado pelo usuário)
- Sempre usar a skill `cenas-novelinha` no roteiro clipe a clipe, nos prompts e na conferência. É o enquadramento do vídeo La noche de bodas.

## Nunca repetir história (ordem do usuário)
- Antes de qualquer roteiro, ler `C:/Users/italo/.claude-conta-2/skills/cenas-novelinha/HISTORIAS_JA_USADAS.md`. Nunca, em hipótese alguma, repetir nomes, segredo, vilão, desfecho, objetos ou frases, nem de outro canal. Registrar lá cada história nova.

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
