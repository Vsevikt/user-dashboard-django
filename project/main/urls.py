from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('theme/<str:theme>/', views.change_theme, name='change_theme'),
    path('delete-username/', views.delete_username, name='delete_username'),
    path('statistics', views.statistics, name='statistics'),
    path('rules/', views.rules, name='rules'),
    path('accept-rules/', views.accept_rules, name='accept_rules'),
    path('language/<str:language>/', views.change_language, name='change_language'),
]