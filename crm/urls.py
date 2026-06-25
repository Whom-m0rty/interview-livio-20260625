from django.urls import path

from .views import CollectionListView

urlpatterns = [
    path("collections/", CollectionListView.as_view(), name="collection-list"),
]
