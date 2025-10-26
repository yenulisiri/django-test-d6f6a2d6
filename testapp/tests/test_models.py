from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            operator='+',
            num2=5.0,
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.result, 15.0)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_string_representation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            operator='+',
            num2=5.0,
            result=15.0
        )
        self.assertEqual(str(calculation), "10.0 + 5.0 = 15.0")
    
    def test_calculation_validation_division_by_zero(self):
        with self.assertRaises(Exception):  # Expecting an error during save
            calculation = Calculation.objects.create(
                num1=10.0,
                operator='/',
                num2=0.0,
                result=float('inf') # This can't be precomputed due to validation
            )