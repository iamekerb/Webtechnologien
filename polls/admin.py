from django.contrib import admin

from .models import WorkExperience, Project, Education, Tag

admin.site.register(WorkExperience)
admin.site.register(Project)
admin.site.register(Education)
admin.site.register(Tag)