# VisionBuild — Comprehensive Web Application for House Building

Django implementation of the mini project "Comprehensive Web Application for
House Building" (Sanjana C M, 4EG22CS032, GEC Challakere).

## Features
- Home page with services and platform-feature overview
- Interior design gallery with add-to-cart
- Site/plot finder filterable by location, with add-to-cart
- Session-backed cart (add / remove / running total)
- Contact form that saves messages to the database
- User registration and login (Django's built-in auth)
- Django admin for managing plots, interior designs, and contact messages

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_data      # loads sample plots + interior designs
python manage.py createsuperuser   # optional, for /admin/

python manage.py runserver
```

Visit http://127.0.0.1:8000/ — a small pre-seeded `db.sqlite3` is already
included, so `runserver` alone works too; run `migrate` + `seed_data` again
only if you delete it.

## Project layout
```
visionbuild/        Django project settings & root urls
core/                app: models, views, forms, templates, static, admin
core/management/commands/seed_data.py   sample data loader
```

## Where the report's other pieces would plug in
The original report also scoped Firebase/Google auth, RapidAPI (Zillow,
Amazon, interior-design) integrations, live messaging, video chat, and a
map on the contact page. Those need external API keys and are left as
extension points here — the models/views are structured so a `Contractor`
model, a chat app, or a maps embed can be added without restructuring what
exists. Swap the built-in auth for `django-allauth` if you want Google
login specifically.
