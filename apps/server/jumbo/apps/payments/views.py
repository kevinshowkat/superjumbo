import stripe

from django.conf import settings
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import CheckoutSession, Subscription
from .hooks import proccess_webhook_event


stripe.api_key = settings.STRIPE_SECRET_KEY


class SubscriptionViewSet(viewsets.ViewSet):
    """Viewset for jumbo subscriptions."""

    permission_classes = [IsAuthenticated]

    def list(self, request):
        return Response(status=204)

    @action(detail=False, methods=["delete"])
    def cancel(self, request):
        subscription = get_object_or_404(Subscription, user=request.user)
        stripe.Subscription.delete(subscription.stripe_id)
        subscription.delete()
        return Response(status=204)

    def create(self, request):
        """
        Creates a new subscription checkout session.
        """

        host = "http://localhost:8080" if settings.DEBUG else "https://wager.town"
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            subscription_data={
                "items": [{"plan": settings.STRIPE_SUBSCRIPTION_PAYMENT_PLAN}]
            },
            success_url=f"{host}/thankyou?baller=true",
            cancel_url=f"{host}/throne-room",
        )
        CheckoutSession.objects.create(session_id=session["id"], user=request.user)
        return Response(status=201, data={"session_id": session["id"]})


class PaymentViewSet(viewsets.ViewSet):
    """Viewset for interacting with payments."""

    permission_classes = [IsAuthenticated]

    def list(self, request):
        return Response(status=204)

    def create(self, request):
        """
        Creates a new payment attempt.

        This will create the stripe payment, a related session in our database,
        and then return the session_id (so the client can actually try to finish
        the payment).
        """

        host = "http://localhost:8080" if settings.DEBUG else "https://wager.town"
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[
                {
                    "name": "Tip Jar",
                    "description": "Show your support for Wager Town.",
                    "amount": 100,
                    "quantity": 1,
                    "currency": "usd",
                }
            ],
            success_url=f"{host}/thankyou-tip?baller=true",
            cancel_url=f"{host}/throne-room",
        )
        CheckoutSession.objects.create(session_id=session["id"], user=request.user)
        return Response(status=201, data={"session_id": session["id"]})


@csrf_exempt
def stripe_webhook(request):
    """Handles all stripe webhook responses. Uses built in Stripe validation."""
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE", None)
    event = None

    if sig_header is None:
        return HttpResponse(status=403)

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError as e:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        return HttpResponse(status=400)

    proccess_webhook_event(event)
    return HttpResponse(status=200)
