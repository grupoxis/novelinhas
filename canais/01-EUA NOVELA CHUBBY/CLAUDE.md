# 01 EUA NOVELA CHUBBY — regras para o Claude

Canal de novelinhas dramatizadas. Variáveis em `canal.json` (idioma, tema, época, duração, vozes, trilha).

## Sempre consultar antes de escrever ou gerar
1. skill `motor-novelinhas` (pipeline e pastas)
2. skill `roteiro-seguro-novela` (política de conteúdo do YouTube)
3. skill `enquadramento-low-priority` (planos, falas, durações)
4. `roteiros/REGISTRO_ANTI_REPETICAO.md` (antes de todo roteiro novo)

## Geração (Dark Planner)
- Vídeo: SOMENTE Low Priority (`quality:"relaxed"`).
- Fichas de personagem/cenário: Nano Banana 3. Imagens de cena: Nano Banana 2.
- API local `http://127.0.0.1:7812` (porta varia); chave na variável de ambiente `DARKPLANNER_API_KEY` ou arquivo `dp_key` (fora de qualquer repositório).

## Regra de ambiente
- Ambiente muda várias vezes: repetir local/hora/clima em todo prompt, interior ≠ exterior, plano de transição a cada troca, figurino por ambiente (ver skill enquadramento-low-priority, seção 'Mudança de ambiente').

## Estrutura
`canal.json` · `dna_canal.md` · `pesquisa/` · `roteiros/` (REGISTRO_ANTI_REPETICAO.md, ROTEIRO_NN_*.md, ROTEIRO_NN_DECUPAGEM_LOW_PRIORITY/ com 00_BIBLIA_VISUAL.md, blocos e referencias/) · `ferramentas/`

## Final de toda novelinha (padrão)
- Vídeos prontos e falas conferidas → usar a skill `capcut-novela` sem esperar pedido: monta o projeto com os clipes em ordem e abre no CapCut para o usuário editar. Nunca fechar o CapCut à força.

## Cenas (padrão aprovado pelo usuário)
- Sempre usar a skill `cenas-novelinha` no roteiro clipe a clipe, nos prompts e na conferência. É o enquadramento do vídeo La noche de bodas.

## Nunca repetir história (ordem do usuário)
- Antes de qualquer roteiro, ler `C:/Users/italo/.claude-conta-2/skills/cenas-novelinha/HISTORIAS_JA_USADAS.md`. Nunca, em hipótese alguma, repetir nomes, segredo, vilão, desfecho, objetos ou frases, nem de outro canal. Registrar lá cada história nova.
