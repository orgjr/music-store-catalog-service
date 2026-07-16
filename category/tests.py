from django.db import IntegrityError
from django.test import TestCase
from rest_framework.test import APITestCase

from .factories import CategoryFactory
from .models import Category
from .serializers import CategorySerializer


class CategoryModelTest(TestCase):
    def test_create(self):
        category = CategoryFactory()
        self.assertIsNotNone(category.pk)

    def test_str(self):
        category = CategoryFactory(name="Test Category")
        self.assertEqual(str(category), "Test Category")

    def test_ordering(self):
        CategoryFactory(name="B", slug="b")
        CategoryFactory(name="A", slug="a")
        CategoryFactory(name="C", slug="c")
        categories = list(Category.objects.all())
        self.assertEqual(categories[0].name, "A")
        self.assertEqual(categories[1].name, "B")
        self.assertEqual(categories[2].name, "C")

    def test_unique_name(self):
        CategoryFactory(name="unique", slug="a")
        with self.assertRaises(IntegrityError):
            CategoryFactory(name="unique", slug="b")

    def test_unique_slug(self):
        CategoryFactory(slug="test-slug", name="a")
        with self.assertRaises(IntegrityError):
            CategoryFactory(slug="test-slug", name="b")

    def test_verbose_name_plural(self):
        self.assertEqual(Category._meta.verbose_name_plural, "categories")


class CategorySerializerTest(TestCase):
    def setUp(self):
        self.valid_data = {
            "name": "Electric Guitars",
            "slug": "electric-guitars",
            "description": "All types of electric guitars.",
        }

    def test_valid(self):
        serializer = CategorySerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())

    def test_invalid_empty(self):
        serializer = CategorySerializer(data={})
        self.assertFalse(serializer.is_valid())
        self.assertIn("name", serializer.errors)
        self.assertIn("slug", serializer.errors)

    def test_read_only_fields(self):
        category = CategoryFactory()
        serializer = CategorySerializer(category)
        self.assertIn("id", serializer.data)
        self.assertIn("created_at", serializer.data)
        self.assertIn("updated_at", serializer.data)

    def test_deserialize(self):
        serializer = CategorySerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        obj = serializer.save()
        self.assertEqual(obj.name, self.valid_data["name"])


class CategoryEndpointTest(APITestCase):
    list_url = "/api/v1/category/"
    detail_url = "/api/v1/category/{id}/"

    def test_list(self):
        CategoryFactory.create_batch(3)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 3)

    def test_create(self):
        data = {"name": "New Cat", "slug": "new-cat", "description": "Desc"}
        response = self.client.post(self.list_url, data, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["name"], "New Cat")

    def test_retrieve(self):
        category = CategoryFactory()
        response = self.client.get(self.detail_url.format(id=category.pk))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["id"], category.pk)

    def test_update(self):
        category = CategoryFactory()
        data = {"name": "Updated", "slug": "updated", "description": "New"}
        response = self.client.put(
            self.detail_url.format(id=category.pk), data, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "Updated")

    def test_partial_update(self):
        category = CategoryFactory()
        response = self.client.patch(
            self.detail_url.format(id=category.pk), {"name": "Partial"}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "Partial")

    def test_destroy(self):
        category = CategoryFactory()
        response = self.client.delete(self.detail_url.format(id=category.pk))
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())


class CategoryNegativeTest(APITestCase):
    list_url = "/api/v1/category/"
    detail_url = "/api/v1/category/{id}/"

    def test_404_retrieve(self):
        response = self.client.get(self.detail_url.format(id=99999))
        self.assertEqual(response.status_code, 404)

    def test_404_update(self):
        response = self.client.put(
            self.detail_url.format(id=99999), {"name": "X", "slug": "x"}, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_partial_update(self):
        response = self.client.patch(
            self.detail_url.format(id=99999), {"name": "X"}, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_destroy(self):
        response = self.client.delete(self.detail_url.format(id=99999))
        self.assertEqual(response.status_code, 404)

    def test_400_create_missing_name(self):
        response = self.client.post(self.list_url, {"slug": "no-name"}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("name", response.data)

    def test_400_create_missing_slug(self):
        response = self.client.post(self.list_url, {"name": "No Slug"}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("slug", response.data)

    def test_400_create_blank_name(self):
        response = self.client.post(
            self.list_url, {"name": "", "slug": "test"}, format="json"
        )
        self.assertEqual(response.status_code, 400)

    def test_400_update_missing_name(self):
        category = CategoryFactory()
        response = self.client.put(
            self.detail_url.format(id=category.pk), {"slug": "new"}, format="json"
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("name", response.data)

    def test_400_create_duplicate_slug(self):
        CategoryFactory(slug="taken")
        response = self.client.post(
            self.list_url, {"name": "Test", "slug": "taken"}, format="json"
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("slug", response.data)
