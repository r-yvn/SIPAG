from django.contrib import admin
from .models import ActivityLog, ResidentRecord, HouseholdRecord

# Register your models here.
admin.site.register(ResidentRecord)
admin.site.register(HouseholdRecord)
admin.site.register(ActivityLog)

