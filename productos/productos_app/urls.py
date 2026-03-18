from django.urls import path
from .views import *
urlpatterns = [
    path("", products, name="products"),
    path("products/<int:product_id>/", product_details, name="product_details"),
    path("products/create/", product_create, name="product_create"),
    path("products/update/<int:product_id>/", product_update, name="product_update"),
    path("products/delete/<int:product_id>/", product_delete, name="product_delete"),
]