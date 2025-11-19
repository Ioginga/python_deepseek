from rest_framework import serializers
from .models import Incident, Attachment

class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = ["id", "file", "uploaded_at"]

class IncidentSerializer(serializers.ModelSerializer):
    attachments = AttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Incident
        fields = ["id", "title", "description", "type", "latitude", "longitude", "status", "created_at", "attachments"]
        read_only_fields = ["id", "status", "created_at", "attachments"]
