# Formato do roteiro de edição (`edit_plan.json`)

```json
{
  "video": "bruto.mp4",
  "fps": 60,
  "resolucao": "1920x1080",
  "estilo": "references/style-profile.md",
  "eventos": [
    {
      "id": 1,
      "t_start": 12.40,
      "t_end": 13.10,
      "tipo": "zoom_punch",
      "parametros": { "escala_final": 1.25, "frames_in": 6, "frames_out": 14, "easing": "ease_out" },
      "gatilho": "fala: 'não acredito'",
      "sfx": { "arquivo": "assets/sfx/impacto_01.wav", "offset_s": -0.03, "ganho_db": 0 }
    },
    {
      "id": 2,
      "t_start": 20.00,
      "t_end": 21.50,
      "tipo": "meme_img",
      "parametros": { "arquivo": "assets/memes/exemplo.png", "pos": "top_right", "pop": [0.8, 1.05, 1.0] },
      "gatilho": "erro no jogo"
    }
  ],
  "legendas": "legendas.srt",
  "audio": { "musica": "assets/music/fundo.mp3", "ducking_db": -10, "lufs_alvo": -14 }
}
```

## Tipos aceitos
`corte`, `zoom_punch`, `zoom_lento`, `shake`, `freeze`, `speed_ramp`, `slowmo`, `reverse`, `meme_img`, `legenda_destaque`, `flash`, `glitch`, `transicao`, `sfx`, `texto_3d`, `overlay_3d`, `cor`.

## Regras
- Eventos não podem se sobrepor se forem do mesmo tipo visual.
- Todo evento tem `gatilho` explicando por que existe.
- Densidade máxima de eventos por minuto vem de `style-profile.md`.
