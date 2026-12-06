from django.db import models

from .file import File


class Code(models.Model):
    file=models.ForeignKey("File", blank=False, null=False, on_delete=models.CASCADE)
    code=models.TextField(blank=True)
    last_updated_time=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.file.name