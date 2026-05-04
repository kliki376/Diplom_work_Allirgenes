# Static Frontend Demo

Local demo UI for the FastAPI backend. It is intentionally static: no npm install, no build step, and no framework lock-in.

`http://localhost:8080` is only a local address on the developer machine. It is not a production URL for real users.

## Run

Open `frontend/index.html` in a browser.

Default backend URL:

```text
http://localhost:8000
```

The page can:

- check `/health`;
- switch UI language between English and Russian;
- show a first-load registration modal with name, login, password field, notification email, and allergen selection;
- create and load users;
- save allergen and diet profile data;
- call `/api/search` and `/api/recommendations`;
- display safety warnings and suggestions;
- create a mock order through `/api/webhooks/tilda/order`;
- show search history.

The notification email is currently stored only as profile metadata. Real notification delivery is a future integration task.

The password field is present for UX flow only. The current backend does not implement authentication yet, so the frontend does not send or store the password.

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
