from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Project, Task
from .forms import ProjectForm, ProjectTaskFormSet


#all projects
@login_required
def view_all_projects(request):

    if request.user.is_superuser:
        projects = Project.objects.all()
    else:
        projects = Project.objects.filter(user_id=request.user)

    return render(request, "projects/view_all_projects.html", {
        "projects": projects
    })


#Projects of user only
def view_projects(request):
    user_id = request.GET.get('uid')

    if user_id:
        projects = Project.objects.filter(user_id=request.user)
    else:
        projects = []

    return render(request, "projects/view_projects.html", {
        "projects": projects
    })


#Create project and tasks via forms
@login_required
def create_edit_project(request):

    if request.method == 'POST':
        project_form = ProjectForm(request.POST)
        formset = ProjectTaskFormSet(request.POST)

        if project_form.is_valid() and formset.is_valid():
            project = project_form.save(commit=False)
            project.user_id = request.user
            project.save()

            formset.instance = project
            formset.save()

            return redirect('view_all_projects')

    else:
        project_form = ProjectForm()
        formset = ProjectTaskFormSet()

    return render(request, 'projects/create_edit_projects.html', {
        'project_form': project_form,
        'formset': formset,
    })


#View tasks
def view_tasks(request):
    user_id = request.GET.get('user_id')
    project_id = request.GET.get('project_id')

    if user_id and project_id:
        tasks = Task.objects.filter(user_id=request.user, project_id=project_id)
    else:
        tasks = Task.objects.none()

    return render(request, 'projects/view_tasks.html', {
        'tasks': tasks
    })