import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_django.settings')
django.setup()
from assessment.models import Attempt
from assessment.serializers import AttemptSerializer
attempts = Attempt.objects.all()
for a in attempts:
    print(AttemptSerializer(a).data)
