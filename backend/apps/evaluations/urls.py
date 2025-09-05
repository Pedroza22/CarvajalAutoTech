from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EvaluationViewSet, ResultViewSet

router = DefaultRouter()
router.register(r'evaluations', EvaluationViewSet)
router.register(r'results', ResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
