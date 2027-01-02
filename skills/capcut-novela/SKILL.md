---
name: capcut-novela
description: Monta o projeto do CapCut de uma novelinha com todos os clipes em ordem e abre para o usuário editar. Use SEMPRE, sem esperar pedido, assim que os vídeos de uma novelinha (Espanhol, Croácia, Chubby ou outra) terminarem e as falas estiverem conferidas; e quando o usuário pedir para abrir, montar ou mandar um projeto para o CapCut.
---

# Novelinha pronta → projeto no CapCut

Etapa final padrão de toda novelinha. O usuário edita depois; aqui só se monta a sequência.

## Antes
1. Todos os clipes com `status: ok` em `videos_state.json` (vale sempre a última tentativa).
2. Um quadro de cada vídeo olhado em mosaico (legenda gravada, pessoa a mais, fusão de imagens) e o rodapé de todos conferido.
3. Falas transcritas e comparadas com o roteiro; clipe com fala errada é refeito antes de montar.

## Montar
```
python "C:/Users/italo/.claude-conta-2/skills/capcut-novela/montar_capcut.py" "<pasta do roteiro>" NOME
```
- Nome: canal + número + título curto, sem acento: `ESP01_NOCHE_DE_BODAS`, `HR01_BRACNA_NOC`, `CHUBBY02_RIDE_WITH_ME`.
- Rodar em segundo plano. Com o CapCut aberto, o projeto costuma aparecer sozinho na lista; só pedir para fechar se o script disser que não apareceu.
- Faltando clipe, o script para e diz quais. `--parcial` só se o usuário pedir.

## O que sai
- Uma trilha com os clipes 001 a N em ordem, com o som original, sem cortes, transições, música ou legenda.
- `montagem/NNN.mp4` na pasta do roteiro. São os arquivos que o projeto usa: não apagar nem mover.

## Regras
- **Nunca fechar o CapCut à força.** Se o projeto não aparecer na lista, pedir ao usuário para fechar; o script registra e abre de novo sozinho.
- Nunca sobrescrever projeto existente (o script cria `_v2`), porque pode ter edição do usuário.
- O índice `root_meta_info.json` ganha backup `.antes-NOME.bak` a cada execução.
- `molde/` veio de um projeto salvo no CapCut 9.5. Se uma versão nova não abrir, salvar um projeto simples nela e trocar o molde.
- Avisar no fim: nome do projeto, quantidade de clipes e duração.
- Depois de montado, conferir `root_meta_info.json` e o número de segmentos antes de trocar ou apagar qualquer coisa: o usuário pode já estar editando.

## Só depois da correção (usuário, 16/12/2026)
- Montar o CapCut apenas depois de gerar tudo, conferir as falas e corrigir os clipes errados. Uma única montagem, nunca uma versão preliminar.

## Corte no fim da fala (usuário, 16/12/2026) — só novelinhas NOVAS
- Ao montar o CapCut de uma novelinha nova, usar `--aparar` (corta cada clipe 0,45 s depois da última palavra). Não usar nos capítulos já prontos.

## Juntar varios rascunhos em um (5 em 5) - usuario, 02/01/2027
`python juntar_capcut.py NOME_DO_LOTE PROJ1 PROJ2 ...` cria um projeto NOVO com cada rascunho em uma faixa (todas a partir de 0:00; a primeira fica embaixo). Copia faixas, velocidade, transicoes e clipe composto como o usuario deixou; nao altera os rascunhos de origem nem fecha o CapCut; usa os mesmos arquivos `montagem_*/NNN.mp4`. O audio das faixas toca junto: ao editar, silenciar as que nao estiver usando.
