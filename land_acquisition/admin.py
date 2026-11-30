
from django.contrib import admin
from .models import AcquisitionProject


@admin.register(AcquisitionProject)
class AcquisitionProjectAdmin(admin.ModelAdmin):

    list_display = (
        'project_name',
        'district',
        'state',
        'progress_percent',
        'risk_level',
        'status'
    )

    list_filter = ('status', 'state', 'district')
    search_fields = ('project_name', 'district', 'state')
