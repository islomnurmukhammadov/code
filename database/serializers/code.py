from rest_framework.serializers import ModelSerializer
from database.models import Code
class CodeSerializer(ModelSerializer):
    class Meta:
        model=Code
        fields="__all__"