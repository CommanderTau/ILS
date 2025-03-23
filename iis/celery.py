# iis/celery.py
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'iis.settings')

app = Celery('iis')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
