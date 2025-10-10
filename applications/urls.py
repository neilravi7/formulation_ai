from django.urls import path
from applications.views import ApplicationDetailView

app_name = 'applications'

urlpatterns=[
    path('<slug:slug>/', ApplicationDetailView.as_view(), name='details'),
]