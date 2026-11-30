# Skill: clonar-estilo

## Quando usar
Quando o usuário quiser replicar o estilo de edição de um canal de referência.

## AVISO DE SEGURANÇA
- Nunca guardar o vídeo de referência após a análise — deletar imediatamente.
- Nunca repostar ou redistribuir conteúdo de outros canais.
- Usar apenas para análise técnica de estilo (ritmo, cores, transições).

## Pré-requisitos
- URL do vídeo de referência (YouTube).
- yt-dlp instalado.

## Passos

1. **Baixar referência** (qualidade reduzida para análise):
   ```
   python ferramentas\buscar_youtube.py "<url>" midia/temp/ --max-height 480
   ```
2. **Detectar cenas** com ffmpeg:
   ```
   ffmpeg -i midia/temp/referencia.mp4 -filter:v "select='gt(scene,0.4)',showinfo" -f null - 2>&1
   ```
3. **Gerar folha de contato da referência**:
   ```
   python ferramentas\folha_contato.py --video midia/temp/referencia.mp4
   ```
4. **Analisar ritmo**: Calcular duração média de cada cena, identificar padrão de cortes.
5. **Analisar visual**: Paleta de cores dominante, estilo de legenda, uso de texto na tela.
6. **Salvar estilo**: Criar `estilos/estilo-<canal>.md` com:
   - Duração média de cena
   - Estilo de legenda (fonte, cor, posição)
   - Ritmo de corte (rápido / médio / lento)
   - Paleta de cores
   - Notas de transição
7. **Deletar referência**: `Remove-Item midia\temp\referencia.mp4`

## Saída esperada
- `estilos/estilo-<canal>.md` — guia de estilo para usar em vídeos futuros.

## Notas
- Para aplicar um estilo salvo, cite o arquivo: "use o estilo estilos/estilo-<canal>.md".
