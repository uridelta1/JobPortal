from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, default='briefcase')
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Company(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200)
    industry = models.CharField(max_length=100, blank=True)
    size = models.CharField(max_length=50, blank=True,
        choices=[('1-10', '1-10'), ('11-50', '11-50'), ('51-200', '51-200'),
                 ('201-500', '201-500'), ('500+', '500+')])
    founded_year = models.PositiveIntegerField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.name


class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('freelance', 'Freelance'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
    ]
    EXPERIENCE_CHOICES = [
        ('entry', 'Entry Level'),
        ('junior', 'Junior (1-2 yrs)'),
        ('mid', 'Mid Level (3-5 yrs)'),
        ('senior', 'Senior (5+ yrs)'),
        ('lead', 'Lead / Principal'),
        ('executive', 'Executive'),
    ]
    LOCATION_TYPE = [
        ('domestic', 'In Country'),
        ('international', 'International'),
        ('remote', 'Remote / Anywhere'),
    ]

    title = models.CharField(max_length=200)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='jobs')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='jobs')
    description = models.TextField()
    requirements = models.TextField()
    responsibilities = models.TextField(blank=True)
    benefits = models.TextField(blank=True)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='mid')
    location_type = models.CharField(max_length=20, choices=LOCATION_TYPE, default='domestic')
    location = models.CharField(max_length=200)
    country = models.CharField(max_length=100, default='India')
    salary_min = models.PositiveIntegerField(blank=True, null=True)
    salary_max = models.PositiveIntegerField(blank=True, null=True)
    salary_currency = models.CharField(max_length=10, default='INR')
    skills_required = models.TextField(help_text="Comma separated skills")
    deadline = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name='posted_jobs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} at {self.company.name}"

    @property
    def skills_list(self):
        return [s.strip() for s in self.skills_required.split(',') if s.strip()]

    @property
    def salary_display(self):
        if self.salary_min and self.salary_max:
            return f"{self.salary_currency} {self.salary_min:,} - {self.salary_max:,}"
        elif self.salary_min:
            return f"From {self.salary_currency} {self.salary_min:,}"
        return "Negotiable"

    @property
    def get_location_badge(self):
        badges = {'domestic': '🇮🇳 India', 'international': '🌍 International', 'remote': '🌐 Remote'}
        return badges.get(self.location_type, self.location_type)


class Application(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewing', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('interview', 'Interview Scheduled'),
        ('offered', 'Offer Extended'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    cover_letter = models.TextField(blank=True)
    resume = models.FileField(upload_to='application_resumes/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ['user', 'job']
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.user.email} → {self.job.title}"

    @property
    def status_color(self):
        colors = {
            'pending': 'amber',
            'reviewing': 'blue',
            'shortlisted': 'purple',
            'interview': 'indigo',
            'offered': 'green',
            'rejected': 'red',
            'withdrawn': 'gray',
        }
        return colors.get(self.status, 'gray')


class SavedJob(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='saved_jobs')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='saved_by')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'job']
        ordering = ['-saved_at']

    def __str__(self):
        return f"{self.user.email} saved {self.job.title}"
