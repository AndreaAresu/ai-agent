# Toy AI Agent

This is a toy implementation of an AI agent that can interact with a file system and execute Python code. It uses the Gemini 2.5 Flash model to reason and perform actions.

**⚠️ WARNING: This is a toy version for demonstration purposes only. It is not intended for production usage. Do not use this as-is in a production environment.**

## Features

The agent enables the following capabilities through function calling:
- **List Files**: Explore the directory structure.
- **Read Files**: Retrieve the content of files.
- **Write Files**: Create or overwrite files.
- **Run Python**: Execute Python scripts.

## Project Structure

```
.
├── call_function.py         # Handles function dispatching and tool definitions
├── config.py                # Configuration settings
├── functions/               # Implementation of the agent's tools
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
├── main.py                  # Entry point for the agent
├── prompts.py               # System prompts for the LLM
├── pyproject.toml           # Project dependencies and configuration
├── test_*.py                # Unit tests for tool functionality
```

## Setup

1.  Clone the repository.
2.  Install dependencies (e.g., using `uv` or `pip`).
3.  Set up your environment variables:
    *   `GEMINI_API_KEY`: Your Google Gemini API key.

## Usage

To run the agent, execute `main.py` with a prompt:

```bash
python main.py "Your prompt here"
```

Example:

```bash
python main.py "List the files in the current directory"
```

## Note

The agent is currently configured to operate within a specific working directory (see `call_function.py`). Ensure you review the code and understand the security implications before running it.
