from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from django.utils.crypto import get_random_string
import string
from .forms import RegisterForm
from django.contrib.auth import get_user_model
from .models import CustomUser

User = get_user_model()

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False  # Require OTP
            user.save()
            messages.success(request, f'OTP sent to {user.email}! Check your email/console.')
            return redirect('verify_otp', user_id=user.id)
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def verify_otp(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        otp = request.POST['otp'].strip()
        
        if (otp == user.otp and 
            user.otp_expiry and 
            user.otp_expiry > timezone.now()):
            user.is_active = True
            user.is_verified = True
            user.otp = ''
            user.otp_expiry = None
            user.save()
            login(request, user)
            messages.success(request, 'Account verified! Welcome to MovieRecs!')
            return redirect('home')  # Redirect to home instead of dashboard
        else:
            messages.error(request, 'Invalid or expired OTP. Please try again.')
    
    return render(request, 'accounts/verify_otp.html', {'user': user})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username'].strip()
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if not user.is_active:
                messages.error(request, 'Please verify your account first using OTP.')
                return redirect('verify_otp', user_id=user.id)
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username/email or password.')
    
    return render(request, 'accounts/login.html')

@login_required
def user_logout(request):
    username = request.user.username
    logout(request)
    messages.success(request, f'Goodbye, {username}! See you soon!')
    return redirect('home')

@login_required
def dashboard(request):
    from movies.models import Movie, Watchlist
    
    # Get user's watchlist and ratings
    watchlist_movies = Watchlist.objects.filter(user=request.user).select_related('movie')[:10]
    total_watchlist = Watchlist.objects.filter(user=request.user).count()
    
    context = {
        'watchlist_movies': watchlist_movies,
        'total_watchlist': total_watchlist,
        'user': request.user,
    }
    return render(request, 'accounts/dashboard.html', context)
