from drf_spectacular.utils import extend_schema_view
from rest_framework.viewsets import ModelViewSet

from .models import Comment
from .serializers import CommentSerializer
from docs.api.comment.create import create_schema
from docs.api.comment.destroy import destroy_schema
from docs.api.comment.list import list_schema
from docs.api.comment.partial_update import partial_update_schema
from docs.api.comment.retrieve import retrieve_schema
from docs.api.comment.update import update_schema


@extend_schema_view(
    list=list_schema,
    create=create_schema,
    retrieve=retrieve_schema,
    update=update_schema,
    partial_update=partial_update_schema,
    destroy=destroy_schema,
)
class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
