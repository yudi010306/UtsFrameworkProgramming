# management_app/views.py
from rest_framework import viewsets
from .models import TeamMember, Project, Task
from .serializers import TeamMemberSerializer, ProjectSerializer, TaskSerializer

class TeamMemberViewSet(viewsets.ModelViewSet):
    """
    API endpoint yang memungkinkan TeamMember dilihat atau diedit.
    """
    queryset = TeamMember.objects.all().order_by('name')
    serializer_class = TeamMemberSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    """
    API endpoint yang memungkinkan Project dilihat atau diedit.
    """
    queryset = Project.objects.all().order_by('-start_date')
    serializer_class = ProjectSerializer

class TaskViewSet(viewsets.ModelViewSet):
    """
    API endpoint yang memungkinkan Task dilihat atau diedit.
    """
    queryset = Task.objects.all().order_by('due_date')
    serializer_class = TaskSerializer
