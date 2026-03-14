import os
from pathlib import Path
from .base import Tool


class FileTool(Tool):
    name = "file"
    description = "Reads and analyzes files from the filesystem"

    def run(self, input: dict) -> str:
        file_path = input.get("file_path")
        if not file_path:
            return "No file path provided."

        try:
            path = Path(file_path)
            if not path.exists():
                return f"File not found: {file_path}"

            if not path.is_file():
                return f"Path is not a file: {file_path}"

            # Read file content
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Basic analysis
            lines = content.split('\n')
            analysis = f"""
File: {file_path}
Size: {len(content)} characters
Lines: {len(lines)}

Content preview (first 500 chars):
{content[:500]}{'...' if len(content) > 500 else ''}
"""

            return analysis.strip()

        except Exception as e:
            return f"Error reading file: {str(e)}"
