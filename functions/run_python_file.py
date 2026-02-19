import os 
import sys
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory, file_path))
        valid_target_file = os.path.commonpath([working_directory, target_file]) == working_directory

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file): 
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith('.py'): 
            return f'Error: "{file_path}" is not a Python file'
        
        command = [sys.executable, target_file]
        if args: command.extend(args)
        flag = subprocess.run(command, cwd= working_directory, capture_output=True, text=True, timeout=30)
        if flag.returncode != 0: return f'Process exited with code {flag.returncode}'
        if not flag.stdout and not flag.stderr: return "No output produced"
        else: 
            text = ''
            if flag.stdout: text += f'STDOUT: {flag.stdout}'
            if flag.stderr: text += f'STDERR: {flag.stderr}'
            return text
            
    except Exception as e:
        return f"Error: executing Python file: {e}"