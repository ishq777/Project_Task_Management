from django import forms
from django.forms import inlineformset_factory
from .models import Project, Task


class ProjectForm(forms.ModelForm):
    class Meta:

        model = Project
        fields = "__all__"


class EditProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['description', 'end_date']



class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        exclude = ['user_id']



ProjectTaskFormSet = inlineformset_factory(Project,Task, form=TaskForm, extra=1, can_delete=True)


