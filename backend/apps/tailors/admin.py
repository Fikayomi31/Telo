from django.contrib import admin

from .models import TailorProfile, TailorLocation, TailorService


class TailorLocationInLine(admin.TabularInline):
    model = TailorLocation
    extra = 0

class TailorServiceInLine(admin.TabularInline):
    model = TailorService


@admin.register(TailorProfile)
class TailorProfileAdmin(admin.ModelAdmin):

    list_display = ("business_name", "owner", "business_phone", "verification_status", "is_active", "created_at")
    list_filter = ("verification_status", "is_active", "created_at")
    search_fields = ("business_name", "owner__username", "owner__email", "business_phono")

    readonly_fields = ("created_at", "updated_at")
    inlines = [TailorLocationInLine, TailorServiceInLine]

@admin.register(TailorLocation)
class TailorLocationAdmin(admin.ModelAdmin):

    list_display = ("tailor","city", "state", "country", "is_primary")
    list_filter = ("tailor__business_name", "city", "state", "lga")

@admin.register(TailorService)
class TailorServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "tailor", "category", "base_price", "currency")
    list_filter = ("category", "currency")
    search_fields = ("name", "tailor__business_name")