from django.contrib import admin
from .models import Aprendiz


@admin.register(Aprendiz)
class AprendizAdmin(admin.ModelAdmin):
    list_display = ('documento', 'nombre', 'apellido', 'telefono', 'correo_personal', 'ciudad', 'programa')
    search_fields = ('documento', 'nombre', 'apellido')
    list_filter = ('programa', 'ciudad')