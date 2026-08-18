from django.conf import settings
from django.test import TestCase
from rest_framework.test import APITestCase

from category.factories import CategoryFactory
from comment.factories import CommentFactory
from product.factories import ProductFactory


class SmokeTest(APITestCase):
    def test_index_returns_200(self):
        response = self.client.get("/api/v1/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("name", response.data)
        self.assertIn("version", response.data)

    def test_health_returns_200(self):
        response = self.client.get("/api/v1/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(int(response.data["status"]), 200)
        self.assertIn("timestamp", response.data)
        self.assertIn("uptime_seconds", response.data)

    def test_environment_is_testing(self):
        response = self.client.get("/api/v1/")
        self.assertEqual(response.data["environment"], settings.ENV)
        self.assertEqual(settings.ENV, "testing")

    def test_schema_returns_200(self):
        response = self.client.get("/api/v1/schema/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["openapi"], "3.0.3")

    def test_swagger_ui_returns_200(self):
        response = self.client.get("/api/v1/docs/")
        self.assertEqual(response.status_code, 200)

    def test_redoc_returns_200(self):
        response = self.client.get("/api/v1/redoc/")
        self.assertEqual(response.status_code, 200)


class FullFlowTest(APITestCase):
    def test_create_and_list_all_resources(self):
        cat_resp = self.client.post(
            "/api/v1/category/",
            {"name": "Guitars", "slug": "guitars", "description": "All guitars"},
            format="json",
        )
        self.assertEqual(cat_resp.status_code, 201)
        cat_id = cat_resp.data["id"]

        prod_resp = self.client.post(
            "/api/v1/product/",
            {
                "category": cat_id,
                "name": "Stratocaster",
                "slug": "stratocaster",
                "price": "999.99",
                "stock": 5,
            },
            format="json",
        )
        self.assertEqual(prod_resp.status_code, 201)
        prod_id = prod_resp.data["uuid"]

        comm_resp = self.client.post(
            "/api/v1/comment/",
            {
                "product": prod_id,
                "author_name": "Alice",
                "email": "alice@test.com",
                "body": "Great guitar!",
                "rating": 5,
            },
            format="json",
        )
        self.assertEqual(comm_resp.status_code, 201)

        cats = self.client.get("/api/v1/category/")
        self.assertGreaterEqual(len(cats.data["results"]), 1)

        prods = self.client.get("/api/v1/product/")
        self.assertGreaterEqual(len(prods.data["results"]), 1)

        comms = self.client.get("/api/v1/comment/")
        self.assertGreaterEqual(len(comms.data["results"]), 1)


class FactoryTest(TestCase):
    def test_category_factory(self):
        cat = CategoryFactory()
        self.assertIsNotNone(cat.pk)

    def test_product_factory(self):
        prod = ProductFactory()
        self.assertIsNotNone(prod.pk)

    def test_comment_factory(self):
        comm = CommentFactory()
        self.assertIsNotNone(comm.pk)
