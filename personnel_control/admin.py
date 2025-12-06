from django.contrib import admin
from .models import Personnel, StatusChange


@admin.register(Personnel)
class PersonnelAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'rango', 'identificacion', 'get_current_status', 'updated_at']
    search_fields = ['nombre', 'rango', 'identificacion']
    list_filter = ['rango', 'created_at']
    ordering = ['nombre']
    
    def get_current_status(self, obj):
        return obj.get_current_status()
    get_current_status.short_description = 'Estado Actual'


@admin.register(StatusChange)
class StatusChangeAdmin(admin.ModelAdmin):
    list_display = ['personal', 'estado', 'fecha', 'hora', 'registrado_por']
    list_filter = ['estado', 'fecha', 'registrado_por']
    search_fields = ['personal__nombre', 'personal__identificacion']
    date_hierarchy = 'fecha'
    ordering = ['-fecha', '-hora']
    readonly_fields = ['fecha', 'hora', 'created_at']
    
    def get_readonly_fields(self, request, obj=None):
        """Solo el admin puede editar todos los campos"""
        if obj and not request.user.is_superuser:
            return ['personal', 'estado', 'fecha', 'hora', 'registrado_por', 'created_at']
        return ['fecha', 'hora', 'created_at']
