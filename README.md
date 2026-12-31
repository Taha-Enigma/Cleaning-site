# Dubai Cleaning Company Website (Django starter)

A responsive Django starter for a Dubai cleaning company. Replace **BRAND NAME**, contact details, sample reviews and images before publishing.

## What's included

- Mobile-first public homepage: services, packages, offer, about, reviews, contact/lead form and WhatsApp link.
- Four-step booking interface: service, customer/address, date/time/hours, price review.
- Automatic price calculation and a 20% first-booking discount.
- Booking records and customer confirmation email (console backend by default).
- Staff-only dashboard at `/staff/dashboard/`.
- Django admin at `/admin/` for services, bookings, leads and status updates.
- SQLite by default; PostgreSQL via `DATABASE_URL`.

## Phase 1: run the project locally

1. Install Python 3.11 or newer.
2. Extract the ZIP and open a terminal in the extracted folder.
3. Create and activate a virtual environment:

   Windows:
   ```bash
   py -m venv .venv
   .venv\\Scripts\\activate
   ```
   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create the app's database migration and database tables:
   ```bash
   python manage.py makemigrations cleaning
   python manage.py migrate
   ```
6. Add the starter services:
   ```bash
   python manage.py seed_services
   ```
7. Create a staff administrator:
   ```bash
   python manage.py createsuperuser
   ```
8. Start the development server:
   ```bash
   python manage.py runserver
   ```
9. Open `http://127.0.0.1:8000/`. Admin: `http://127.0.0.1:8000/admin/`. Staff dashboard: `http://127.0.0.1:8000/staff/dashboard/`.

## How the code is organized

- `config/settings.py`: Django configuration, database and email settings.
- `cleaning/models.py`: Service, Booking and Lead database tables.
- `cleaning/forms.py`: validates customer booking and contact form input.
- `cleaning/views.py`: homepage, booking submission and staff dashboard logic.
- `cleaning/admin.py`: staff management screens.
- `templates/`: HTML pages.
- `static/css/style.css`: responsive visual design.
- `static/js/site.js`: mobile navigation and booking-step/price interactions.

## Important notes before production

- The booking flow stores requests as **Pending**; staff should confirm them in Django admin.
- The 20% offer is applied to every booking in this starter. Add customer/offer eligibility tracking before treating it as a real first-booking-only promotion.
- The booking total is calculated server-side. The browser price preview is only a convenience.
- Online card payments are not connected. Do not collect card details in this app. Phase 4 should integrate Stripe, PayTabs or Telr using their hosted checkout and verified webhooks, in test mode first.
- The dashboard is staff-login protected, but its revenue figure currently sums non-cancelled booking totals, not verified payments.
- Configure SMTP in environment variables to send real emails. By default, emails print to the runserver console.
- Replace demo phone, email, WhatsApp number, reviews and external image URLs. Confirm you have rights to use all brand assets and reviews.
- For production, set a strong `SECRET_KEY`, `DEBUG=False`, real `ALLOWED_HOSTS`, HTTPS, secure cookies, PostgreSQL `DATABASE_URL`, backups and monitoring.
- Do not deploy with the development secret key.

## PostgreSQL example

Set `DATABASE_URL` in your deployment environment, for example:
`postgresql://username:password@host:5432/database_name`

The settings module automatically uses PostgreSQL when `DATABASE_URL` is present; otherwise it uses SQLite.

## Build phases

This ZIP is a working starter for the public site and basic booking/admin foundation. Complete and test payment integration, schedule/availability conflict checks, richer charts, automated tests and deployment hardening as separate next phases before accepting real customer payments.
