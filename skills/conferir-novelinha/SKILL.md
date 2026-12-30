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
- Omni Flash só nas contas 2 e 3 (nos 5 primeiros); conta 4 sempre Low Priority. Omni Flash = `quality:"omni12"` (conta ativa no painel; a API não escolhe conta). Se acabarem os créditos do Omni Flash, gerar o resto em Low Priority sem pedir. Low Priority = `quality:"relaxed"`.

## 3. Depois de cada vídeo (SEMPRE, sem pular)
1. **Fala:** transcrever e comparar com `cenas.txt`/`prompts.json`:
   `python <esta pasta>/transc.py <pasta do capítulo> <idioma: es|el|hr|en>`
   Mostra só o que diverge (ratio < 0,85) ou clipe mudo que fala. Clipe que fala algo diferente (nome trocado, frase mudada, sem áudio) → refazer, mudando a frase/cena se repetir o erro, mantendo os personagens.
2. **Ordem e totalidade:** a lista `001..N` está completa, sem buraco nem duplicata, cada número no arquivo certo (a última tentativa boa de cada um; versões velhas fora).
3. **Imagem/vídeo:** sem texto na tela, sem pessoa extra, sem mão solta, ambiente e figurino certos.
4. Só então (depois de corrigir tudo): montar o CapCut (`capcut-novela`), uma única vez, sempre com TODOS os clipes (nunca `--parcial` sem o usuário pedir).

## 4. Ao entregar
- Dizer os números dos clipes em ordem e onde estão (pasta), e qual arquivo vale (ex.: `042_t2.mp4`).
- Dizer o que foi conferido e o que não foi.

## Filtro de pessoa famosa
- Se o vídeo falhar com PROMINENT_PEOPLE_FILTER_FAILED: modificar traços do rosto do personagem (nariz, queixo, sobrancelha, cabelo, barba, marcas) no prompt da imagem/ficha e refazer imagem e vídeo; manter roupa e papel. Plano aberto de pessoa genérica (OVR) também funciona. Sem pedir ao usuário.

## Trava do gancho (16/12/2026)
- Omni Flash sem crédito (erro "acabou o crédito ... Omni") = reenviar na hora em Low Priority. O motor já faz isso sozinho (vid_submit ignora VID_MODEL após esse erro).
- Antes de declarar a geração concluída: listar 001..N e conferir que os clipes 1 a 5 (gancho) existem. Faltando, reenviar imediatamente.

## Ordem fixa (usuário, 16/12/2026)
1. Gerar TUDO junto (gancho incluído). 2. Conferir falas e ordem e corrigir tudo. 3. SÓ DEPOIS montar/exportar no CapCut, uma única vez. Nunca montar o CapCut antes da correção; se houver clipe pendente ou com fala errada, esperar.

## Corte no fim da fala (só novelinhas novas)
- Na montagem final de uma novelinha nova: `python montar_capcut.py "<pasta>" NOME --aparar`. Capítulos já prontos ficam como estão.

## Minutagem com o corte (usuário, 16/12/2026)
- Em novelinha nova, medir a duração DEPOIS do corte (`novela.py ... prompts` imprime "min bruto | min DEPOIS DO CORTE"). Fator medido 0,79: bruto alvo = final ÷ 0,79. Reels 5 min -> ~6,3 min brutos; Chubby 15-17 min -> 19-21,5 min brutos. Escrever mais história até o número pós-corte cair na minutagem pedida.
