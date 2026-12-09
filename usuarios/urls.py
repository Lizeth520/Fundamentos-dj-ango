from django.urls import path 
from . import views 

urlpatterns = [ 
    path('saludar/', views.saludar, name='saludo'), 
    path('lista/', views.usuarios, name='lista_usuarios'),
    path('<int:usuario_id>/', views.detalle_usuario, name='detalle_usuario')
]