from django.contrib import admin
from .models import Job, Company, Category, Application, SavedJob


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'industry', 'size']
    search_fields = ['name', 'location']


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location_type', 'job_type', 'experience_level', 'is_active', 'is_featured', 'created_at']
    list_filter = ['location_type', 'job_type', 'experience_level', 'is_active', 'is_featured', 'category']
    search_fields = ['title', 'company__name', 'location']
    list_editable = ['is_active', 'is_featured']
    date_hierarchy = 'created_at'


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'status', 'applied_at']
    list_filter = ['status']
    search_fields = ['user__email', 'job__title']
    list_editable = ['status']


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'saved_at']
