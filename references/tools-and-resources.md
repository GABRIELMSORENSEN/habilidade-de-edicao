# Ferramentas, plugins, MCPs, skills e packs

Verifique licença e disponibilidade atual de cada item antes de usar. Nada aqui foi testado com o EffectCraft.

## Ferramentas de linha de comando e bibliotecas
| Ferramenta | Para quê |
|---|---|
| FFmpeg | cortes, filtros, overlay, loudness, fallback de qualquer efeito |
| yt-dlp | baixar vídeo de referência para análise |
| PySceneDetect | detectar cortes e mudanças de cena |
| faster-whisper / Whisper | transcrição com tempo por palavra (gatilhos de efeito e legenda) |
| librosa | picos de áudio, ritmo, onsets |
| OpenCV | análise de frames, detecção de movimento, facecam |
| MoviePy | montagem programática simples em Python |
| Remotion | motion graphics e legendas animadas em React/TypeScript |
| Blender (modo headless) | objetos e texto 3D renderizados com fundo transparente |
| auto-editor | cortar silêncios automaticamente |
| rembg | remover fundo de imagens de meme |

## MCPs e skills
Nomes de MCP específicos não foram verificados. Caminho recomendado:
1. Procurar no registro/diretório de MCP do ambiente por: `ffmpeg`, `video`, `blender`, `filesystem`, `youtube transcript`.
2. Adicionar só os que o Codex realmente precisa.
3. Registrar os escolhidos em `references/mcp-installed.md` com versão e comando.

## Fontes de SFX, música e imagens (conferir a licença de cada arquivo)
- Freesound (muitos arquivos CC0 ou CC-BY; exige atribuição em alguns)
- Pixabay (sons e música com licença própria)
- Mixkit (SFX e música gratuitos com licença própria)
- YouTube Audio Library (música e SFX liberados para YouTube)

Áudios de meme prontos (botões de som, trechos de vídeos virais) geralmente têm direitos autorais. Se usar, registre a fonte em `assets/CREDITS.md`.

## Packs de edição
Procurar por "pack SFX meme", "pack transições glitch", "pack overlays", "pack legendas animadas". Antes de baixar:
- conferir se a licença permite uso comercial e monetização;
- evitar packs "grátis" de origem duvidosa (risco de malware e de strike);
- guardar a licença junto do arquivo.

## Organização dos assets
```
assets/
  sfx/        # impacto, whoosh, erro, risada...
  music/
  memes/      # imagens e GIFs
  overlays/   # flash, poeira, glitch, partículas
  fonts/
  CREDITS.md  # origem + licença de cada arquivo
```
