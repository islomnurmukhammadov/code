from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CodeViewSet, DirViewSet,FileViewSet
router=DefaultRouter()
router.register("code", CodeViewSet, basename="code")
router.register("dir", DirViewSet, basename="dir")
router.register("file", FileViewSet, basename="file")
urlpatterns=[
    path('', include(router.urls))
]