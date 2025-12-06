from django.contrib import admin
from jumbo.apps.users.models import Group, Profile, Referral


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    pass


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    search_fields = ["user__username"]
    list_display = ("__str__", "paypal_username", "referred_by")


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    pass
