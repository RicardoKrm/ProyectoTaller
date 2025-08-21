from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # Default role can be set here, e.g., 'client'
        Profile.objects.create(user=instance, role='client')

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    try:
        instance.profile.save()
    except Profile.DoesNotExist:
        # This might happen for existing users created before the Profile model/signal existed
        Profile.objects.create(user=instance, role='client')
