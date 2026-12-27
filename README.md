# Test Case Generator

Generate test cases for a source file and save them as a reviewable test-plan document.

## Setup
Requires Python 3.10+. Local AI defaults to Ollama.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen2.5-coder:7b
```

Set optional provider variables:
```powershell
$env:AI_BASE_URL="http://localhost:11434/v1"
$env:AI_MODEL="qwen2.5-coder:7b"
$env:AI_API_KEY="ollama"
```
Run `python main.py --help` for usage. No paid API key is required with Ollama.

## License
MIT
