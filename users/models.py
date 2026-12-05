# users/models.py

from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    # ─────────────────────────────────────────
    # PERSONAL INFORMATION
    # ─────────────────────────────────────────
    age = models.IntegerField(
        null=True,
        blank=True
    )

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        null=True,
        blank=True
    )

    state = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # SOCIO ECONOMIC INFORMATION
    # ─────────────────────────────────────────
    CASTE_CHOICES = [
        ('General', 'General'),
        ('OBC', 'OBC'),
        ('SC', 'SC'),
        ('ST', 'ST'),
        ('Other', 'Other'),
    ]
    caste = models.CharField(
        max_length=50,
        choices=CASTE_CHOICES,
        null=True,
        blank=True
    )

    INCOME_CHOICES = [
        ('Below 1 LPA', 'Below 1 LPA'),
        ('1-2.5 LPA', '1-2.5 LPA'),
        ('2.5-5 LPA', '2.5-5 LPA'),
        ('5-10 LPA', '5-10 LPA'),
        ('Above 10 LPA', 'Above 10 LPA'),
    ]
    annual_income = models.CharField(
        max_length=50,
        choices=INCOME_CHOICES,
        null=True,
        blank=True
    )

    OCCUPATION_CHOICES = [
        ('Student', 'Student'),
        ('Farmer', 'Farmer'),
        ('Self Employed', 'Self Employed'),
        ('Salaried', 'Salaried'),
        ('Business', 'Business'),
        ('Unemployed', 'Unemployed'),
        ('Retired', 'Retired'),
        ('Other', 'Other'),
    ]
    occupation = models.CharField(
        max_length=50,
        choices=OCCUPATION_CHOICES,
        null=True,
        blank=True
    )

    RESIDENCE_CHOICES = [
        ('Rural', 'Rural'),
        ('Urban', 'Urban'),
        ('Semi-Urban', 'Semi-Urban'),
    ]
    residence_type = models.CharField(
        max_length=50,
        choices=RESIDENCE_CHOICES,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # SPECIAL CATEGORIES
    # ─────────────────────────────────────────
    is_bpl = models.BooleanField(
        default=False,
        verbose_name='BPL Category'
    )
    is_differently_abled = models.BooleanField(
        default=False,
        verbose_name='Differently Abled'
    )
    is_minority = models.BooleanField(
        default=False,
        verbose_name='Minority Community'
    )
    is_student = models.BooleanField(
        default=False,
        verbose_name='Student'
    )
    is_farmer = models.BooleanField(
        default=False,
        verbose_name='Farmer'
    )
    is_senior_citizen = models.BooleanField(
        default=False,
        verbose_name='Senior Citizen (60+)'
    )

    # ─────────────────────────────────────────
    # TIMESTAMP
    # ─────────────────────────────────────────
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Profile"

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

class SavedScheme(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='saved_schemes'
    )
    scheme = models.ForeignKey(
        'schemes.Scheme',
        on_delete=models.CASCADE,
        related_name='saved_by'
    )
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'scheme')
        ordering = ['-saved_at']
        verbose_name = 'Saved Scheme'
        verbose_name_plural = 'Saved Schemes'

    def __str__(self):
        return f"{self.user.username} → {self.scheme.scheme_name}"