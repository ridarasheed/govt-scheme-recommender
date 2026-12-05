from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import UserProfile
from .models import SavedScheme

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = [
        'get_name',
        'get_username',
        'age',
        'gender',
        'state',
        'occupation',
        'income_badge',
        'flags',
    ]

    search_fields = [
        'user__username',
        'user__first_name',
        'user__last_name',
        'state',
        'occupation',
    ]

    list_filter = [
        'gender',
        'caste',
        'occupation',
        'residence_type',
        'annual_income',
        'is_bpl',
        'is_differently_abled',
        'is_minority',
        'is_student',
        'is_farmer',
        'is_senior_citizen',
    ]

    list_per_page = 25

    fieldsets = (
        ('Account', {
            'fields': ('user',),
            'classes': ('wide',),
        }),
        ('Personal Info', {
            'fields': ('age', 'gender', 'state'),
            'classes': ('wide',),
        }),
        ('Economic Info', {
            'fields': ('caste', 'annual_income', 'occupation', 'residence_type'),
            'classes': ('wide',),
        }),
        ('Special Categories', {
            'fields': (
                'is_bpl',
                'is_differently_abled',
                'is_minority',
                'is_student',
                'is_farmer',
                'is_senior_citizen',
            ),
            'classes': ('wide',),
        }),
    )

    def get_name(self, obj):
        name = f"{obj.user.first_name} {obj.user.last_name}".strip()
        return name if name else obj.user.username
    get_name.short_description = 'Name'

    def get_username(self, obj):
        return obj.user.username
    get_username.short_description = 'Username'

    def income_badge(self, obj):
        if not obj.annual_income:
            return '-'
        colors = {
            'Below 1 LPA': '#dc3545',
            '1-2.5 LPA': '#fd7e14',
            '2.5-5 LPA': '#ffc107',
            '5-10 LPA': '#198754',
            'Above 10 LPA': '#0d6efd',
        }
        color = colors.get(obj.annual_income, '#6c757d')
        return mark_safe(
            f'<span style="background:{color};color:white;padding:3px 10px;border-radius:20px;font-size:0.78rem;">'
            f'{obj.annual_income}</span>'
        )
    income_badge.short_description = 'Income'

    def flags(self, obj):
        flag_list = []

        flag_config = [
            (obj.is_bpl, 'BPL', '#dc3545'),
            (obj.is_differently_abled, 'Disabled', '#0d6efd'),
            (obj.is_minority, 'Minority', '#6f42c1'),
            (obj.is_student, 'Student', '#fd7e14'),
            (obj.is_farmer, 'Farmer', '#198754'),
            (obj.is_senior_citizen, 'Senior', '#0d6efd'),
        ]

        for condition, label, color in flag_config:
            if condition:
                flag_list.append(
                    f'<span style="background:{color};color:white;padding:3px 8px;'
                    f'border-radius:10px;font-size:0.75rem;margin:2px;">{label}</span>'
                )

        return mark_safe(' '.join(flag_list)) if flag_list else '-'
    flags.short_description = 'Categories'


@admin.register(SavedScheme)
class SavedSchemeAdmin(admin.ModelAdmin):
    list_display = ['user', 'scheme', 'saved_at']
    search_fields = ['user__username', 'scheme__scheme_name']
    list_filter = ['saved_at']