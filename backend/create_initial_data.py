#!/usr/bin/env python
"""
Django management script to create initial data
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carvajalautotech.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.categories.models import Category
from apps.questions.models import Question

User = get_user_model()

def create_initial_data():
    """Create initial data for the application"""
    
    print("Creating initial data...")
    
    # Create admin user
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@carvajalautotech.com',
            'first_name': 'Administrador',
            'last_name': 'Sistema',
            'role': 'admin',
            'is_staff': True,
            'is_superuser': True,
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print("✓ Admin user created")
    else:
        print("✓ Admin user already exists")
    
    # Create student user
    student_user, created = User.objects.get_or_create(
        username='student',
        defaults={
            'email': 'student@carvajalautotech.com',
            'first_name': 'Estudiante',
            'last_name': 'Demo',
            'role': 'student',
        }
    )
    if created:
        student_user.set_password('student123')
        student_user.save()
        print("✓ Student user created")
    else:
        print("✓ Student user already exists")
    
    # Create categories
    categories_data = [
        {
            'name': 'Motores',
            'description': 'Evaluación sobre sistemas de motores automotrices'
        },
        {
            'name': 'Frenos',
            'description': 'Evaluación sobre sistemas de frenos'
        },
        {
            'name': 'Suspensión',
            'description': 'Evaluación sobre sistemas de suspensión'
        },
        {
            'name': 'Electricidad',
            'description': 'Evaluación sobre sistemas eléctricos automotrices'
        },
        {
            'name': 'Transmisión',
            'description': 'Evaluación sobre sistemas de transmisión'
        }
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults=cat_data
        )
        categories.append(category)
        if created:
            print(f"✓ Category '{category.name}' created")
        else:
            print(f"✓ Category '{category.name}' already exists")
    
    # Create sample questions
    questions_data = [
        # Motores
        {
            'category': categories[0],
            'text': '¿Cuál es la función principal del sistema de lubricación en un motor?',
            'option_a': 'Enfriar el motor',
            'option_b': 'Reducir la fricción entre las piezas móviles',
            'option_c': 'Mejorar la combustión',
            'option_d': 'Aumentar la potencia',
            'correct_answer': 'B',
            'explanation': 'El sistema de lubricación reduce la fricción entre las piezas móviles del motor.'
        },
        {
            'category': categories[0],
            'text': '¿Qué componente del motor controla la apertura y cierre de las válvulas?',
            'option_a': 'El cigüeñal',
            'option_b': 'El árbol de levas',
            'option_c': 'La biela',
            'option_d': 'El pistón',
            'correct_answer': 'B',
            'explanation': 'El árbol de levas controla la apertura y cierre de las válvulas.'
        },
        # Frenos
        {
            'category': categories[1],
            'text': '¿Qué tipo de sistema de frenos es más común en vehículos modernos?',
            'option_a': 'Frenos de tambor',
            'option_b': 'Frenos de disco',
            'option_c': 'Frenos de banda',
            'option_d': 'Frenos de aire',
            'correct_answer': 'B',
            'explanation': 'Los frenos de disco son más comunes en vehículos modernos por su mejor rendimiento.'
        },
        {
            'category': categories[1],
            'text': '¿Cuál es la función del líquido de frenos?',
            'option_a': 'Lubricar el sistema',
            'option_b': 'Transmitir la fuerza de frenado',
            'option_c': 'Enfriar los frenos',
            'option_d': 'Limpiar el sistema',
            'correct_answer': 'B',
            'explanation': 'El líquido de frenos transmite la fuerza de frenado desde el pedal hasta las ruedas.'
        },
        # Suspensión
        {
            'category': categories[2],
            'text': '¿Qué componente de la suspensión absorbe las vibraciones del camino?',
            'option_a': 'El amortiguador',
            'option_b': 'El resorte',
            'option_c': 'La barra estabilizadora',
            'option_d': 'El brazo de control',
            'correct_answer': 'A',
            'explanation': 'El amortiguador absorbe las vibraciones del camino.'
        },
        # Electricidad
        {
            'category': categories[3],
            'text': '¿Cuál es la función de la batería en un vehículo?',
            'option_a': 'Generar electricidad',
            'option_b': 'Almacenar energía eléctrica',
            'option_c': 'Distribuir electricidad',
            'option_d': 'Convertir energía mecánica en eléctrica',
            'correct_answer': 'B',
            'explanation': 'La batería almacena energía eléctrica para el sistema eléctrico del vehículo.'
        },
        # Transmisión
        {
            'category': categories[4],
            'text': '¿Qué tipo de transmisión no requiere embrague manual?',
            'option_a': 'Transmisión manual',
            'option_b': 'Transmisión automática',
            'option_c': 'Transmisión CVT',
            'option_d': 'Tanto B como C',
            'correct_answer': 'D',
            'explanation': 'Tanto la transmisión automática como la CVT no requieren embrague manual.'
        }
    ]
    
    for q_data in questions_data:
        question, created = Question.objects.get_or_create(
            text=q_data['text'],
            defaults=q_data
        )
        if created:
            print(f"✓ Question created for {question.category.name}")
        else:
            print(f"✓ Question already exists for {question.category.name}")
    
    print("\nInitial data creation completed!")
    print("\nDefault credentials:")
    print("Admin: username=admin, password=admin123")
    print("Student: username=student, password=student123")

if __name__ == '__main__':
    create_initial_data()
