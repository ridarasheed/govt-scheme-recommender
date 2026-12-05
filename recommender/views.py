# recommender/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from users.models import UserProfile
from .engine import get_recommendations


@login_required
def recommend_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    # Basic profile check
    if not any([
        profile.age,
        profile.gender,
        profile.state,
        profile.occupation,
        profile.caste,
        profile.annual_income,
    ]):
        messages.warning(request, "Please complete your profile first to get recommendations.")
        return redirect('users:profile')

    recommendations = get_recommendations(profile, top_n=12)

    context = {
        'profile': profile,
        'recommendations': recommendations,
    }
    return render(request, 'recommender/results.html', context)