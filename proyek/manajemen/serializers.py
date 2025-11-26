# management_app/serializers.py
from rest_framework import serializers
from .models import TeamMember, Project, Task

class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer):
    # Menambahkan field read-only untuk menampilkan nama anggota tim dan judul proyek
    assigned_to_name = serializers.ReadOnlyField(source='assigned_to.name')
    project_name = serializers.ReadOnlyField(source='project.name')

    class Meta:
        model = Task
        # Memungkinkan CRUD penuh: client mengirim ID `project` dan `assigned_to`
        fields = ['id', 'title', 'due_date', 'is_completed', 
                  'project', 'project_name', 
                  'assigned_to', 'assigned_to_name']

class ProjectSerializer(serializers.ModelSerializer):
    # Field bersarang: Saat melihat detail proyek, kita juga melihat semua tugasnya.
    tasks = TaskSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'status', 'start_date', 'tasks']

