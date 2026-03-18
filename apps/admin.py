from django.contrib import admin
from django.contrib.admin import ModelAdmin
from parler.admin import TranslatableAdmin

from apps.models import Category, Product, SiteSettings, Order, Withdraw


# Register your models here.
@admin.register(Category)
class CategoryAdmin(TranslatableAdmin):
    exclude = 'slug',


@admin.register(Product)
class ProductAdmin(TranslatableAdmin):
    exclude = 'slug',


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    pass

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    pass


@admin.register(Withdraw)
class WithdrawAdmin(admin.ModelAdmin):
    list_display = ("card_number", 'user', 'amount', "status", "pay_check")

    def save_model(self, request, obj, form, change):
        if obj.status == Withdraw.PaymentStatus.CANCEL:
            user = obj.user
            user.balance += obj.amount
            user.save()
        obj.save()



















