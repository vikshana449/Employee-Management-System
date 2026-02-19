from django.contrib import admin
from app1.models import employee,holidays,news

# Register your models here.
class employeeAdmin(admin.ModelAdmin):
    list_display=['empname','empid','designation','dateofjoining','department','salarypackage','experience']
admin.site.register(employee,employeeAdmin)
class holidaysAdmin(admin.ModelAdmin):
    list_display=["date","occation"]
admin.site.register(holidays,holidaysAdmin)
class newsAdmin(admin.ModelAdmin):
    list_display=['occation']
admin.site.register(news,newsAdmin)