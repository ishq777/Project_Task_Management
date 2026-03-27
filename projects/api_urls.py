from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import TaskViewSet, ProjectViewSet


router = DefaultRouter()
router.register('projects', ProjectViewSet, basename='projects')
router.register('tasks', TaskViewSet, basename='tasks')

urlpatterns = [

    path('', include(router.urls)),
]