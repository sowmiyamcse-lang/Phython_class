# Ollama Setup on Windows (PowerShell)

## Objective
Install Ollama on Windows, download the `llama3.2` open-weight LLM, and test both CLI interaction and the local REST API (`http://localhost:11434`).

## Steps
1. Download and install Ollama from [https://ollama.com/download](https://ollama.com/download).
2. Open Windows PowerShell and run the commands listed in `commands.txt`.
3. Optionally capture your terminal session output in UTF-8 using:
   ```powershell
   Start-Transcript -Path .\ollama_terminal_log.txt
   # run verification and prompt commands
   Stop-Transcript
   ```
