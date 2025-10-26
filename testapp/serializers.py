from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'operator', 'num2', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that num2 is not zero for division.
        """
        if data['operator'] == '/' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data