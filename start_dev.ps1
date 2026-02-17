# Start Development Environment for MatheMon
# This script sets up the environment and starts necessary services

Write-Host "=== MatheMon - Development Environment Startup ===" -ForegroundColor Cyan
Write-Host ""

$comfyuiPath = "C:\ComfyUI"
$runBat = Join-Path $comfyuiPath "run_nvidia_gpu.bat"
$comfyPort = 8188

# --- 0. Python Environment Setup ------------------------------------------------
Write-Host "0. Checking Python Environment..." -ForegroundColor Green

$venvPath = Join-Path $PWD ".venv"
$venvPython = Join-Path $venvPath "Scripts/python.exe"

if (-not (Test-Path $venvPath)) {
    Write-Host "   Creating virtual environment..." -ForegroundColor Gray
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Error "Failed to create virtual environment"
        exit 1
    }
}

if (-not (Test-Path $venvPython)) {
    Write-Host "   ERROR: Virtual environment python not found at $venvPython" -ForegroundColor Red
    exit 1
}

Write-Host "   Installing/Updating dependencies..." -ForegroundColor Gray
# Install generic MCP dependencies
& $venvPython -m pip install mcp websockets requests -q

# Install Blender/GIMP MCP dependencies
if (Test-Path "blender-mcp-server\requirements.txt") {
    & $venvPython -m pip install -r blender-mcp-server\requirements.txt -q
}
if (Test-Path "gimp-mcp-server\requirements.txt") {
    & $venvPython -m pip install -r gimp-mcp-server\requirements.txt -q
}

Write-Host "   Environment ready." -ForegroundColor Gray
Write-Host ""

# --- 1. ComfyUI Startup ---------------------------------------------------------
Write-Host "1. Starting ComfyUI..." -ForegroundColor Green

if (Test-Path $runBat) {
    # Check if ComfyUI is listening on port 8188
    $comfyRunning = $null
    try {
        $comfyRunning = Test-NetConnection -ComputerName 'localhost' -Port $comfyPort -InformationLevel Quiet
    } catch {
        # Ignore errors
    }

    if ($comfyRunning) {
        Write-Host "   ComfyUI is already running on port $comfyPort." -ForegroundColor Gray
    } else {
        Write-Host "   Launching ComfyUI..." -ForegroundColor Gray
        # Launch in a new minimized window
        Start-Process -FilePath cmd.exe -ArgumentList @('/c', $runBat) -WorkingDirectory $comfyuiPath -WindowStyle Minimized
        
        Write-Host "   Waiting for ComfyUI to become available..." -NoNewline
        $tries = 0
        while (-not (Test-NetConnection -ComputerName 'localhost' -Port $comfyPort -InformationLevel Quiet) -and $tries -lt 60) {
            Start-Sleep -Seconds 1
            Write-Host "." -NoNewline
            $tries++
        }
        Write-Host ""
        if ($tries -ge 60) {
            Write-Host "WARNING: ComfyUI did not respond within 60s." -ForegroundColor Yellow
        } else {
            Write-Host "   ComfyUI is ready." -ForegroundColor Gray
        }
    }
} else {
    Write-Host "   ComfyUI launcher not found at $runBat - skipping." -ForegroundColor Yellow
}

# --- 2. ComfyUI MCP Bridge Startup ----------------------------------------------
Write-Host ""
Write-Host "2. Starting ComfyUI MCP Server (Bridge)..." -ForegroundColor Green

$mcpBridgePath = Join-Path $PWD "comfyui-mcp-server"
$bridgeScriptPath = Join-Path $mcpBridgePath "server.py"

if (Test-Path $bridgeScriptPath) {
    
    # Launch the MCP server via venv python
    $mcpCommand = "Set-Location -Path '$mcpBridgePath'; & '$venvPython' 'server.py'"
    
    # Check if port 9200 is already in use
    $port9200 = Get-NetTCPConnection -LocalPort 9200 -ErrorAction SilentlyContinue

    if ($port9200) {
        Write-Host "   Port 9200 is in use. Assuming MCP server is already running." -ForegroundColor Yellow
    } else {
        Write-Host "   Launching MCP Server on port 9200..." -ForegroundColor Gray
        Start-Process -FilePath pwsh -ArgumentList @("-NoExit", "-Command", $mcpCommand)
        Write-Host "   MCP Server started in new window." -ForegroundColor Gray
    }

} else {
    Write-Host "   ERROR: MCP server script not found at $bridgeScriptPath" -ForegroundColor Red
}

Write-Host ""
Write-Host "=== Setup Complete ===" -ForegroundColor Cyan
Write-Host "Note: Blender and GIMP MCP servers are configured to run via Claude Desktop (stdio)." -ForegroundColor Gray
