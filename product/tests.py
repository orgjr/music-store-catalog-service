from django.core.exceptions import ValidationError
from django.test import TestCase
from rest_framework.test import APITestCase

from category.factories import CategoryFactory
from .factories import ProductFactory
from .models import Product
from .serializers import ProductSerializer


class ProductModelTest(TestCase):
    def test_create(self):
        product = ProductFactory()
        self.assertIsNotNone(product.pk)

    def test_str(self):
        product = ProductFactory(name="Test Product")
        self.assertEqual(str(product), "Test Product")

    def test_defaults(self):
        category = CategoryFactory()
        product = Product(category=category, name="Test", slug="test", price="10.00")
        product.save()
        product.refresh_from_db()
        self.assertEqual(product.stock, 0)
        self.assertTrue(product.is_active)

    def test_ordering(self):
        ProductFactory(name="B")
        ProductFactory(name="A")
        ProductFactory(name="C")
        products = list(Product.objects.all())
        self.assertEqual(products[0].name, "A")
        self.assertEqual(products[1].name, "B")
        self.assertEqual(products[2].name, "C")

    def test_unique_slug(self):
        ProductFactory(slug="test-slug")
        with self.assertRaises(ValidationError):
            ProductFactory(slug="test-slug")

    def test_fk_set_null(self):
        category = CategoryFactory()
        product = ProductFactory(category=category)
        category.delete()
        product.refresh_from_db()
        self.assertTrue(Product.objects.filter(pk=product.pk).exists())
        self.assertIsNone(product.category_id)


class ProductSerializerTest(TestCase):
    def setUp(self):
        self.category = CategoryFactory()
        self.valid_data = {
            "category": self.category.pk,
            "name": "Fender Stratocaster",
            "slug": "fender-stratocaster",
            "description": "Classic electric guitar.",
            "price": "1499.99",
            "stock": 10,
            "is_active": True,
        }

    def test_valid(self):
        serializer = ProductSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())

    def test_invalid_empty(self):
        serializer = ProductSerializer(data={})
        self.assertFalse(serializer.is_valid())
        self.assertIn("name", serializer.errors)
        self.assertIn("slug", serializer.errors)
        self.assertIn("price", serializer.errors)

    def test_read_only_fields(self):
        product = ProductFactory()
        serializer = ProductSerializer(product)
        self.assertIn("uuid", serializer.data)
        self.assertIn("created_at", serializer.data)
        self.assertIn("updated_at", serializer.data)

    def test_deserialize(self):
        serializer = ProductSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        obj = serializer.save()
        self.assertEqual(obj.name, self.valid_data["name"])
        self.assertEqual(str(obj.price), self.valid_data["price"])


class ProductEndpointTest(APITestCase):
    list_url = "/api/v1/product/"
    detail_url = "/api/v1/product/{slug}/"

    def test_list(self):
        ProductFactory.create_batch(3)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 3)

    def test_create(self):
        category = CategoryFactory()
        data = {
            "category": category.pk,
            "name": "New Product",
            "slug": "new-product",
            "price": "99.99",
            "stock": 5,
        }
        response = self.client.post(self.list_url, data, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["name"], "New Product")

    def test_retrieve(self):
        product = ProductFactory()
        response = self.client.get(self.detail_url.format(slug=product.slug))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["uuid"], str(product.uuid))

    def test_update(self):
        product = ProductFactory()
        data = {
            "category": product.category_id,
            "name": "Updated",
            "slug": "updated",
            "price": "99.99",
            "stock": 5,
        }
        response = self.client.put(
            self.detail_url.format(slug=product.slug), data, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "Updated")

    def test_partial_update(self):
        product = ProductFactory()
        response = self.client.patch(
            self.detail_url.format(slug=product.slug),
            {"price": "199.99"},
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["price"], "199.99")

    def test_destroy(self):
        product = ProductFactory()
        response = self.client.delete(self.detail_url.format(slug=product.slug))
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Product.objects.filter(pk=product.pk).exists())

    def test_list_pagination(self):
        ProductFactory.create_batch(25)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 10)
        self.assertEqual(response.data["count"], 25)


class ProductNegativeTest(APITestCase):
    list_url = "/api/v1/product/"
    detail_url = "/api/v1/product/{slug}/"

    def test_404_retrieve(self):
        response = self.client.get(self.detail_url.format(slug="nonexistent"))
        self.assertEqual(response.status_code, 404)

    def test_404_update(self):
        category = CategoryFactory()
        data = {
            "category": category.pk,
            "name": "X",
            "slug": "x",
            "price": "10.00",
        }
        response = self.client.put(
            self.detail_url.format(slug="nonexistent"), data, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_partial_update(self):
        response = self.client.patch(
            self.detail_url.format(slug="nonexistent"), {"name": "X"}, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_destroy(self):
        response = self.client.delete(self.detail_url.format(slug="nonexistent"))
        self.assertEqual(response.status_code, 404)

    def test_400_create_missing_fields(self):
        response = self.client.post(self.list_url, {}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("name", response.data)
        self.assertIn("slug", response.data)
        self.assertIn("price", response.data)

    def test_400_create_non_numeric_price(self):
        category = CategoryFactory()
        response = self.client.post(
            self.list_url,
            {
                "category": category.pk,
                "name": "Test",
                "slug": "test",
                "price": "not-a-number",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("price", response.data)

    def test_400_create_invalid_category(self):
        response = self.client.post(
            self.list_url,
            {
                "category": 99999,
                "name": "Test",
                "slug": "test",
                "price": "10.00",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("category", response.data)

    def test_400_create_duplicate_slug(self):
        category = CategoryFactory()
        ProductFactory(slug="taken")
        response = self.client.post(
            self.list_url,
            {
                "category": category.pk,
                "name": "Test",
                "slug": "taken",
                "price": "10.00",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("slug", response.data)

    def test_400_update_invalid_price(self):
        product = ProductFactory()
        response = self.client.patch(
            self.detail_url.format(slug=product.slug),
            {"price": "not-a-number"},
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("price", response.data)

    def test_400_update_invalid_category(self):
        product = ProductFactory()
        response = self.client.patch(
            self.detail_url.format(slug=product.slug),
            {"category": 99999},
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("category", response.data)
