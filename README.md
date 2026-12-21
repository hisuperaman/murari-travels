# Murari Travels

Website for Murari Travels, a travel agency in Sundernagar, Himachal Pradesh, offering handcrafted domestic and international tour packages across India and the world.

## Project Setup

1. Clone the repository and navigate to the project root:

```bash
git clone https://github.com/hisuperaman/murari-travels.git
cd murari-travels
```

2. Install dependencies and create a virtual environment using Pipenv (needs Python 3.14 and PostgreSQL):

```bash
pipenv install
pipenv shell
```

3. Create a .env file in the root directory with the following template:

```bash
SECRET_KEY=YOUR_SECRET_KEY_HERE
DEBUG=True
HOST=localhost
RDS_HOSTNAME=localhost
RDS_DB_NAME=murari_travels
# leave both empty to connect as your system user
RDS_USERNAME=
RDS_PASSWORD=
```

4. Create the database and apply migrations:

```bash
createdb murari_travels
python manage.py migrate
```

5. Create a superuser:

```bash
python manage.py createsuperuser
```

6. Start the server, which also rebuilds the Tailwind CSS as you edit:

```bash
python manage.py tailwind runserver
```

- Website: http://localhost:8000
- Admin: http://localhost:8000/admin/

If you start the server from PyCharm, run `python manage.py tailwind watch` in a terminal beside it.

## Project Structure

```
config/                     # reads .env
server/                     # settings, root URLs and code shared by several apps
iam/                        # users and login
website/                    # general pages, such as the homepage
templates/                  # shared by the whole site
  base.html                 # page layout every page extends
  partials/                 # shared pieces of a page: header, footer
static/vendor/              # HTMX and Alpine.js
assets/css/app.css          # Tailwind source, built into static/css/app.css
```

Each app follows the same layout. Add only the files it needs:

```
<app>/
  models.py
  querysets.py              # reusable database queries
  admin.py
  forms.py
  views.py
  urls.py                   # sets app_name, included from server/urls.py
  templates/<app>/          # the app's pages
    partials/               # pieces only this app uses, including HTMX responses
  static/<app>/             # the app's own JS and images
  tests/                    # test_models.py, test_views.py
```

- A page extends `base.html` and fills the `title`, `description` and `content` blocks.
- Link to pages by name: `{% url 'website:home' %}`.
- Don't edit `static/css/app.css`. Tailwind overwrites it.
- Review rules are in [CLAUDE.md](CLAUDE.md).

## Tests

```bash
python manage.py test
```
