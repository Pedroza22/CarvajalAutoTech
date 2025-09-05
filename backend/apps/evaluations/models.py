from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.users.models import User
from apps.categories.models import Category
from apps.questions.models import Question

class Evaluation(models.Model):
    """
    Model for evaluations/exams
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='evaluations',
        verbose_name=_('Usuario')
    )
    
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='evaluations',
        verbose_name=_('Categoría')
    )
    
    start_time = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Hora de inicio')
    )
    
    end_time = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_('Hora de finalización')
    )
    
    score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name=_('Puntaje')
    )
    
    passed = models.BooleanField(
        null=True,
        blank=True,
        verbose_name=_('Aprobado')
    )
    
    total_questions = models.PositiveIntegerField(
        default=0,
        verbose_name=_('Total de preguntas')
    )
    
    correct_answers = models.PositiveIntegerField(
        default=0,
        verbose_name=_('Respuestas correctas')
    )
    
    is_completed = models.BooleanField(
        default=False,
        verbose_name=_('Completada')
    )
    
    class Meta:
        verbose_name = _('Evaluación')
        verbose_name_plural = _('Evaluaciones')
        ordering = ['-start_time']
    
    def __str__(self):
        return f"{self.user.username} - {self.category.name} ({self.start_time.strftime('%Y-%m-%d %H:%M')})"
    
    def calculate_score(self):
        """Calculate the score based on correct answers"""
        if self.total_questions > 0:
            self.score = (self.correct_answers / self.total_questions) * 100
            self.passed = self.score >= 70  # Pass threshold
        else:
            self.score = 0
            self.passed = False
        self.save()
    
    @property
    def duration_minutes(self):
        """Calculate duration in minutes"""
        if self.end_time and self.start_time:
            duration = self.end_time - self.start_time
            return duration.total_seconds() / 60
        return None

class Result(models.Model):
    """
    Model for individual question results
    """
    ANSWER_CHOICES = [
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
    ]
    
    evaluation = models.ForeignKey(
        Evaluation,
        on_delete=models.CASCADE,
        related_name='results',
        verbose_name=_('Evaluación')
    )
    
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='results',
        verbose_name=_('Pregunta')
    )
    
    selected_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES,
        verbose_name=_('Respuesta seleccionada')
    )
    
    is_correct = models.BooleanField(
        verbose_name=_('Es correcta')
    )
    
    time_taken = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text=_('Tiempo en segundos'),
        verbose_name=_('Tiempo tomado')
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Fecha de creación')
    )
    
    class Meta:
        verbose_name = _('Resultado')
        verbose_name_plural = _('Resultados')
        ordering = ['evaluation', 'created_at']
        unique_together = ['evaluation', 'question']
    
    def __str__(self):
        return f"{self.evaluation} - {self.question.text[:30]}... ({self.selected_answer})"
    
    def save(self, *args, **kwargs):
        # Auto-calculate if answer is correct
        if not self.is_correct:
            self.is_correct = self.question.is_correct_answer(self.selected_answer)
        super().save(*args, **kwargs)
