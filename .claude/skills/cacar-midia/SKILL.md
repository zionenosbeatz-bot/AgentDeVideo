# Skill: cacar-midia

## Quando usar
Quando precisar encontrar imagens ou vídeos para cada frase do roteiro.

## Pré-requisitos
- `.env` com `PIXABAY_KEY` e/ou `PEXELS_KEY` preenchidos (para bancos grátis).
- `.env` com `GEMINI_KEY` (para geração de imagem quando não encontrar nada).
- `cenas.json` com as frases a ilustrar.

## Ordem de preferência (por frase)
1. **Pixabay/Pexels** — banco grátis, sem marca d'água.
2. **Google Imagens** — apenas quando o banco não tem nada relevante.
3. **YouTube** — clipe de no máximo 30s, apenas quando precisa de movimento real.
4. **Gemini (geração)** — último recurso, quando nenhuma fonte tem a imagem certa.

## Passos

1. **Ler `cenas.json`**: Carregue a lista de frases.
2. **Para cada frase**:
   a. Execute `python ferramentas\cacar_midia.py "<frase>" "<pasta-saida>"`.
   b. O script tenta cada fonte na ordem e retorna o caminho do arquivo baixado.
   c. Verifique se o arquivo abre e se tem a ver com a frase.
   d. Se a mídia não condizer, tente a próxima fonte ou refine o termo de busca.
3. **Nunca reutilizar** a mesma mídia duas vezes no mesmo vídeo.
4. **Nenhuma marca d'água**: Rejeite qualquer arquivo com logo visível.
5. **Atualizar `cenas.json`** com o caminho da mídia escolhida para cada frase.

## Saída esperada
- Arquivos em `midia/imagens/<nome>/` ou `midia/videos/<nome>/`.
- `cenas.json` atualizado com campo `midia` em cada cena.

## Notas
- Vídeos do YouTube: só baixar se o trecho for relevante. Deletar após o vídeo ficar pronto se for de outro canal.
- Imagens do Google: preferir domínio público, Creative Commons ou sem copyright explícito.
