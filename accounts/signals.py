from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string
from datetime import timedelta
from django.utils import timezone
import string

User = get_user_model()
from .models import Profile

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        print(f"✅ Profile created for {instance.username}")

@receiver(post_save, sender=User)
def send_otp(sender, instance, created, **kwargs):
    if created:
        otp = ''.join(get_random_string(6, allowed_chars=string.digits))
        profile = Profile.objects.get(user=instance)  # 👈 FIXED: Use Profile!
        profile.otp = otp
        profile.otp_expiry = timezone.now() + timedelta(minutes=5)
        profile.save()
        
        send_mail(
            'Your MovieRecs OTP',
            f'Your OTP is: {otp}',
            settings.DEFAULT_FROM_EMAIL,
            [instance.email],
        )
        print(f"✅ OTP sent to {instance.email}")
