from rest_framework.serializers import ModelSerializer
from database.models import File

class FileSerializer(ModelSerializer):
    class Meta:
        model=File
        fields="__all__"