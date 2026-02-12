from rest_framework import viewsets
from api_doador.api import serializers
from api_doador import models

class TipoSanguineoViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.TipoSanguineoSerializer
    queryset = models.tipo_sanguineo.objects.all()

class DoadorViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.DoadorSerializer
    queryset = models.doador.objects.all()