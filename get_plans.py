import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_django.settings')
django.setup()
from payment.models import Plan
for p in Plan.objects.all():
    print(p.id, p.name)
