from rest_framework.serializers import ModelSerializer
from database.models import Dir
class DirSerializer(ModelSerializer):
    class Meta:
        model=Dir
        fields="__all__"