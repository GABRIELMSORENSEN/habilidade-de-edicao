# Mapa: técnica → EffectCraft

## Status
**A preencher.** Este arquivo foi escrito sem acesso à documentação do EffectCraft. Nomes de recursos, formato de projeto e API não foram verificados.

## Primeira tarefa do Codex
Antes de qualquer edição:
1. Localizar a pasta de instalação e a documentação do EffectCraft e listar: formato do arquivo de projeto, linguagem de script ou API, lista de efeitos/transições/presets, suporte a keyframes, câmera 3D, importação de .glb/.fbx, plugins e extensões.
2. Escrever o resultado em `references/effectcraft-capabilities.md`.
3. Preencher a tabela abaixo, linha por linha, com o nome exato do recurso.
4. Para o que não existir, manter o fallback FFmpeg.

## Tabela de mapeamento
| Técnica | Recurso no EffectCraft | Parâmetros | Fallback |
|---|---|---|---|
| Zoom punch | ? | escala 100→125%, 6 frames, ease-out | FFmpeg `scale`+`crop` ou `zoompan` |
| Shake | ? | 10 px, 8 frames | FFmpeg `crop` com expressão aleatória |
| Freeze frame | ? | 1 s | FFmpeg `tpad`/`loop` |
| Speed ramp | ? | 100→300→100% | FFmpeg `setpts` por trecho |
| Overlay de imagem | ? | pop 80→105→100% | FFmpeg `overlay` |
| Legenda animada | ? | palavra por palavra | ASS/SRT + `subtitles` |
| Flash | ? | 3 frames branco | FFmpeg `fade`/`drawbox` |
| Glitch/RGB split | ? | 6 frames | FFmpeg `rgbashift`/`chromashift` |
| Whip transition | ? | 8 frames + whoosh | FFmpeg `xfade=slideleft` + blur |
| Ducking | ? | -10 dB | FFmpeg `sidechaincompress` |
| Texto 3D | ? | bounce, extrusão | Blender render + overlay |
| Câmera 3D / parallax | ? | camadas em Z | Blender / Remotion |

## Regras
- Nunca chamar um recurso que não esteja confirmado em `effectcraft-capabilities.md`.
- Se o EffectCraft aceitar projeto em JSON/script, gerar o projeto direto a partir de `edit_plan.json`; senão, produzir lista de instruções passo a passo + EDL/SRT para importação.
