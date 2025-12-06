from django.test import TestCase
from django.contrib.auth.models import User

from jumbo.apps.users.models import Referral


class ReferralTestCase(TestCase):
    def setUp(self):
        self.user_1 = User.objects.create_user(username="user_1")
        self.user_2 = User.objects.create_user(username="user_2")
        self.user_3 = User.objects.create_user(username="user_3")

    def test_referrals(self):
        self.user_2.profile.referred_by = "user_1"
        self.user_2.profile.save()
        self.assertEqual(1, Referral.objects.count())

        self.user_3.profile.referred_by = "user_2"
        self.user_3.profile.save()
        self.assertEqual(2, Referral.objects.count())

        self.user_3.profile.save()
        self.assertEqual(2, Referral.objects.count())

        self.user_3.profile.referred_by = "user_1"
        self.user_3.profile.save()
        self.assertEqual(2, Referral.objects.count())
