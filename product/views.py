from drf_spectacular.utils import extend_schema_view
from rest_framework.viewsets import ModelViewSet

from docs.api.product.create import create_schema
from docs.api.product.destroy import destroy_schema
from docs.api.product.list import list_schema
from docs.api.product.partial_update import partial_update_schema
from docs.api.product.retrieve import retrieve_schema
from docs.api.product.update import update_schema

from .models import Product
from .serializers import ProductSerializer


@extend_schema_view(
    list=list_schema,
    create=create_schema,
    retrieve=retrieve_schema,
    update=update_schema,
    partial_update=partial_update_schema,
    destroy=destroy_schema,
)
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "slug"
