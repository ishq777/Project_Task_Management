from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "home.html")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("view_all_projects")

    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("view_all_projects")
        else:
            error = "Invalid credentials"

    return render(request, "login.html", {"error": error})


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")