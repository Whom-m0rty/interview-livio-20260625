from django.urls import path

from .views import CollectionListView, CollectionSummaryView

urlpatterns = [
    path("collections/", CollectionListView.as_view(), name="collection-list"),
    path("collections/summary/", CollectionSummaryView.as_view(), name="collection-summary"),
]
