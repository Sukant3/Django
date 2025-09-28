from rest_framework import serializers
from .models import *

class parkingSerializer(serializers.ModelSerializer):
    class Meta:
        model=parking
        fields='__all__'