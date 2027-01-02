---
name: cenas-novelinha
description: Padrão APROVADO de cenas das novelinhas (enquadramento, câmera que muda a cada fala, quem fala sempre de frente, ordem dos planos por capítulo, prompts de imagem e vídeo, conferência). Use SEMPRE em toda novelinha, de qualquer canal ou idioma, ao escrever o roteiro clipe a clipe, montar prompts, gerar imagens e vídeos no Dark Planner ou refazer cenas.
---

# Cenas de novelinha: o padrão aprovado

Receita do vídeo "La noche de bodas" (Novelas Espanhol 01, 164 clipes, 16 min), aprovada pelo usuário em 15/12/2026: "ficou bom o enquadramento de cenas, sempre utilize". Seguir esta receita; não inventar outro estilo sem ele pedir.

Usar junto: `roteiro-seguro-novela` (texto), `enquadramento-low-priority` (tabela de correções e detalhes), `capcut-novela` (final). Se houver conflito de enquadramento, vale esta.

`exemplo_gerador.py` é o gerador real desse vídeo: copiar para `ferramentas/` do canal e trocar elenco, locações, vozes, ações e projeto. `mosaico.py` monta a folha de conferência.

## Antes de tudo: nunca repetir
Ler `HISTORIAS_JA_USADAS.md` (nesta pasta) antes de propor título, gancho ou personagens. Nomes, golpe, vilão, descoberta, desfecho, objetos e frases já usados são **proibidos**, em qualquer canal. Depois de aprovado o roteiro, registrar a história nova lá. Esta skill repete o **enquadramento**, nunca a **história**.

## As 5 regras
1. **Um clipe = uma fala = um falante.** Troca de falante é troca de clipe.
2. **Quem fala está sempre de frente, em foco, com os dois olhos visíveis.** Quem ouve fica de costas ou desfocado. Nunca perfil.
3. **A câmera muda a cada clipe.** Nunca o mesmo código duas vezes seguidas (exceção: OTS seguido do contraplano OTS, porque o lado inverte).
4. **Câmera parada.** Aproximação quase imperceptível só em revelação (CU+DI) e fala de força (LOW).
5. **Todo capítulo muda de lugar** e abre com plano geral.

## Códigos de plano
| Código | O que é | Quando | Uso em 164 |
|---|---|---|---|
| AER | fachada ou paisagem, sem fala, 24mm | abre capítulo em lugar novo | 7 |
| GER34 | geral 3/4, 35mm, corpo até o joelho; câmera atrás de quem ouve | primeira fala do capítulo | 16 |
| OTS | por cima do ombro, 50mm | resposta; é a base do diálogo | 27 |
| CUOTS | por cima do ombro fechado, 85mm | fala íntima ou pergunta importante | 9 |
| CU | close do rosto, 85mm, fundo desfocado | emoção, frase de efeito | 27 |
| CU+DI | close com aproximação lenta | revelação (1 por capítulo, no máximo) | 7 |
| SOLO / MCU | peito para cima, 50mm, sozinho | explicação, fala mais longa | 14 |
| LOW / HIGH | câmera de baixo / de cima | autoridade / fragilidade | 5 / 4 |
| 2S | os dois no quadro, 50mm | momento compartilhado, humor | 5 |
| TRIO | um de frente falando, um de costas em primeiro plano, um de perfil | chegada de um terceiro | 5 |
| REA | reação sem fala, 4 s | depois da revelação; fecha capítulo | 16 |
| ACAO | ação simples sem fala | entrada de alguém, objeto da história | 10 |
| MS+DO | médio, pessoa pequena no espaço | fim de capítulo, solidão | 2 |
| CAR-P / CAR-M | passageiro / motorista, **câmera no painel, de frente** | conversa no carro, alternando | 8 |
| CAR-EXT / CAR-T | carro por fora / os dois de costas | abre a cena / respiro no meio | 1 / 1 |

Proporção: 127 clipes com fala e 37 sem fala (cerca de 1 respiro a cada 3 ou 4 falas).

## Ordem dos planos em um capítulo (10 a 16 clipes, 1 a 1min40)
```
AER* → GER34 → OTS → SOLO → CU → CUOTS → REA* → OTS → LOW → CU → CU+DI → ACAO* → TRIO → OTS → REA*
```
(* sem fala.) Entra aberto, fecha no rosto, respira numa reação, sobe a tensão até o CU+DI, e termina em reação ou frase forte.
- Capítulo 1 começa direto na fala do gancho, em SOLO, sem plano de paisagem: "Quítate el anillo, Valeria."
- Carro: CAR-EXT* → CAR-P → CAR-M → CAR-P → CAR-M → CAR-T* → repete → REA*.

## Falas e duração
- De **6 a 19 palavras**, média 11. **Nunca menos de 6**: fala curtinha volta sem som. Alongar ("¿Dónde?" → "¿Y dónde fue esa única vez, Valeria?").
- 6 s até umas 12 palavras, 8 s acima disso. 4 s só para clipe sem fala.
- Evitar apelido ou interjeição solta no começo ("¡Vale!"): sai embolado. Começar com o nome inteiro ou com a frase.

## Linha do roteiro
```
NNN [CÓDIGO] Xs | FRENTE: quem fala | COSTAS: quem ouve | PERSONAGEM: fala
```

## Prompt da imagem (Nano Banana 2, 16:9)
Estilo → plano e lente → `Location: [Tag] INTERIOR/EXTERIOR` + hora + luz → `[Tag]` e descrição fixa de quem fala → quem ouve → ação → frases fixas.
- Quem fala: `is the main subject, in sharp focus, face clearly visible and turned toward the camera, speaking, mouth slightly open mid-sentence, looking just past the lens.`
- Quem ouve (OTS, CUOTS): `In the foreground at the LEFT edge, [B] is seen ONLY FROM BEHIND: blurred back of the head and one shoulder, face not visible, listening. Only these two people.`
- GER34 e 2S, sempre: `the camera is placed behind the listener (...) the speaker stands farther away facing STRAIGHT toward the camera: full frontal face, both eyes visible, NOT a side profile.`
- Sozinho: `completely ALONE in the frame; no other person, not even a partial body or shoulder at the edges.`
- Carro: `FRONTAL view of the face, camera mounted on top of the dashboard right in front of the person (...) NOT a side profile`.
- O lado de quem fala alterna entre clipes (par e ímpar).
- Figurino fixo por personagem, uma cor forte para cada um, descrito igual em todo prompt.

## Prompt do vídeo (SOMENTE Low Priority, a partir da imagem)
Plano → câmera parada → ação curta → `{Nome}, the person facing the camera, speaks in {idioma e sotaque}, in a {voz}, natural conversational tone, with clear lip sync. The exact spoken words being: {fala sem aspas}` → dita uma vez, depois silêncio → só ele fala → som ambiente baixo, **sem música** → um plano contínuo, sem corte → anatomia, sem texto, sem efeitos.
- Uma voz fixa por personagem (`voice`).

## Ordem de produção
1. Roteiro → fichas e locações (Nano Banana 3) → pacote de ingredientes no projeto.
2. **Todas as imagens**, depois mosaico: pessoa duplicada, perfil, intruso, cenário errado, carro espelhado. Refazer antes de animar.
3. Vídeos. Som conferido assim que baixa; mudo é refeito na hora.
4. Transcrever tudo e comparar com o roteiro: procurar também **palavras a mais antes da fala**.
5. Um quadro de cada vídeo e o rodapé de todos: legenda gravada, fusão de imagens.
6. `capcut-novela`.

## Quando um clipe falha
| Problema | Solução que funcionou |
|---|---|
| Sem som várias vezes | alongar a fala para 6 palavras ou mais; mudar a duração não resolve |
| `PROMINENT_PEOPLE_FILTER` | gerar a imagem de novo; se repetir, cena nova com o mesmo personagem, sozinho, em plano aberto, e sem o nome dele no prompt do vídeo |
| Fala embolada ou palavras antes da fala | cena nova, sozinho, com `Nothing is said before or after the line`; ou cortar o começo ruim |
| Legenda na tela | gerar de novo |
| Imagem se funde com outra cena | trocar afastamento de câmera (MS+DO) por câmera parada |

Erro novo corrigido pelo usuário: acrescentar aqui e na tabela da `enquadramento-low-priority`.

## Gancho e roteiro (usuário, 30/12/2026)
Antes de escrever qualquer roteiro novo, ler `MODELO_GANCHO_VIRAL.md` nesta pasta e seguir a estrutura.

## Capa
Toda novelinha: gerar a capa 9:16 e entregar o prompt no chat (ver seção Capa em `MODELO_GANCHO_VIRAL.md`).

## Elenco: galã e atriz de novela (usuário, 31/12/2026) — vale para TODA novelinha
- Homens: **galã de novela mexicana**: bonito e produzido, cabelo com movimento (ondulado, médio ou comprido, para trás), mandíbula marcada, barba rala cuidada, olhar intenso. Vilões e coadjuvantes com o mesmo acabamento de ator; idosos como ator veterano.
- Texto base no prompt do personagem: `strikingly handsome telenovela leading-man looks, camera-ready actor face with a defined jawline and intense eyes, well-groomed, original face not resembling any real person`.
- Mulheres: **atriz de novela mexicana**: cabelo longo com volume (ondas soltas ou liso brilhante), castanho, preto ou com luzes mel/acobreadas, sobrancelhas marcadas, olhos expressivos, maquiagem completa (lábios vermelhos ou nude com brilho), brincos, roupa bem vestida no corpo do papel. Mesmo humilde ou no trabalho, continua com cara de protagonista.
- Texto base: `strikingly beautiful telenovela lead actress looks, long glossy voluminous hair, defined eyebrows, expressive eyes, polished television makeup, elegant earrings, original face not resembling any real person`.
- Fotos de referência servem só para o estilo: não enviar como referência de geração, não copiar o rosto nem citar nome de ator.
