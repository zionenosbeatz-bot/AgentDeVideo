# Skill: transcricao

## Quando usar
Quando precisar gerar timestamps palavra a palavra para sincronizar mídia com narração.

## Pré-requisitos
- `audio/<nome>_limpo.wav` gerado pela skill `narracao`.
- faster-whisper instalado (`pip install faster-whisper`).

## Passos

1. **Executar transcrição**:
   ```
   python ferramentas\transcrever.py audio/<nome>_limpo.wav
   ```
2. **O script gera** `audio/<nome>_palavras.json` com estrutura:
   ```json
   [{"word": "exemplo", "start": 0.0, "end": 0.4}, ...]
   ```
3. **Verificar**: Confira se o número de palavras bate com o roteiro. Se faltar mais de 5%, avise o usuário.
4. **Confirmar**: Mostre as primeiras 10 palavras com timestamps para validação.

## Saída esperada
- `audio/<nome>_palavras.json` — timestamps por palavra.

## Notas
- Modelo recomendado: `base` (rápido) ou `small` (mais preciso).
- Idioma: `pt` (português).
