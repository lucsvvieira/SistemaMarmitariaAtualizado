@echo off
echo ========================================
echo    INSTALADOR SISTEMA MARMITARIA
echo ========================================
echo.

echo Verificando se o Python esta instalado...
python --version >nul 2>&1
if errorlevel 1 (
    py --version >nul 2>&1
    if errorlevel 1 (
        echo ERRO: Python nao encontrado!
        echo.
        echo Por favor, instale o Python 3.7+ em:
        echo https://www.python.org/downloads/
        echo.
        echo IMPORTANTE: Marque a opcao "Add Python to PATH"
        echo.
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=py
    )
) else (
    set PYTHON_CMD=python
)

echo Python encontrado! Continuando...
echo.

echo Instalando dependencias do sistema...
echo Tentando metodo 1: pip install
pip install -r requirements_web.txt
if errorlevel 1 (
    echo Tentando metodo 2: python -m pip install
    python -m pip install -r requirements_web.txt
    if errorlevel 1 (
        echo Tentando metodo 3: py -m pip install
        py -m pip install -r requirements_web.txt
        if errorlevel 1 (
            echo ERRO: Falha ao instalar dependencias!
            echo.
            echo Tente executar manualmente:
            echo pip install -r requirements_web.txt
            echo.
            pause
            exit /b 1
        )
    )
)

echo.
echo ========================================
echo    INSTALACAO CONCLUIDA COM SUCESSO!
echo ========================================
echo.
echo Para executar o sistema:
echo 1. Execute: python app.py
echo 2. Abra o navegador em: http://localhost:5000
echo.
echo Pressione qualquer tecla para executar o sistema agora...
pause >nul

echo.
echo Iniciando o Sistema Marmitaria...
echo.
echo IMPORTANTE: Mantenha esta janela aberta!
echo Para parar o sistema, pressione Ctrl+C
echo.
python app.py

pause 