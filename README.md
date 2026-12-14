# OllamaMesh Python Client

This computer does not need Ollama or a GPU. It calls your Render gateway.

## Windows setup

Open PowerShell in this folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:OLLAMAMESH_API_KEY = "YOUR_API_KEY"
$env:OLLAMAMESH_URL = "https://ollamamesh.onrender.com"
python client.py
```

Choose a model number and chat. Type `/switch` to change model or `/exit` to quit.

Keep your API key private. Do not commit it to GitHub.
