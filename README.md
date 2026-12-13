# Eita Bixo

Este repositório reúne um fluxo de empacotamento Android e dois protótipos Python independentes.

## Estrutura

- `AndroidManifest.xml` e `src/`: entrada e fontes Java usados pelo fluxo de APK.
- `main.py`: demonstração de janela GLFW/OpenGL (requer `glfw` e PyOpenGL).
- `mundo.py`: protótipo de mundo em blocos feito com Tkinter; no Android, o script tenta iniciar o Termux:X11 no display `:1`.
- `.github/workflows/build.yml`: fluxo de compilação e empacotamento do APK.

## APK

O workflow roda em pushes e também pode ser iniciado manualmente. Usa Java 17 e Android API 34/build-tools 34.0.0, e publica o artefato `minecraft2-apk` (arquivo `build/minecraft2.apk`). Os scripts Python não fazem parte desse APK. Instruções de compilação local não estão definidas no repositório.
