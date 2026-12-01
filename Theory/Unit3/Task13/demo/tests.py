
from django.test import TestCase
from django.core.cache import cache


class StudentCacheTests(TestCase):

    def setUp(self):
        cache.clear()

    def tearDown(self):
        cache.clear()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_cache_miss(self):
        response = self.client.get("/students/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["source"], "Cache Miss")

    def test_cache_hit(self):
        first = self.client.get("/students/")
        second = self.client.get("/students/")

        self.assertEqual(second.status_code, 200)
        self.assertEqual(second.json()["source"], "Cache Hit")
        self.assertEqual(
            first.json()["data"],
            second.json()["data"]
        )
