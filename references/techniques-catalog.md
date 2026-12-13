# Catálogo de técnicas (edição meme / gameplay-humor)

Parâmetros são pontos de partida. Ajustar com os valores medidos em `style-profile.md`.

## Cortes e ritmo
- **Jump cut**: remover pausas, "é...", silêncio. Limiar de silêncio sugerido: -35 dB por mais de 0,35 s.
- **Corte na reação**: cortar no frame em que a expressão ou o erro acontece, não depois.
- **Respiro estratégico**: 0,3 a 0,6 s de silêncio antes de uma punchline aumenta o impacto.

## Câmera simulada
- **Zoom punch**: escala 100% para 115 a 130% em 4 a 8 frames, easing out, volta em 10 a 20 frames. Gatilho: palavra forte, erro, susto.
- **Shake**: deslocamento aleatório de 6 a 20 px, 6 a 12 frames, decaimento rápido. Combinar com SFX de impacto.
- **Zoom lento (push-in)**: 100% para 108% em 3 a 6 s durante fala longa para manter atenção.

## Tempo
- **Freeze frame**: congelar 0,5 a 1,5 s no erro ou no susto, com legenda ou imagem.
- **Speed ramp**: 100% para 300% e volta, para encurtar trechos chatos com graça.
- **Slow-mo**: 30 a 50% no momento "épico" ou no erro, com SFX grave.
- **Reverse curto**: 0,3 a 0,8 s para efeito cômico.

## Sobreposições
- **Imagem de meme**: entra com escala pop (80% para 105% para 100%) em 6 a 10 frames, dura 0,6 a 2 s, sai com corte seco ou fade rápido.
- **Legenda**: palavra por palavra, caixa alta, contorno grosso, sombra, cor destacando a palavra-chave. Zona segura: terço inferior, sem cobrir facecam.
- **Setas, círculos, "zoom no detalhe"**: destacar algo no gameplay.
- **Barra/cartela**: título de seção, contador, "capítulo".

## Cor e filtros
- **Flash branco** de 2 a 4 frames em impacto.
- **Preto e branco / dessaturado** em momento dramático ou "morte".
- **Vinheta e contraste** leves em cena de tensão.
- **Glitch / RGB split / chromatic aberration** em transição ou erro.

## Transições
- **Corte seco** (padrão, ~80% dos casos).
- **Whip pan / swipe** com blur direcional e SFX de whoosh.
- **Glitch** entre cenas de assunto diferente.
- **Zoom transition**: zoom in forte no fim do clipe A, zoom out no início do B.
- **Match cut**: formas ou movimentos iguais entre clipes.

## Áudio
- **SFX**: impacto, whoosh, erro, "bruh", risada, notificação, vine boom, etc. Alinhar o pico do SFX ao frame do evento (ou 1 a 2 frames antes).
- **Ducking**: baixar música 8 a 12 dB enquanto a voz fala.
- **Camadas**: voz limpa, música baixa, SFX por cima. Normalizar para ~-14 LUFS.
- **Limpeza de voz**: remover ruído, equalizar graves e agudos, compressão leve.
- **Stinger de abertura**: som curto de identidade do canal.

## 3D / motion (After Effects style)
- Texto 3D que entra com bounce.
- Câmera 3D com parallax entre camadas (gameplay ao fundo, imagem à frente).
- Objetos 3D simples (Blender) renderizados com fundo transparente e inseridos como overlay.
- Partículas leves (confete, faíscas, fumaça) em momentos de impacto.

## Fallbacks FFmpeg (quando o EffectCraft não tiver o recurso)
```bash
# Zoom punch estático (exemplo: 1,25x centralizado)
ffmpeg -i in.mp4 -vf "scale=iw*1.25:ih*1.25,crop=iw/1.25:ih/1.25" out.mp4

# Cortar silêncios (detectar)
ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.35 -f null - 2>&1 | grep silence

# Normalizar loudness para -14 LUFS
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 out.mp4

# Speed up 2x (vídeo e áudio)
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" out.mp4

# Overlay de imagem entre 3s e 4,5s
ffmpeg -i in.mp4 -i meme.png -filter_complex "[0:v][1:v]overlay=W-w-40:40:enable='between(t,3,4.5)'" out.mp4
```
