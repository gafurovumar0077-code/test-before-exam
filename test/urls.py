from django.urls import path, include
from .views import *

urlpatterns = [
    path("create_category/", add_category, name="create category"),
    path("show_category/", show_category, name="show_category"),
    path("update_category/<int:pk>", update_categories, name="update_categories"),
    path("delete_cateogry/<int:pk>", delete_cateogry, name="delete_cateogry"),
    path("add_vacansiya/", add_vacansiya, name="add_vacansiya"),
    path("show_vacansiya/", show_vacansiya, name="show_vacansiya"),
    path("update_vacansiya/<int:pk>", update_vacansiya, name="update_vacansiya"),
    path("delete_vacansiya/<int:pk>", delete_vacansiya, name="delete_vacansiya")
    
]
