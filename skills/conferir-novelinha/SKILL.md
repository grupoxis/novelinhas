---
name: conferir-novelinha
description: REGRA DE OURO das novelinhas (normal 16:9 e Reels 9:16, qualquer idioma). Use SEMPRE ao escrever falas e roteiro (coerência) e a cada vídeo gerado (conferir fala e ordem) antes de dar como pronto, montar o CapCut ou entregar. Inclui os clipes do gancho em Omni Flash.
---

# Correção e coerência das cenas (regra de ouro do usuário, 16/12/2026)

## 1. Ao escrever as falas (antes de gerar)
- Coerência da história: quem fala, quem ouve, nomes, parentescos, tempo, objetos e lugares batem de cena em cena e com a ficha dos personagens.
- A ordem dos clipes conta a história sem buraco; o gancho abre e depois a trama segue; o final fecha em gancho.
- Cada fala: 6 a 19 palavras (menos de 6 sai mudo); só um falante por clipe.
- Conferir contra `HISTORIAS_JA_USADAS.md` (nunca repetir nomes/segredo/desfecho) e as regras de `roteiro-seguro-novela` e `cenas-novelinha`.

## 2. Ao gerar os vídeos
- Gerar o gancho (clipes 1 a 5) primeiro e junto com todos os demais. Nunca deixar para depois.
- Omni Flash só nas contas 2 e 3 (nos 5 primeiros); conta 4 sempre Low Priority. Omni Flash = `quality:"omni12"` (conta ativa no painel; a API não escolhe conta). Low Priority = `quality:"relaxed"`.

## 3. Depois de cada vídeo (SEMPRE, sem pular)
1. **Fala:** transcrever e comparar com `cenas.txt`/`prompts.json`:
   `python <esta pasta>/transc.py <pasta do capítulo> <idioma: es|el|hr|en>`
   Mostra só o que diverge (ratio < 0,85) ou clipe mudo que fala. Clipe que fala algo diferente (nome trocado, frase mudada, sem áudio) → refazer, mudando a frase/cena se repetir o erro, mantendo os personagens.
2. **Ordem e totalidade:** a lista `001..N` está completa, sem buraco nem duplicata, cada número no arquivo certo (a última tentativa boa de cada um; versões velhas fora).
3. **Imagem/vídeo:** sem texto na tela, sem pessoa extra, sem mão solta, ambiente e figurino certos.
4. Só então: montar o CapCut (`capcut-novela`), sempre com TODOS os clipes (nunca `--parcial` sem o usuário pedir).

## 4. Ao entregar
- Dizer os números dos clipes em ordem e onde estão (pasta), e qual arquivo vale (ex.: `042_t2.mp4`).
- Dizer o que foi conferido e o que não foi.
