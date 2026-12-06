from django.test import TestCase

from settings.serializers import SessionSerializer
from settings.models import Session

class TestSessionSerializer(TestCase):
    def setUp(self) -> None:
        pass

    def test_is_valid(self):
        data={"device":"Macbook","mode":"time","timeout":1}
        serializer=SessionSerializer(data=data)
        self.assertTrue(serializer.is_valid())
    def test_is_not_valid(self):
        data={"device":"Macbook","mode":"111","timeout":""}
        serializer=SessionSerializer(data=data)

        self.assertFalse(serializer.is_valid())