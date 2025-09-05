from rest_framework import serializers
from django.utils import timezone
from .models import Evaluation, Result
from apps.users.serializers import UserSerializer
from apps.categories.serializers import CategorySerializer
from apps.questions.serializers import QuestionSerializer

class ResultSerializer(serializers.ModelSerializer):
    """Serializer for Result model"""
    
    question = QuestionSerializer(read_only=True)
    
    class Meta:
        model = Result
        fields = ['id', 'question', 'selected_answer', 'is_correct', 'time_taken', 'created_at']
        read_only_fields = ['id', 'is_correct', 'created_at']

class ResultCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating results"""
    
    class Meta:
        model = Result
        fields = ['question', 'selected_answer', 'time_taken']

class EvaluationSerializer(serializers.ModelSerializer):
    """Serializer for Evaluation model"""
    
    user = UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    results = ResultSerializer(many=True, read_only=True)
    duration_minutes = serializers.ReadOnlyField()
    
    class Meta:
        model = Evaluation
        fields = [
            'id', 'user', 'category', 'start_time', 'end_time', 'score', 'passed',
            'total_questions', 'correct_answers', 'is_completed', 'results', 'duration_minutes'
        ]
        read_only_fields = ['id', 'start_time', 'end_time', 'score', 'passed', 'total_questions', 'correct_answers', 'is_completed', 'duration_minutes']

class EvaluationCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating evaluations"""
    
    class Meta:
        model = Evaluation
        fields = ['category']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class EvaluationListSerializer(serializers.ModelSerializer):
    """Serializer for listing evaluations"""
    
    category_name = serializers.CharField(source='category.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)
    duration_minutes = serializers.ReadOnlyField()
    
    class Meta:
        model = Evaluation
        fields = [
            'id', 'user', 'user_name', 'category', 'category_name', 'start_time', 
            'end_time', 'score', 'passed', 'is_completed', 'duration_minutes'
        ]

class EvaluationSubmitSerializer(serializers.Serializer):
    """Serializer for submitting evaluation answers"""
    
    answers = serializers.ListField(
        child=serializers.DictField(),
        help_text="List of answers with question_id and selected_answer"
    )
    
    def validate_answers(self, value):
        for answer in value:
            if 'question_id' not in answer or 'selected_answer' not in answer:
                raise serializers.ValidationError("Cada respuesta debe contener question_id y selected_answer")
            
            if answer['selected_answer'] not in ['A', 'B', 'C', 'D']:
                raise serializers.ValidationError("La respuesta seleccionada debe ser A, B, C o D")
        
        return value
