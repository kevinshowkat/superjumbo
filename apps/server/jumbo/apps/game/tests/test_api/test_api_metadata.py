"""
Test for the API metadata.

Our only custom metadata at this point is the create_structured endpoint.
"""

from django.test import TestCase
from rest_framework.test import APIClient


class ApiMetadataTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_structured_prop(self):
        """Make sure the structured prop metadata includes the "subjects" line."""
        response = self.client.options("/api/props/create_structured")
        self.assertIn("expressions", response.json())
