from datetime import timedelta
from django.utils import timezone
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from user_agents import parse

from settings.models import Session
from settings.serializers import SessionSerializer

class SessionView(CreateAPIView):
    serializer_class = SessionSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        request=self.request

        agent=parse(request.META.get("HTTP_USER_AGENT",""))

        session=serializer.save(device=f"{agent.os.family} - {agent.browser.family}",session_key=request.session.session_key)

        if session.mode==Session.TIME:
            request.session.set_expiry(
                timezone.now()+timedelta(minutes=session.timeout)
            )
        else:
            request.session.set_expiry(None)
