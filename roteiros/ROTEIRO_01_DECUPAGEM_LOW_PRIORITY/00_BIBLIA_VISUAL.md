# O AMIGO OCULTO — Decupagem para o Low Priority (bíblia visual)

Adaptação do `ROTEIRO_01_O_AMIGO_OCULTO.md` para a skill **enquadramento-low-priority**.
O roteiro original **não foi alterado**. As falas são as mesmas. Algumas falas longas foram **divididas em mais de um plano**, sem mudar o texto.

## Configuração fixa
- **Vídeo:** Flow **Low Priority**, 4, 6 ou 8 s (escolhido pelo tamanho da fala).
- **Imagem:** **Nano Banana 2.1** (personagens, documentos, objetos com texto).
- **Idioma da fala:** português do Brasil. O prompt é em inglês e a fala vai entre aspas.
- **Narrador:** NÃO é gerado no vídeo. Os planos marcados `NARRADOR (edição)` são gerados **sem fala** e a narração entra na edição (TTS do Studio).
- **Fade para preto** entre blocos de cena: feito na edição.

## Regras usadas em todos os planos
1. Um plano = um falante. Os demais aparecem de costas, cortados na borda ou explicitamente calados.
2. Até 2 rostos visíveis num plano de fala. Plano aberto da mesa = sem fala ou 1 fala curta.
3. Lados fixos (mapa abaixo). Quem está à esquerda olha para a direita, e vice-versa.
4. Câmera fixa, altura dos olhos.
5. Ação física (abrir presente, levantar, andar, abraçar, vidro quebrando) = **plano sem fala**, curto, ou **IMG** (imagem parada).
6. Texto legível (edital, cartão, e-mail, livro-caixa, promissória, placa) = **IMG no Nano Banana 2.1**, usada parada na edição com zoom lento. Vídeo não escreve texto direito.

Legenda das marcações:
- `[V]` vídeo Low Priority · `[IMG]` imagem Nano Banana 2.1 (uso parado na edição)
- `PG` plano geral · `PC` plano de conjunto · `PM` plano médio (cintura) · `PP` primeiro plano (peito) · `OTS` sobre o ombro · `INS` inserto/detalhe

---

## Personagens (ingredientes `[Nome]` no Dark Planner)

Gerar **um retrato de corpo inteiro e um de meio corpo** de cada um no Nano Banana 2.1, fundo neutro, e importar como ingrediente com o nome exato abaixo. Em **todo** prompt de vídeo, a roupa é repetida igual (já está nos prompts).

| Tag | Descrição fixa (usar sempre igual) |
|---|---|
| `[Aurora]` | 72-year-old Brazilian woman, silver hair in a low bun, ivory lace blouse, reading glasses hanging on a thin gold chain, slightly trembling hands |
| `[Renato]` | 52-year-old Brazilian man, tall, short grey hair, navy blue polo shirt, large silver wristwatch |
| `[Claudia]` | 49-year-old Brazilian woman, straight brown shoulder-length hair, bottle-green dress, pearl earrings |
| `[Bia]` | 23-year-old Brazilian woman, curly dark hair tied up, red sweater |
| `[Marta]` | 47-year-old Brazilian woman, wavy brown hair, discreet floral dress, tired eyes |
| `[Jair]` | 50-year-old Brazilian man, beige dress shirt, dark grease stains under fingernails |
| `[Davi]` | 43-year-old Brazilian man, short beard, tanned skin, dark denim jacket over white shirt |
| `[Osvaldo]` | 70-year-old Brazilian man, thin, white hair combed back, neatly ironed plaid shirt |
| `[Helena]` | 36-year-old Brazilian woman, dark hair tied back, white blouse with grey cardigan |

**Versões de flashback (ingredientes separados):**

| Tag | Descrição fixa |
|---|---|
| `[Helio]` | 76-year-old Brazilian man, pale and thin, sparse white hair, light blue striped pajamas *(visual não definido no roteiro: proposta)* |
| `[Helio1998]` | 48-year-old Brazilian man, dark hair with grey temples, rolled-up white shirt sleeves *(proposta)* |
| `[Osvaldo1998]` | 42-year-old Brazilian man, thin, dark hair combed back, work shirt covered in sawdust |
| `[Osvaldo2011]` | 55-year-old Brazilian man, thin, greying hair messy, wrinkled plaid shirt, unshaven |
| `[Renato2011]` | 37-year-old Brazilian man, tall, short dark hair, navy blue polo shirt |
| `[Davi2011]` | 28-year-old Brazilian man, clean-shaven, short dark hair, grey t-shirt |
| `[Helio2011]` | 61-year-old Brazilian man, grey hair, white short-sleeve dress shirt *(proposta)* |
| `[Marta2011]` | 32-year-old Brazilian woman, wavy brown hair down, white nightgown with a cardigan |
| `[Aurora2011]` | 57-year-old Brazilian woman, dark grey hair in a low bun, ivory blouse |
| `[Antenor]` | 65-year-old Brazilian lawyer, bald with grey beard, dark suit, round glasses *(proposta)* |

⚠️ São 19 ingredientes. Antes de importar, conferir no projeto se nenhum `[Nome]` dá conflito.

---

## Ingredientes já criados no Dark Planner (11/12/2026)
Pacote **"O Amigo Oculto"** importado no projeto **01-novela** (39 itens, 0 conflitos). Fichas e cenários gerados no Nano Banana 3. Cópias locais em [referencias/](referencias/).
- **Personagens:** `[Aurora]` `[Renato]` `[Claudia]` `[Bia]` `[Marta]` `[Jair]` `[Davi]` `[Osvaldo]` `[Helena]` `[Helio]` `[Antenor]`
- **Flashback:** `[Helio1998]` `[Helio2011]` `[Osvaldo1998]` `[Osvaldo2011]` `[Renato2011]` `[Davi2011]` `[Marta2011]` `[Aurora2011]`
- **Cenários:** `[Sala]` `[Cozinha]` `[Fachada]` `[Varanda]` `[Edicula]` `[Quintal]` `[Madeireira1998]` `[Rua2011]` `[CozinhaMarta2011]` `[Madeireira2011]` `[EscritorioBH]` `[QuartoBia]` `[QuartoCasal]` `[HomeOffice]` `[Oficina]` `[QuartoHelio]` `[EscritorioAntenor]` `[MadeireiraFachada]` `[CidadeNoite]` `[Corredor]`
- Vozes ainda **não** definidas nos itens do pacote.

## Locações (texto fixo para colar nos prompts)

| Código | Texto fixo |
|---|---|
| **SALA** | `a simple Brazilian country house dining room at night, dark wooden table set for nine, small Christmas tree in the corner with warm yellow string lights, warm low light` |
| **SALA-RUÍNA** | igual à SALA + `the Christmas dinner table in ruins: dirty plates, torn wrapping paper on the floor` |
| **COZINHA** | `a simple Brazilian country kitchen at dusk, wooden counter, old tiles, a small wooden stool, warm light` |
| **FACHADA** | `a simple white Brazilian country house with a front porch, yellow Christmas string lights on the porch, golden late-afternoon light, mountain town of Minas Gerais` |
| **VARANDA** | `the front porch of a simple Brazilian country house at night, wooden railing, yellow Christmas string lights, dark backyard behind` |
| **EDÍCULA** | `a small simple back-house room, a small mirror on the wall, single bed, late-afternoon light` |
| **QUINTAL** | `the backyard of a Brazilian country house at dusk, grass path between a small back-house and the main house` |

## Mapa da mesa (vale para TODOS os planos da ceia)

Câmera mestra no pé da mesa, olhando para a cabeceira.

```
                 [Aurora]  (cabeceira, centro do quadro)
 ESQUERDA DO QUADRO                 DIREITA DO QUADRO
   [Helena]                            [Renato]
   [Davi]                              [Claudia]
   [Jair]                              [Bia]
   [Marta]                             [Osvaldo]
            (pé da mesa: cadeira vazia com a foto de Hélio)
```

- Lado esquerdo (Helena, Davi, Jair, Marta) **olha para a direita** do quadro.
- Lado direito (Renato, Cláudia, Bia, Osvaldo) **olha para a esquerda**.
- Aurora olha para a frente (para a câmera ou levemente para o lado de quem fala).
- Quando alguém **se levanta para entregar um presente**, o plano de entrega é sem fala. A fala seguinte é gravada com a pessoa **de pé, parada, ao lado de quem recebe**, mantendo o lado de origem.

## Por que algumas escolhas
- **Vidro quebrando, presente sendo desembrulhado, abraço:** são os maiores riscos de bug de física. Ficaram como plano curto sem fala ou como IMG do resultado (vidro já quebrado, caixa já aberta).
- **Rostos ao fundo:** em plano de fala, quem está ao fundo aparece desfocado e de boca fechada.
- **Falas longas** (Helena em 1998, Aurora explicando a escada, Renato confessando): divididas em 2 a 5 planos alternando PP, OTS e reação, sempre com o mesmo falante.
