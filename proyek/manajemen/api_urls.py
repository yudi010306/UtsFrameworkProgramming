# management_app/urls.py
from rest_framework.routers import DefaultRouter
from .views import TeamMemberViewSet, ProjectViewSet, TaskViewSet

router = DefaultRouter()
router.register(r'members', TeamMemberViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)

# URL patterns untuk aplikasi ini
urlpatterns = router.urls
