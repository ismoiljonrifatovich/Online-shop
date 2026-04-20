from rest_framework import serializers
from .models import Categoriya,Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Categoriya
        fields='__all__'
        


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields='__all__'