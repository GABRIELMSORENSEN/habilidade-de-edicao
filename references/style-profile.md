# Perfil de estilo: @DinoMalofc

## Status da análise
**NÃO CONFIRMADO.** Este arquivo é um modelo. A análise automática dos vídeos ainda precisa ser rodada (`scripts/analyze_channel.py`) e os valores abaixo devem ser substituídos pelos medidos.

O que se sabe do canal (página pública):
- Nome: Dinomal, handle @DinoMalofc
- Descrição: "um cara com um microfone e opiniões que ninguém pediu"
- Palavras-chave: gameplay, divertido
- Leitura provável: gameplay com comentário em voz e humor, no formato de meme. Isto é uma hipótese a partir da descrição, não uma observação dos vídeos.

Marcação: `[PADRÃO]` = valor genérico de partida; `[MEDIDO]` = veio do `report.json`.

## Métricas a preencher (rodar a análise)
| Métrica | Valor | Fonte |
|---|---|---|
| Cortes por minuto (média) | [PADRÃO] 12 a 25 | report.json: `cuts_per_min` |
| Duração média de plano (s) | [PADRÃO] 2 a 5 | report.json: `avg_shot_len` |
| Loudness integrado (LUFS) | [PADRÃO] -14 | report.json: `lufs_integrated` |
| Picos de SFX acima da voz (dB) | [PADRÃO] +3 a +6 | a medir |
| Proporção de tela com facecam | a medir | inspeção de frames |
| Resolução / fps | [PADRÃO] 1080p / 60 | report.json: `fps`, `resolution` |
| Fonte e cor das legendas | a medir | contact sheets |
| Frequência de imagens de meme (por min) | a medir | contact sheets + transcrição |
| Uso de música de fundo (sim/não, volume) | a medir | análise de áudio |
| Transições mais usadas | a medir | contact sheets em torno dos cortes |

## Inventário de efeitos observados (preencher)
Para cada efeito, registrar: nome, quando aparece, duração, curva de animação, exemplo (vídeo + timestamp).

- [ ] Zoom punch / zoom in rápido na fala
- [ ] Tremor de câmera (shake)
- [ ] Freeze frame com legenda ou imagem
- [ ] Imagem/meme sobreposto
- [ ] SFX de impacto, erro, risada, notificação
- [ ] Legenda estilizada (palavra por palavra ou frase)
- [ ] Speed ramp (acelerar/desacelerar)
- [ ] Transição (corte seco, whip, glitch, fade)
- [ ] Música de fundo e ducking
- [ ] Efeitos de cor (preto e branco, saturação, flash)
- [ ] Abertura, encerramento, cartelas

## Regras de decisão (depois da análise)
Escrever aqui regras do tipo "quando X na fala, então efeito Y com parâmetros Z", baseadas em exemplos reais com timestamp.
