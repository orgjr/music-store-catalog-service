from drf_spectacular.utils import extend_schema_view
from rest_framework.viewsets import ModelViewSet

from .models import Category
from .serializers import CategorySerializer
from docs.api.category.create import create_schema
from docs.api.category.destroy import destroy_schema
from docs.api.category.list import list_schema
from docs.api.category.partial_update import partial_update_schema
from docs.api.category.retrieve import retrieve_schema
from docs.api.category.update import update_schema


@extend_schema_view(
    list=list_schema,
    create=create_schema,
    retrieve=retrieve_schema,
    update=update_schema,
    partial_update=partial_update_schema,
    destroy=destroy_schema,
)
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
