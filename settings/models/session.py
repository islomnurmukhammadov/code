from django.db import models
import uuid
class Session(models.Model):
    FULL="full"
    TIME="time"
    MODE=[
        (FULL,"full"),
        (TIME, "time")
    ]
    device_id=models.UUIDField(default=uuid.uuid4, editable=False)
    device=models.CharField(max_length=150, blank=False,null=False)
    session_key=models.CharField(max_length=40, blank=True, null=True)
    mode=models.CharField(max_length=4, choices=MODE, default=TIME)
    timeout=models.PositiveIntegerField(null=True, blank=True)
    started_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)