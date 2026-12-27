# Before Going Live

- Replace [PHONE], [EMAIL], [ADDRESS], [ESTABLISHED_YEAR], [YEARS_OF_EXPERIENCE], [LOCATION], [EXPERIENCE], and all [CLIENT_*] placeholders.
- Replace placeholder social URLs and configure production analytics only after consent requirements are confirmed.
- Set a strong SECRET_KEY and DATABASE_URL.
- Configure Gmail SMTP with an app password in MAIL_PASSWORD, and verify MAIL_DEFAULT_SENDER and SALES_EMAIL.
- Contact and quote enquiries are sent to veninspvtltd@gmail.com by default; keep mail credentials in .env.
- Set AI_PROVIDER, AI_API_KEY, AI_MODEL, AI_DAILY_LIMIT and relevant feature flags.
- Configure PostgreSQL, Redis or supported Flask-Limiter storage if required.
- Set SESSION_COOKIE_SECURE=true and review Talisman/HSTS settings.
- Configure HTTPS, backups, firewall, logging and upload storage permissions.
- Verify privacy retention, consent copy, legal terms and data-processing commitments.
- Create the first administrator with `flask create-admin`.
- Run migrations, seed data and remove any placeholder testimonials/jobs.
