from rest_framework import serializers
from .models import Personaje

class PersonajeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personaje
        fields = '__all__'  # Esto indica que queremos enviar todos los campos del modelo