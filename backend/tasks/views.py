from django.shortcuts import render
from rest_framework import generics
from .models import tasks
from .serializers import TaskSerializer


# Create your views here.
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = tasks.objects.all()
    serializer_class = TaskSerializer
    
    
class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = tasks.objects.all()
    serializer_class = TaskSerializer