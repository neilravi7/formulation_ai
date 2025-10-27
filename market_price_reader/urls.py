from django.urls import path
from .views import MarketPriceReaderView

app_name = "market_price_reader"

urlpatterns = [
    path('<slug:slug>/overview/', MarketPriceReaderView.as_view(), name='overview'),

]