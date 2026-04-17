from rest_framework import serializers


class ReportSerializer(serializers.Serializer):
    id = serializers.CharField()
    extracted_text = serializers.CharField()
    category = serializers.CharField()
    urgency_level = serializers.CharField()
    latitude = serializers.FloatField(allow_null=True)
    longitude = serializers.FloatField(allow_null=True)
    created_at = serializers.DateTimeField()
