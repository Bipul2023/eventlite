from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Profile
from django.db import transaction
from django.contrib.auth import authenticate, login, logout

class RegisterView(View):
    template_name = 'register.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')

        if not all([first_name, email, password, confirm_password, role]):
            messages.error(request, "All fields are required!")
            return render(request, self.template_name)

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, self.template_name)

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email is already registered!")
            return render(request, self.template_name)

        if role not in ["Organizer", "Attendee"]:
            messages.error(request, "Invalid role!")
            return render(request, self.template_name)
            
        try:
            with transaction.atomic():  
                user = User.objects.create_user(
                    username=email,  
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    password=password
                )

                Profile.objects.create(user=user, role=role)

            messages.success(request, f"Account created successfully as {role}!")
            return redirect('login')

        except Exception as e:
            messages.error(request, f"Registration failed: {e}")
            return render(request, self.template_name)

        


class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "Both email and password are required!")
            return render(request, self.template_name)
        
        user = authenticate(request, username=email, password=password)   
        if user :
            login(request, user)
            # messages.success(request, "Login successful!")
            return redirect('events')
        else:
            messages.error(request, "Invalid email or password!")

        return render(request, self.template_name)

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "Logout successful!")
        return redirect('login')

