from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group
from .models import Customer

def create_customer_profile(sender, instance, created, **kwargs):
    if created:
        group, created = Group.objects.get_or_create(name="customer")
        instance.groups.add(group)
        Customer.objects.create(
            user=instance,
            first_name=instance.username,
            email=instance.email,
        )
        print("Profile created")
post_save.connect(create_customer_profile, sender=User)