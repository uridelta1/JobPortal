from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from .models import Job, Category, Company, Application, SavedJob
from .forms import ApplicationForm, JobSearchForm


def home_view(request):
    featured_jobs = Job.objects.filter(is_active=True, is_featured=True).select_related('company', 'category')[:6]
    latest_jobs = Job.objects.filter(is_active=True).select_related('company', 'category')[:8]
    categories = Category.objects.all()
    total_jobs = Job.objects.filter(is_active=True).count()
    total_companies = Company.objects.count()
    domestic_count = Job.objects.filter(is_active=True, location_type='domestic').count()
    international_count = Job.objects.filter(is_active=True, location_type='international').count()
    return render(request, 'jobs/home.html', {
        'featured_jobs': featured_jobs,
        'latest_jobs': latest_jobs,
        'categories': categories,
        'stats': {
            'total_jobs': total_jobs,
            'total_companies': total_companies,
            'domestic': domestic_count,
            'international': international_count,
        }
    })


def job_list_view(request):
    form = JobSearchForm(request.GET)
    jobs = Job.objects.filter(is_active=True).select_related('company', 'category')

    query = request.GET.get('q', '')
    location_type = request.GET.get('location_type', '')
    category = request.GET.get('category', '')
    job_type = request.GET.get('job_type', '')
    experience = request.GET.get('experience', '')
    country = request.GET.get('country', '')

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company__name__icontains=query) |
            Q(skills_required__icontains=query) |
            Q(location__icontains=query)
        )
    if location_type:
        jobs = jobs.filter(location_type=location_type)
    if category:
        jobs = jobs.filter(category__slug=category)
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    if experience:
        jobs = jobs.filter(experience_level=experience)
    if country:
        jobs = jobs.filter(country__icontains=country)

    paginator = Paginator(jobs, 12)
    page = request.GET.get('page', 1)
    jobs_page = paginator.get_page(page)

    categories = Category.objects.all()
    return render(request, 'jobs/job_list.html', {
        'jobs': jobs_page,
        'categories': categories,
        'form': form,
        'total': jobs.count(),
        'query': query,
        'location_type': location_type,
        'selected_category': category,
        'job_type': job_type,
        'experience': experience,
    })


def job_detail_view(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    job.views_count += 1
    job.save(update_fields=['views_count'])

    has_applied = False
    is_saved = False
    if request.user.is_authenticated:
        has_applied = Application.objects.filter(user=request.user, job=job).exists()
        is_saved = SavedJob.objects.filter(user=request.user, job=job).exists()

    related_jobs = Job.objects.filter(
        is_active=True, category=job.category
    ).exclude(pk=job.pk).select_related('company')[:4]

    form = ApplicationForm()
    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'has_applied': has_applied,
        'is_saved': is_saved,
        'related_jobs': related_jobs,
        'form': form,
    })


@login_required
def apply_job_view(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if Application.objects.filter(user=request.user, job=job).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.job = job
            if not application.resume and request.user.resume:
                application.resume = request.user.resume
            application.save()
            messages.success(request, f'Successfully applied for {job.title}!')
            return redirect('dashboard')
    return redirect('job_detail', pk=pk)


@login_required
def save_job_view(request, pk):
    job = get_object_or_404(Job, pk=pk)
    saved, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved.delete()
        return JsonResponse({'saved': False, 'message': 'Job removed from saved list'})
    return JsonResponse({'saved': True, 'message': 'Job saved successfully'})


@login_required
def withdraw_application_view(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    application.status = 'withdrawn'
    application.save()
    messages.info(request, 'Application withdrawn.')
    return redirect('dashboard')
