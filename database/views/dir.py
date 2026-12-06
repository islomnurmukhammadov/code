from rest_framework.viewsets import ModelViewSet
from database.serializers import DirSerializer
from database.models import Dir
class DirViewSet(ModelViewSet):
    serializer_class = DirSerializer
    queryset =  Dir.objects.all()
