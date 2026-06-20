from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import RegisterForm, LoginForm, ProfileUpdateForm
from jobs.models import Application, SavedJob
from django.middleware.csrf import get_token
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def register_view(request):
    csrf_token = get_token(request)

    # Redirect if already logged in
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            # ✅ Send Welcome Email (HTML Template)
            try:
                subject = "Welcome to JobPortal!"
                from_email = settings.DEFAULT_FROM_EMAIL
                to = [user.email]

                # Render HTML template
                html_content = render_to_string(
                    'emails/welcome_email.html',
                    {'user': user}
                )

                # Plain text fallback
                text_content = strip_tags(html_content)

                # Send email
                email = EmailMultiAlternatives(
                    subject,
                    text_content,
                    from_email,
                    to
                )
                email.attach_alternative(html_content, "text/html")
                email.send()

            except Exception as e:
                messages.warning(
                    request,
                    'Account created but welcome email could not be sent.'
                )

            messages.success(
                request,
                f'Welcome {user.get_full_name()}! Your account has been created.'
            )
            return redirect('dashboard')

        else:
            messages.error(request, 'Please correct the errors below.')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name()}!')
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid email or password.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def dashboard_view(request):
    user = request.user
    applications = Application.objects.filter(user=user).select_related('job').order_by('-applied_at')
    saved_jobs = SavedJob.objects.filter(user=user).select_related('job').order_by('-saved_at')
    stats = {
        'total_applications': applications.count(),
        'pending': applications.filter(status='pending').count(),
        'shortlisted': applications.filter(status='shortlisted').count(),
        'rejected': applications.filter(status='rejected').count(),
        'saved_jobs': saved_jobs.count(),
    }
    # Profile completion
    profile_fields = [user.bio, user.phone, user.location, user.skills, user.resume]
    filled = sum(1 for f in profile_fields if f)
    profile_pct = int(filled / 5 * 100)
    return render(request, 'accounts/dashboard.html', {
        'applications': applications[:10],
        'saved_jobs': saved_jobs[:6],
        'stats': stats,
        'profile_pct': profile_pct,
    })


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'accounts/profile.html', {'form': form})
