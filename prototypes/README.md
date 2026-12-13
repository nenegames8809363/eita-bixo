# Protótipos Python

Os códigos completos dos três protótipos estão nesta pasta: `main.py` (GLFW/OpenGL), `mundo.py` (Tkinter/Termux:X11) e `debug.py` (diagnóstico GLFW). Para manter compatibilidade com comandos e links existentes, os arquivos homônimos na raiz continuam como launchers e encaminham a execução para os códigos daqui. Estes scripts são independentes do workflow de APK em `.github/workflows/build.yml`.

## Download avulso

Os launchers da raiz (`main.py`, `mundo.py`, `debug.py`) precisam da pasta `prototypes/` ao lado, como no checkout/ZIP do repositório. Um download Raw isolado de um launcher da raiz falha porque o código de destino não vem junto. Para baixar um único script, use o arquivo correspondente nesta pasta (`prototypes/main.py`, `prototypes/mundo.py` ou `prototypes/debug.py`); o script ainda precisa das dependências e do ambiente descritos no código.
