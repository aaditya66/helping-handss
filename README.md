
# Plumbing Service (Django)

This project is a Django port of your Laravel "PlumbingService" app.

## Quickstart

```bash
python -m venv venv
venv\Scripts\activate  # on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## URLs
- `/` (Home / User page)
- `/adopt/` (Adopt page)
- `/hire/` (Service booking form) — saves to SQLite `ServiceBooking`
- `/register/` (Register new auth user)
- `/login/` (Login)
- `/logout/`
- `/apply/` (Caretaker application) — saves to SQLite `Caretaker`

## Admin
```bash
python manage.py createsuperuser
```
Then visit `/admin/`.

## Notes
- Frontend assets were copied from Laravel `public/` into Django `static/` and paths converted from `{{ asset() }}` to `{% static %}`.
- Blade templates were converted to Django templates with minimal changes; complex Blade logic was not present.
- Forms use Django forms and show validation errors/messages.
