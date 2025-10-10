from django.urls import path
from accounts.views import (
    LoginView,
    DashboardView,
    LogoutView,
)

app_name = 'accounts'

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name="logout"),
    path('', DashboardView.as_view(), name="dashboard"),
]