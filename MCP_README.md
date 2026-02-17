# MatheMon MCP Servers

This repository contains Model Context Protocol (MCP) servers for automating creative tools.

## Included Servers

1.  **Blender MCP Server** (`blender-mcp-server/`)
    - Automates Blender 3.6+ (tested with 5.0 path).
    - Capabilities: Run arbitrary Python scripts, render frames.
    - Configuration: Set `BLENDER_PATH` env var if not in standard location.

2.  **GIMP MCP Server** (`gimp-mcp-server/`)
    - Automates GIMP (2.10 or 3.0).
    - Capabilities: Run Script-Fu (Scheme) and Python-Fu commands.
    - Configuration: Set `GIMP_PATH` env var if not in standard location.

3.  **ComfyUI MCP Server** (`comfyui-mcp-server/`)
    - Automates ComfyUI workflows.
    - See its own README for details.

## Installation

1.  **Run Setup Script**
    ```powershell
    .\setup_mcp.ps1
    ```
    This creates a `.venv` and installs the required `mcp` package.

## Usage

### Running Servers
Activate the environment first:
```powershell
.\.venv\Scripts\Activate
```

**Blender:**
```powershell
python blender-mcp-server/server.py
```

**GIMP:**
```powershell
python gimp-mcp-server/server.py
```

### Configure Claude Desktop / MCP Client
Add these to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "blender": {
      "command": "python",
      "args": ["c:/Users/intel/Documents/git/MatheMon/blender-mcp-server/server.py"]
    },
    "gimp": {
      "command": "python",
      "args": ["c:/Users/intel/Documents/git/MatheMon/gimp-mcp-server/server.py"]
    }
  }
}
```
*Note: Depending on your environment, you might need to use the full path to the python executable in the .venv.*

## Troubleshooting
- If Blender/GIMP is not found, set `BLENDER_PATH` or `GIMP_PATH` in your environment variables.
