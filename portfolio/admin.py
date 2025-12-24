from django.contrib import admin
from .models import Work

@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_by', 'uploaded_at')
    list_filter = ('uploaded_at',)
    search_fields = ('title', 'description')
    
    def save_model(self, request, obj, form, change):
        if not obj.pk:  # если объект создается впервые
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)