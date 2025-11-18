
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.forms import AuthenticationForm
# from django.contrib.auth.models import User
# from .forms import HireForm, ApplyForm, RegisterUserForm

# def user_home(request):
#     return render(request, 'user.html')

# def adopt(request):
#     return render(request, 'adopt.html')

# def hire(request):
#     if request.method == 'POST':
#         form = HireForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'You have registered successfully.')
#             return redirect('hire')
#         else:
#             messages.error(request, 'Please fix the errors below.')
#     else:
#         form = HireForm()
#     return render(request, 'hire.html', {'form': form})

# def register_view(request):
#     if request.method == 'POST':
#         form = RegisterUserForm(request.POST)
#         if form.is_valid():
#             user = User.objects.create_user(
#                 username=form.cleaned_data['username'],
#                 email=form.cleaned_data['email'],
#                 password=form.cleaned_data['password']
#             )
#             messages.success(request, 'Registered successfully. You can now log in.')
#             return redirect('login')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = RegisterUserForm()
#     return render(request, 'register.html', {'form': form})

# def login_view(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             messages.success(request, 'Logged in successfully.')
#             return redirect('user')
#         else:
#             messages.error(request, 'Invalid credentials.')
#     else:
#         form = AuthenticationForm()
#     return render(request, 'login.html', {'form': form})

# def logout_view(request):
#     logout(request)
#     messages.info(request, 'You have been logged out.')
#     return redirect('user')

# def apply_view(request):
#     if request.method == 'POST':
#         form = ApplyForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Your application has been submitted.')
#             return redirect('apply_form')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = ApplyForm()
#     return render(request, 'apply.html', {'form': form})


# from django.views.decorators.http import require_GET
# from django.http import Http404

# @require_GET
# def static_page(request, template_name):
#     try:
#         return render(request, template_name)
#     except Exception:
#         raise Http404()

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.forms import AuthenticationForm
# from django.contrib.auth.models import User
# from .forms import HireForm, ApplyForm, RegisterUserForm


# # 🏠 Home Page
# def user_home(request):
#     return render(request, 'user.html')


# # 🛠 Adopt / Buy Page
# def adopt(request):
#     new_arrivals = [
#         {'img': 'images/buy1.webp', 'name': 'Pipes'},
#         {'img': 'images/buy2.webp', 'name': 'Pipe Wrench'},
#         {'img': 'images/buy3.jpg', 'name': 'Hole Saw Kit'},
#     ]

#     products = [
#         {'img': 'images/buy4.webp', 'title': 'Flaring and Skwaging Tools', 'desc': 'Used to tighten small pipes.'},
#         {'img': 'images/buy5.webp', 'title': 'Wash Basin', 'desc': 'Ceramic, Porcelain — ensuring durability and a glossy, easy-to-clean surface.'},
#         {'img': 'images/buy6.webp', 'title': 'Commode', 'desc': 'Durable ceramic offering a stain-resistant surface.'},
#         {'img': 'images/buy7.webp', 'title': 'Lateral Pipes', 'desc': 'Secondary pipes branching from the main water system to different areas.'},
#         {'img': 'images/buy8.webp', 'title': 'Supply Lines', 'desc': 'Flexible tubes connecting water system to fixtures.'},
#         {'img': 'images/buy9.webp', 'title': 'Drain Auger', 'desc': 'Used to clear clogs in plumbing systems.'},
#     ]

#     return render(request, 'adopt.html', {'new_arrivals': new_arrivals, 'products': products})


# # 🔧 Hire Service Page
# def hire(request):
#     if request.method == 'POST':
#         form = HireForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Your plumbing service has been booked successfully!')
#             return redirect('hire')
#         else:
#             messages.error(request, 'Please fix the errors below.')
#     else:
#         form = HireForm()
#     return render(request, 'hire.html', {'form': form})


# # 🧍 Register User Page
# def register_view(request):
#     if request.method == 'POST':
#         form = RegisterUserForm(request.POST)
#         if form.is_valid():
#             User.objects.create_user(
#                 username=form.cleaned_data['username'],
#                 email=form.cleaned_data['email'],
#                 password=form.cleaned_data['password']
#             )
#             messages.success(request, 'Registered successfully! You can now log in.')
#             return redirect('login')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = RegisterUserForm()
#     return render(request, 'register.html', {'form': form})


# # 🔐 Login Page
# def login_view(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             messages.success(request, f'Welcome back, {user.username}!')
#             return redirect('user')
#         else:
#             messages.error(request, 'Invalid username or password.')
#     else:
#         form = AuthenticationForm()
#     return render(request, 'login.html', {'form': form})


# # 🚪 Logout Function
# def logout_view(request):
#     logout(request)
#     messages.info(request, 'You have been logged out successfully.')
#     return redirect('user')


# # 🧰 Apply as Caretaker / Plumber
# def apply_view(request):
#     if request.method == 'POST':
#         form = ApplyForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Your application has been submitted successfully!')
#             return redirect('apply_form')
#         else:
#             messages.error(request, 'Please correct the errors below.')
#     else:
#         form = ApplyForm()
#     return render(request, 'apply.html', {'form': form})


# # 🧾 Static pages (optional)
# from django.views.decorators.http import require_GET
# from django.http import Http404

# @require_GET
# def static_page(request, template_name):
#     """Render any static page dynamically, e.g., 'about.html'."""
#     try:
#         return render(request, template_name)
#     except Exception:
#         raise Http404("Page not found")
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .forms import HireForm, ApplyForm, RegisterUserForm
from django.views.decorators.http import require_GET
from django.http import Http404


# 🏠 Home Page
def user_home(request):
    return render(request, 'user.html')


# 🛠 Adopt / Buy Page
def adopt(request):
    new_arrivals = [
        {'img': 'images/buy1.webp', 'name': 'Pipes'},
        {'img': 'images/buy2.webp', 'name': 'Pipe Wrench'},
        {'img': 'images/buy3.jpg', 'name': 'Hole Saw Kit'},
    ]

    products = [
        {'img': 'images/buy4.webp', 'title': 'Flaring and Skwaging Tools', 'desc': 'Used to tighten small pipes.'},
        {'img': 'images/buy5.webp', 'title': 'Wash Basin', 'desc': 'Ceramic, Porcelain — ensuring durability and a glossy, easy-to-clean surface.'},
        {'img': 'images/buy6.webp', 'title': 'Commode', 'desc': 'Durable ceramic offering a stain-resistant surface.'},
        {'img': 'images/buy7.webp', 'title': 'Lateral Pipes', 'desc': 'Secondary pipes branching from the main water system to different areas.'},
        {'img': 'images/buy8.webp', 'title': 'Supply Lines', 'desc': 'Flexible tubes connecting water system to fixtures.'},
        {'img': 'images/buy9.webp', 'title': 'Drain Auger', 'desc': 'Used to clear clogs in plumbing systems.'},
    ]

    return render(request, 'adopt.html', {
        'new_arrivals': new_arrivals,
        'products': products
    })


# 🔧 Hire Service Page
def hire(request):
    if request.method == 'POST':
        form = HireForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your plumbing service has been booked successfully!')
            return redirect('hire')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = HireForm()

    # Context for plumber services, services list, and plumbers
    plumber_services = [
        {'image': 'images/draining.webp', 'title': 'Drain Cleaning', 'description': 'Quick and effective drain unclogging services.'},
        {'image': 'images/plumbing.webp', 'title': 'Plumbing Repairs', 'description': 'Professional repair of leaks, fixtures, and pipes.'},
        {'image': 'images/sewer.webp', 'title': 'Sewer Line Repair', 'description': 'Advanced tools for sewer pipe maintenance.'},
        {'image': 'images/repairs.webp', 'title': 'Emergency Plumbing', 'description': '24/7 emergency repair services for leaks or bursts.'},
    ]

    services = [
        {'image': 'images/draining.webp', 'title': 'Drain Cleaning'},
        {'image': 'images/plumbing.webp', 'title': 'Plumbing Repairs'},
        {'image': 'images/toilet.webp', 'title': 'Toilet Repair'},
        {'image': 'images/sewer.webp', 'title': 'Sewer Line Repair'},
        {'image': 'images/emg.webp', 'title': 'Emergency Repair'},
        {'image': 'images/leak.webp', 'title': 'Leak Detection'},
    ]

    plumbers = [
        {'image': 'images/h1.jpg', 'name': 'Alex', 'experience': 2, 'description': 'Specialist in residential pipe systems.'},
        {'image': 'images/h2.jpg', 'name': 'Ruby', 'experience': 3, 'description': 'Expert in sanitation and maintenance.'},
        {'image': 'images/h3.jpg', 'name': 'Ethan', 'experience': 4, 'description': 'Master plumber for complex installations.'},
    ]

    return render(request, 'hire.html', {
        'form': form,
        'plumber_services': plumber_services,
        'services': services,
        'plumbers': plumbers,
    })


# 🧍 Register User Page
def register_view(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            messages.success(request, 'Registered successfully! You can now log in.')
            return redirect('login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterUserForm()
    return render(request, 'register.html', {'form': form})


# 🔐 Login Page
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # Removed the welcome back message
            return redirect('user')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})



# 🚪 Logout Function
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('user')


# 🧰 Apply as Caretaker / Plumber
def apply_view(request):
    if request.method == 'POST':
        form = ApplyForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your application has been submitted successfully!')
            return redirect('apply_form')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ApplyForm()
    return render(request, 'apply.html', {'form': form})


# 🧾 Static Pages Renderer
@require_GET
def static_page(request, template_name):
    """Render any static page dynamically, e.g., 'about.html' or 'contact.html'."""
    try:
        return render(request, template_name)
    except Exception:
        raise Http404("Page not found")
