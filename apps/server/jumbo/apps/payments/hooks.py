from django.shortcuts import get_object_or_404
from .models import CheckoutSession, Subscription

WEB_HOOKS = {}


def webhook_handler(hook_type):
    """
    This decorator allows you to register hook handlers to be called with 
    `process_webhook_event`
    """

    def wrapper(func):
        if hook_type not in WEB_HOOKS:
            WEB_HOOKS[hook_type] = []
        WEB_HOOKS[hook_type].append(func)
        return func

    return wrapper


@webhook_handler("checkout.session.completed")
def handle_checkout_completed(event, **kwargs):
    """
    Handles the checkout complete event.

    For the MVP this is hardcoded to mark the user as a baller. At some point
    we may want to expand this to different functionality/payments.
    """
    session = event.data["object"]
    session_model = get_object_or_404(CheckoutSession, session_id=session["id"])
    if session["mode"] == "subscription":
        subscription_id = session["subscription"]
        subscription, _ = Subscription.objects.get_or_create(stripe_id=subscription_id)
        subscription.user = session_model.user
        subscription.save()
    else:
        session_model = get_object_or_404(CheckoutSession, session_id=session["id"])
        user = session_model.user
        user.profile.is_baller = True
        user.profile.save()


@webhook_handler("customer.subscription.created")
def handle_subscription_created(event, **kwargs):
    """Handles changes when a subscription is created."""
    subscription_id = event.data["object"]["id"]
    subscription_status = event.data["object"]["status"]
    Subscription.objects.get_or_create(
        stripe_id=subscription_id,
        defaults={"status": subscription_status, "user": None},
    )


@webhook_handler("customer.subscription.updated")
def handle_subscription_updated(event, **kwargs):
    """Subscription updated."""
    subscription_id = event.data["object"]["id"]
    subscription_status = event.data["object"]["status"]
    subscription = get_object_or_404(Subscription, stripe_id=subscription_id)
    subscription.status = subscription_status
    subscription.save()

    if subscription.user is None:
        return

    profile = subscription.user.profile
    if subscription.status == "active":
        profile.is_subscriber = True
    else:
        profile.is_subscriber = False
    profile.save()


@webhook_handler("customer.subscription.deleted")
def handle_subscription_deleted(event, **kwargs):
    """Subscription deleted."""
    subscription_id = event.data["object"]["id"]
    subscription = get_object_or_404(Subscription, stripe_id=subscription_id)
    user = subscription.user
    subscription.delete()
    if user is not None:
        user.profile.is_subscriber = False
        user.profile.save()


def proccess_webhook_event(event):
    """Process an event. The event should already be validated."""
    if event.type in WEB_HOOKS:
        for callback in WEB_HOOKS[event.type]:
            callback(event)
