from django.db import models

class Incident(models.Model):
    INCIDENT_TYPES = [
        ("flood", "Flood"),
        ("fire", "Fire"),
        ("earthquake", "Earthquake"),
        ("other", "Other"),
    ]
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    type = models.CharField(max_length=50, choices=INCIDENT_TYPES, default="other")
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(max_length=50, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} {self.title}"

class Attachment(models.Model):
    incident = models.ForeignKey(Incident, related_name="attachments", on_delete=models.CASCADE)
    file = models.FileField(upload_to="incidents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
