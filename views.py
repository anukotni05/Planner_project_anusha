from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Task
from django.contrib.auth import authenticate,login
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')   # ✅ safe
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Password match check
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Check existing user
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        user.save()

        return redirect('index')

    return render(request, 'register.html')

@login_required(login_url='index')
def dashboard(request):
    if request.method=="POST":
        Task.objects.create(
            user=request.user,
            name=request.POST['task'],
            date=request.POST['date']
        )
    tasks = Task.objects.filter(user=request.user)
    return render(request,'dashboard.html',{'tasks':tasks})

def user_logout(request):
    logout(request)
    return redirect('index')
def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')  # already logged in

    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'index.html')

def delete_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)
    task.delete()
    return redirect('dashboard')
def edit_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == "POST":
        task.name = request.POST['task']
        task.date = request.POST['date']
        task.save()
        return redirect('dashboard')

    return render(request, 'edit.html', {'task': task})