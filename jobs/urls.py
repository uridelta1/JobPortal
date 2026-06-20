from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('jobs/', views.job_list_view, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail_view, name='job_detail'),
    path('jobs/<int:pk>/apply/', views.apply_job_view, name='apply_job'),
    path('jobs/<int:pk>/save/', views.save_job_view, name='save_job'),
    path('applications/<int:pk>/withdraw/', views.withdraw_application_view, name='withdraw_application'),
]
