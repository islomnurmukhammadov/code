from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet
from database.serializers import CodeSerializer
from database.models import Code
class CodeViewSet(ModelViewSet):
    serializer_class = CodeSerializer
    queryset = Code.objects.all()
    filter_backends =[DjangoFilterBackend]
    filterset_fields=["file__name"]
