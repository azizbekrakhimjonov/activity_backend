from django.contrib import admin
from .models import PatientData
from .utils import generate_excel

def export_as_excel(modeladmin, request, queryset):
    return generate_excel(queryset)

export_as_excel.short_description = "Tanlangan bemorlarni Excel’ga chiqarish"

@admin.register(PatientData)
class PatientDataAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "reg_no", "date_of_birth")
    actions = [export_as_excel]

