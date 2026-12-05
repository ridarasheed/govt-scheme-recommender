# schemes/models.py

from django.db import models


class Scheme(models.Model):

    # ─────────────────────────────────────────
    # IDENTIFICATION FIELDS
    # ─────────────────────────────────────────
    slug = models.SlugField(
        max_length=255,
        unique=True,
        null=True,
        blank=True
    )
    scheme_name = models.CharField(
        max_length=500,
        null=True,
        blank=True
    )
    short_title = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # ADMINISTRATIVE FIELDS
    # ─────────────────────────────────────────
    LEVEL_CHOICES = [
        ('Central', 'Central'),
        ('State', 'State'),
        ('State/ UT', 'State/ UT'),
        ('Other', 'Other'),
    ]
    level = models.CharField(
        max_length=100,
        choices=LEVEL_CHOICES,
        null=True,
        blank=True
    )
    state = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    ministry = models.CharField(
        max_length=300,
        null=True,
        blank=True
    )
    department = models.CharField(
        max_length=300,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # BENEFICIARY FIELDS
    # ─────────────────────────────────────────
    BENEFICIARY_TYPE_CHOICES = [
        ('Individual', 'Individual'),
        ('Family', 'Family'),
        ('Infra', 'Infra'),
        ('Other', 'Other'),
    ]
    beneficiary_type = models.CharField(
        max_length=100,
        choices=BENEFICIARY_TYPE_CHOICES,
        null=True,
        blank=True
    )
    target_beneficiaries = models.TextField(
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # BENEFIT FIELDS
    # ─────────────────────────────────────────
    BENEFIT_TYPE_CHOICES = [
        ('Cash', 'Cash'),
        ('In Kind', 'In Kind'),
        ('Composite', 'Composite'),
        ('Other', 'Other'),
    ]
    benefit_type = models.CharField(
        max_length=100,
        choices=BENEFIT_TYPE_CHOICES,
        null=True,
        blank=True
    )
    benefits = models.TextField(
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # DESCRIPTION FIELDS
    # ─────────────────────────────────────────
    brief_description = models.TextField(
        null=True,
        blank=True
    )
    detailed_description = models.TextField(
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # ELIGIBILITY FIELDS
    # ─────────────────────────────────────────
    eligibility = models.TextField(
        null=True,
        blank=True
    )
    exclusions = models.TextField(
        null=True,
        blank=True
    )
    gender = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )
    caste = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )
    income_limit = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )
    residence_type = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    differently_abled = models.BooleanField(
        default=False,
        null=True,
        blank=True
    )
    bpl_category = models.BooleanField(
        default=False,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # CATEGORY FIELDS
    # ─────────────────────────────────────────
    categories = models.TextField(
        null=True,
        blank=True
    )
    sub_categories = models.TextField(
        null=True,
        blank=True
    )
    tags = models.TextField(
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # APPLICATION FIELDS
    # ─────────────────────────────────────────
    application_mode = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )
    application_process = models.TextField(
        null=True,
        blank=True
    )
    documents_required = models.TextField(
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # REFERENCE FIELDS
    # ─────────────────────────────────────────
    references = models.TextField(
        null=True,
        blank=True
    )
    source_url = models.URLField(
        max_length=500,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # SCHEME DATE FIELDS
    # ─────────────────────────────────────────
    scheme_open_date = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    scheme_close_date = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    # ─────────────────────────────────────────
    # ADDITIONAL FIELDS
    # ─────────────────────────────────────────
    dbt_scheme = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    faq_count = models.IntegerField(
        null=True,
        blank=True,
        default=0
    )

    # ─────────────────────────────────────────
    # TIMESTAMP FIELDS
    # ─────────────────────────────────────────
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['scheme_name']
        verbose_name = 'Scheme'
        verbose_name_plural = 'Schemes'

    def __str__(self):
        return self.scheme_name or self.short_title or self.slug or 'Unnamed Scheme'