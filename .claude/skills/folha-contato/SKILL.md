# Skill: folha-contato

## Quando usar
Quando precisar de uma imagem de revisão mostrando todas as cenas do vídeo lado a lado, antes de montar.

## Pré-requisitos
- `audio/<nome>_cenas.json` com campo `midia` preenchido para cada cena.
- Arquivos de mídia já baixados em `midia/`.

## Passos

1. **Executar gerador**:
   ```
   python ferramentas\folha_contato.py audio/<nome>_cenas.json
   ```
2. **O script gera** `saida/<nome>_folha.jpg`:
   - Grade de miniaturas (4 colunas × N linhas).
   - Número da cena + primeiras 5 palavras da frase abaixo de cada miniatura.
   - Duração da cena no canto.
3. **Mostrar ao usuário**: Exiba ou envie o caminho da imagem gerada.
4. **Aguardar aprovação**: O usuário confirma ou pede trocas de mídia antes da montagem final.

## Saída esperada
- `saida/<nome>_folha.jpg` — folha de contato para revisão visual.

## Notas
- Dependência: Pillow (`pip install Pillow`).
- Se uma cena não tiver mídia (`null`), use um placeholder cinza com "SEM MÍDIA".
