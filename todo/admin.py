from django.contrib import admin
from .models import Task

# Admin panel-la Task model register pannrom
# /admin/ URL-la tasks manage panna mudiyum
admin.site.register(Task)
