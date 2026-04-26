# Todo Site

A simple and robust Todo list application built with Django 6.0 and Python 3.13, optimized for easy deployment on Railway.

## Key Features

- **Task Management**: Create, view, update, and delete tasks.
- **Tagging System**: Organize tasks using custom tags.
- **Mobile First**: Clean and responsive UI using Vanilla CSS.
- **Production Ready**: Pre-configured for Railway with Gunicorn and WhiteNoise.
- **Modern Tooling**: Powered by `uv` for lightning-fast dependency management.

## Tech Stack

- **Language**: Python 3.13+
- **Framework**: Django 6.0.4
- **Database**: SQLite (Development) / PostgreSQL (Production ready)
- **Package Manager**: [uv](https://github.com/astral-sh/uv)
- **Static Files**: WhiteNoise
- **WSGI Server**: Gunicorn
- **Deployment**: Railway

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed on your machine.
- Python 3.13 (managed by uv).

## Getting Started

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd todo-site
```

### 2. Install Dependencies

Using `uv`, all dependencies and the virtual environment are managed automatically:

```bash
uv sync
```

### 3. Environment Setup

The application uses environment variables for production settings. For local development, it defaults to safe values.

You can create a `.env` file (optional for local):

```env
DEBUG=True
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost 127.0.0.1
```

### 4. Database Setup

Run migrations to create the database schema:

```bash
uv run manage.py migrate
```

### 5. Create a Superuser (Optional)

To access the Django Admin:

```bash
uv run manage.py createsuperuser
```

### 6. Start Development Server

```bash
uv run manage.py runserver
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

## Architecture

### Directory Structure

```
├── todo/                # Main application logic
│   ├── models.py        # Task and Tag models
│   ├── views.py         # CRUD logic for Tasks and Tags
│   ├── urls.py          # App-specific routing
│   └── templates/       # HTML templates (task/tag lists and forms)
├── todolist/            # Project configuration
│   ├── settings.py      # Production-ready Django settings
│   ├── wsgi.py          # WSGI entry point
│   └── urls.py          # Root URL configuration
├── static/              # Static assets (CSS, JS, Images)
├── pyproject.toml       # Project metadata and dependencies
├── uv.lock              # Deterministic lockfile
├── Procfile             # Railway/Gunicorn command
└── README.md            # This file
```

### Data Models

- **Tag**: Simple labels with a name and color.
- **Task**: The core unit, containing a title, description, due date, status (completed/pending), and associated tags.

## Environment Variables

| Variable        | Description                    | Default                            |
| :-------------- | :----------------------------- | :--------------------------------- |
| `SECRET_KEY`    | Django secret key for security | (development fallback)             |
| `DEBUG`         | Toggle debug mode              | `True`                             |
| `ALLOWED_HOSTS` | Allowed host headers           | `localhost 127.0.0.1 .railway.app` |
| `DATABASE_URL`  | Connection string for DB       | `sqlite:///db.sqlite3`             |

## Available Scripts

| Command                          | Description                        |
| :------------------------------- | :--------------------------------- |
| `uv run manage.py migrate`       | Apply database migrations          |
| `uv run manage.py collectstatic` | Gather static files for production |
| `uv run manage.py runserver`     | Run local development server       |
| `uv run manage.py test`          | Run test suite                     |

## Deployment on Railway

This project is configured for **Railway** out of the box.

### Steps:

1. **Connect your GitHub Repo**: In Railway, create a new project and select your repository.
2. **Environment Variables**: Add your `SECRET_KEY` and set `DEBUG=False` in the Railway dashboard.
3. **Database**: Railway will automatically detect the `Procfile` and use `gunicorn`. If you add a PostgreSQL plugin, Railway will provide the `DATABASE_URL` automatically, and the app will switch to it.
4. **Deploy**: Railway will build the app using `uv` (it detects `pyproject.toml`) and start the server.

The `Procfile` ensures the web process starts correctly:

```bash
web: gunicorn todolist.wsgi --log-file -
```

## Troubleshooting

- **Static files not loading**: Ensure `DEBUG=False` in production and that `collectstatic` was run (Railway handles this if configured).
- **Database errors**: Check the `DATABASE_URL` format. The app uses `dj-database-url` for automatic parsing.

## License

This project is licensed under the MIT License.
