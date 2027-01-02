---
name: editar-novelinha
description: Edicao final das novelinhas de Reels (9:16) por pagina - nome do personagem na 1a fala, legenda palavra por palavra com fade suave, marca d'agua discreta passando pelo video e, nos videos novos, velocidade 1.2x e 5 transicoes suaves alternadas. Use SEMPRE no fim de toda novelinha (depois de conferida) e quando o usuario pedir para editar/finalizar videos de uma pagina. Tudo que muda de pagina para pagina fica em paginas/<pagina>/pagina.json.
---

# Edicao final de novelinha (por pagina)

Aprovado pelo usuario em 02/01/2027 com amostras. A base de edicao e a mesma para toda pagina; so o `pagina.json` muda (nome da pagina, marca d'agua, idioma, pais, temas).

## O que a edicao faz
| Item | Regra aprovada |
|---|---|
| Nome do personagem | Tarja escura no canto superior esquerdo, fonte Montserrat ExtraBold, so na **primeira fala** de cada personagem (2,5 s). Nome vem do `elenco.json` (`P[chave][0]`). |
| Legenda | Centro inferior (margem 270), branca com contorno preto. Cada palavra **aparece em fade suave (260 ms), parada no lugar, e fica** ate fechar a frase. Sem pular, sem mudar de tamanho. Quebra em linhas de ate ~34 caracteres; o espaco das palavras futuras fica reservado, entao nada se mexe. |
| Marca d'agua | Texto da pagina, branco a ~16% de opacidade com sombra leve, atravessa a tela da esquerda para a direita a cada 9 s, com ondulacao vertical leve. |
| Velocidade | **1,20x** nos videos NOVOS (voz com `atempo`, sem ficar fina). Videos antigos: 1,0. |
| Transicoes | Videos NOVOS: 0,3 s, alternando em ciclo `fade`, `fadeblack`, `fadegrays`, `hblur`. (O "dissolve granulado" foi removido a pedido.) Antigos: nenhuma. |

Velocidade 1,20x encurta o video em ~17%: para manter 4 minutos ou mais, escrever o roteiro com ~20% mais falas.

## Como rodar
```
python skills/editar-novelinha/editar_novelinha.py "<pasta do projeto>" \
   --pagina paginas/<pagina>/pagina.json --saida "<pasta de saida>"
```
- Le a ordem e os cortes do **rascunho do CapCut** de mesmo nome da pasta (respeita edicao do usuario); `--sem-rascunho` usa `montagem_<pasta>/001.mp4...`.
- Fala de cada clipe = linha N de `cenas.txt`; tempo das palavras = faster-whisper (modelo `small`). Se a fala do roteiro nao bate com o audio (<0,55), usa o que foi ouvido.
- `--limite N` testa so os N primeiros clipes (saida `_TESTE`). `--velocidade 1.2` e `transicoes` no JSON para videos novos. Nao sobrescreve arquivo existente.
- Saida: `<saida>/<projeto>/<projeto>.mp4` + `capa.jpg` + `PUBLICACAO.txt` (titulo e descricao).
- Requer ffmpeg, Pillow e faster-whisper; fonte Montserrat ExtraBold instalada (caminho em `pagina.json`).

## Pagina nova
1. Copiar `paginas/_MODELO/` para `paginas/<nome-da-pagina>/`.
2. Trocar: `pagina`, `marca_dagua.texto`, `idioma_whisper`, `idioma_falas`, `pais_cenario`, `temas`.
3. Manter o resto (e a base de edicao). Videos novos: `velocidade 1.2` e as 4 transicoes.
4. Nao misturar: a marca d'agua, o pais e os temas sao da pagina; a estrutura de novela (gancho, planos, conferencia, CapCut) e a mesma.

## Paginas
- `paginas/almas-que-tocan/`: Facebook Reels, espanhol do Mexico. Marca "Almas Que Tocan".

## Limites conhecidos
- Rascunho com clipe sem arquivo (ex.: ESP_EL_ALBANIL, que esta como um unico clipe 1,2x) nao e lido: tratar a parte.
- Rascunho com transicoes feitas pelo usuario no CapCut (ex.: ESP_EL_MARIACHI): a edicao recorta so pelos clipes e nao reproduz as transicoes dele.
- Transicoes em video completo (50+ clipes) testadas so em 6 clipes.
