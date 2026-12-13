---
name: habilidade-de-edicao
description: Planeje, edite, revise e verifique vídeos de gameplay, lives, dublagens e Shorts, com cortes que preservem contexto, mixagem centrada na voz, memes e efeitos motivados pela cena, legendas precisas e trilhas editáveis.
---

# Habilidade de edição

1. Confira as mídias reais, faixas de áudio e o pedido atual. Monte uma sequência com situação, ação e consequência. Transcrição e picos de áudio ajudam a buscar trechos, mas não substituem assistir e ouvir.
2. Trabalhe a partir dos originais e mantenha vídeo, voz, música, efeitos, memes, textos e máscaras em trilhas separadas quando o editor permitir. Em revisões, preserve o que já foi aprovado.
3. Use cortes, zooms, efeitos e memes quando a ação pede. Faça zoom no assunto em destaque, não sempre no centro. Não apague a reação ou o desfecho para encurtar e não repita um meme para preencher espaço.
4. Priorize a voz. Preserve falas completas, respirações relevantes e pausas naturais. Música e efeitos não devem esconder consonantes nem subir a cada intervalo; varie a ambientação conforme a cena.
5. Use legendas pontuais por padrão e legendas contínuas somente quando pedidas. Valide a fala, identifique pessoas quando necessário e sincronize pela linha do tempo final. Para Shorts, reenquadre cada trecho sem ocultar ação, HUD ou sujeito.
6. Revise o arquivo exportado, não só a timeline. Confirme enquadramento, regiões seguras, bordas de chroma, transições e sincronização. A verificação técnica não substitui a revisão visual e auditiva.

Na montagem e na entrega, consulte [o fluxo de edição](references/fluxo-edicao.md). Para checar metadados e decodificação, execute `scripts/verificar_exportacao.py`. Não publique nem envie mídias a serviços externos sem pedido para isso.

## Estilo de referência: meme / gameplay-humor (@DinoMalofc)

Quando o pedido for editar no estilo do canal de referência, use também o material abaixo. Regra de ouro: nunca invente características do estilo. Todo número (cortes por minuto, loudness, duração de zoom) vem de `analysis/<video_id>/report.json`, gerado por `scripts/analyze_channel.py`. Sem relatório, use só os valores marcados como `[PADRÃO]` em `references/style-profile.md` e avise o usuário de que o estilo ainda não foi medido.

Fluxo adicional:
1. Rodar a análise do canal (`references/analysis-workflow.md`) e consolidar os valores `[MEDIDO]` em `references/style-profile.md`.
2. Gerar o roteiro `edit_plan.json` (`references/edit-plan-schema.md`). Todo evento precisa de `gatilho` (a fala, o erro ou a reação que o justifica).
3. Escolher efeitos no catálogo (`references/techniques-catalog.md`) e traduzir para o EffectCraft (`references/effectcraft-mapping.md`). Só use recurso confirmado em `references/effectcraft-capabilities.md`; se esse arquivo não existir, inspecione o EffectCraft instalado e crie-o primeiro. Para o que não existir, use o fallback FFmpeg do catálogo.
4. Revisar a exportação com `scripts/verificar_exportacao.py` e com revisão visual e auditiva, como no fluxo acima.

Direitos autorais: replicar a técnica, não o material. Não copiar vídeo, música ou SFX exclusivos do canal de referência. Registrar a origem de cada asset em `assets/CREDITS.md`.

Referências do estilo:
- `references/style-profile.md`: perfil de estilo (preencher com a análise)
- `references/techniques-catalog.md`: técnicas, parâmetros e fallbacks FFmpeg
- `references/effectcraft-mapping.md`: técnica para recurso do EffectCraft
- `references/edit-plan-schema.md`: formato do roteiro de edição
- `references/analysis-workflow.md`: como analisar o canal
- `references/tools-and-resources.md`: ferramentas, MCPs, SFX e packs
