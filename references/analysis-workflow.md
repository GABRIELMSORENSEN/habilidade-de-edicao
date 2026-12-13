# Como analisar o canal de referência

A análise real dos vídeos roda na máquina do usuário com o script abaixo (o conteúdo dos vídeos não foi acessível na criação desta skill; só a página pública do canal).

## Pré-requisitos (Windows, VS Code)
```powershell
winget install Gyan.FFmpeg
pip install -r requirements.txt
```

## Passo a passo
1. Listar e baixar os últimos vídeos em baixa resolução (só para análise):
   ```powershell
   python scripts/analyze_channel.py --channel https://www.youtube.com/@DinoMalofc --max-videos 8 --transcribe --out analysis
   ```
2. O script gera, por vídeo, em `analysis/<video_id>/`:
   - `report.json`: duração, fps, cortes por minuto, duração média de plano, loudness, picos de áudio, palavras por minuto.
   - `cuts.csv`: timestamp de cada corte.
   - `contact_sheets/`: miniaturas antes e depois de cada corte (para ver as transições).
   - `transcript.json`: transcrição com tempo por palavra (se `--transcribe`).
3. Revisar visualmente os `contact_sheets` e preencher os campos qualitativos de `references/style-profile.md` (fonte da legenda, tipo de meme, transições).
4. Consolidar tudo em `style-profile.md` com valores `[MEDIDO]` e exemplos com timestamp.

## Observações
- Use os vídeos apenas para estudar a técnica. Não reutilize o conteúdo, a música ou os SFX do canal.
- Baixar vídeos pode ir contra os termos do YouTube. Se preferir não baixar, assista e anote manualmente os mesmos campos, ou use `--no-download` com `--local arquivo.mp4`.
- Métricas automáticas (cortes, loudness) são confiáveis. Efeitos específicos (qual transição, qual fonte) exigem olhar os frames.
