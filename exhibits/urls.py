from django.urls import path
from . import views

app_name = 'exhibits'

urlpatterns = [
    path("", views.exhibit_list, name = "list"),
    path("create/", views.exhibit_create, name = "create"),
    path("<int:pk>/", views.exhibit_detail, name = "detail"),
    path("<int:pk>/edit/", views.exhibit_edit, name = "edit"),
    path("<int:pk>/delete/", views.exhibit_delete, name = "delete"),
]