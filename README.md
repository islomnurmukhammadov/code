# Islom’s Code Project

A Django REST API for storing personal code snippets. Directories group file records, and each file can have multiple code entries. A separate endpoint lets signed-in users configure the expiry of their current Django session.

## Features

- Create, list, retrieve, update, and delete directories, files, and code entries.
- Store Python and C++ file records. The model appends the matching extension when it is missing.
- Filter files by directory name and code entries by file name.
- Set a session timeout in minutes or restore Django’s default session expiry.
- Manage records through Django admin and browse the API reference in ReDoc.

## Stack and structure

Python 3.15, Django 6.1.4, Django REST Framework 3.18.3, and PostgreSQL with `psycopg2-binary`. Pipenv locks dependencies, `django-filter` handles list filters, `user-agents` parses device labels, and `drf-yasg` serves ReDoc.

```text
.
├── config/              # Django settings, root URLs, and ASGI/WSGI entry points
├── database/            # Directory, file, and code models, API, migrations, and tests
├── settings/            # Session model, API, migrations, and tests
├── manage.py            # Django management commands
├── Pipfile              # Dependencies and Python requirement
├── Pipfile.lock         # Locked dependencies
├── Dockerfile           # Application image
├── docker-compose.yaml  # Application and PostgreSQL services
└── entrypoint.sh        # Applies migrations and starts the development server
```

## Local development

Install Python 3.15, Pipenv, and PostgreSQL. Run the commands from the project root.

```bash
pipenv sync
```

Create a local `.env` file using the following example. Replace the placeholder with the password for your local PostgreSQL role. Pipenv loads this file when running Django commands.

```dotenv
POSTGRES_USER=backend_dev
POSTGRES_PASSWORD=<local-postgres-password>
POSTGRES_HOST=127.0.0.1
```

Django defaults to `127.0.0.1` for `POSTGRES_HOST` and uses the database name `codedb` and port `5432` from `config/settings.py`.

For a fresh local PostgreSQL instance, run the following in `psql` as a PostgreSQL administrator. The password prompt keeps the password out of the SQL statement. The role’s `CREATEDB` privilege lets Django create its test database.

```sql
CREATE ROLE backend_dev WITH LOGIN CREATEDB;
\password backend_dev
CREATE DATABASE codedb OWNER backend_dev;
```

Apply migrations, create an account for Django admin and API login, and start the server.

```bash
pipenv run python manage.py migrate
pipenv run python manage.py createsuperuser
pipenv run python manage.py runserver
```

The development server listens at `http://127.0.0.1:8000/`. Django admin is at `/admin/`.

## Docker Compose

With Docker and Compose running, start PostgreSQL and wait for its configured health check before starting the app.

```bash
docker compose up -d --wait db
docker compose up --build app
```

The app entry point applies migrations and starts Django on port `8000`. Inside Compose, the app reaches PostgreSQL at `db:5432`. From the host, Compose publishes PostgreSQL on port `5433` and stores its data under `data/db/`. Compose reads the service credentials from literal settings in `docker-compose.yaml`. The local `.env` above is for the Pipenv setup.

With the app running, create a Django account from another terminal if you need to sign in.

```bash
docker compose exec app python manage.py createsuperuser
```

## API

| Endpoint | Methods | Description |
| --- | --- | --- |
| `/api/` | `GET` | API root with links to the three CRUD collections |
| `/api/dir/` | `GET`, `POST` | List or create directories |
| `/api/dir/{id}/` | `GET`, `PUT`, `PATCH`, `DELETE` | Retrieve, replace, update, or delete a directory |
| `/api/file/` | `GET`, `POST` | List or create files. Filter by `dir__name` |
| `/api/file/{id}/` | `GET`, `PUT`, `PATCH`, `DELETE` | Retrieve, replace, update, or delete a file |
| `/api/code/` | `GET`, `POST` | List or create code entries. Filter by `file__name` |
| `/api/code/{id}/` | `GET`, `PUT`, `PATCH`, `DELETE` | Retrieve, replace, update, or delete a code entry |
| `/api/session/` | `POST` | Save session settings for a signed-in user |

The CRUD endpoints allow anonymous requests. Deleting a directory also deletes its files and their code entries. Deleting a file deletes its code entries.

### Create a directory, file, and code entry

Use the IDs returned by your API when creating related records. Each successful create request returns `201 Created`.

```bash
curl --json '{"name":"Python"}' http://127.0.0.1:8000/api/dir/
curl --json '{"dir":1,"name":"hello","code_type":"py"}' http://127.0.0.1:8000/api/file/
curl --json '{"file":1,"code":"print(42)"}' http://127.0.0.1:8000/api/code/
```

Example response bodies in the same order, with illustrative IDs and timestamps.

```json
{"id":1,"name":"Python","created_date":"2026-12-01"}
```

```json
{"id":1,"name":"hello.py","code_type":"py","created_date":"2026-12-01","dir":1}
```

```json
{"id":1,"code":"print(42)","last_updated_time":"2026-12-01T12:00:00Z","file":1}
```

For filtered lists, use `GET /api/file/?dir__name=Python` or `GET /api/code/?file__name=hello.py`. Successful list requests return `200 OK` with a JSON array. Successful deletions return `204 No Content`.

### Configure a session

Sign in through `/api-auth/login/` or Django admin. Send `POST /api/session/` with the Django session cookie and CSRF token. The default mode, `time`, requires a positive timeout in minutes. Use `full` to restore Django’s default expiry.

```json
{"mode":"time","timeout":30}
```

Example `201 Created` response. The generated device ID identifies the record, and the device label comes from the request’s user agent.

```json
{"id":1,"device_id":"98ef48f9-6747-46c4-9edc-c0af78bf37c8","device":"Mac OS X - Chrome","mode":"time","timeout":30}
```

## API documentation

The ReDoc reference is available at `/api/docs/` while the server is running.

## Tests

The Django suite covers serializers and API views in both apps. Run it with the local PostgreSQL configuration above.

```bash
pipenv run python manage.py test
```

On a fresh PostgreSQL instance, 10 of the 18 tests pass. The eight failing view tests hard-code primary key `1`. PostgreSQL sequences advance across test cases, so that ID can differ from the fixture’s actual ID.
