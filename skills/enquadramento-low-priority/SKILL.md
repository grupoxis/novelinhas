---
name: enquadramento-low-priority
description: Regras de enquadramento e construção de cena para prompts de vídeo de novela no Low Priority (Veo/Flow, Dark Planner). Use SEMPRE que for escrever, revisar ou quebrar em cenas prompts de vídeo com personagens e diálogo (novela, drama, rancho, hacienda), para evitar fala trocada entre personagens, bug de física e erro de continuidade. Baseado no padrão do canal Novelas MDE ("Aroma de Cacao").
---

# Enquadramento de cenas para o Low Priority

Referência estudada: canal **Novelas MDE**, vídeo "AROMA DE CACAO" (youtube.com/watch?v=gLeHEuObUl8), primeiros 3 minutos analisados quadro a quadro (1 quadro/s).

## Configuração fixa (sempre)
- ⭐ **REGRA DE OURO — VÍDEO:** SOMENTE E SEMPRE no **Low Priority do Flow**. Nunca outro modelo de vídeo, nem como fallback. Na API do Dark Planner: `params.quality: "relaxed"`.
- **Imagens de PERSONAGEM e de CENÁRIO (referências/ingredientes):** **Nano Banana 3** (`params.model: "nano_banana_3"`).
  - Se der limite: 1º Nano Banana 3 em outra conta conectada no Dark Planner → 2º **Muse** (`provider: "muse"`) → 3º Nano Banana 2.
- **Imagens das CENAS (planos do roteiro):** **Nano Banana 2.1** (`params.model: "nano_banana_2"`; o catálogo não tem id "2.1").

### Ficha de personagem (padrão do usuário)
Uma imagem 16:9, fundo cinza neutro de estúdio, 3 painéis da mesma pessoa:
1. **Esquerda:** corpo inteiro de FRENTE, **sem a cabeça** (cortado no pescoço), roupa completa até os sapatos.
2. **Meio:** corpo inteiro de COSTAS, até os sapatos.
3. **Direita (maior, ~40%):** zoom no rosto, de frente, expressão neutra.
- Nome em branco no canto superior esquerdo; "Altura: X,XX m" no canto superior direito.
- Versões de outra idade (flashback): gerar com a ficha atual como `reference_image_ids` ("the same man/woman as in the reference image but N years younger") e reforçar cor de cabelo e pele, senão sai velho demais.
- Depois de gerar: pacote de ingredientes → `items/from-job` com o nome da tag → `import-pack` no projeto. Cenários também viram ingrediente (tag = nome da locação).
- **Duração:** no máximo **8 s** por vídeo. Escolha pela fala:
  - fala que cabe em ~4 s (até ~10 palavras) → **4 s**
  - fala de ~6 s (até ~15 palavras) → **6 s**
  - fala maior (até ~20 palavras) → **8 s**
  - fala maior que isso → divida em dois planos (plano/contraplano ou plano + reação).
  - Plano sem fala (chegada, cavalgada, paisagem) → 4 ou 6 s.
- Durações disponíveis no Low Priority: **4, 6 e 8 s** (confirmado pelo usuário).

## Limitações do Low Priority que estas regras combatem
1. **Fala trocada:** o personagem errado mexe a boca e diz a fala de outro.
2. **Bug de física:** mãos, objetos, cavalos e ferramentas se deformam ou atravessam coisas.
3. **Continuidade:** roupa, cabelo, posição e cenário mudam entre cenas.

A lógica do canal resolve isso com uma regra central: **em cada plano, só um rosto pode falar.**

---

## O que o canal faz (padrão observado)

**Ritmo e cortes**
- Blocos de ~10 s separados por um **fade rápido para preto** (≈1 s). Dentro do bloco, costuma haver **2 planos de ~5 s**: um plano aberto e depois um fechado, ou plano e contraplano.
- Uma fala, no máximo uma fala e meia, por plano de ~5 s. Nunca há troca de diálogo dentro do mesmo plano.

**Quantidade de personagens por plano**
- **1 personagem** em quadro: o plano mais usado para falas (plano médio, da cintura para cima).
- **2 personagens:** plano e contraplano, com o ouvinte **de costas, de perfil cortado ou só com o ombro** na borda do quadro (over-the-shoulder). O rosto que aparece é o de quem fala.
- **3 personagens:** só em plano aberto de situação (todos de corpo inteiro, parados), com **uma única** pessoa falando. Os outros ficam ouvindo, de boca fechada e quase imóveis.
- Mais de 3 só ao fundo, desfocados e pequenos (trabalhadores na plantação).

**Posição e olhar (regra dos 180°)**
- Cada personagem tem um **lado fixo** na cena e não troca durante a conversa. Ex.: o rapaz a cavalo sempre à esquerda e as moças à direita; na varanda, o avô e o primo à esquerda e o neto à direita.
- Quem está à esquerda olha para a direita do quadro, e vice-versa. No plano fechado, o personagem olha **para fora do quadro, na direção onde o outro estava** no plano aberto.
- Câmera na altura dos olhos, quase sempre **fixa** (no máximo um leve push-in). Sem câmera na mão e sem giro.

**Movimento**
- Personagens **parados** enquanto falam. Gestos simples: abrir os braços, apontar, cruzar os braços.
- Movimento grande (andar, cavalgar) só em plano **sem fala** ou com a pessoa de costas indo embora. Ex.: o neto saindo a cavalo de costas; o neto andando sozinho pela plantação.
- Cavalo sempre parado ou andando devagar, nunca interagindo de perto com outras pessoas.

**Continuidade visual**
- Cada personagem tem **uma cor de roupa única e fixa**: blusa vermelha, blusa turquesa, camisa bege de linho, camisa cinza, guayabera azul-clara com chapéu. Isso ajuda o modelo e o público a não confundir ninguém.
- Poucas locações por bloco de história (plantação de cacau, varanda da hacienda), sempre com a mesma luz (dia, sol suave).
- Nome do personagem aparece como letreiro na primeira entrada (ex.: "SALOMÉ").

**Gramática do diálogo (exemplo real, 81–89 s)**
- Plano A: OTS do avô (de costas, borda esquerda) → o neto de frente fala.
- Plano B: contraplano, OTS do neto (ombro na borda direita) → o avô de frente responde.
- Fade para preto. Novo bloco.

---

## Como escrever o prompt (regras para aplicar)

1. **Um prompt = um plano = um falante.** Se a cena tem troca de falas, quebre em vários prompts (plano/contraplano).
2. **Diga quem NÃO fala.** Ex.: "Analía listens silently with her mouth closed." Sem isso, o modelo distribui a fala.
3. **Esconda o rosto do ouvinte** sempre que possível: "seen from behind", "only his shoulder visible at the left edge of frame", "out of focus".
4. **No máximo 2 personagens com rosto visível**, e só um falando. Para 3 em quadro, use plano aberto com fala curta de um só.
5. **Fixe o lado e o olhar:** "Benjamín on the left of frame, looking right"; "Analía on the right, looking left toward him".
6. **Câmera fixa e explícita:** "static camera, eye level, medium shot (waist up)" ou "wide shot, full body". Sem movimentos complexos.
7. **Ação mínima durante a fala:** pessoa parada, um gesto no máximo. Nada de entregar objetos, abraçar, montar ou desmontar do cavalo enquanto fala.
8. **Repita a descrição fixa do personagem em todo prompt**: roupa, cor, cabelo e acessório, iguais palavra por palavra. Se usar ingrediente `[Nome]` no Dark Planner, mantenha a mesma roupa descrita.
9. **Mesma locação e luz descritas igual** em todos os planos do mesmo bloco.
10. **Fala curta e com duração definida**: ~10 palavras → 4 s; ~15 → 6 s; ~20 → 8 s (máximo). Passou disso, divida em dois planos.
11. **Movimento grande = plano sem fala** (andar, cavalgar, chegar). Coloque-o entre blocos de diálogo.
12. A transição com fade para preto entre blocos é feita na edição, não no prompt.

## Modelo de prompt (plano de fala)

```
[Medium shot, static camera, eye level.] {LOCAÇÃO, luz}. 
{PERSONAGEM QUE FALA} — {descrição fixa} — stands on the {left/right} of frame, facing {right/left}, and says: "{FALA CURTA}".
{OUVINTE} — {descrição fixa} — is seen from behind, only {his/her} shoulder visible at the {lado oposto} edge of frame, silent, mouth closed.
No other people speak. Minimal movement, one simple gesture.
```

## Modelo de prompt (plano aberto de situação)

```
[Wide shot, static camera, eye level.] {LOCAÇÃO, luz}.
{A} on the left, {B} in the center, {C} on the right, all standing still, full body.
Only {A} speaks: "{FALA CURTA}". {B} and {C} listen silently with mouths closed.
```

## Sequência típica de um bloco (cada plano de 4, 6 ou 8 s)
1. Plano aberto (situação, 1 falante) ou OTS do ouvinte → fala do personagem 1.
2. Contraplano OTS → resposta do personagem 2.
3. (Edição) fade para preto → próximo bloco.

## Checklist antes de enviar
- [ ] Só um personagem fala neste prompt?
- [ ] O ouvinte está de costas, cortado ou explicitamente calado?
- [ ] Lados e direção do olhar batem com o plano anterior?
- [ ] Roupa e aparência repetidas igual aos outros prompts?
- [ ] Câmera fixa e tipo de plano definidos?
- [ ] Nenhuma ação física complexa durante a fala?
- [ ] Duração escolhida (4, 6 ou 8 s) bate com o tamanho da fala?
- [ ] Vídeo SOMENTE em Low Priority? Imagem de cena em Nano Banana 2.1? (Nano Banana 3 só para personagem/cenário)
