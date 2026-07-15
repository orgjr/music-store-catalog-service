from django.urls import include, path

from app import views

urlpatterns = [
    path("category/", include("category.urls")),
    path("comment/", include("comment.urls")),
    path("product/", include("product.urls")),
    path("health/", views.health, name="health"),
    path("", views.index, name="index"),
]
