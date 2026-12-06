from django.urls import path
from settings.views import SessionView
urlpatterns=[
    path("api/session/", SessionView.as_view())
]