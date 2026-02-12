from rest_framework import serializers
from api_doador import models

class TipoSanguineoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.tipo_sanguineo
        fields = '__all__'

class DoadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.doador
        fields = '__all__'