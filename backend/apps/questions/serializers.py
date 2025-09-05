from rest_framework import serializers
from .models import Question
from apps.categories.serializers import CategorySerializer

class QuestionSerializer(serializers.ModelSerializer):
    """Serializer for Question model"""
    
    category = CategorySerializer(read_only=True)
    options = serializers.SerializerMethodField()
    
    class Meta:
        model = Question
        fields = [
            'id', 'category', 'text', 'option_a', 'option_b', 'option_c', 'option_d',
            'correct_answer', 'explanation', 'is_active', 'created_at', 'updated_at', 'options'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_options(self, obj):
        return obj.get_options()

class QuestionCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating questions"""
    
    class Meta:
        model = Question
        fields = [
            'category', 'text', 'option_a', 'option_b', 'option_c', 'option_d',
            'correct_answer', 'explanation', 'is_active'
        ]

class QuestionListSerializer(serializers.ModelSerializer):
    """Serializer for listing questions"""
    
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Question
        fields = ['id', 'category', 'category_name', 'text', 'is_active', 'created_at']

class QuestionExamSerializer(serializers.ModelSerializer):
    """Serializer for exam questions (without correct answer)"""
    
    category_name = serializers.CharField(source='category.name', read_only=True)
    options = serializers.SerializerMethodField()
    
    class Meta:
        model = Question
        fields = ['id', 'category', 'category_name', 'text', 'options']
    
    def get_options(self, obj):
        return obj.get_options()
