@echo off
echo ========================================
echo    SISTEMA MARMITARIA
echo ========================================
echo.

echo Verificando se o Python esta instalado...
python --version >nul 2>&1
if errorlevel 1 (
    py --version >nul 2>&1
    if errorlevel 1 (
        echo ERRO: Python nao encontrado!
        echo.
        echo Por favor, instale o Python primeiro:
        echo 1. Vá para: https://www.python.org/downloads/
        echo 2. Baixe a versao mais recente
        echo 3. Durante a instalacao, MARQUE "Add Python to PATH"
        echo 4. Depois execute: instalar_sistema.bat
        echo.
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=py
    )
) else (
    set PYTHON_CMD=python
)

echo Python encontrado! Iniciando o sistema...
echo.
echo IMPORTANTE: 
echo - Mantenha esta janela aberta
echo - Para parar o sistema, pressione Ctrl+C
echo - Acesse: http://localhost:5000
echo.
%PYTHON_CMD% app.py
pause 