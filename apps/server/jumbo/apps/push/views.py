from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from webpush import send_user_notification
from webpush.forms import WebPushForm, SubscriptionForm
from webpush.views import process_subscription_data


class PushViewSet(viewsets.ViewSet):
    """Viewset for interacting with push notifications."""

    permission_classes = [IsAuthenticated]

    def list(self, request):
        return Response(status=204)

    @action(detail=False, methods=["post"])
    def subscribe(self, request):
        return self.update_webpush_info(request.data, request.user, True)

    @action(detail=False, methods=["post"])
    def unsubscribe(self, request):
        return self.update_webpush_info(request.data, request.user, False)

    @action(detail=False, methods=["post"])
    def send_test(self, request):
        payload = {"head": "Wager Town", "body": "Game notifications are working!"}
        send_user_notification(user=request.user, payload=payload, ttl=0)
        return Response(status=204)

    def update_webpush_info(self, data, user, subscribe=True):
        subscription_data = process_subscription_data(data)
        subscription_form = SubscriptionForm(subscription_data)
        web_push_form = WebPushForm(data)
        web_push_form.data["status_type"] = "subscribe" if subscribe else "unsubscribe"

        if not (subscription_form.is_valid() and web_push_form.is_valid()):
            return Response({"error": "Subscription is not valid"}, status=400)

        subscription = subscription_form.get_or_save()
        web_push_form.save_or_delete(
            subscription=subscription,
            user=user,
            status_type="subscribe" if subscribe else "unsubscribe",
            group_name=None,
        )
        return Response({}, status=201 if subscribe else 202)
