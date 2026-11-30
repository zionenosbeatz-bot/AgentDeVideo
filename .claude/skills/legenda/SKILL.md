# Skill: legenda

## Quando usar
Quando precisar gerar legendas com destaque palavra a palavra (karaokê) no formato ASS.

## Pré-requisitos
- `audio/<nome>_palavras.json` com timestamps por palavra.
- `audio/<nome>_cenas.json` com as frases e intervalos.

## Passos

1. **Executar gerador**:
   ```
   python ferramentas\gerar_legenda.py audio/<nome>_palavras.json audio/<nome>_cenas.json
   ```
2. **O script gera** `saida/<nome>.ass` com:
   - Fonte: Montserrat ExtraBold, tamanho 60, centralizada na parte inferior.
   - Cor padrão: branco com sombra preta.
   - Palavra ativa: amarela enquanto está sendo falada.
3. **Verificar**: Abra no VLC ou MPC-HC para confirmar sincronização visual.
4. **Ajustes**: Se a sincronização estiver errada em mais de 0,3s, reexecutar `transcricao`.

## Saída esperada
- `saida/<nome>.ass` — legenda ASS pronta para queimar no vídeo.

## Notas
- Formato ASS (Advanced SubStation Alpha) suporta cor por palavra, ao contrário de SRT.
- Para exportar SRT simples também: `python ferramentas\gerar_legenda.py --formato srt`.
