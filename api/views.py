from django.shortcuts import render
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Personaje
from .serializers import PersonajeSerializer

class PersonajeViewSet(viewsets.ModelViewSet):
    # 1. Le decimos de dónde sacar los datos y qué serializador usar
    queryset = Personaje.objects.all()
    serializer_class = PersonajeSerializer
    
    # 2. Habilitamos las herramientas de filtrado y ordenamiento
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    
    # 3. Configuramos los campos exactos por los que se puede filtrar (Mínimo 3)
    filterset_fields = ['nombre_personaje', 'parte', 'stand']
    
    # 4. Configuramos los campos exactos por los que se puede ordenar (Mínimo 2)
    ordering_fields = ['nombre_personaje', 'fecha_creacion']