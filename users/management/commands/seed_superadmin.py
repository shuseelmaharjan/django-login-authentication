from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.hashers import make_password
from users.models import Users

class Command(BaseCommand):
    help = 'Seed the database with a superadmin user if not already present.'

    def handle(self, *args, **options):
        username = 'shuseel'
        email = 'shuseel@gmail.com'
        first_name = 'Shuseel'
        last_name = 'Maharjan'
        sex = 'MALE'
        is_active = True
        created_at = timezone.now()
        password = 'admin'
        role = 'ENGINEER'

        if Users.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING('Superadmin already created in the database.'))
        else:
            user = Users.objects.create(
                username=username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                sex=sex,
                is_active=is_active,
                created_at=created_at,
                password=make_password(password),
                role=role,
            )
            self.stdout.write(self.style.SUCCESS(
                f'Superadmin created! Username: {user.username}, Email: {user.email}, Password: {password}'
            ))