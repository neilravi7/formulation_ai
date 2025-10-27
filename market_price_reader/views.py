from django.shortcuts import render, get_object_or_404
from django.views import View
from applications.models import Application
from django.contrib.auth.mixins import LoginRequiredMixin
from utils.mixins import AppAccessMixin


class MarketPriceReaderView(AppAccessMixin, View):
    def get(self, request, slug):
        print("In market price reader view")
        app = get_object_or_404(Application, slug=slug)
        return render(request, 'applications/market_price_reader.html', {'app': app})