from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Avg, Q
from .models import Evaluation, Result
from .serializers import (
    EvaluationSerializer,
    EvaluationCreateSerializer,
    EvaluationListSerializer,
    EvaluationSubmitSerializer,
    ResultSerializer,
    ResultCreateSerializer
)
from apps.users.permissions import IsAdminUser, IsOwnerOrAdmin
from apps.questions.models import Question

class EvaluationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Evaluation model
    """
    queryset = Evaluation.objects.all()
    serializer_class = EvaluationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['user', 'category', 'passed', 'is_completed']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return EvaluationCreateSerializer
        elif self.action == 'list':
            return EvaluationListSerializer
        elif self.action == 'submit':
            return EvaluationSubmitSerializer
        return EvaluationSerializer
    
    def get_permissions(self):
        if self.action in ['destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsOwnerOrAdmin]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    def get_queryset(self):
        """Filter queryset based on user role"""
        if self.request.user.is_admin:
            return Evaluation.objects.all()
        else:
            return Evaluation.objects.filter(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_evaluations(self, request):
        """Get current user's evaluations"""
        evaluations = Evaluation.objects.filter(user=request.user)
        serializer = self.get_serializer(evaluations, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def submit(self, request, pk=None):
        """Submit evaluation answers"""
        evaluation = self.get_object()
        
        if evaluation.is_completed:
            return Response(
                {'error': 'Esta evaluación ya ha sido completada'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = EvaluationSubmitSerializer(data=request.data)
        if serializer.is_valid():
            answers = serializer.validated_data['answers']
            
            # Process each answer
            correct_count = 0
            for answer_data in answers:
                question_id = answer_data['question_id']
                selected_answer = answer_data['selected_answer']
                time_taken = answer_data.get('time_taken', 0)
                
                try:
                    question = Question.objects.get(id=question_id)
                    is_correct = question.is_correct_answer(selected_answer)
                    
                    if is_correct:
                        correct_count += 1
                    
                    # Create or update result
                    Result.objects.create(
                        evaluation=evaluation,
                        question=question,
                        selected_answer=selected_answer,
                        time_taken=time_taken
                    )
                    
                except Question.DoesNotExist:
                    return Response(
                        {'error': f'Pregunta {question_id} no encontrada'}, 
                        status=status.HTTP_400_BAD_REQUEST
                    )
            
            # Update evaluation
            evaluation.end_time = timezone.now()
            evaluation.total_questions = len(answers)
            evaluation.correct_answers = correct_count
            evaluation.is_completed = True
            evaluation.calculate_score()
            
            serializer = EvaluationSerializer(evaluation)
            return Response(serializer.data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def statistics(self, request):
        """Get evaluation statistics for admin dashboard"""
        total_evaluations = Evaluation.objects.count()
        completed_evaluations = Evaluation.objects.filter(is_completed=True).count()
        passed_evaluations = Evaluation.objects.filter(passed=True).count()
        failed_evaluations = Evaluation.objects.filter(passed=False).count()
        
        # Average score
        avg_score = Evaluation.objects.filter(is_completed=True).aggregate(
            avg_score=Avg('score')
        )['avg_score'] or 0
        
        # Recent evaluations (last 7 days)
        from datetime import timedelta
        recent_evaluations = Evaluation.objects.filter(
            start_time__gte=timezone.now() - timedelta(days=7)
        ).count()
        
        return Response({
            'total_evaluations': total_evaluations,
            'completed_evaluations': completed_evaluations,
            'passed_evaluations': passed_evaluations,
            'failed_evaluations': failed_evaluations,
            'average_score': round(float(avg_score), 2),
            'recent_evaluations': recent_evaluations,
            'pass_rate': round((passed_evaluations / completed_evaluations * 100) if completed_evaluations > 0 else 0, 2)
        })
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def by_category(self, request):
        """Get evaluations grouped by category"""
        category_stats = Evaluation.objects.filter(is_completed=True).values(
            'category__name'
        ).annotate(
            total=Count('id'),
            passed=Count('id', filter=Q(passed=True)),
            avg_score=Avg('score')
        )
        
        return Response(category_stats)

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def recommendations(self, request):
        """Get personalized recommendations and weak areas for the current student"""
        user = request.user
        if user.is_admin:
            return Response({'detail': 'Solo estudiantes pueden ver recomendaciones.'}, status=403)

        # Agrupar evaluaciones por categoría
        categories = Category.objects.all()
        data = []
        for category in categories:
            evals = Evaluation.objects.filter(user=user, category=category, is_completed=True)
            total = evals.count()
            avg_score = evals.aggregate(avg=Avg('score'))['avg'] or 0
            passed = evals.filter(passed=True).count()
            failed = evals.filter(passed=False).count()
            if total > 0:
                data.append({
                    'category': category.name,
                    'total_evaluations': total,
                    'average_score': round(float(avg_score), 2),
                    'passed': passed,
                    'failed': failed,
                    'needs_improvement': avg_score < 70
                })

        # Áreas débiles
        weak_areas = [d['category'] for d in data if d['needs_improvement']]

        # Recomendaciones simples
        recommendations = []
        if weak_areas:
            for area in weak_areas:
                recommendations.append(f"Revisa el material de la categoría '{area}' y realiza más prácticas.")
        else:
            recommendations.append("¡Excelente! No tienes áreas débiles identificadas. Sigue practicando para mantener tu nivel.")

        return Response({
            'progress': data,
            'weak_areas': weak_areas,
            'recommendations': recommendations
        })

class ResultViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for Result model (read-only)
    """
    queryset = Result.objects.all()
    serializer_class = ResultSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['evaluation', 'is_correct']
    
    def get_queryset(self):
        """Filter queryset based on user role"""
        if self.request.user.is_admin:
            return Result.objects.all()
        else:
            return Result.objects.filter(evaluation__user=self.request.user)
