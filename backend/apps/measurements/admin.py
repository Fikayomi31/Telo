from django.contrib import admin

from .models import Measurement

@admin.register(Measurement)
class Measurement(admin.ModelAdmin):
    list_display = ("tailor_customer", "unit", "source", "ai_confidence", "is_verified", "created_at")
    list_filter = ("unit", "source", "is_verified", "created_at")

    search_fields = (
        "tailor_customer__customer__full_name",
        "tailor_customer__customer__phone_number",
        "tailor_customer__tailor__business_name"
    )

    readonly_fields = ("created_at",)
