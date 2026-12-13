# Habilidade de edição

Skill reutilizável para editar gameplay, lives, dublagens e vídeos curtos com o Codex.

- [SKILL.md](SKILL.md): instruções da habilidade.
- [Fluxo de edição e revisão](references/fluxo-edicao.md): decisões de montagem, áudio e entrega.
- [Verificador de exportação](scripts/verificar_exportacao.py): lê metadados e decodifica o áudio e o vídeo usando FFmpeg.

Para usar como skill, coloque o conteúdo deste repositório em uma pasta chamada `habilidade-de-edicao` dentro do diretório de skills do Codex. O verificador exige Python 3.9+ e `ffmpeg` e `ffprobe` disponíveis no PATH:

```sh
python scripts/verificar_exportacao.py "export.mp4" --exigir-audio
```

Nenhuma mídia de terceiros é distribuída aqui.
