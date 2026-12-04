from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'local-development-only'
DEBUG = True
ALLOWED_HOSTS = ['localhost','127.0.0.1']
ROOT_URLCONF = 'travel.urls'
INSTALLED_APPS = ['django.contrib.staticfiles','home']
MIDDLEWARE = ['django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware']
TEMPLATES = [{'BACKEND':'django.template.backends.django.DjangoTemplates','APP_DIRS':True}]
DATABASES = {'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
STATIC_URL = '/static/'
LANGUAGE_CODE = 'ko-kr'
DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'
