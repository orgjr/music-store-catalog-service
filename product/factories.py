import factory
from .models import Product


class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Product

    category = factory.SubFactory("category.factories.CategoryFactory")
    name = factory.Sequence(lambda n: f"Product {n}")
    slug = factory.Sequence(lambda n: f"product-{n}")
    description = factory.Faker("text", max_nb_chars=200)
    price = factory.Faker(
        "pydecimal", left_digits=8, right_digits=2, positive=True, max_value=99999999
    )
    stock = factory.Faker("random_int", min=0, max=1000)
    is_active = True
