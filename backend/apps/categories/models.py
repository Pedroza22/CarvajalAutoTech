from django.db import models
from django.utils.translation import gettext_lazy as _

class Category(models.Model):
    """
    Model for evaluation categories
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name=_('Nombre')
    )
    
    description = models.TextField(
        blank=True,
        verbose_name=_('Descripción')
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
        verbose_name = _('Categoría')
        verbose_name_plural = _('Categorías')
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def questions_count(self):
        """Return the number of questions in this category"""
        return self.questions.count()
    
    @property
    def evaluations_count(self):
        """Return the number of evaluations in this category"""
        return self.evaluations.count()
