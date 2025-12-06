from unittest import mock

from rest_framework.test import APITestCase
from django.contrib.auth.models import User

from jumbo.apps.payments.models import Subscription


class PaymentsAPITestCase(APITestCase):
    """Tests for the payments API."""

    @mock.patch("stripe.Subscription.delete")
    def test_delete_subscription(self, delete_mock):
        """Make sure we can cancel a subscription."""
        user = User.objects.create_user(username="test")
        sub = Subscription.objects.create(
            stripe_id="foobar", user=user, status="active"
        )
        self.client.force_authenticate(user)
        self.client.delete("/api/subscriptions/cancel")
        self.assertEqual(Subscription.objects.filter(pk=sub.pk).count(), 0)
        delete_mock.assert_called_with("foobar")
