from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student

@receiver(post_save, sender=Student)
def student_created(sender, instance, created, **kwargs):
    if created:
        print(f"✅ New Student Added: {instance.name} ({instance.email}) from {instance.city}")
    else:
        print(f"🌀 Student Updated: {instance.name}")
