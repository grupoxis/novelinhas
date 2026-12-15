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
