# management_app/models.py
from django.db import models

class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField()
    status = models.CharField(max_length=50, default='Planning')

    def __str__(self):
        return self.name

class Task(models.Model):
    # Relasi 1: Many-to-One ke Project
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks') 
    # Relasi 2: Many-to-One ke TeamMember
    assigned_to = models.ForeignKey(TeamMember, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks') 
    
    title = models.CharField(max_length=150)
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} for {self.project.name}"
