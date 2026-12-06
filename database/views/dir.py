from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from database.serializers import DirSerializer
from database.models import Dir
class DirViewSet(ModelViewSet):

    permission_classes = [IsAuthenticated]
    serializer_class = DirSerializer
    queryset =  Dir.objects.all()
