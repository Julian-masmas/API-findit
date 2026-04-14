# api/serializers.py
from dataclasses import fields

from rest_framework import serializers
from .models import Producto, Tienda

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'
        
class TiendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tienda
        fields = '__all__'