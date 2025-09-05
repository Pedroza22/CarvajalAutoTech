from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model"""
    
    questions_count = serializers.ReadOnlyField()
    evaluations_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'is_active', 'created_at', 'updated_at', 'questions_count', 'evaluations_count']
        read_only_fields = ['id', 'created_at', 'updated_at', 'questions_count', 'evaluations_count']

class CategoryListSerializer(serializers.ModelSerializer):
    """Serializer for listing categories"""
    
    questions_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'is_active', 'questions_count']
