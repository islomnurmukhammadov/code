from typing import Iterable

from django.db import models
from django.db.models.base import ModelBase


class File(models.Model):
    PY="py"
    CPP="cpp"
    CODETYPE=[
        (PY, "py"),
        (CPP, "cpp")
    ]
    dir=models.ForeignKey('Dir', blank=False, null=False, on_delete=models.CASCADE)
    name=models.CharField(max_length=50, blank=False, null=False)
    code_type=models.CharField(max_length=3, choices=CODETYPE, default=PY)
    created_date=models.DateField(auto_now=True)

    def save(self, *args,**kwargs):
        if not self.name.endswith(f'.{self.code_type}'):
            self.name=f'{self.name}.{self.code_type}'

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name