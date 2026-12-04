# College Event Management AI
Local Qwen AI planner with Flask, Supabase, HTML/CSS/JS.

## Windows setup
Install Python, Ollama and Git. Open this folder in VS Code.
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull qwen2.5:1.5b
Copy-Item .env.example .env
```
Fill .env with your authorized Supabase URL and publishable key. Enable anonymous sign-ins and execute schema.sql in SQL Editor. Existing unrelated tables are untouched. Start Ollama, then `python app.py`. Open http://127.0.0.1:5002.

## API testing
GET /api/ai-status; POST /api/guest with empty JSON object; use returned token as Bearer token for POST /api/generate (body below), GET /api/history, GET /api/saved, GET /api/tracking.
```json
{
  "settings": {
    "name": "Tech Fest",
    "category": "Workshop",
    "date": "2027-01-20",
    "venue": "Auditorium",
    "budget": 10000
  }
}
```
Do not share tokens or .env. Verify generated records in Supabase. Guest history is tied to browser storage; clearing it can lose access. If session expires reload page. AI output is advisory; verify dates, budgets and study hours manually. Registrations are private organizer records, not a public registration portal. Regeneration requests different titles but cannot guarantee uniqueness. Longer plans may take minutes. No live AI or database test performed in packaging environment.

## GitHub
Check git status and ensure .env is ignored. Commit and push to your authorized repository; do not force push existing history.
