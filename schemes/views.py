# schemes/views.py
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from users.models import SavedScheme
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from .models import Scheme


def clean_text(value):
    if value is None:
        return ''
    if isinstance(value, str) and value.strip().lower() in ['nan', 'none', 'null', '']:
        return ''
    return value


def format_as_points(value):
    """
    Converts text separated by | or ; or numbered items
    into clean line-by-line bullet points
    """
    text = clean_text(value)
    if not text:
        return ''

    # Split by common separators
    separators = ['|', ';', '•', '●']
    for sep in separators:
        if sep in text:
            lines = text.split(sep)
            lines = [line.strip() for line in lines if line.strip()]
            if len(lines) > 1:
                return lines

    # Try splitting by numbered patterns like "1." "2." etc
    import re
    numbered = re.split(r'\d+[\.\)]\s*', text)
    numbered = [line.strip() for line in numbered if line.strip()]
    if len(numbered) > 1:
        return numbered

    # If no separator found return as single item list
    return [text]


def scheme_list(request):
    query = request.GET.get('q', '').strip()
    state = request.GET.get('state', '').strip()
    level = request.GET.get('level', '').strip()
    benefit_type = request.GET.get('benefit_type', '').strip()

    schemes = Scheme.objects.all()

    if query:
        schemes = schemes.filter(
            Q(scheme_name__icontains=query) |
            Q(short_title__icontains=query) |
            Q(categories__icontains=query) |
            Q(sub_categories__icontains=query) |
            Q(target_beneficiaries__icontains=query) |
            Q(eligibility__icontains=query) |
            Q(brief_description__icontains=query)
        )

    if state:
        schemes = schemes.filter(state__iexact=state)

    if level:
        schemes = schemes.filter(level__iexact=level)

    if benefit_type:
        schemes = schemes.filter(benefit_type__iexact=benefit_type)

    states = (
        Scheme.objects
        .exclude(state__isnull=True)
        .exclude(state__exact='')
        .exclude(state__iexact='nan')
        .values_list('state', flat=True)
        .distinct()
        .order_by('state')
    )

    levels = (
        Scheme.objects
        .exclude(level__isnull=True)
        .exclude(level__exact='')
        .exclude(level__iexact='nan')
        .values_list('level', flat=True)
        .distinct()
        .order_by('level')
    )

    benefit_types = (
        Scheme.objects
        .exclude(benefit_type__isnull=True)
        .exclude(benefit_type__exact='')
        .exclude(benefit_type__iexact='nan')
        .values_list('benefit_type', flat=True)
        .distinct()
        .order_by('benefit_type')
    )

    paginator = Paginator(schemes, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    for scheme in page_obj.object_list:
        scheme.scheme_name = clean_text(scheme.scheme_name)
        scheme.short_title = clean_text(scheme.short_title)
        scheme.state = clean_text(scheme.state)
        scheme.level = clean_text(scheme.level)
        scheme.benefit_type = clean_text(scheme.benefit_type)
        scheme.brief_description = clean_text(scheme.brief_description)

    context = {
        'page_obj': page_obj,
        'total_count': schemes.count(),
        'query': query,
        'states': states,
        'levels': levels,
        'benefit_types': benefit_types,
        'selected_state': state,
        'selected_level': level,
        'selected_benefit_type': benefit_type,
    }
    return render(request, 'schemes/scheme_list.html', context)


def scheme_detail(request, slug):
    scheme = get_object_or_404(Scheme, slug=slug)

    # Check if user has saved this scheme
    is_saved = False
    if request.user.is_authenticated:
        is_saved = SavedScheme.objects.filter(
            user=request.user,
            scheme=scheme
        ).exists()

    # Clean all text fields
    text_fields = [
        'scheme_name', 'short_title', 'level', 'state',
        'ministry', 'department', 'beneficiary_type',
        'target_beneficiaries', 'benefit_type', 'categories',
        'sub_categories', 'tags', 'brief_description',
        'detailed_description', 'dbt_scheme', 'source_url',
        'application_mode', 'scheme_open_date', 'scheme_close_date',
    ]

    for field in text_fields:
        setattr(scheme, field, clean_text(getattr(scheme, field)))

    benefits_list = format_as_points(scheme.benefits)
    eligibility_list = format_as_points(scheme.eligibility)
    exclusions_list = format_as_points(scheme.exclusions)
    application_list = format_as_points(scheme.application_process)
    documents_list = format_as_points(scheme.documents_required)
    references_list = format_as_points(scheme.references)

    context = {
        'scheme': scheme,
        'is_saved': is_saved,
        'benefits_list': benefits_list,
        'eligibility_list': eligibility_list,
        'exclusions_list': exclusions_list,
        'application_list': application_list,
        'documents_list': documents_list,
        'references_list': references_list,
    }
    return render(request, 'schemes/scheme_detail.html', context)

@login_required
def save_scheme(request, slug):
    scheme = get_object_or_404(Scheme, slug=slug)
    saved, created = SavedScheme.objects.get_or_create(
        user=request.user,
        scheme=scheme
    )
    if not created:
        saved.delete()
        return JsonResponse({'status': 'unsaved'})
    return JsonResponse({'status': 'saved'})


@login_required
def saved_schemes_list(request):
    saved = SavedScheme.objects.filter(user=request.user).select_related('scheme')
    context = {
        'saved_schemes': saved,
        'total_saved': saved.count(),
    }
    return render(request, 'schemes/saved_schemes.html', context)