import asyncio
import os
import subprocess
import tempfile
from mcp.server.fastmcp import FastMCP

# Attempt to find GIMP paths
POSSIBLE_GIMP_PATHS = [
    r"C:\Program Files\GIMP 2\bin\gimp-console-2.10.exe",
    r"C:\Program Files\GIMP 3\bin\gimp-console-3.0.exe",  # If exists
    r"C:\Program Files (x86)\GIMP 2\bin\gimp-console-2.10.exe"
]

GIMP_Executable = os.environ.get("GIMP_PATH")
if not GIMP_Executable:
    for path in POSSIBLE_GIMP_PATHS:
        if os.path.exists(path):
            GIMP_Executable = path
            break

mcp = FastMCP("GIMP MCP")

@mcp.tool()
def get_gimp_path() -> str:
    """Returns the configured GIMP executable path."""
    if not GIMP_Executable:
        return "GIMP executable not found in standard locations. Please set GIMP_PATH environment variable."
    return GIMP_Executable

@mcp.tool()
def run_gimp_script_fu(script_code: str, batch_mode: bool = True) -> str:
    """
    Execute a Script-Fu (Scheme) command in GIMP.
    
    Args:
        script_code: The Scheme code to execute.
        batch_mode: If True, uses batch mode (no GUI).
    """
    if not GIMP_Executable or not os.path.exists(GIMP_Executable):
        return "Error: GIMP executable not found."

    # Construct command
    # Warning: Script-Fu execution via command line can be tricky due to escaping.
    # The safest way is to pass '-b' with the code.
    
    cmd = [
        GIMP_Executable,
        "-i" if batch_mode else "", # No interface
        "-b", script_code,
        "-b", "(gimp-quit 0)"
    ]
    
    try:
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        return f"Exit Code: {process.returncode}\n\nOutput: {process.stdout}\nErrors: {process.stderr}"
    except Exception as e:
        return f"Error executing GIMP: {str(e)}"

# Note: Python-Fu support varies greatly by GIMP version.
# For GIMP 2.10, python2 is used. For GIMP 3, python3 is used (GObject Introspection).
# This tool assumes standard Python-Fu availability.

@mcp.tool()
def run_gimp_python_expression(expr: str) -> str:
    """
    Run Python code in GIMP's python-fu environment.
    Note: This might require proper setup of GIMP's python environment.
    """
    if not GIMP_Executable or not os.path.exists(GIMP_Executable):
        return "GIMP executable not found."

    # For GIMP 2.10, typically: gimp-console --batch-interpreter python-fu-eval -b "<code>" -b "pdb.gimp_quit(1)"
    cmd = [
        GIMP_Executable,
        "-i",
        "--batch-interpreter", "python-fu-eval",
        "-b", expr,
        "-b", "pdb.gimp_quit(1)"
    ]
    
    try:
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        return f"Python Exec Output:\n{process.stdout}\n{process.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
