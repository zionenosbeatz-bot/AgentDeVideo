# AgentDeVideo

Agente de vídeo para Claude Code: transforma um roteiro em vídeo pronto (narração, mídia, legenda e montagem).

- `CLAUDE.md` — papel e regras do agente.
- `.claude/skills/` — skills (roteiro, narração, caçar mídia, lista de cenas, legenda, motion, pipeline-video, etc.).
- `ferramentas/` — scripts Python usados pelas skills.
- `externos/` — material de terceiros (motion-plus, MIT; Claude Code Video Toolkit).
- `entrada/`, `audio/`, `midia/`, `estilos/`, `saida/` — pastas de trabalho.

## Configuração

```bash
pip install -r requirements.txt
cp .env.example .env   # preencha suas chaves de API
```
