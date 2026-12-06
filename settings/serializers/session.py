from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer
from settings.models import Session
class SessionSerializer(ModelSerializer):
    class Meta:
        model=Session
        fields=["id", "device_id","device","mode","timeout"]
        read_only_fields=["device_id","device"]

    def validate(self, data):
        if data.get('mode', Session.TIME)==Session.TIME:
            if not data.get("timeout"):
                raise ValidationError("Vaqtni bering!")
        return data