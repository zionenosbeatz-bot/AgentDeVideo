# Skill: narracao

## Quando usar
Quando precisar gerar o áudio de narração de um roteiro usando ElevenLabs.

## Pré-requisitos
- `.env` com `ELEVENLABS_KEY` e `ELEVENLABS_VOICE_ID` preenchidos pelo usuário.
- Roteiro em `entrada/<nome>.txt`.

## Passos

1. **Ler o roteiro**: Carregue `entrada/<nome>.txt` como texto único.
2. **Chamar ElevenLabs API**:
   ```
   POST https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}
   Headers: xi-api-key: {ELEVENLABS_KEY}
   Body: { "text": "<roteiro>", "model_id": "eleven_multilingual_v2" }
   ```
3. **Salvar**: `audio/<nome>.mp3`
4. **Limpar áudio**: Executar `python ferramentas\limpar_audio.py audio/<nome>.mp3`
   - Saída limpa: `audio/<nome>_limpo.wav` (mono 48kHz, -14 LUFS)
5. **Confirmar**: Informe o caminho e duração do arquivo gerado.

## Saída esperada
- `audio/<nome>_limpo.wav` — narração limpa, pronta para edição.

## Notas
- Nunca exiba ou logue as chaves de API na conversa.
- Se a chave não estiver no `.env`, instrua o usuário a preenchê-la manualmente.
