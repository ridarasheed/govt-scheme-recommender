from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import UserProfile


class UserAuthTest(TestCase):
    def test_register_page_loads(self):
        response = self.client.get(reverse('users:register'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('users:login'))
        self.assertEqual(response.status_code, 200)

    def test_profile_requires_login(self):
        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, 302)


class UserProfileTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.profile = UserProfile.objects.create(user=self.user)

    def test_profile_update(self):
        self.client.login(username='testuser', password='testpass123')

        response = self.client.post(reverse('users:profile'), {
            'age': 22,
            'gender': 'Female',
            'state': 'Kerala',
            'caste': 'OBC',
            'annual_income': 'Below 1 LPA',
            'occupation': 'Student',
            'residence_type': 'Urban',
            'is_bpl': True,
            'is_differently_abled': False,
            'is_minority': False,
            'is_student': True,
            'is_farmer': False,
            'is_senior_citizen': False,
        })

        self.assertEqual(response.status_code, 302)

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.age, 22)
        self.assertEqual(self.profile.state, 'Kerala')
        self.assertEqual(self.profile.occupation, 'Student')