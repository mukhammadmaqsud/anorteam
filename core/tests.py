from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import ContactLead, Project


class LandingPageTests(TestCase):
    def test_seed_projects_idempotent(self):
        call_command('seed_projects')
        call_command('seed_projects')
        self.assertEqual(Project.objects.count(), 3)

    def test_home_get_renders_featured_projects(self):
        Project.objects.create(
            title='Featured App',
            category_tag='SaaS',
            tag_style='anor',
            description='Featured description.',
            is_featured=True,
            order=1,
        )
        Project.objects.create(
            title='Hidden App',
            category_tag='Internal',
            tag_style='denim',
            description='Should not appear.',
            is_featured=False,
            order=2,
        )

        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Featured App')
        self.assertNotContains(response, 'Hidden App')

    def test_home_post_creates_lead_and_redirects(self):
        response = self.client.post(
            reverse('home'),
            data={
                'name': 'Ali Valiyev',
                'contact': '+998901234567',
                'message': 'CRM tizimi kerak',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"{reverse('home')}#contact")
        self.assertEqual(ContactLead.objects.count(), 1)
        lead = ContactLead.objects.first()
        self.assertEqual(lead.name, 'Ali Valiyev')
        self.assertEqual(lead.contact, '+998901234567')
