from django.contrib import admin
from .models import Dir,File,Code

admin.site.register([Dir,File,Code])