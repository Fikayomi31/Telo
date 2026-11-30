from django.contrib import admin

from .models import Design, CustomerPhoto, TryOnResult


@admin.register(Design)
class DesignAdmin(admin.ModelAdmin):
    list_display = ("title", "tailor", "category", "source", "uploaded_by", "created_at")
    list_filter = ("category", "source", "created_at")

    search_fields = ("title", "tailor__business_name", "tailor_customer__customer__full_name")
    readonly_fields = ("created_at",)

@admin.register(CustomerPhoto)
class CustomerPhotoAdmin(admin.ModelAdmin):

    list_display = ("tailor_customer", "photo_type", "uploaded_by", "created_at")
    list_filter = ("photo_type", "created_at")

    search_fields = ("tailor_customer__customer__full_name", "tailor_customer__tailor__business_name")
    readonly_fields = ("created_at",)


@admin.register(TryOnResult)
class TryOnResultAdmin(admin.ModelAdmin):

    list_display = ("tailor_customer", "design", "status", "ai_model", "created_at")
    list_filter = ("status", "ai_model", "created_at")

    search_fields = ("tailor_customer__customer__full_name", "design__title", "ai_model")
    readonly_fields = ("created_at", "updated_at")

