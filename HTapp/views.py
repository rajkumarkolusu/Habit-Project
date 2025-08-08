from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import HT

# Create your views here.

def loginpage(request):
    if request.method == "POST":
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        
        validate_user = authenticate(username=username, password=password)
        if validate_user is not None:
            login(request, validate_user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
        
    return render(request, 'HTapp/login.html')


def home(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        new_HT = HT(user=request.user, HT_name=task)
        new_HT.save()
        
    all_Hts = HT.objects.filter(user=request.user)
    context = {
        'Hts' : all_Hts
    }
    # return render(request, 'HTapp/HT.html')
    return render(request, 'HTapp/HT.html', context)




def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if len(password) < 3:
            messages.error(request, "Password should be at least 3 (or) more characters long")
            return redirect('register')
        
        get_all_users_by_username = User.objects.filter(username=username)
        if get_all_users_by_username:
            messages.error(request, "User already exists, choose another username")
            return redirect('register')
        
        new_user = User.objects.create_user(username=username, email=email, password=password)
        new_user.save()
        messages.success(request, 'User successfully created account, login now')
        return redirect('login')
    return render(request, 'HTapp/register.html')



from django.contrib import messages
from django.shortcuts import redirect
from .models import HT

def delete_habit(request, habit_name):
    try:
        # Use filter to get a queryset of all matching habits
        habits = HT.objects.filter(user=request.user, HT_name=habit_name)
        
        # Check if any matching habits exist
        if habits.exists():
            # Delete all matching habits
            habits.delete()
            messages.success(request, f"Habit '{habit_name}' deleted successfully!")
        else:
            messages.error(request, f"Habit '{habit_name}' does not exist!")

    except Exception as e:
        # Catch any unexpected errors
        messages.error(request, f"An error occurred: {str(e)}")
    
    return redirect('home')  # Redirect to the desired page after deletion


from django.shortcuts import redirect
from .models import HT

def update_habit(request, habit_name):
    try:
        habit = HT.objects.get(user=request.user, HT_name=habit_name)
        habit.status = True  # Update the status to 'Completed'
        habit.save()
        messages.success(request, f"Habit '{habit_name}' marked as completed!")
    except HT.DoesNotExist:
        messages.error(request, f"Habit '{habit_name}' does not exist!")
    return redirect('home')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import HT

def edit_habit(request, habit_name):
    try:
        habit = HT.objects.get(user=request.user, HT_name=habit_name)
        if request.method == 'POST':
            new_name = request.POST.get('new_name')
            if new_name:
                habit.HT_name = new_name
                habit.save()
                messages.success(request, f"Habit renamed to '{new_name}'!")
                return redirect('home')
            else:
                messages.error(request, "New name cannot be empty!")
        return render(request, 'HTapp/edit_habit.html', {'habit': habit})
    except HT.DoesNotExist:
        messages.error(request, f"Habit '{habit_name}' not found!")
        return redirect('home')
