from django.contrib import admin
from import_export import resources

from .models import Table, Employee, Category


class TableResource(resources.ModelResource):
    class Meta:
        model = Table

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category',)
    list_editable = ('title', 'category',)
    search_fields = ('title', 'id',)
    list_filter = ('category', )
    list_display_links = ('id',)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'surname', 'gender', 'skill')
    list_editable = ('gender', 'skill',)
    search_fields = ('skill', 'id',)
    list_filter = ('level_skill', )
    list_display_links = ('id',)


admin.site.register(Category)

