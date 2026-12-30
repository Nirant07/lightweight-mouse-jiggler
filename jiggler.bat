@echo off
title Mouse Jiggler (Running)

set "INTERVAL=%~1"
if "%INTERVAL%"=="" set "INTERVAL=10"

echo Starting F15 keep-awake (every %INTERVAL%s)... Press Ctrl+C to stop.
echo.

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$ws = New-Object -ComObject WScript.Shell; while($true) { $t = Get-Date -Format 'HH:mm:ss'; $ws.SendKeys('{F15}'); Write-Host \"[$t] Sent F15 keep-awake signal\"; Start-Sleep -Seconds %INTERVAL% }"

pause