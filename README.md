# Vidhisara Corporate Website

Production-oriented Flask implementation for Vidhisara IT services.

## Features

- Responsive corporate website with enterprise IT services, industries, insights and careers.
- Contact, quote and application forms with database storage and CSRF protection.
- Flask-Login administration, CSV exports and resume downloads.
- Grounded AI assistant with disabled-provider fallback.
- Dark/light theme, mobile navigation, scroll reveal and reduced-motion support.
- Custom CSS-based technology diagrams and interface illustrations; no stock photography or external image dependencies.

## Stage 2 setup

```powershell
cd vidhisara-website
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
flask db init
flask db migrate -m "Initial database"
flask db upgrade
flask run
```

## Create an administrator and seed content

```powershell
flask create-admin --email admin@example.com --name Administrator
flask seed
```

## Linux deployment

System packages:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip nginx certbot python3-certbot-nginx
```

Application setup:

```bash
sudo adduser --system --group vidhisara
sudo mkdir -p /srv/vidhisara
sudo chown vidhisara:vidhisara /srv/vidhisara
cd /srv/vidhisara
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask db upgrade
flask seed
gunicorn -c gunicorn.conf.py wsgi:app
```

Create `/etc/systemd/system/vidhisara.service` with:

```ini
[Unit]
Description=Vidhisara Flask application
After=network.target

[Service]
User=vidhisara
Group=vidhisara
WorkingDirectory=/srv/vidhisara
EnvironmentFile=/srv/vidhisara/.env
ExecStart=/srv/vidhisara/.venv/bin/gunicorn -c gunicorn.conf.py wsgi:app
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now vidhisara
sudo cp deploy/nginx.conf.sample /etc/nginx/sites-available/vidhisara
sudo ln -s /etc/nginx/sites-available/vidhisara /etc/nginx/sites-enabled/vidhisara
sudo nginx -t
sudo systemctl reload nginx
sudo certbot --nginx -d example.com -d www.example.com
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

## Tests

```powershell
python -m pytest -q
```

## Database backup

```bash
pg_dump "$DATABASE_URL" > /srv/backups/vidhisara-$(date +%F).sql
```
