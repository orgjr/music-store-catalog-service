import factory
from .models import Comment


class CommentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Comment

    product = factory.SubFactory("product.factories.ProductFactory")
    author_name = factory.Faker("name")
    email = factory.Faker("email")
    body = factory.Faker("paragraph")
    rating = factory.Faker("random_int", min=1, max=5)
    is_approved = False
