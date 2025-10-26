from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_data = {
            'num1': 10.0,
            'operator': '+',
            'num2': 5.0,
        }

    def test_calculation_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.calculation_data)
        self.assertTrue(serializer.is_valid())
        
    def test_calculation_serializer_invalid_data_division_by_zero(self):
        invalid_data = {
            'num1': 10.0,
            'operator': '/',
            'num2': 0.0,
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors['non_field_errors'], ['Cannot divide by zero.'])

    def test_calculation_serializer_create(self):
        serializer = CalculationSerializer(data=self.calculation_data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.save(result=15.0)  # Manually provide the result
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.result, 15.0)

    def test_calculation_serializer_read_only_fields(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            operator='+',
            num2=5.0,
            result=15.0
        )
        serializer = CalculationSerializer(calculation)
        self.assertIn('id', serializer.data)
        self.assertIn('result', serializer.data)
        self.assertIn('timestamp', serializer.data)