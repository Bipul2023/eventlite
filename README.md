# EventLite (Models-Only Starter)

This is the **models-only** starter for the EventLite take-home assignment.

Included:
- Django project scaffolding
- Apps: `accounts`, `events`
- **Models defined** for Profile, Event, Session, Bookmark, Comment, Notification

Excluded (candidate must implement):
- Views (all CBVs)
- URLs
- Templates
- Static assets
- Context processor, custom decorator, pagination, jQuery interactions

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Anti AI Pledge
“I confirm that no code or text in this submission was produced by any AI tool (e.g., ChatGPT,
Copilot). Any automated generation (e.g., icons or placeholder text) used is explicitly listed
with its exact prompt.”

## ORM
Django ORM is used to interact with the database by writing queries in python not in SQL.

## Context Processor
Context processor is used to pass any additional context to all the templates without explicitly passing it in in the views. For example, to show bookmark count in the navbar, pagination and request.user.

## Decorator
In python decorator is a function which takes another function as an argument and then modify it and then return a function.
Here for example csrf_exempt is a decorator which is used to exempt the view from csrf protection. Also we can make any custom decorator.