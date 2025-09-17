from django.urls import path
from . import views

app_name = "gestion"

urlpatterns = [
    path("", views.entidad1_list, name="entidad1_list"),

    path("entidad1/nuevo/", views.entidad1_create, name="entidad1_create"),
    path("entidad1/<int:pk>/editar/", views.entidad1_update, name="entidad1_update"),
    path("entidad1/<int:pk>/eliminar/", views.entidad1_delete, name="entidad1_delete"),

    path("entidad2/", views.entidad2_list, name="entidad2_list"),
    path("entidad2/nuevo/", views.entidad2_create, name="entidad2_create"),
    path("entidad2/<int:pk>/editar/", views.entidad2_update, name="entidad2_update"),
    path("entidad2/<int:pk>/eliminar/", views.entidad2_delete, name="entidad2_delete"),
    path("entidad2/<int:pk>/", views.entidad2_detail, name="entidad2_detail"),
]
