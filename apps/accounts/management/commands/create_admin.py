# === apps/accounts/management/commands/create_admin.py ===
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Créer un administrateur par défaut'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_user(
                username='admin',
                email='admin@example.com',
                password='admin123',
                role='admin',
                is_staff=True,
                is_superuser=True,
                first_name='Admin',
                last_name='Système'
            )
            self.stdout.write(
                self.style.SUCCESS('Administrateur créé avec succès!')
            )
            self.stdout.write('Username: admin')
            self.stdout.write('Password: admin123')
        else:
            self.stdout.write(
                self.style.WARNING('Un utilisateur admin existe déjà.')
            )