"""jumbo URL Configuration"""
from django.contrib import admin
from django.conf import settings
from django.urls import re_path, path, include
from django.views.generic import TemplateView
from rest_framework import routers

from jumbo.apps.game.views import (
    GameViewSet,
    PropViewSet,
    WagerViewSet,
    GameScoreViewSet,
    GameShortViewSet,
)
from jumbo.apps.users.views import UserViewSet, GroupViewSet, UserProfileViewSet
from jumbo.apps.push.views import PushViewSet
from jumbo.apps.stats.views import StatsViewSet
from jumbo.apps.uploads.views import UploadViewSet
from jumbo.apps.payments.views import (
    PaymentViewSet,
    SubscriptionViewSet,
    stripe_webhook,
)

router = routers.DefaultRouter(trailing_slash=False)
router.register("props", PropViewSet, basename="props")
router.register("game_scores", GameScoreViewSet)
router.register("games", GameViewSet)
router.register("games_short", GameShortViewSet, basename="games_short")
router.register("groups", GroupViewSet, basename="group")
router.register("users", UserViewSet)
router.register("wagers", WagerViewSet)
router.register("payments", PaymentViewSet, basename="payments")
router.register("subscriptions", SubscriptionViewSet, basename="subscriptions")
router.register("push", PushViewSet, basename="push")
router.register("stats", StatsViewSet, basename="stats")
router.register("upload", UploadViewSet)
router.register("user_profiles", UserProfileViewSet, basename="user_profile")

urlpatterns = [
    # This is a bit weird since the client actually lives somewhere else but meh?
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/auth/", include("rest_auth.urls")),
    path("api/auth/registration/", include("rest_auth.registration.urls")),
    path("hooks/stripe/webhook/", stripe_webhook),
]

if settings.DEBUG is True:
    from django.conf.urls.static import static

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
