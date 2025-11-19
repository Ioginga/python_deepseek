from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Incident, Attachment
from .serializers import IncidentSerializer, AttachmentSerializer
from django.conf import settings
import pika, json

def publish_incident_message(payload: dict):
    try:
        params = pika.ConnectionParameters(host=settings.RABBITMQ_HOST, port=settings.RABBITMQ_PORT)
        conn = pika.BlockingConnection(params)
        ch = conn.channel()
        ch.queue_declare(queue=settings.RABBITMQ_QUEUE, durable=True)
        ch.basic_publish(exchange="", routing_key=settings.RABBITMQ_QUEUE, body=json.dumps(payload))
        conn.close()
    except Exception as e:
        # log in real app
        print("Failed to publish message:", e)

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all().order_by("-created_at")
    serializer_class = IncidentSerializer

    def perform_create(self, serializer):
        instance = serializer.save()
        # Publish message to RabbitMQ
        payload = {
            "id": instance.id, "type": instance.type,
            "latitude": instance.latitude, "longitude": instance.longitude
        }
        publish_incident_message(payload)

    @action(detail=True, methods=["post"])
    def upload(self, request, pk=None):
        incident = get_object_or_404(Incident, pk=pk)
        file_obj = request.FILES.get("file")
        if not file_obj:
            return Response({"detail": "No file supplied"}, status=status.HTTP_400_BAD_REQUEST)
        att = Attachment.objects.create(incident=incident, file=file_obj)
        return Response(AttachmentSerializer(att).data, status=status.HTTP_201_CREATED)
