from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.categories.models import Category

class Question(models.Model):
    """
    Model for evaluation questions
    """
    ANSWER_CHOICES = [
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
    ]
    
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='questions',
        verbose_name=_('Categoría')
    )
    
    text = models.TextField(
        verbose_name=_('Pregunta')
    )
    
    option_a = models.CharField(
        max_length=500,
        verbose_name=_('Opción A')
    )
    
    option_b = models.CharField(
        max_length=500,
        verbose_name=_('Opción B')
    )
    
    option_c = models.CharField(
        max_length=500,
        verbose_name=_('Opción C')
    )
    
    option_d = models.CharField(
        max_length=500,
        verbose_name=_('Opción D')
    )
    
    correct_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES,
        verbose_name=_('Respuesta correcta')
    )
    
    explanation = models.TextField(
        blank=True,
        verbose_name=_('Explicación')
    )
    
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Activo')
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Fecha de creación')
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_('Fecha de actualización')
    )
    
    class Meta:
        verbose_name = _('Pregunta')
        verbose_name_plural = _('Preguntas')
        ordering = ['category', 'created_at']
    
    def __str__(self):
        return f"{self.category.name}: {self.text[:50]}..."
    
    def get_options(self):
        """Return all options as a dictionary"""
        return {
            'A': self.option_a,
            'B': self.option_b,
            'C': self.option_c,
            'D': self.option_d,
        }
    
    def is_correct_answer(self, selected_answer):
        """Check if the selected answer is correct"""
        return selected_answer == self.correct_answer
