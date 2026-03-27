from django.urls import path
from . import views

urlpatterns = [
    path('view_all/', views.view_all_projects, name='view_all_projects'),
    path('create_edit/', views.create_edit_project, name='create_edit_project'),
    path('view_projects/', views.view_projects, name='view_projects'),

    path('task_view/<int:project_id>/', views.view_tasks, name='view_tasks'),
]