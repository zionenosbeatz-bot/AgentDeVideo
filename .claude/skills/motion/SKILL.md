# Skill: motion

## Quando usar
Quando precisar montar o vídeo final com animações (Ken Burns, títulos, transições) usando Remotion ou ffmpeg puro.

## Pré-requisitos
- `audio/<nome>_cenas.json` com todos os campos preenchidos (frase, inicio, fim, midia).
- `saida/<nome>.ass` (legenda).
- `audio/<nome>_limpo.wav` (narração).
- Remotion instalado em `motion/` OU ffmpeg (Plano B).

## Plano A — Remotion (qualidade máxima)

1. **Verificar projeto Remotion**: `cd motion && npx remotion --version`
2. **Gerar composição**: O agente escreve/atualiza `motion/src/VideoFinal.tsx` com base em `cenas.json`.
3. **Renderizar**:
   ```
   cd motion
   npx remotion render VideoFinal ..\saida\<nome>.mp4 --props="..\audio\<nome>_cenas.json"
   ```
4. **Componentes disponíveis**: `ImagemKenBurns`, `TituloAnimado`, `Contador`, `Destaque`, `LegendaAnimada`, `BarraProgresso`.

## Plano B — ffmpeg puro (sem Remotion)

1. **Para cada cena**: aplicar Ken Burns com `zoompan`:
   ```
   ffmpeg -loop 1 -t <duracao> -i <midia> -vf "zoompan=z='min(zoom+0.001,1.5)':d=<frames>:s=1920x1080" -r 30 cena_<n>.mp4
   ```
2. **Concatenar cenas**: `ffmpeg -f concat -safe 0 -i lista.txt -c copy video_sem_audio.mp4`
3. **Adicionar narração + música**:
   ```
   ffmpeg -i video_sem_audio.mp4 -i audio/<nome>_limpo.wav -i midia/musica/<musica>.mp3
   -filter_complex "[1:a]volume=1[narr];[2:a]volume=0.15[music];[narr][music]amix=inputs=2[audio]"
   -map 0:v -map "[audio]" saida/<nome>_sem_legenda.mp4
   ```
4. **Queimar legenda**:
   ```
   ffmpeg -i saida/<nome>_sem_legenda.mp4 -vf "ass=saida/<nome>.ass" -c:a copy saida/<nome>.mp4
   ```

## Saída esperada
- `saida/<nome>.mp4` — vídeo final 1920×1080, 30fps, H.264+AAC.
