from django.core.management.base import BaseCommand

from core.models import Project


class Command(BaseCommand):
    help = 'Seed initial portfolio projects for AnorTeam landing page.'

    def handle(self, *args, **options):
        initial_projects = [
            {
                'title': 'AnorDesk',
                'category_tag': 'Flagship Mahsulot',
                'tag_style': 'anor',
                'description': (
                    "Ta'lim va samaradorlik uchun yagona EdTech ekotizimi. "
                    'Interaktiv konspektlar, fokus taymer va AI mentor.'
                ),
                'url': 'https://anordesk.uz',
                'url_label': 'anordesk.uz',
                'footer_meta': '',
                'order': 1,
                'is_featured': True,
            },
            {
                'title': 'Dilerlik POS & CRM',
                'category_tag': 'B2B / E-commerce',
                'tag_style': 'denim',
                'description': (
                    'Savdo va dilerlik tarmog‘i uchun ishlab chiqilgan individual '
                    'ombor, kassa va buyurtmalar boshqaruvi.'
                ),
                'url': None,
                'url_label': '',
                'footer_meta': 'Web Platforma • Avtomatlashtirish',
                'order': 2,
                'is_featured': True,
            },
            {
                'title': 'O‘quv Markazi CRM',
                'category_tag': 'EdTech CRM',
                'tag_style': 'denim',
                'description': (
                    'Guruhlar, davomat, to‘lovlar va o‘quvchilar reytingini '
                    'avtomatik nazorat qiluvchi ichki tizim.'
                ),
                'url': None,
                'url_label': '',
                'footer_meta': 'Ichki CRM • Analitika',
                'order': 3,
                'is_featured': True,
            },
        ]

        created_count = 0
        for item in initial_projects:
            _, created = Project.objects.get_or_create(
                title=item['title'],
                defaults=item,
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete: {created_count} project(s) created, '
                f'{len(initial_projects) - created_count} already existed.'
            )
        )
