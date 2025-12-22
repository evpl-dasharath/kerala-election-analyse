from django.contrib import admin
from .models import Alliance, Party, District, AssemblyConstituency, LocalBody, Ward, Result


@admin.register(Alliance)
class AllianceAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'color']
    search_fields = ['name', 'code']


@admin.register(Party)
class PartyAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'alliance']
    list_filter = ['alliance']
    search_fields = ['code', 'name']


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'number']
    search_fields = ['name', 'code']
    ordering = ['number']


@admin.register(AssemblyConstituency)
class AssemblyConstituencyAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'number', 'district']
    list_filter = ['district']
    search_fields = ['name', 'code']
    ordering = ['number']


@admin.register(LocalBody)
class LocalBodyAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'lb_type', 'district', 'total_wards']
    list_filter = ['lb_type', 'district']
    search_fields = ['name', 'code']
    ordering = ['name']


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'number', 'local_body', 'assembly_constituency']
    list_filter = ['local_body__district', 'local_body__lb_type', 'assembly_constituency']
    search_fields = ['name', 'code', 'local_body__name']
    raw_id_fields = ['local_body', 'assembly_constituency']


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ['ward', 'party', 'candidate_name_en', 'votes', 'rank', 'is_winner', 'is_attributed', 'election_year']
    list_filter = [
        'party__alliance', 
        'party', 
        'is_winner', 
        'is_attributed',
        'election_year',
        'ward__local_body__district'
    ]
    search_fields = ['candidate_name_en', 'candidate_name_ml', 'ward__name']
    raw_id_fields = ['ward', 'party', 'attributed_alliance']
    ordering = ['-votes']
