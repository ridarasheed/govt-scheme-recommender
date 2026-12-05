# users/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

from .forms import UserRegisterForm, UserProfileForm
from .models import UserProfile


# ─────────────────────────────────────────
# REGISTER VIEW
# ─────────────────────────────────────────
def register_view(request):
    if request.user.is_authenticated:
        return redirect('recommender:recommend')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Account created successfully! Please complete your profile.')
            return redirect('users:profile')
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})


# ─────────────────────────────────────────
# LOGIN VIEW
# ─────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('recommender:recommend')

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('users:profile')
    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {'form': form})


# ─────────────────────────────────────────
# LOGOUT VIEW
# ─────────────────────────────────────────
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('users:login')


# ─────────────────────────────────────────
# PROFILE VIEW
# ─────────────────────────────────────────
@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('recommender:recommend')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'users/profile.html', {'form': form})