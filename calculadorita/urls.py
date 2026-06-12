from django.urls import path

from . import views

# urlpatterns = [
#     path('', views.inicio, name='inicio')
# ]

urlpatterns = [
    path('', 
         views.inicio, 
         name='inicio'),
    path('calculadora/', 
         views.inicio, 
         name='calculadora'),
    path(
        "operaciones/",
        views.lista_operaciones,
        name="lista_operaciones"
    ),
    path(
        "operaciones/<int:id>/",
        views.detalle_operacion,
        name="detalle_operacion"
    )
]

