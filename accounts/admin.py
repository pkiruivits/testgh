from django.contrib import admin
from .models import Farmer


@admin.register(Farmer)
class FarmerAdmin(admin.ModelAdmin):
    list_display  = ("first_name", "last_name", "phone", "gender", "region", "district", "crop", "farm_size", "created_at")
    list_filter   = ("gender", "region", "district", "crop")
    search_fields = ("first_name", "last_name", "phone", "email", "farm_name")
    ordering      = ("-created_at",)
    date_hierarchy = "created_at"
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Personal Info", {
            "fields": ("first_name", "last_name", "phone", "email", "gender", "date_of_birth")
        }),
        ("Location", {
            "fields": ("region", "district", "village")
        }),
        ("Farm Details", {
            "fields": ("farm_name", "farm_size", "crop")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
