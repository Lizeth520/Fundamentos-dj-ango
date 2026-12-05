from django.urls import path 
from . import views 

urlpatterns = [ 
    path('saludar/', views.saludar, name='saludo'), 
    path('usuarios/', views.usuarios, name='lista_usuarios'),
    path('usuarios/<int:usuario_id>/', views.detalle_usuario, name='detalle_usuario')
]