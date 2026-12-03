from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-project/', views.add_project, name='add_project'),
    path('projects/', views.project_list, name='project_list'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('projects/<int:pk>/edit/', views.edit_project, name='edit_project'),
    path('projects/<int:pk>/delete/', views.delete_project, name='delete_project'),
    path('analytics/', views.analytics, name='analytics'),

    path('users/', views.manage_users, name='manage_users'),
    path(
    'users/<int:user_id>/delete/',
    views.delete_user,
    name='delete_user',
    
),
path(
    'users/<int:user_id>/change-role/',
    views.change_user_role,
    name='change_user_role'
),
]