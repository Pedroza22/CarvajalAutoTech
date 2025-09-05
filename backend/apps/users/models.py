from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """
    Custom User model for CarvajalAutoTech
    """
    ROLE_CHOICES = [
        ('student', _('Estudiante')),
        ('admin', _('Administrador')),
    ]
    
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='student',
        verbose_name=_('Rol')
    )
    
    email = models.EmailField(
        unique=True,
        verbose_name=_('Correo electrónico')
    )
    
    # Override username to use email
    username = models.CharField(
        max_length=150,
        unique=True,
        verbose_name=_('Nombre de usuario'),
        help_text=_('Requerido. 150 caracteres o menos. Letras, dígitos y @/./+/-/_ únicamente.')
    )
    
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Activo')
    )
    
    date_joined = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Fecha de registro')
    )
    
    class Meta:
        verbose_name = _('Usuario')
        verbose_name_plural = _('Usuarios')
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    @property
    def is_student(self):
        return self.role == 'student'
    
    @property
    def is_admin(self):
        return self.role == 'admin'
