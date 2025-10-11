from django.urls import path
from .views import FormulaReaderView

app_name = "formula_reader"

urlpatterns=[
    path('<slug:slug>/overview/', FormulaReaderView.as_view(), name='overview'),
]