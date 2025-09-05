from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Question
from .serializers import (
    QuestionSerializer, 
    QuestionCreateSerializer, 
    QuestionListSerializer,
    QuestionExamSerializer
)
from apps.users.permissions import IsAdminUser

class QuestionViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Question model
    """
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'is_active']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return QuestionCreateSerializer
        elif self.action == 'list':
            return QuestionListSerializer
        elif self.action == 'exam':
            return QuestionExamSerializer
        return QuestionSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get'])
    def exam(self, request):
        """Get questions for exam (without correct answers)"""
        category_id = request.query_params.get('category')
        if category_id:
            questions = Question.objects.filter(category_id=category_id, is_active=True)
        else:
            questions = Question.objects.filter(is_active=True)
        
        # Limit to 20 questions per exam
        questions = questions.order_by('?')[:20]
        serializer = self.get_serializer(questions, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get only active questions"""
        questions = Question.objects.filter(is_active=True)
        serializer = self.get_serializer(questions, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def check_answer(self, request, pk=None):
        """Check if an answer is correct"""
        question = self.get_object()
        selected_answer = request.query_params.get('answer')
        
        if not selected_answer:
            return Response(
                {'error': 'Se requiere el parámetro "answer"'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        is_correct = question.is_correct_answer(selected_answer)
        return Response({
            'is_correct': is_correct,
            'correct_answer': question.correct_answer,
            'explanation': question.explanation,
        })
