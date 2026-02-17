import asyncio
import os
import subprocess
import tempfile
from mcp.server.fastmcp import FastMCP

# Configuration
# Attempt to find Blender executable
POSSIBLE_BLENDER_PATHS = [
    r"C:\Program Files\Blender Foundation\Blender 5.0\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender 4.3\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender 4.1\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender 4.0\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender 3.6\blender.exe",
]

BLENDER_Executable = os.environ.get("BLENDER_PATH")
if not BLENDER_Executable:
    for path in POSSIBLE_BLENDER_PATHS:
        if os.path.exists(path):
            BLENDER_Executable = path
            break

mcp = FastMCP("Blender MCP")

@mcp.tool()
def get_blender_path() -> str:
    """Returns the configured Blender executable path."""
    if not BLENDER_Executable:
        return "Blender executable not found in standard locations. Please set BLENDER_PATH environment variable."
    return BLENDER_Executable

@mcp.tool()
def run_blender_script(script_code: str, background: bool = True) -> str:
    """
    Execute a Python script in Blender.
    
    Args:
        script_code: The Python code to run inside Blender.
        background: If True (default), runs in background mode (headless).
    """
    if not BLENDER_Executable or not os.path.exists(BLENDER_Executable):
        return "Error: Blender executable not found."

    # Create a temporary file for the script
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as tmp:
        tmp.write(script_code)
        tmp_path = tmp.name

    try:
        cmd = [BLENDER_Executable]
        if background:
            cmd.append("--background")
        cmd.extend(["--python", tmp_path])
        
        # Run Blender
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )
        
        stdout = process.stdout
        stderr = process.stderr
        
        result = f"Exit Code: {process.returncode}\n\nSTDOUT:\n{stdout}\n\nSTDERR:\n{stderr}"
        return result

    except Exception as e:
        return f"Error executing Blender: {str(e)}"
    finally:
        # Cleanup temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

@mcp.tool()
def render_frame(blend_file: str, output_path: str, frame: int = 1) -> str:
    """
    Render a specific frame from a .blend file.
    """
    if not BLENDER_Executable or not os.path.exists(BLENDER_Executable):
        return "Error: Blender executable not found."
        
    cmd = [
        BLENDER_Executable,
        "--background",
        blend_file,
        "--render-output", output_path,
        "--render-frame", str(frame)
    ]
    
    try:
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        return f"Render completed.\nOutput: {process.stdout}\nErrors: {process.stderr}"
    except Exception as e:
        return f"Error rendering: {str(e)}"

if __name__ == "__main__":
    mcp.run()
