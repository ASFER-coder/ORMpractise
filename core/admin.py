from django.contrib import admin

# Register your models here.
from . models import Market, Products
@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    pass


@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    pass