from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer

# List all tasks or create a new task
class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer

    def get_queryset(self):
        queryset = Task.objects.all().order_by("-created_at")
        date = self.request.query_params.get("date")
        if date:
            queryset = queryset.filter(due_date=date)
        return queryset


# Retrieve, update, or delete a specific task
class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
