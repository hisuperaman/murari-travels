from pathlib import Path

from config import env

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = env('SECRET_KEY')
DEBUG = env.bool('DEBUG', default=False)
HOST = env('HOST')

ALLOWED_HOSTS = [f'.{HOST}']
if DEBUG:
	ALLOWED_HOSTS.append('127.0.0.1')

SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG

# Application definition

INSTALLED_APPS = [
	'django.contrib.admin',
	'django.contrib.auth',
	'django.contrib.contenttypes',
	'django.contrib.sessions',
	'django.contrib.messages',
	'whitenoise.runserver_nostatic',
	'django.contrib.staticfiles',
	'django_tailwind_cli',
	'lucide',
	'allauth',
	'allauth.account',
	'allauth.socialaccount',
	'allauth.socialaccount.providers.google',

	# user-defined apps
	'iam',
	'website',
]

MIDDLEWARE = [
	'django.middleware.security.SecurityMiddleware',
	'whitenoise.middleware.WhiteNoiseMiddleware',
	'django.contrib.sessions.middleware.SessionMiddleware',
	'django.middleware.common.CommonMiddleware',
	'django.middleware.csrf.CsrfViewMiddleware',
	'django.contrib.auth.middleware.AuthenticationMiddleware',
	'django.contrib.messages.middleware.MessageMiddleware',
	'django.middleware.clickjacking.XFrameOptionsMiddleware',
	'allauth.account.middleware.AccountMiddleware',
]

ROOT_URLCONF = 'server.urls'
WSGI_APPLICATION = 'server.wsgi.application'
ASGI_APPLICATION = 'server.asgi.application'

TEMPLATES = [
	{
		'BACKEND': 'django.template.backends.django.DjangoTemplates',
		'DIRS': [BASE_DIR / 'templates'],
		'APP_DIRS': True,
		'OPTIONS': {
			'context_processors': [
				'django.template.context_processors.request',
				'django.contrib.auth.context_processors.auth',
				'django.contrib.messages.context_processors.messages',
				'server.context_processors.contact',
			],
		},
	},
]

# Database

DATABASES = {
	'default': {
		'ENGINE': 'django.db.backends.postgresql',
		'HOST': env('RDS_HOSTNAME'),
		'NAME': env('RDS_DB_NAME'),
		'USER': env('RDS_USERNAME', default=None),
		'PASSWORD': env('RDS_PASSWORD', default=None),
		'ATOMIC_REQUESTS': True,
	},
}

# Authentication

AUTH_USER_MODEL = 'iam.User'

AUTHENTICATION_BACKENDS = [
	'django.contrib.auth.backends.ModelBackend',
	'allauth.account.auth_backends.AuthenticationBackend',
]

LOGIN_URL = 'account_login'
LOGIN_REDIRECT_URL = 'website:home'
LOGOUT_REDIRECT_URL = 'website:home'

AUTH_PASSWORD_VALIDATORS = [
	{'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
	{'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
	{'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
	{'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

ACCOUNT_ADAPTER = 'iam.adapters.AccountAdapter'
ACCOUNT_FORMS = {'signup': 'iam.forms.SignupForm'}
ACCOUNT_USER_MODEL_USERNAME_FIELD = None
ACCOUNT_LOGIN_METHODS = {'email'}
ACCOUNT_SIGNUP_FIELDS = ['email*', 'password1*']
ACCOUNT_SESSION_REMEMBER = True
ACCOUNT_EMAIL_VERIFICATION = 'mandatory'
ACCOUNT_LOGIN_ON_EMAIL_CONFIRMATION = True
ACCOUNT_EMAIL_SUBJECT_PREFIX = ''
ACCOUNT_DEFAULT_HTTP_PROTOCOL = 'http' if DEBUG else 'https'

GOOGLE_CLIENT_ID = env('GOOGLE_CLIENT_ID', default='')

# Google has already verified the address, so it can sign in to the account that uses it.
SOCIALACCOUNT_EMAIL_AUTHENTICATION = True
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = True
SOCIALACCOUNT_PROVIDERS = {
	'google': {
		'APPS': [{'client_id': GOOGLE_CLIENT_ID, 'secret': env('GOOGLE_CLIENT_SECRET')}] if GOOGLE_CLIENT_ID else [],
		'AUTH_PARAMS': {'prompt': 'select_account'},
		'OAUTH_PKCE_ENABLED': True,
	},
}

# Email

SMTP_USERNAME = env('EMAIL_HOST_USER', default='') if DEBUG else env('EMAIL_HOST_USER')
DEFAULT_FROM_EMAIL = f'Murari Travels <{SMTP_USERNAME or "noreply@localhost"}>'

if SMTP_USERNAME:
	MAILERS = {
		'default': {
			'BACKEND': 'django.core.mail.backends.smtp.EmailBackend',
			'OPTIONS': {
				'host': env('EMAIL_HOST', default='smtp.gmail.com'),
				'port': 587,
				'use_tls': True,
				'username': SMTP_USERNAME,
				'password': env('EMAIL_HOST_PASSWORD'),
				'timeout': 30,
			},
		},
	}
else:
	MAILERS = {'default': {'BACKEND': 'django.core.mail.backends.console.EmailBackend'}}

# Internationalization

LANGUAGE_CODE = 'en-in'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
FORMAT_MODULE_PATH = 'server.formats'
USE_TZ = True

# Static files

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
WHITENOISE_AUTOREFRESH = DEBUG

STORAGES = {
	'default': {
		'BACKEND': 'django.core.files.storage.FileSystemStorage',
	},
	'staticfiles': {
		'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage' if DEBUG
		else 'whitenoise.storage.CompressedManifestStaticFilesStorage',
	},
}

TAILWIND_CLI_VERSION = '4.3.5'
TAILWIND_CLI_SRC_CSS = 'assets/css/app.css'
TAILWIND_CLI_DIST_CSS = 'css/app.css'
