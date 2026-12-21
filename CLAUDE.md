# Review standards

Murari Travels is a tour package booking site: Django, Django templates, Tailwind CSS, HTMX, Alpine.js and PostgreSQL.
Setup is in `README.md`.

Cite rules by id in review comments ("S-1"). Rules marked ⚠ guard against bugs that are exploitable or silently wrong,
not just untidy.

## Pass 1: mechanical checks

Run these before reading the diff.

```bash
python manage.py makemigrations --check --dry-run   # models match migrations
python manage.py test                               # and read the warnings, not just the result
python manage.py tailwind build                     # the CSS compiles
pipenv verify                                       # Pipfile.lock matches the Pipfile

# should print nothing (F-4)
grep -rnE '\|safe|mark_safe|autoescape off' --include='*.html' --include='*.py' .
```

## C: Comments and docstrings

- **C-1** A docstring is one line saying what the thing does.
- **C-2** Rationale belongs in the commit message or the PR description.
- **C-3** Comments never narrate history: no "rather than", "used to" or "now uses".
- **C-4** An inline comment may explain a mechanic the code can't state itself, in one or two lines. Cut anything that
  restates the next line.

## G: General style

- **G-1** Python and templates are indented with tabs. Python uses single quotes.
- **G-2** Import names, not modules: `from django.db.models import CharField`, never `models.CharField`. Exceptions:
  generated migrations and `django.contrib.admin`.
- **G-3** Anything not about one app's domain lives in `server/`.
- **G-4** A helper only one class calls is a private method of that class. Share code only when several classes call it.
- **G-5** An error message a visitor sees says what went wrong, then what they can do about it.
- **G-6** Verify framework behaviour by running a throwaway probe, not by reasoning about it.

## M: Models

- **M-1** Don't store what you can derive, such as a destination's package count.
- **M-2** ⚠ Copy the agreed price onto the booking. Changing a package's price must never change past bookings.
- **M-3** ⚠ Money is a `DecimalField`, never a float.
- **M-4** ⚠ Use `on_delete=PROTECT` for anything a booking refers to.
- **M-5** Anything the database can express is a constraint. `clean()` keeps only what it can't.
- **M-6** A fixed set of values is a `TextChoices` class.
- **M-7** The second time you write the same filter, it becomes a queryset method in `<app>/querysets.py`.
- **M-8** Public pages find packages and destinations by `slug`, not by id.
- **M-9** Never edit a migration that has been merged. Add a new one.

## S: Forms and security

- **S-1** ⚠ Validate every submission with a Django form and use only `cleaned_data`. List `fields` by name; `'__all__'`
  is for admin forms only.
- **S-2** ⚠ The server works out prices, totals and statuses. Never accept them from the browser.
- **S-3** ⚠ Fetch a customer's rows through their own queryset, such as `Booking.objects.filter(user=request.user)`, so
  another customer's id gives a 404.
- **S-4** ⚠ Hiding a button is not authorisation. Guard the view.
- **S-5** ⚠ Anything that changes data is a POST with a CSRF token.
- **S-6** Never log or commit secrets or customers' personal details.

## V: Views and queries

- **V-1** Views stay thin: check access, validate, call the model, render or redirect.
- **V-2** Every URL has a name. Link with `{% url %}` or `reverse()`, never a hard-coded path.
- **V-3** Redirect after a successful POST, so a refresh can't submit it twice.
- **V-4** ⚠ Load what a template needs with `select_related`, `prefetch_related` or annotations. Prove a list page is
  query-flat by comparing its query count at 1 row and at 5.
- **V-5** ⚠ Paginate every list that can grow, with an explicit order that ends in a unique field.
- **V-6** ⚠ Lock the row with `select_for_update()` before checking something limited, such as remaining seats.
- **V-7** Send emails with `transaction.on_commit()`. Every request runs in a transaction.

## F: Frontend

- **F-1** Pick the simplest tool that does the job:
  - a plain link or form, when a normal page load is fine
  - **HTMX**, when it needs the server: filters, suggestions, "load more", seat checks
  - **Alpine.js**, when it only changes the screen: menus, popups, galleries, counters
- **F-2** A page must be complete in the HTML Django sends, so search engines and link previews can read it.
- **F-3** Every public page sets its own `title` and `description` block.
- **F-4** ⚠ Never use `|safe` or `mark_safe` on text a user or staff member typed.
- **F-5** Style with Tailwind classes. Write class names in full; Tailwind can't see `text-{{ colour }}-500`.
- **F-6** Markup used twice becomes a partial: in `<app>/templates/<app>/partials/`, or `templates/partials/` when
  several apps use it.
- **F-7** Every page works on a phone. Images have `alt` text and dimensions.

## T: Tests

- **T-1** A test file mirrors one source file: `test_models`, `test_views`.
- **T-2** Test at the layer that enforces the rule. A constraint gets an `IntegrityError` test, a form rule gets a test
  of its field error.
- **T-3** Every bug fix lands with a regression test in the same commit.
- **T-4** Delete tests for behaviour that no longer exists. Don't adapt them until they pass.
