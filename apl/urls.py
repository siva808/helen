
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-guide/', views.add_guide, name='add_guide'),
    path('add-leader/', views.add_leader, name='add_leader'),
    path('add-trek/', views.add_trek, name='add_trek'),
    path('reminder-assessor/', views.reminder_assessor, name='reminder_assessor'),
    path('guides/',views.guides,name='guidess'),
    path('trek_leader_directory/',views.trek_leader_directory,name='trek_leader_directory')
    
]