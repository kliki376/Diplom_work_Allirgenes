# Static Frontend Demo

Test UI for the FastAPI backend. It is intentionally static: no npm install, no build step, and no framework lock-in.

## Run

Open `frontend/index.html` in a browser.

Default backend URL:

```text
http://localhost:8000
```

The page can:

- check `/health`;
- switch UI language between English and Russian;
- create and load users;
- save allergen and diet profile data;
- call `/api/search` and `/api/recommendations`;
- display safety warnings and suggestions;
- create a mock order through `/api/webhooks/tilda/order`;
- show search history.

## Demo Data

The default screen assumes the seeded user:

```text
demo@example.com
```

If `user_id=1` does not exist, create a user from the sidebar or run:

```powershell
cd backend
$env:PYTHONPATH="."
python scripts/seed_data.py
```
