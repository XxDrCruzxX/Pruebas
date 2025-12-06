from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from personnel_control.models import Personnel, StatusChange
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Carga datos de prueba para el sistema de control de personal'

    def handle(self, *args, **options):
        self.stdout.write('Creando datos de prueba...')
        
        # Crear usuarios si no existen
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'is_staff': True,
                'is_superuser': True,
                'email': 'admin@example.com'
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Superusuario creado: admin / admin123'))
        
        user1, created = User.objects.get_or_create(
            username='operador1',
            defaults={'email': 'operador1@example.com'}
        )
        if created:
            user1.set_password('operador123')
            user1.save()
            self.stdout.write(self.style.SUCCESS('✓ Usuario creado: operador1 / operador123'))
        
        user2, created = User.objects.get_or_create(
            username='operador2',
            defaults={'email': 'operador2@example.com'}
        )
        if created:
            user2.set_password('operador123')
            user2.save()
            self.stdout.write(self.style.SUCCESS('✓ Usuario creado: operador2 / operador123'))
        
        # Crear personal de prueba
        personal_data = [
            {'nombre': 'Juan Carlos Rodríguez', 'rango': 'Coronel', 'identificacion': 'ID-001'},
            {'nombre': 'María Fernanda López', 'rango': 'Teniente Coronel', 'identificacion': 'ID-002'},
            {'nombre': 'Roberto García Martínez', 'rango': 'Mayor', 'identificacion': 'ID-003'},
            {'nombre': 'Ana Patricia Sánchez', 'rango': 'Capitán', 'identificacion': 'ID-004'},
            {'nombre': 'Carlos Alberto Méndez', 'rango': 'Teniente', 'identificacion': 'ID-005'},
            {'nombre': 'Laura Isabel Torres', 'rango': 'Subteniente', 'identificacion': 'ID-006'},
            {'nombre': 'Miguel Ángel Ramírez', 'rango': 'Sargento Primero', 'identificacion': 'ID-007'},
            {'nombre': 'Gabriela Morales', 'rango': 'Sargento Segundo', 'identificacion': 'ID-008'},
            {'nombre': 'Fernando Castillo', 'rango': 'Cabo Primero', 'identificacion': 'ID-009'},
            {'nombre': 'Diana Carolina Vega', 'rango': 'Cabo', 'identificacion': 'ID-010'},
        ]
        
        estados = ['disponible', 'mision', 'reposo', 'fin_semana', 'tiempo_disponibilidad']
        usuarios = [admin_user, user1, user2]
        
        for data in personal_data:
            person, created = Personnel.objects.get_or_create(
                identificacion=data['identificacion'],
                defaults={
                    'nombre': data['nombre'],
                    'rango': data['rango']
                }
            )
            
            if created:
                self.stdout.write(f'✓ Personal creado: {person.nombre}')
                
                # Crear algunos registros históricos
                for i in range(random.randint(3, 7)):
                    days_ago = random.randint(1, 30)
                    estado = random.choice(estados)
                    usuario = random.choice(usuarios)
                    
                    StatusChange.objects.create(
                        personal=person,
                        estado=estado,
                        registrado_por=usuario,
                        observaciones=f'Registro de prueba {i+1}'
                    )
        
        # Crear algunos registros para hoy
        hoy = datetime.now().date()
        personas_hoy = random.sample(list(Personnel.objects.all()), 5)
        
        for person in personas_hoy:
            estado = random.choice(estados)
            usuario = random.choice(usuarios)
            
            StatusChange.objects.create(
                personal=person,
                estado=estado,
                registrado_por=usuario,
                observaciones='Registro del día de hoy'
            )
        
        self.stdout.write(self.style.SUCCESS('\n✓ Datos de prueba cargados exitosamente'))
        self.stdout.write(self.style.SUCCESS(f'Total de personal: {Personnel.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Total de registros: {StatusChange.objects.count()}'))
        self.stdout.write(self.style.WARNING('\nCredenciales:'))
        self.stdout.write('  Admin: admin / admin123')
        self.stdout.write('  Usuario: operador1 / operador123')
        self.stdout.write('  Usuario: operador2 / operador123')
