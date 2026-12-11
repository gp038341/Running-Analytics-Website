from django.db import models
from django.conf import settings
#how to show specific models depending on which user is logged in
#from django.contrib.auth.models import Users


# Create your models here.

class Data(models.Model):
    strava_id = models.BigIntegerField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="activities")
    activity_name = models.CharField(max_length=255)
    activity_date = models.DateTimeField()
    activity_type = models.CharField(max_length=255)

    distance = models.FloatField()
    moving_time = models.FloatField()
    elapsed_time = models.FloatField()
    elevation_gain = models.FloatField(null=True, blank=True)

    avg_heart_rate = models.FloatField(null=True, blank=True)
    max_heart_rate = models.FloatField(null=True, blank=True)
    avg_cadence = models.FloatField(null=True, blank=True)

    source = models.CharField(max_length=30, default="strava")
    imported_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "source", "strava_id"],
                name="unique_user_source_activity"
            )
        ]
    def __str__(self):
        return self.activity_name

