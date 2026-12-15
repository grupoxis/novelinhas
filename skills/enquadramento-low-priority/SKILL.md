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

## Regra de texto (obrigatória)
Toda imagem e todo vídeo SAI SEM legenda, sem texto na tela, sem marca d'água e sem letras ou palavras escritas em lugar nenhum do quadro. A fala é só ouvida, nunca escrita. Todo prompt termina com: "No subtitles, no captions, no on-screen text, no watermark, no letters or words written anywhere in the frame. Dialogue is spoken only, never shown as text." Sem exceção: a ficha, o cenário e o plano de vídeo.

## Mudança de ambiente (regra obrigatória — o cenário muda várias vezes na história)
1. **Mapa de ambientes** na bíblia visual: para cada cena, listar local, interior/exterior, hora, clima/luz e figurino (casaco vestido ou não). Conferir o mapa ANTES de gerar imagens.
2. **Todo prompt (imagem e vídeo) repete o ambiente completo** (tag do cenário + hora + luz + clima visível pela janela). Nunca depender do clipe anterior.
3. **Interior ≠ exterior do mesmo lugar** (fachada do restaurante não é o salão). Escrever "EXTERIOR view from the street" ou "INTERIOR" explicitamente; se preciso, ingrediente separado.
4. **Cada troca de ambiente tem um plano de transição** no roteiro (porta, janela, carro, plano geral), nunca um corte seco entre locais.
5. **Figurino acompanha o ambiente:** casaco/cachecol só ao ar livre ou na saída/entrada; dentro de casa e do restaurante, sem casaco. Mudou de ambiente, rever figurino e posição dos personagens.
6. **Continuidade de clima:** neve/chuva/noite visíveis pela janela em todo plano interno da mesma cena.
7. **Curadoria:** no mosaico, marcar por clipe "ambiente correto?" antes de animar. Rodar `gerar_imagens.py ambientes` (lista cena→cenário) e revisar antes de enviar.

## Receita validada de geração (11/12/2026)
1. **Imagem da cena** no Nano Banana 2 (`nano_banana_2`, 16:9), com as tags `[Nome]` dos ingredientes. A fala NÃO vai no prompt da imagem (boca levemente aberta).
2. **Vídeo** a partir dessa imagem: `type:video`, `quality:"relaxed"` (Low Priority), `aspect_ratio:"16:9"`, `duration` 4/6/8, `start_image_id` = media_id da imagem e `voice` = voz do personagem que fala. Sem `voice` o vídeo sai SEM áudio.
3. **Fala sem aspas** no prompt: `speaks in Brazilian Portuguese, in a male/female voice, the exact spoken words being: ...`. Aspas fazem o modelo gravar legenda na tela.
4. Fechar com: fala dita uma única vez, sem repetir (o modelo tende a repetir falas curtas em 8 s); sem partículas, poeira ou efeitos; sem legenda nem texto.
5. Voz = gênero e idade do personagem. Cada versão de idade tem voz própria: Aurora gacrux (2011: despina), Renato alnilam (2011: iapetus), Cláudia kore, Bia leda, Marta vindemiatrix (2011: aoede), Jair zubenelgenubi, Davi orus (2011: fenrir), Osvaldo algieba (1998: schedar; 2011: rasalgethi), Helena sulafat, Hélio umbriel (1998: achird; 2011: sadaltager), Antenor charon.
6. Texto/vídeo de texto puro (`[Nome]` sem imagem inicial) só aceita 8 s no Low Priority; 4 e 6 s só partindo de imagem.
7. Se o filtro de pessoa famosa (`PROMINENT_PEOPLE_FILTER`) barrar, refazer o avatar do personagem com traços diferentes, apagar o antigo (DELETE no item do pacote e no job do ingrediente) e reimportar.
8. Plano sem fala (narrador na edição) sai sem `voice`. Fora de `producao/` nada disso é commitado.
9. **Anatomia:** nunca gerar mão solta, braço extra ou membro desconectado. Todo prompt de imagem e vídeo inclui: "Correct human anatomy: every person has exactly two arms and two hands, all attached to their own body; no extra, floating, detached or disembodied hands, arms or limbs; hands stay still unless the action requires them." Evitar cenas com mãos entrelaçadas ou segurando mãos em primeiro plano; quando o roteiro pedir, deixar uma mão só em quadro. Conferir cada imagem antes de animar.

## Referência 2 — "Amor de Cristal" (análise quadro a quadro em 14/12/2026)
Vídeo: youtube.com/watch?v=Yj_T6uxN7mU ("Le pagó a una mesera para que finja ser su novia…"), 21:54, 2,48 mi views em 13 dias, canal com 20 mil inscritos. Analisados os 2 primeiros minutos a 1 quadro/s, o resto a 1 quadro a cada 4 s, os cortes detectados por ffmpeg e o áudio transcrito.

**Medido:** 328 planos. Média de **4,0 s**, mediana **3,9 s**, 80% dos planos entre 2 e 6 s e quase nenhum acima de 7 s. **Sem narrador:** é 100% diálogo. Falas de 3–5 s (6–14 palavras), secas e com subtexto.

**Gancho (o que prende):**
1. A **premissa do título é dita em voz alta no 1º segundo**, sem intro e sem flash-forward: "Te pago lo que ganas en un mes y esta noche dices que eres mi novia."
2. Aos 5 s, a outra pessoa **recusa com humor**: "Los hombres como usted no necesitan pagar por una novia."
3. Aos 16 s, um **insert do objeto-prova** (envelope com dinheiro). O letreiro com o título entra sobre esse insert.
4. Aos 24 s, entra um **terceiro personagem** que aumenta a aposta.
5. Aos 75 s aparece o **segredo que segura o vídeo inteiro**: "Si le digo mi apellido se acaba todo antes de empezar." É uma pergunta aberta que só se resolve no fim.
6. Os créditos, no estilo de novela (nome da novela e elenco), ficam sobrepostos aos primeiros planos. O botão animado de "inscreva-se" é sobreposto na edição por volta de 2:00 e na metade do vídeo.

**Cobertura (ordem típica de cada cena):**
plano GERAL de entrada (os dois de corpo inteiro, 3–5 s) → OTS alternados (nuca ou ombro do ouvinte desfocado ocupando ~1/3 do quadro) → CU solo de **reação** → INSERT de objeto ou mãos (envelope, relógio, aperto de mão) → volta ao GERAL quando alguém entra ou sai.
- **Corte de reação:** a fala é cortada por 1–2 s do rosto de quem ouve, e o áudio continua por baixo. → **Gerar clipes de REAÇÃO sem fala (4 s) para intercalar na edição.**
- **Troca de local:** plano aéreo/drone ou fachada (3–4 s) antes do primeiro plano no novo local.
- **Carro (4 ângulos):** (a) 2-shot do banco de trás, os dois de costas, com o para-brisa e a cidade à frente; (b) perfil do motorista visto do banco do passageiro; (c) perfil do passageiro visto do lado do motorista, com a janela e as luzes atrás; (d) exterior do carro andando à noite como transição. O motorista olha a estrada e só vira o rosto na fala-chave.
- Lados fixos (regra dos 180°) em toda a cena; lente de retrato com bokeh; luz quente prática (arandelas, velas, painel); câmera fixa ou dolly-in lento; nunca câmera na mão.

## Catálogo de câmera por emoção (padrão do usuário, 14/12/2026 — obrigatório em todo prompt de vídeo)
Varie enquadramento, lente, ângulo e movimento sutil conforme a emoção do momento. **Nunca repetir o mesmo setup em dois clipes seguidos.** Todo prompt inclui:
1. **Lente e profundidade:** 50mm or 85mm portrait lens, shallow depth of field, creamy background bokeh, sharp focus on eyes and facial micro-expressions.
2. **Enquadramento por emoção:**
   - Reação/emoção intensa → `Close-up shot, 85mm portrait lens, shallow depth of field with creamy bokeh background, sharp focus on eyes, soft natural window lighting.`
   - Diálogo firme/confronto → `Medium close-up shot from chest up, 50mm lens, eye-level angle, crisp facial details, softly blurred interior background.`
   - Conexão/quem ouve → `Over-the-shoulder medium shot, 50mm lens, foreground character slightly out of focus, sharp focus on the listening character's face, natural eyeline match.`
   - Momento compartilhado/tensão à mesa → `Medium two-shot, characters framed together in warm natural light, 50mm lens, balanced cinematic composition, subtle foreground framing.`
   - Objeto simbólico → `Extreme close-up detail shot, 85mm macro-style focus, shallow depth of field, emphasizing subtle hand movement or symbolic prop.`
3. **Movimento (sutil, para manter o rosto estável em 8 s):**
   - Fala de impacto/revelação → `Slow, almost imperceptible dolly-in, steady tripod feel, maintaining sharp facial focus throughout the take.`
   - Isolamento/tristeza/fim de cena → `Very slow dolly-out, gradually revealing the surrounding room while keeping the subject centered and in focus.`
   - Diálogo normal → `Locked-off static camera with subtle, organic micro-breathing motion, cinema tripod stability, zero jitter.`
   - Tensão entre dois → `Subtle, ultra-slow lateral truck movement, gliding smoothly across the scene, maintaining shallow depth of field.`
   - Mudança de foco → `Static 85mm shot with a smooth, slow rack focus shifting from the foreground character to the background character's reaction.`
4. **Ângulos de poder (quando a tensão pedir):**
   - Autoridade/força → `Subtle low-angle medium shot looking slightly upward, 50mm lens.`
   - Vulnerabilidade/hesitação → `Subtle high-angle close-up looking slightly downward, 85mm lens.`

**Códigos de plano usados nos roteiros** (cada um expande para o texto do catálogo acima):
`GER` plano geral de entrada · `AER` aéreo/fachada · `OTS` over-the-shoulder · `MCU` peito pra cima 50mm · `CU` close 85mm · `CU+DI` close com dolly-in (revelação) · `MS+DO` médio com dolly-out (isolamento) · `2S` two-shot 50mm · `2S+TR` two-shot com truck lateral · `RACK` foco que passa de um para outro · `ECU` insert macro · `LOW` contra-plongée · `HIGH` plongée · `REA` reação sem fala 4 s (corte de reação) · `CAR-T` 2-shot do banco de trás · `CAR-M` perfil do motorista · `CAR-P` perfil do passageiro · `CAR-EXT` carro andando visto de fora.

## Correções registradas (cada erro corrigido vira regra; conferir antes de gerar)
| Data | Erro visto | Regra para não repetir |
|---|---|---|
| 11/12/2026 | Legenda queimada na tela do vídeo | Fala sem aspas ('the exact spoken words being: ...') e frase de proibição de texto em todo prompt |
| 11/12/2026 | Partículas, poeira e brilhos flutuando | 'no particles, no dust, no sparkles, no visual effects' em todo prompt |
| 11/12/2026 | Vídeo sem áudio (ex.: planos 007 e 011) | Passar sempre `voice` quando há fala; conferir o arquivo (faixa de áudio e volume > -38 dB); refazer até 4 vezes; reportar se esgotar |
| 11/12/2026 | Fala repetida duas vezes | Frase 'cada fala é dita uma única vez, sem repetir, seguida de silêncio' |
| 11/12/2026 | Voz não combinava com gênero/idade | Voz por personagem E por idade (versões de flashback têm voz própria); homem = voz masculina, mulher = feminina |
| 11/12/2026 | Mão solta/terceira mão na imagem (#76, plano 003) | Regra de anatomia em todo prompt; em plano de mãos, dizer 'exactly two hands, one person, five fingers each'; conferir imagem antes de animar |
| 11/12/2026 | Filtro de pessoa famosa barrando o vídeo (Renato) | Refazer o avatar com traços diferentes, apagar o antigo (pacote e job) e reimportar |
| 11/12/2026 | Texto→vídeo com personagem não aceita 4 s | 4 e 6 s só com imagem inicial; sem imagem, 8 s |
| 11/12/2026 | Vídeo gerado logo após cada imagem | Ordem certa: TODAS as imagens primeiro, depois os vídeos a partir delas; nomes NNN pela ordem da história |
| 11/12/2026 | Pessoa extra aparecendo na borda/ao lado em plano de 1 só personagem (imagem de cena ignorava 'No one else in frame'; ex.: planos 049 e 052) | Identificar quem está na cena: plano de 1 personagem leva no prompt da IMAGEM 'completely ALONE in the frame, no other person, not even partial body, shoulder, hair or silhouette at edges; whoever they talk to is off-screen'. Em dúvida, colocar só 1 pessoa. Após gerar, conferir contact sheet das imagens e refazer as com intruso |
| 11/12/2026 | Mulher aleatória aparece no canto de plano em que um homem fala com o Renato (#658, repetição do erro anterior) | A regra 'ALONE' vale também no prompt do VÍDEO ('ONLY person visible during the entire clip; nobody enters or appears at edges; interlocutor off-screen'), não só na imagem. Conferir o resultado nas duas etapas |
| 11/12/2026 | Ação sem sentido no vídeo: mulher 'cortando' o copo (plano 098, 'taps a knife against a glass') | Descrever objeto e gesto fisicamente plausíveis e inequívocos: brinde = colher pequena batendo de leve na borda do copo, 'the glass stays whole, nothing is cut or broken'. Evitar facas perto de objetos que não devem ser cortados. Rever planos de inserto de ação antes de gerar |
| 11/12/2026 | Vídeos curtos (4 s) de plano com fala saem sem áudio mesmo após 4 tentativas (#1309, #1315: planos 115, 127, 205, 251) | Checar áudio de TODO vídeo com fala (faixa + mean > -38 dB). Refazer; a partir da 3ª tentativa usar 6 s e depois 8 s (mais tempo p/ a fala), até 6 tentativas; a sobra corta-se no CapCut |
| 12/12/2026 | Ambiente trocado: fachada (exterior) gerada como salão (interior); cena de casaco dentro do restaurante gerada na rua | Seção 'Mudança de ambiente': mapa de ambientes por cena, ambiente repetido em todo prompt, interior ≠ exterior, plano de transição a cada troca, figurino por ambiente, conferir cenário na curadoria |
| 14/12/2026 | Ritmo lento demais frente ao canal de referência (Amor de Cristal: plano médio de 4 s, sem narrador) e câmera repetida | Seguir 'Referência 2' e o 'Catálogo de câmera': título dito no 1º segundo, falas de 6–16 palavras, clipes de REAÇÃO de 4 s para cortar as falas, nunca o mesmo setup duas vezes seguidas, cobertura do carro em 4 ângulos |
| 15/12/2026 | Falas em clipes de 4 s saíram mudas (#273, #276: clipes 069, 073, 077 do espanhol) e só seriam conferidas no fim da fila | Todo clipe COM fala tem no mínimo 6 s (4 s só sem fala); conferir a faixa de áudio assim que cada vídeo baixa e refazer na hora |
| 15/12/2026 | Plano geral ou de dois com quem fala de perfil | Em GER34 e 2S escrever que a câmera fica atrás de quem ouve e que quem fala está de frente, 'full frontal face, both eyes visible, NOT a side profile' |
| 15/12/2026 | Falas de 1 a 4 palavras ('¿Dónde?', '¿Cuál?') saíram mudas em 5 tentativas seguidas, mesmo com 6 e 8 s | Toda fala tem no mínimo 6 palavras: alongar a fala no roteiro ('¿Y dónde fue esa única vez, Valeria?'). Com isso os 6 clipes voltaram com som na 1ª tentativa; aumentar a duração não resolve |
**Procedimento:** quando o usuário corrigir algo, no mesmo turno (1) consertar, (2) acrescentar linha nesta tabela nas 3 cópias da skill, (3) refletir no `build.py` do gerador, se for regra de prompt.

## Referência 3 — jogo de câmera "muda sempre" (análise quadro a quadro em 14/12/2026)
Vídeo: youtube.com/watch?v=z2d9sd76t_0 (canal Puxando o Fio), 5 primeiros minutos a 1 quadro/s, 48 cortes medidos.

**Medido:** planos de **6–8 s** (média 6,9 s); cada plano é **um clipe com uma fala**. Câmera sempre **parada** (no máximo um dolly-in quase imperceptível), altura dos olhos, lente de retrato, fundo bem desfocado nos planos fechados. Luz quente de janela ou de fim de tarde, realismo de documentário.

**Regra 1 — a câmera muda de posição a CADA plano.** Nunca dois planos seguidos do mesmo lugar. A câmera "gira" em volta dos personagens:
1. GERAL 3/4: os dois de corpo inteiro; quem fala de frente para a câmera, o outro de perfil ou 3/4 de costas.
2. OTS: a nuca e o ombro do ouvinte ocupam ~1/3 do quadro, desfocados; quem fala aparece **de frente**, nítido.
3. Contraplano OTS do outro lado, invertendo quem fica de costas (porque agora o outro fala).
4. CLOSE-OTS: os dois rostos próximos; quem fala em 3/4 de frente, o ouvinte de perfil, cortado e desfocado na borda.
5. SOLO: quem fala sozinho, do peito para cima, cenário visível atrás.
6. AÇÃO: plano aberto **sem fala** (abrir caixa, assinar papel, guardar coisa na bolsa, costurar), entre blocos de diálogo.

**Regra 2 — quem fala fica SEMPRE de frente e em foco.** Com duas ou três pessoas no quadro, a que fala está virada para a câmera; quem escuta fica de costas, de perfil ou desfocado. Quando a fala passa para o outro, a câmera **troca de lado** em vez de girar o personagem.

**Regra 3 — trio:** duas pessoas ao fundo, de frente (a que fala nítida), e a terceira em primeiro plano, de costas ou de perfil. Se o terceiro fala, corta para um OTS dele.

**Regra 4 — a geografia gira, mas os figurinos e o cenário não mudam:** o personagem pode aparecer à esquerda num plano e à direita no seguinte (a câmera mudou de lado), desde que o cenário de fundo confirme o lugar.

**Códigos novos:** `GER34` geral 3/4 · `OTS` (já existia) · `CUOTS` close-OTS · `SOLO` peito pra cima sozinho · `ACAO` ação sem fala · `TRIO` três no quadro. Em todo roteiro, cada linha diz quem fica de frente e quem fica de costas.
