(Minimal AI Agent demo)

Setup
-----

1) Create a virtualenv and install requirements:

	python3 -m venv .venv
	source .venv/bin/activate
	pip install -r requirements.txt

2) Optional: Add environment variables. Copy `.env.example` to `.env` or set env vars in your shell.

	cp .env.example .env
	# edit .env and fill values, or set vars directly:
	export GOOGLE_PLACES_API_KEY="YOUR_KEY"

Run locally
---

Streamlit (local):

	streamlit run app.py

Run with Docker
--------------

Build image:

	docker build -t ai-agent-demo .

Run container (map port 8501):

	docker run --rm -p 8501:8501 --env-file .env ai-agent-demo

Deploy to Heroku (example)
---------------------------

1) Create a Heroku app and set buildpack (or use container-based deploy)
2) Add the environment variables in the Heroku dashboard.
3) Push your repository and release. A `Procfile` is included for Heroku.

Notes
-----
- The project supports optional integrations (Google Places, Google Calendar, Amadeus) which require API keys and setup. See `.env.example` for variables to set.
- Without API keys the app runs in demo/simulated mode using local mock data.
- Do not commit real API keys to the repository. Use environment variables or secret stores.

Files added to help sharing
-------------------------
- `Dockerfile` — build a Docker image for the app.
- `.dockerignore` — files to ignore when building the image.
- `.env.example` — sample environment variables for optional integrations.
- `Procfile` — helpful for Heroku deployments.

If you want, I can also:
- Add GitHub Actions workflow that builds the Docker image and runs tests on push.
- Add a small script to export bookings to CSV or to persist them to a lightweight database.
(Minimal AI Agent demo)

Setup
-----

1) Create a virtualenv and install requirements:

	python3 -m venv .venv
	source .venv/bin/activate
	pip install -r requirements.txt

2) Optional: Amadeus (flight search)

	- Sign up for Amadeus for Developers and get client ID & secret.
	- Set env vars:

	  export AMADEUS_CLIENT_ID="your_amadeus_id"
	  export AMADEUS_CLIENT_SECRET="your_amadeus_secret"

	- The code will attempt to call Amadeus if these vars are set and the `amadeus` package is installed.

3) Optional: Google Calendar service account (doctor appointments)

	- Create a Google Cloud service account, grant it Calendar scope, and download the JSON key file.
	- Share the target calendar with the service account's email address.
	- Set env vars:

	  export GOOGLE_SERVICE_ACCOUNT_FILE="/path/to/service-account.json"
	  export GOOGLE_CALENDAR_ID="your_calendar_id_or_email"

	- When these are set the agent will create calendar events for doctor bookings.

Run
---

	streamlit run app.py

Notes
-----
- Real flight ticketing/payments are complex — this project provides search scaffolding via Amadeus and simulated booking confirmations. Completing a booking usually requires payment through the airline or an OTA.
- For doctors, the preferred real integration here is Google Calendar using a service account (no interactive OAuth). If you prefer OAuth desktop flow, we can add that instead.
