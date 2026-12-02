# Django REST API

A reference pack provided by the pytemplate-hub maintainer. Adapted from
[agconti/cookiecutter-django-rest](https://github.com/agconti/cookiecutter-django-rest) (MIT); not
affiliated with or endorsed by its authors.

One starting point for a versioned Django REST Framework API: a custom user model, token
authentication, one paginated resource with a serializer, viewset, router, and permissions, an
OpenAPI schema from drf-spectacular, and offline APIClient tests.

## What you get

Generated project with `-p api`:

```text
my_app/
  manage.py                  # defaults to the local settings
  pyproject.toml             # uv_build, ruff, strict mypy with the Django and DRF plugins, pytest-django
  README.md  AGENTS.md  CLAUDE.md
  .env.example  .gitignore
  my_app/
    config/                  # settings/{base,local,production,test}.py, urls, wsgi, asgi
    users/                   # custom User model and admin
    api/v1/                  # token endpoint (/api/v1/auth/token/) and the router
    notes/                   # model, serializer, permissions, viewset, admin, migrations
  tests/                     # settings, users, API through APIClient, schema
```

## Profiles and components

| Profile | Kind | Status | What it adds |
| --- | --- | --- | --- |
| `api` | service | stable | Django 5.2+, Django REST Framework, token auth, custom user model, versioned `/api/v1/`, paginated `notes` resource, drf-spectacular schema and docs, split settings, SQLite or PostgreSQL |

This pack has no optional components.

## Create a project

```bash
uvx pytemplate-uv@latest create my-app -p api --template gh:yuxuzi/django-rest-api --template-ref v1.0.0 -y
```

The hub's listing page gives the pinned commit and digest flags.

## What the generated checks run

Each profile's lifecycle runs, in order: `uv sync`, `uv run ruff check .`, `uv run ruff format --check .`,
`uv run mypy <package> tests`, `uv run pytest`, `uv run python manage.py check`, and
`uv run python manage.py makemigrations --check --dry-run`.

The tests run offline on in-memory SQLite and call the API in process. They do not test PostgreSQL,
TLS, a deployment, a real identity provider, token expiry, or rate limits. Tokens never expire in the
generated code.

## Differences from the original

- Uses `uv` and `pyproject.toml` only; the original's `requirements.txt`, pip, and setup files are gone.
- No Docker, docker-compose, mkdocs site, pyup, or setup.cfg; the API documentation is generated from
  the code with drf-spectacular instead of written by hand.
- Adds a versioned URL prefix (`/api/v1/`), an explicit `IsOwner` permission, and strict typing with
  django-stubs and djangorestframework-stubs.
- Responses are JSON only, and every endpoint requires a token unless a view says otherwise.

## Customizing

Fork the repository or copy the profile, edit the files under `api/template/`, and tag your own
version. Keep `pytemplate-pack.toml`, `copier.yml`, `questions.yml`, and `api/profile.toml` consistent
with the template files.

## License

MIT. See [LICENSE](LICENSE). It keeps the original copyright line and adds `Copyright (c) 2026 yuxuzi`.
The generated project's own license is the `license` answer.
