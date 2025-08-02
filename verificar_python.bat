@echo off
echo ========================================
echo    VERIFICADOR DE PYTHON
echo ========================================
echo.

echo Verificando instalacoes do Python...
echo.

echo 1. Testando comando 'python':
python --version
if errorlevel 1 (
    echo ❌ Comando 'python' nao encontrado
) else (
    echo ✅ Comando 'python' funcionando
)

echo.
echo 2. Testando comando 'py':
py --version
if errorlevel 1 (
    echo ❌ Comando 'py' nao encontrado
) else (
    echo ✅ Comando 'py' funcionando
)

echo.
echo 3. Testando comando 'pip':
pip --version
if errorlevel 1 (
    echo ❌ Comando 'pip' nao encontrado
) else (
    echo ✅ Comando 'pip' funcionando
)

echo.
echo 4. Testando 'python -m pip':
python -m pip --version
if errorlevel 1 (
    echo ❌ 'python -m pip' nao encontrado
) else (
    echo ✅ 'python -m pip' funcionando
)

echo.
echo 5. Testando 'py -m pip':
py -m pip --version
if errorlevel 1 (
    echo ❌ 'py -m pip' nao encontrado
) else (
    echo ✅ 'py -m pip' funcionando
)

echo.
echo ========================================
echo    RESULTADO DA VERIFICACAO
echo ========================================
echo.

echo Se todos os comandos falharam, voce precisa:
echo 1. Instalar o Python: https://www.python.org/downloads/
echo 2. Marcar "Add Python to PATH" durante a instalacao
echo 3. Reiniciar o computador
echo 4. Executar este verificador novamente
echo.

pause 