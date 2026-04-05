from .models import tasks
from rest_framework import serializers



class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = tasks
        fields = '__all__'
        
        
        