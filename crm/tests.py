from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Collection


class CollectionListTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", password="x")
        self.bob = User.objects.create_user("bob", password="x")
        Collection.objects.create(owner=self.alice, name="Alice A")
        Collection.objects.create(owner=self.bob, name="Bob B")

    def test_list_is_scoped_to_user(self):
        self.client.force_authenticate(self.alice)
        resp = self.client.get("/api/collections/")
        self.assertEqual(resp.status_code, 200)
        names = sorted(c["name"] for c in resp.json())
        self.assertEqual(names, ["Alice A"])
