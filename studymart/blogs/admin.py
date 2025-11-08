from django.contrib import admin
from blogs.models import Teacher

# Register your models here.
class TeacherAdmin(admin.ModelAdmin):
    list_display=('id','tid','tname')
admin.site.register(Teacher, TeacherAdmin)