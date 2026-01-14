from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for Task
    """
    class Meta:
        model = Task
        fields = '__all__'

    def validate_due_date(self, value):
        """
        Validate due_date is not in the past
        """
        from datetime import date
        if value and value < date.today():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value
