from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter', 'resume']
        widgets = {
            'cover_letter': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 6,
                'placeholder': 'Tell the employer why you are the perfect fit for this role...'
            }),
            'resume': forms.FileInput(attrs={'class': 'form-input'}),
        }


class JobSearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'placeholder': 'Job title, company or skill...',
        'class': 'search-input'
    }))
    location_type = forms.ChoiceField(required=False, choices=[
        ('', 'All Locations'),
        ('domestic', 'In Country (India)'),
        ('international', 'International'),
        ('remote', 'Remote'),
    ], widget=forms.Select(attrs={'class': 'filter-select'}))
    job_type = forms.ChoiceField(required=False, choices=[
        ('', 'All Types'),
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('freelance', 'Freelance'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
    ], widget=forms.Select(attrs={'class': 'filter-select'}))
    experience = forms.ChoiceField(required=False, choices=[
        ('', 'All Levels'),
        ('entry', 'Entry Level'),
        ('junior', 'Junior'),
        ('mid', 'Mid Level'),
        ('senior', 'Senior'),
        ('lead', 'Lead / Principal'),
        ('executive', 'Executive'),
    ], widget=forms.Select(attrs={'class': 'filter-select'}))
