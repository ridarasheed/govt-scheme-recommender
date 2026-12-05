from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from users.models import UserProfile
from schemes.models import Scheme
from .engine import get_recommendations, get_scheme_index


class RecommendationEngineTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='rida',
            password='testpass123'
        )

        self.profile = UserProfile.objects.create(
            user=self.user,
            age=21,
            gender='Female',
            state='Kerala',
            caste='OBC',
            annual_income='Below 1 LPA',
            occupation='Student',
            residence_type='Urban',
            is_bpl=True,
            is_student=True
        )

        Scheme.objects.create(
            slug='student-scholarship',
            scheme_name='Student Scholarship Scheme',
            short_title='SSS',
            level='Central',
            state='Kerala',
            benefit_type='Cash',
            target_beneficiaries='Students',
            categories='Education',
            brief_description='Scholarship for students',
            benefits='Financial assistance',
            eligibility='Students from low income families'
        )

        Scheme.objects.create(
            slug='farmer-support',
            scheme_name='Farmer Support Scheme',
            short_title='FSS',
            level='State',
            state='Punjab',
            benefit_type='Cash',
            target_beneficiaries='Farmers',
            categories='Agriculture',
            brief_description='Support for farmers',
            benefits='Subsidy',
            eligibility='Farmers only'
        )

        get_scheme_index.cache_clear()

    def test_get_recommendations_returns_results(self):
        recommendations = get_recommendations(self.profile, top_n=5)
        self.assertTrue(len(recommendations) > 0)
        self.assertEqual(recommendations[0]['scheme'].scheme_name, 'Student Scholarship Scheme')

    def test_recommendation_page_loads(self):
        self.client.login(username='rida', password='testpass123')
        response = self.client.get(reverse('recommender:recommend'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Personalized Scheme Recommendations')