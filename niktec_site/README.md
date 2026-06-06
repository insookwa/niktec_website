# Niktec Automation Services — Django Website
## Complete Setup & Deployment Guide

---

## Project Structure

```
niktec_site/
├── niktec_site/        # Main Django config (settings, urls, wsgi)
├── core/               # Home page, services, projects, team, contact
├── blog/               # Blog with categories, posts, tags
├── shop/               # Product shop with WhatsApp ordering
├── templates/          # All HTML templates
│   ├── base.html
│   ├── core/home.html
│   ├── blog/list.html, detail.html
│   └── shop/list.html, detail.html
├── static/
│   ├── css/main.css    # Full design system
│   └── js/main.js      # Interactions + animations
├── media/              # User-uploaded files (auto-created)
└── requirements.txt
```

---

## Step 1: Install Requirements

```bash
pip install -r requirements.txt
```

**requirements.txt**
```
Django>=5.0
mysqlclient>=2.2
Pillow>=10.0
python-slugify>=8.0
gunicorn>=21.0
```

---

## Step 2: MySQL Database Setup

```sql
CREATE DATABASE niktec_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'niktec_user'@'localhost' IDENTIFIED BY 'your_strong_password';
GRANT ALL PRIVILEGES ON niktec_db.* TO 'niktec_user'@'localhost';
FLUSH PRIVILEGES;
```

Then update `niktec_site/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'niktec_db',
        'USER': 'niktec_user',
        'PASSWORD': 'your_strong_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

---

## Step 3: Run Migrations & Load Data

```bash
python manage.py migrate
python manage.py loaddata core/fixtures/initial_data.json
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

---

## Step 4: Admin Panel

Visit `/admin/` to manage:
- **Core** → Services, Portfolio, Projects, Team Members, Project Updates, Testimonials
- **Blog** → Categories, Posts (set `is_published=True` to make live)
- **Shop** → Categories, Products (set `is_active=True`, `is_featured=True` for homepage)

### Adding Blog Posts
1. Go to `/admin/blog/post/add/`
2. Fill title, content, category
3. Upload cover image
4. Check **Is published** → Save

### Adding Shop Products
1. Go to `/admin/shop/product/add/`
2. Fill name, description, price (UGX), stock
3. Upload product image
4. Set category, check **Is active**
5. Optionally: add specifications (Key: Value per line)

### Adding Project Updates (Homepage widget)
1. Go to `/admin/core/projectupdate/add/`
2. Enter project name, title, content
3. Check **Is published**

---

## Step 5: Production Deployment (Ubuntu VPS)

### Nginx Config (`/etc/nginx/sites-available/niktecautomations.com`)

```nginx
server {
    listen 80;
    server_name niktecautomations.com www.niktecautomations.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name niktecautomations.com www.niktecautomations.com;

    # SSL — use certbot: sudo certbot --nginx -d niktecautomations.com
    ssl_certificate /etc/letsencrypt/live/niktecautomations.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/niktecautomations.com/privkey.pem;

    client_max_body_size 20M;

    location /static/ {
        alias /path/to/niktec_site/staticfiles/;
        expires 30d;
    }

    location /media/ {
        alias /path/to/niktec_site/media/;
        expires 7d;
    }

    location / {
        proxy_pass http://127.0.0.1:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Gunicorn via Supervisor

`/etc/supervisor/conf.d/niktec_website.conf`:
```ini
[program:niktec_website]
command=/path/to/venv/bin/gunicorn niktec_site.wsgi:application --workers 3 --bind 127.0.0.1:8001
directory=/path/to/niktec_site
user=www-data
autostart=true
autorestart=true
stderr_logfile=/var/log/niktec_website_err.log
stdout_logfile=/var/log/niktec_website_out.log
environment=
    DJANGO_SETTINGS_MODULE="niktec_site.settings",
    SECRET_KEY="your-production-secret-key",
    EMAIL_PASSWORD="your-email-password"
```

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start niktec_website
```

---

## Step 6: Production Settings

In `settings.py` for production:
```python
DEBUG = False
ALLOWED_HOSTS = ['niktecautomations.com', 'www.niktecautomations.com']
SECRET_KEY = os.environ.get('SECRET_KEY')

# Security headers
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

---

## Customisation Quick Reference

| What to change | Where |
|---|---|
| Logo / brand name | `templates/base.html` → `.nav__logo` |
| Colors / fonts | `static/css/main.css` → `:root` variables |
| Hero text | `templates/core/home.html` → `.hero` section |
| Contact redirect | `core/views.py` → `contact()` function |
| WhatsApp number | `static/js/main.js` + `base.html` wa-float link |
| Admin branding | `core/apps.py` or admin site title |
| Port (if conflict) | Gunicorn `--bind 127.0.0.1:XXXX` + Nginx `proxy_pass` |

---

## Pages

| URL | Description |
|---|---|
| `/` | Home — hero, services, portfolio, projects, blog preview, shop preview, team |
| `/blog/` | Blog listing with category filter |
| `/blog/<slug>/` | Individual blog post |
| `/shop/` | Product listing with search & category filter |
| `/shop/product/<slug>/` | Product detail with WhatsApp ordering |
| `/contact/` | Redirects to Mailchimp form |
| `/admin/` | Django admin panel |

---

*Built by Claude for Niktec Automation Services LTD © 2025*
