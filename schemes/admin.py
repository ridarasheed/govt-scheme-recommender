from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Scheme

admin.site.site_header = "AI Scheme Recommender Admin"
admin.site.site_title = "Scheme Recommender"
admin.site.index_title = "Welcome to the Admin Dashboard"


@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):

    list_display = [
        'scheme_name',
        'short_title',
        'colored_level',
        'state',
        'colored_benefit',
        'beneficiary_type',
    ]

    search_fields = [
        'scheme_name',
        'short_title',
        'state',
        'ministry',
        'department',
        'eligibility',
        'categories',
        'tags',
    ]

    list_filter = [
        'level',
        'benefit_type',
        'beneficiary_type',
        'state',
    ]

    list_per_page = 25

    fieldsets = (
        ('Identification', {
            'fields': ('slug', 'scheme_name', 'short_title'),
            'classes': ('wide',),
        }),
        ('Administrative', {
            'fields': ('level', 'state', 'ministry', 'department'),
            'classes': ('wide',),
        }),
        ('Beneficiary', {
            'fields': ('beneficiary_type', 'target_beneficiaries'),
            'classes': ('wide',),
        }),
        ('Benefits', {
            'fields': ('benefit_type', 'benefits'),
            'classes': ('wide', 'collapse'),
        }),
        ('Description', {
            'fields': ('brief_description', 'detailed_description'),
            'classes': ('wide', 'collapse'),
        }),
        ('Eligibility', {
            'fields': ('eligibility', 'exclusions'),
            'classes': ('wide', 'collapse'),
        }),
        ('Categories', {
            'fields': ('categories', 'sub_categories', 'tags'),
            'classes': ('wide', 'collapse'),
        }),
        ('Application', {
            'fields': ('application_mode', 'application_process', 'documents_required'),
            'classes': ('wide', 'collapse'),
        }),
        ('References', {
            'fields': ('references', 'source_url'),
            'classes': ('wide', 'collapse'),
        }),
        ('Dates', {
            'fields': ('scheme_open_date', 'scheme_close_date', 'dbt_scheme', 'faq_count'),
            'classes': ('wide',),
        }),
    )

    def colored_level(self, obj):
        colors = {
            'Central': '#0d6efd',
            'State': '#198754',
            'State/ UT': '#fd7e14',
        }
        color = colors.get(obj.level, '#6c757d')
        return mark_safe(
            f'<span style="background:{color};color:white;padding:4px 12px;border-radius:20px;font-size:0.8rem;">'
            f'{obj.level or "N/A"}</span>'
        )
    colored_level.short_description = 'Level'

    def colored_benefit(self, obj):
        colors = {
            'Cash': '#198754',
            'In Kind': '#0d6efd',
            'Composite': '#6f42c1',
        }
        color = colors.get(obj.benefit_type, '#6c757d')
        return mark_safe(
            f'<span style="background:{color};color:white;padding:4px 12px;border-radius:20px;font-size:0.8rem;">'
            f'{obj.benefit_type or "N/A"}</span>'
        )
    colored_benefit.short_description = 'Benefit Type'