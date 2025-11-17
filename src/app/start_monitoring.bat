@echo off
echo.
echo ========================================
echo   SISTEMA DE MONITORAMENTO DE TAREFAS
echo ========================================
echo.
echo Escolha uma opcao:
echo.
echo 1. Iniciar API (background)
echo 2. Monitor de tarefas (tempo real)
echo 3. Listar todas as tarefas
echo 4. Recuperar resultados
echo 5. Status rapido
echo 6. Limpar tarefas concluidas
echo 0. Sair
echo.

:menu
set /p choice="Digite sua opcao: "

if "%choice%"=="1" (
    echo Iniciando API em background...
    start "API" cmd /c "python main.py"
    echo API iniciada! Acesse http://localhost:8000/docs
    pause
    goto menu
)

if "%choice%"=="2" (
    echo Iniciando monitor de tarefas...
    python task_monitor.py monitor
    goto menu
)

if "%choice%"=="3" (
    echo Listando todas as tarefas...
    python recover_results.py list
    pause
    goto menu
)

if "%choice%"=="4" (
    echo Digite o ID da tarefa para recuperar resultados:
    set /p task_id="Task ID: "
    python recover_results.py save %task_id%
    pause
    goto menu
)

if "%choice%"=="5" (
    echo Status rapido das tarefas...
    python task_monitor.py status
    pause
    goto menu
)

if "%choice%"=="6" (
    echo Limpando tarefas concluidas...
    python task_monitor.py cleanup
    pause
    goto menu
)

if "%choice%"=="0" (
    echo Saindo...
    exit /b 0
)

echo Opcao invalida!
goto menu