# Skill: pipeline-video

## Quando usar
Quando o usuário quiser transformar um roteiro em vídeo completo, do início ao fim.

## Esta é a skill mestre — ela chama todas as outras em ordem.

## Pré-requisitos
- `entrada/<nome>.txt` com o roteiro pronto.
- `.env` preenchido com as chaves (ElevenLabs, Pixabay, Pexels, Gemini).

## Pipeline completo

```
roteiro → narracao → transcricao → lista-cenas → cacar-midia → folha-contato → [aprovação] → motion → saída
```

### Etapa 1: Narração
```
/narracao entrada/<nome>.txt
```
→ `audio/<nome>_limpo.wav`

### Etapa 2: Transcrição
```
/transcricao audio/<nome>_limpo.wav
```
→ `audio/<nome>_palavras.json`

### Etapa 3: Montar cenas
```
/lista-cenas entrada/<nome>.txt audio/<nome>_palavras.json
```
→ `audio/<nome>_cenas.json`

### Etapa 4: Caçar mídia
```
/cacar-midia audio/<nome>_cenas.json
```
→ `cenas.json` com campo `midia` preenchido

### Etapa 5: Legenda
```
/legenda audio/<nome>_palavras.json audio/<nome>_cenas.json
```
→ `saida/<nome>.ass`

### Etapa 6: Folha de contato (revisão)
```
/folha-contato audio/<nome>_cenas.json
```
→ `saida/<nome>_folha.jpg` — **AGUARDAR APROVAÇÃO DO USUÁRIO**

### Etapa 7: Montar vídeo
```
/motion audio/<nome>_cenas.json
```
→ `saida/<nome>.mp4`

## Ponto de parada obrigatório
Após a folha de contato (etapa 6), **sempre parar e mostrar ao usuário**.
Só prosseguir para montagem após aprovação explícita.

## Saída esperada
- `saida/<nome>.mp4` — vídeo final.
- `saida/<nome>.ass` — legenda.
- Informe o caminho e a duração do vídeo ao final.
