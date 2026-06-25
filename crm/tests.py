from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Collection, Company


class CollectionSummaryTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("alice", password="x")
        c = Collection.objects.create(owner=self.user, name="Alpha")
        Company.objects.create(collection=c, name="Acme", status="active", replied=True)
        Company.objects.create(collection=c, name="Globex", status="active", opened=True)
        Company.objects.create(collection=c, name="Initech", status="active")

    def test_summary_returns_collections(self):
        self.client.force_authenticate(self.user)
        resp = self.client.get("/api/collections/summary/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.json()), 1)
