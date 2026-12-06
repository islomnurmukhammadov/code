from django.test import TestCase,Client

from settings.views import SessionView
from settings.models import Session

class TestSessionView(TestCase):
    def setUp(self) -> None:
        self.client=Client()
        self.session=Session.objects.create(device="Mac", mode="time", timeout=1)
    def test_session(self):
        response=self.client.get("/api/session/")
        self.assertEqual(response.status_code, 403)
