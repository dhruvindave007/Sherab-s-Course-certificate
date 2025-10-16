# Open edX Certificate Simulator

This repository contains a small Django app that simulates certificate rendering used by Open edX. It includes templates, views, static assets, and utilities to customize and preview certificate designs locally.

## Quick setup

Recommended: use the included Python virtual environment steps to isolate dependencies.

1. Create a virtual environment (Python 3.11+ recommended):

```bash
python3 -m venv env
```

2. Activate the virtual environment:

```bash
# Bash (Linux / macOS)
source env/bin/activate

# Windows (PowerShell)
env\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run migrations and start the server:

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser to explore the simulator.

## Customize certificate design

Two kinds of changes are commonly required when customizing a certificate:

- Text/content changes (certificate fields, wording): modify the Django view that prepares certificate context.
- Styling/layout changes (fonts, colors, positions): edit the CSS used by the certificate templates.

Files to update

- [certificates/views.py](certificates/views.py)
  - Modify this file when you need to change the dynamic text or context passed into the certificate templates. This is where the certificate data (recipient name, course name, dates, grade, etc.) is assembled.

- [certificates/static/css/extra.css](certificates/static/css/extra.css)
  - Add or update CSS rules here to change the appearance of certificates (font-family, sizes, colors, layout). The certificate templates reference this stylesheet.

Templates

- Look in [certificates/templates/certificates/](certificates/templates/certificates/) for certificate template files such as [accomplishment-rendering.html](certificates/templates/certificates/accomplishment-rendering.html) and [accomplishment-base.html](certificates/templates/certificates/accomplishment-base.html). Most of the visual structure lives in those templates.

Sample image

Here is a sample certificate image [docs/images/certificate_sample.png](docs/images/certificate_sample.png) for the reference output that we need to achieve.


## Notes for contributors

- Keep styling changes in `certificates/static/css/extra.css` to avoid divergence across stylesheets.
- Keep textual/context changes in `certificates/views.py` to centralize certificate data logic.

---
