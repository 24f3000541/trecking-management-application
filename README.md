# TrekMate

TrekMate is a web-based trekking management application for organising treks, handling bookings, and coordinating the people involved in each trip. It provides separate interfaces for administrators, trek staff, and registered users, with a Flask API powering the Vue.js frontend.

## Features

### User
- Create an account and sign in securely.
- Browse available treks, view trek details, and search using trek information.
- Book treks and view current and previous bookings.
- Cancel eligible bookings and manage profile details.
- Change account password and request a booking-history export by email.

### Staff
- View a dashboard of assigned treks and participant information.
- Manage assigned trek availability and trek status.
- View participants and booking details for managed treks.
- Update staff profile information.

### Administrator
- View an overview of users, staff, treks, and bookings.
- Create, update, and remove trek listings.
- Manage staff and user accounts.
- Assign staff to treks, with schedule checks during assignment.
- Review bookings and view yearly activity reports.

### Background tasks
- Send reminders to users with a booking for a trek starting the following day.
- Email a monthly activity summary to the administrator.
- Generate a CSV export of a user's booking history and send it by email.

Celery Beat schedules the daily reminder for 8:00 AM and the monthly report for 9:00 AM on the first day of the month. The schedules use the `Asia/Kolkata` timezone.

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | Vue 3, Vue Router, Vite, Axios, Bootstrap 5, Bootstrap Icons, Chart.js |
| Backend | Python, Flask, Flask-CORS, Flask-JWT-Extended, Flask-SQLAlchemy, Flask-Mail |
| Database | SQLite, SQLAlchemy |
| Cache and task queue | Redis, Celery, Celery Beat |
| Local email testing | Mailpit (SMTP capture) |

## Project structure

```text
Trekking_Management_24f3000541/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── seedd_demo_data.py
│   ├── application/
│   │   ├── config.py
│   │   ├── controllers.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── celery_app.py
│   │   └── tasks.py
│   └── instance/
│       └── trekmate.db
└── frontend/
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── components/
        ├── layouts/
        ├── pages/
        ├── router/
        └── services/
```

## Requirements

Install the following before starting the application:

- Python 3.13 (or a compatible Python version supported by the packages in `backend/requirements.txt`).
- Node.js matching the frontend requirement: `^22.18.0` or `>=24.12.0`.
- npm.
- Redis.
- Mailpit, if you want to test email-based tasks locally.

The commands below use macOS with Homebrew for Redis. On other operating systems, install and start Redis using the instructions for that platform.

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Trekking_Management_24f3000541
```

Replace `<your-repository-url>` with the URL of your Git repository.

### 2. Start Redis

Install Redis on macOS if it is not already installed:

```bash
brew install redis
```

Start it as a background service:

```bash
brew services start redis
```

Check that Redis is responding:

```bash
redis-cli ping
```

The expected response is:

```text
PONG
```

TrekMate uses separate Redis databases for caching, the Celery broker, and Celery task results:

| Purpose | Redis database |
|---|---:|
| Application cache | 1 |
| Celery broker | 2 |
| Celery result backend | 3 |

### 3. Set up the backend

Open a terminal in the project root and run:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the Flask API:

```bash
python app.py
```

The backend runs at `http://localhost:5001`. The SQLite database is stored at `backend/instance/trekmate.db`; the application creates the database tables when it starts if they do not already exist.

### 4. Set up the frontend

Open another terminal:

```bash
cd frontend
npm ci
npm run dev
```

Vite prints the local frontend URL when the development server starts. The default is `http://localhost:5173`.

The frontend Axios client is currently configured to send API requests to `http://localhost:5001`.

### 5. Start the email testing server

Email tasks use an SMTP server at `localhost:1025`. For local development on macOS, install Mailpit and run it in a separate terminal:

```bash
brew install mailpit
mailpit
```

Open `http://localhost:8025` to view captured emails. Mailpit captures messages locally; it does not deliver them to real recipients. If Mailpit is not running, tasks that send email will fail to connect to the SMTP server.

### 6. Start the Celery worker

Open a new terminal at the project root. The following commands enter the `backend` directory and activate its virtual environment:

```bash
cd backend
source .venv/bin/activate
python -m celery -A application.celery_app:celery worker --loglevel=info --pool=solo
```

The `--pool=solo` option is suitable for local development on macOS.

### 7. Start Celery Beat

Open one more terminal at the project root. Celery Beat must run separately from the worker:

```bash
cd backend
source .venv/bin/activate
python -m celery -A application.celery_app:celery beat --loglevel=info
```

Keep the Redis service, Flask server, Vite server, Mailpit (when testing email), Celery worker, and Celery Beat running while using the corresponding features.

## Local URLs

| Service | URL |
|---|---|
| Vue frontend | http://localhost:5173 |
| Flask API | http://localhost:5001 |
| Mailpit inbox | http://localhost:8025 |
| Mailpit SMTP | `localhost:1025` |

## Demo data

The backend creates an initial administrator account when the database does not already contain one. For a fresh local database, the current bootstrap login is:

- Email: `admin@trekmate.com`
- Password: `admin123`

These credentials are for local development only. Change them in `backend/app.py` before sharing or deploying the application.

To populate the database with sample users, staff, and treks, run the seed script from the `backend` directory:

```bash
source .venv/bin/activate
python seedd_demo_data.py
```

Run the seed script only against a development database. It creates or updates 30 demo user accounts, 5 demo staff accounts, and 7 sample treks. The script currently assigns the shared demo password `12345` to those sample accounts.

## Authentication and application notes

- Login returns a JWT access token. The frontend stores the token in browser `localStorage` and attaches it to API requests as a Bearer token.
- Backend routes use role checks for administrator, staff, and user access.
- The available-treks endpoint uses Redis caching with a five-minute expiry.
- Booking-history exports and scheduled email tasks are processed asynchronously by Celery.
- The current application records a booking's payment status, but does not include a payment-gateway integration.

## Development commands

Run these from the relevant folder.

**Frontend production build**

```bash
cd frontend
npm run build
```

**Frontend lint**

```bash
cd frontend
npm run lint
```

## Configuration and deployment

The checked-in configuration is intended for local development. Before deploying or exposing the application publicly:

- Replace the Flask and JWT secret keys in `backend/application/config.py` with secure, private values.
- Change the initial administrator credentials in `backend/app.py`.
- Restrict CORS to the frontend origin instead of allowing all origins.
- Disable Flask debug mode.
- Configure an actual SMTP provider if emails must reach real users.
- Use an appropriate production database and deployment setup rather than relying on the local SQLite development database.
- Do not commit virtual environments, `node_modules`, private credentials, or local data that should not be shared.

## License

No license has been specified for this project yet. Add a `LICENSE` file before distributing or reusing the project under specific license terms.
