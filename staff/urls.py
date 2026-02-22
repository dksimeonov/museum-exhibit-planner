from django.urls import path
from . import views

app_name = 'staff'

urlpatterns = [
    path("", views.curator_list, name="list"),
    path("create/", views.curator_create, name="create"),
    path("<int:pk>/", views.curator_detail, name="detail"),
    path("<int:pk>/edit/", views.curator_edit, name="edit"),
    path("<int:pk>/delete/", views.curator_delete, name="delete"),
]