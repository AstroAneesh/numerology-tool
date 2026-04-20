# Numerology Calculator

A simple Flask web app that calculates the Life Path Number from a user's date of birth and a Chaldean Name Number from the user's full name.

## Features

- Full name and date of birth input
- Life Path Number calculation
- Chaldean Name Number calculation
- Short interpretations for each result
- Simple mobile-friendly UI

## Project Structure

- `app.py` - Flask routes and form handling
- `numerology.py` - Life Path and Chaldean numerology logic
- `interpretations.py` - Interpretation text for each number
- `templates/index.html` - App template
- `static/style.css` - Styling

## Run Locally

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the Flask app:

```bash
python3 app.py
```

4. Open your browser at:

```text
http://127.0.0.1:5000
```

## Deploy On Render

1. Push this project to a GitHub repository.

2. In Render, create a new `Web Service` and connect that GitHub repo.

3. Use these settings:

```text
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

4. After deployment, Render will give you a public `onrender.com` URL.

5. If you want to connect it to your website, point a subdomain like `numerology.astroaneesh.com` to Render and add that link to your Hostinger site.
