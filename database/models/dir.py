from django.db import models

class Dir(models.Model):
    name=models.CharField(max_length=50,blank=False, null=False)
    created_date=models.DateField(auto_now=True)

    def __str__(self):
        return self.name