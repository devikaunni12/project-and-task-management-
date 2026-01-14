from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Task
from .serializers import TaskSerializer

class TaskListCreateView(generics.ListCreateAPIView):
    """
    View for listing and creating tasks under a project
    """
    serializer_class = TaskSerializer

    def get_queryset(self):
        """
        Filter tasks by project
        """
        project_id = self.kwargs['project_id']
        return Task.objects.filter(project_id=project_id).select_related('project')

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    View for retrieving, updating, and deleting a task
    """
    queryset = Task.objects.all().select_related('project')
    serializer_class = TaskSerializer

class TaskStatusUpdateView(APIView):
    """
    View for updating task status
    """
    def post(self, request, task_id):
        """
        Update task status
        """
        try:
            task = Task.objects.get(id=task_id)
            new_status = request.data.get('status')
            if new_status in ['todo', 'inprogress', 'done']:
                task.status = new_status
                task.save()
                return Response({"success": True, "message": "Task status updated successfully"})
            else:
                return Response({"success": False, "message": "Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        except Task.DoesNotExist:
            return Response({"success": False, "message": "Task not found"}, status=status.HTTP_404_NOT_FOUND)
