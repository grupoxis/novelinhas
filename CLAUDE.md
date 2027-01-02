# Novelinhas — regras para o Claude

Projeto de novelinhas dramatizadas para o YouTube (melodrama familiar), produzidas no **Dark Planner** (Flow/Google).

## Sempre consultar antes de escrever ou gerar
1. [skills/roteiro-seguro-novela/SKILL.md](skills/roteiro-seguro-novela/SKILL.md): roteiro, falas, narração, título e thumbnail dentro da política do YouTube ("Conteúdo Chocante e Desagradável"). Vale para **todo** roteiro novo e toda revisão.
2. [skills/enquadramento-low-priority/SKILL.md](skills/enquadramento-low-priority/SKILL.md): enquadramento de cada plano para o vídeo, baseado no canal Novelas MDE.

3. [skills/editar-novelinha/SKILL.md](skills/editar-novelinha/SKILL.md): edicao final por pagina (nome do personagem, legenda por palavra, marca d'agua, 1.2x e transicoes nos videos novos). Config de cada pagina em `paginas/<pagina>/pagina.json` (modelo em `paginas/_MODELO/`); pagina atual: Almas Que Tocan.

Para instalar as skills numa máquina nova, copie as pastas de `skills/` para `~/.claude/skills/`.

## Regras de geração (Dark Planner)
- ⭐ **Vídeo: SOMENTE E SEMPRE Low Priority** (`quality: "relaxed"`). Regra de ouro, sem exceção.
- **Fichas de personagem e cenário:** Nano Banana 3. Se der limite: Nano Banana 3 em outra conta → Muse → Nano Banana 2.
- **Imagens das cenas:** Nano Banana 2 ("2.1").
- Ficha de personagem: 16:9, fundo cinza, 3 painéis (frente sem cabeça, costas, zoom no rosto), nome e altura no topo.
- API local: `http://127.0.0.1:7812` (a porta pode variar), header `X-API-Key` (a chave fica fora do repositório, na variável de ambiente `DARKPLANNER_API_KEY`).

## Estrutura
- `01_…08_*.md`: pesquisa de mercado, canais de referência, títulos, thumbnails e plano de produção.
- `roteiros/ROTEIRO_01_O_AMIGO_OCULTO.md`: roteiro completo (com a revisão de política).
- `roteiros/ROTEIRO_01_DECUPAGEM_LOW_PRIORITY/`: decupagem plano a plano (525 planos), bíblia visual e `referencias/` (fichas e cenários gerados).
- `ferramentas/gerar_referencias_darkplanner.py`: script que gerou as fichas e os cenários e montou o pacote de ingredientes.
