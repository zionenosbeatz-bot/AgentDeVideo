# Skill: lista-cenas

## Quando usar
Quando precisar montar o arquivo `cenas.json` que mapeia cada frase ao seu intervalo de tempo e mídia.

## Pré-requisitos
- `audio/<nome>_palavras.json` gerado pela skill `transcricao`.
- `entrada/<nome>.txt` com o roteiro (frases originais).

## Passos

1. **Executar montagem**:
   ```
   python ferramentas\montar_cenas.py entrada/<nome>.txt audio/<nome>_palavras.json
   ```
2. **O script gera** `audio/<nome>_cenas.json` com estrutura:
   ```json
   [
     {
       "id": 1,
       "frase": "Texto da frase aqui.",
       "inicio": 0.0,
       "fim": 3.5,
       "duracao": 3.5,
       "midia": null
     },
     ...
   ]
   ```
3. **Verificar**: Confirme que `inicio` e `fim` de cada cena fazem sentido.
   - Se uma cena tiver duração > 5s, marque para usar 2 mídias.
4. **Mostrar ao usuário**: Exiba a tabela de cenas com durações antes de prosseguir.

## Saída esperada
- `audio/<nome>_cenas.json` — mapa completo de cenas com timestamps.

## Notas
- Se uma frase do roteiro não aparecer na transcrição, avise o usuário: pode ser erro de pronúncia ou corte.
