from django.contrib import admin
from .models import Plot, InteriorDesign, ContactMessage


@admin.register(Plot)
class PlotAdmin(admin.ModelAdmin):
    list_display = ("location", "size_sqft", "price")
    list_filter = ("location",)


@admin.register(InteriorDesign)
class InteriorDesignAdmin(admin.ModelAdmin):
    list_display = ("name", "style", "price", "rating")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "phone", "project", "created_at")
    readonly_fields = ("created_at",)
