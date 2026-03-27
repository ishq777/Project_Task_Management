from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Count, Q
from .serializers import TaskSerializer, ProjectSerializer
from .models import Project, Task
from rest_framework.filters import SearchFilter, OrderingFilter

class ProjectViewSet(viewsets.ModelViewSet):

    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    # filter_backends = [SearchFilter, OrderingFilter]
    # search_field = ['project_uid']
    # ordering_fields = ['project_uid']


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer