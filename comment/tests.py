from django.core.exceptions import ValidationError
from django.test import TestCase
from rest_framework.test import APITestCase

from product.factories import ProductFactory
from .factories import CommentFactory
from .models import Comment
from .serializers import CommentSerializer


class CommentModelTest(TestCase):
    def test_create(self):
        comment = CommentFactory()
        self.assertIsNotNone(comment.pk)

    def test_str(self):
        product = ProductFactory(name="Guitar")
        comment = CommentFactory(product=product, author_name="John")
        self.assertEqual(str(comment), "Comment by John on Guitar")

    def test_defaults(self):
        comment = CommentFactory()
        self.assertFalse(comment.is_approved)

    def test_ordering(self):
        c1 = CommentFactory()
        c2 = CommentFactory()
        c3 = CommentFactory()
        comments = list(Comment.objects.all())
        self.assertEqual(comments[0].pk, c3.pk)
        self.assertEqual(comments[1].pk, c2.pk)
        self.assertEqual(comments[2].pk, c1.pk)

    def test_rating_validators(self):
        comment = CommentFactory.build(rating=6)
        with self.assertRaises(ValidationError):
            comment.full_clean()

        comment = CommentFactory.build(rating=0)
        with self.assertRaises(ValidationError):
            comment.full_clean()

    def test_fk_cascade(self):
        product = ProductFactory()
        comment = CommentFactory(product=product)
        product.delete()
        self.assertFalse(Comment.objects.filter(pk=comment.pk).exists())


class CommentSerializerTest(TestCase):
    def setUp(self):
        self.product = ProductFactory()
        self.valid_data = {
            "product": self.product.pk,
            "author_name": "John Doe",
            "email": "john@example.com",
            "body": "Amazing guitar!",
            "rating": 5,
        }

    def test_valid(self):
        serializer = CommentSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())

    def test_invalid_empty(self):
        serializer = CommentSerializer(data={})
        self.assertFalse(serializer.is_valid())
        self.assertIn("product", serializer.errors)
        self.assertIn("author_name", serializer.errors)
        self.assertIn("email", serializer.errors)
        self.assertIn("body", serializer.errors)
        self.assertIn("rating", serializer.errors)

    def test_read_only_fields(self):
        comment = CommentFactory()
        serializer = CommentSerializer(comment)
        self.assertIn("id", serializer.data)
        self.assertIn("created_at", serializer.data)
        self.assertIn("updated_at", serializer.data)

    def test_deserialize(self):
        serializer = CommentSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        obj = serializer.save()
        self.assertEqual(obj.author_name, self.valid_data["author_name"])

    def test_invalid_rating_too_high(self):
        data = {**self.valid_data, "rating": 6}
        serializer = CommentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("rating", serializer.errors)

    def test_invalid_rating_too_low(self):
        data = {**self.valid_data, "rating": 0}
        serializer = CommentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("rating", serializer.errors)

    def test_invalid_email(self):
        data = {**self.valid_data, "email": "not-an-email"}
        serializer = CommentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("email", serializer.errors)


class CommentEndpointTest(APITestCase):
    list_url = "/api/v1/comment/"
    detail_url = "/api/v1/comment/{id}/"

    def test_list(self):
        CommentFactory.create_batch(3)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 3)

    def test_create(self):
        product = ProductFactory()
        data = {
            "product": product.pk,
            "author_name": "Alice",
            "email": "alice@test.com",
            "body": "Great!",
            "rating": 5,
        }
        response = self.client.post(self.list_url, data, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["author_name"], "Alice")

    def test_retrieve(self):
        comment = CommentFactory()
        response = self.client.get(self.detail_url.format(id=comment.pk))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["id"], comment.pk)

    def test_update(self):
        comment = CommentFactory()
        data = {
            "product": comment.product_id,
            "author_name": "Updated Name",
            "email": "new@example.com",
            "body": "Updated body",
            "rating": 3,
        }
        response = self.client.put(
            self.detail_url.format(id=comment.pk), data, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["author_name"], "Updated Name")

    def test_partial_update(self):
        comment = CommentFactory()
        response = self.client.patch(
            self.detail_url.format(id=comment.pk), {"rating": 2}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["rating"], 2)

    def test_destroy(self):
        comment = CommentFactory()
        response = self.client.delete(self.detail_url.format(id=comment.pk))
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Comment.objects.filter(pk=comment.pk).exists())


class CommentNegativeTest(APITestCase):
    list_url = "/api/v1/comment/"
    detail_url = "/api/v1/comment/{id}/"

    def test_404_retrieve(self):
        response = self.client.get(self.detail_url.format(id=99999))
        self.assertEqual(response.status_code, 404)

    def test_404_update(self):
        product = ProductFactory()
        data = {
            "product": product.pk,
            "author_name": "X",
            "email": "x@x.com",
            "body": "Body",
            "rating": 3,
        }
        response = self.client.put(
            self.detail_url.format(id=99999), data, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_partial_update(self):
        response = self.client.patch(
            self.detail_url.format(id=99999), {"body": "X"}, format="json"
        )
        self.assertEqual(response.status_code, 404)

    def test_404_destroy(self):
        response = self.client.delete(self.detail_url.format(id=99999))
        self.assertEqual(response.status_code, 404)

    def test_400_create_missing_fields(self):
        response = self.client.post(self.list_url, {}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("product", response.data)
        self.assertIn("author_name", response.data)
        self.assertIn("email", response.data)
        self.assertIn("body", response.data)
        self.assertIn("rating", response.data)

    def test_400_create_invalid_rating(self):
        product = ProductFactory()
        response = self.client.post(
            self.list_url,
            {
                "product": product.pk,
                "author_name": "Test",
                "email": "test@test.com",
                "body": "Body",
                "rating": 10,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("rating", response.data)

    def test_400_create_invalid_product(self):
        response = self.client.post(
            self.list_url,
            {
                "product": 99999,
                "author_name": "Test",
                "email": "test@test.com",
                "body": "Body",
                "rating": 3,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("product", response.data)

    def test_400_create_invalid_email(self):
        product = ProductFactory()
        response = self.client.post(
            self.list_url,
            {
                "product": product.pk,
                "author_name": "Test",
                "email": "not-email",
                "body": "Body",
                "rating": 3,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.data)

    def test_400_create_blank_author(self):
        product = ProductFactory()
        response = self.client.post(
            self.list_url,
            {
                "product": product.pk,
                "author_name": "",
                "email": "test@test.com",
                "body": "Body",
                "rating": 3,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("author_name", response.data)

    def test_400_update_invalid_rating(self):
        comment = CommentFactory()
        response = self.client.patch(
            self.detail_url.format(id=comment.pk),
            {"rating": -1},
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("rating", response.data)
