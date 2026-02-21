from django.urls import path

from . import views


app_name = "artifacts"

urlpatterns = [
    path("", views.artifact_list, name="list"),
    path("create/", views.artifact_create, name="create"),
    path("<int:pk>/", views.artifact_detail, name="detail"),
    path("<int:pk>/edit/", views.artifact_edit, name="edit"),
    path("<int:pk>/delete/", views.artifact_delete, name="delete"),
]
