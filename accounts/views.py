from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from user_applications.models import UserApplication



# Create your views here.
class LoginView(View):
    template_name = 'accounts/auth/login.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid email or password!')
            return render(request, self.template_name)
        

class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('accounts:login')


class DashboardView(LoginRequiredMixin, View):
    template_name = 'dashboard/home.html'
    login_url = 'accounts:login'  # Redirect to login if not authenticated

    def get(self, request):
        user_apps = UserApplication.objects.filter(user=request.user)
        return render(request, self.template_name, {
            'user': request.user,
            'user_apps': user_apps
        })