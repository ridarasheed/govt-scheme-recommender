from django.test import TestCase
from django.urls import reverse

from .models import Scheme


class SchemeModelTest(TestCase):
    def test_scheme_creation(self):
        scheme = Scheme.objects.create(
            slug='test-scheme',
            scheme_name='Test Scheme',
            level='Central',
            state='Kerala',
            benefit_type='Cash'
        )
        self.assertEqual(str(scheme), 'Test Scheme')


class SchemeViewsTest(TestCase):
    def setUp(self):
        self.scheme = Scheme.objects.create(
            slug='test-scheme',
            scheme_name='Test Scheme',
            short_title='TS',
            level='Central',
            state='Kerala',
            benefit_type='Cash',
            brief_description='This is a test scheme',
            eligibility='Students from low income families'
        )

    def test_scheme_list_page_loads(self):
        response = self.client.get(reverse('schemes:scheme_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Scheme')

    def test_scheme_detail_page_loads(self):
        response = self.client.get(reverse('schemes:scheme_detail', args=[self.scheme.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Scheme')

    def test_scheme_search_works(self):
        response = self.client.get(reverse('schemes:scheme_list'), {'q': 'student'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Scheme')