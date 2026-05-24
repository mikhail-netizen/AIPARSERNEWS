from django.db import models

class Event(models.Model):
    title = models.TextField()
    summary = models.TextField()

    risk_score = models.FloatField()
    trend_score = models.FloatField(default=0.0)

    is_attacked = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    real_outcome = models.CharField(max_length=55, null=True, blank=True)
    features = models.JSONField(null=True, blank=True)

    def __str__(self):
        return self.title

class Mention(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='mentions')

    source = models.CharField(max_length=255)
    url = models.URLField(null=True, blank=True)

    sentiment = models.FloatField()
    emotion = models.CharField(max_length=50)
    manipulation_score = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)