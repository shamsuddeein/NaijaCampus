from django.contrib import admin
from .models import University, Faculty, Department, PastQuestion, ProjectTopic

# This class customizes the admin interface for the University model.
class UniversityAdmin(admin.ModelAdmin):
    # This will automatically fill the 'slug' field based on the 'name' field.
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'date_created') # Columns to display in the list view

# This class customizes the admin interface for the Faculty model.
class FacultyAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'university', 'date_created')
    list_filter = ('university',) # Adds a filter sidebar by university

# This class customizes the admin interface for the Department model.
class DepartmentAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'faculty', 'date_created')
    list_filter = ('faculty__university', 'faculty',)

# Register your models here, using the custom admin classes.
admin.site.register(University, UniversityAdmin)
admin.site.register(Faculty, FacultyAdmin)
admin.site.register(Department, DepartmentAdmin)
admin.site.register(PastQuestion) # We can customize these later
admin.site.register(ProjectTopic)

