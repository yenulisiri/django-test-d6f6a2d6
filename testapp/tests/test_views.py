from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_api_view_addition(self):
        url = reverse('calculate')
        data = {'num1': 5.75, 'operator': '+', 'num2': 3.25}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 5.75)
        self.assertEqual(response.data['operator'], '+')
        self.assertEqual(response.data['num2'], 3.25)
        self.assertEqual(response.data['result'], 9.0)
        self.assertIsInstance(response.data['result'], float)

    def test_calculation_api_view_subtraction(self):
        url = reverse('calculate')
        data = {'num1': 10.5, 'operator': '-', 'num2': 4.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 6.5)
        self.assertIsInstance(response.data['result'], float)

    def test_calculation_api_view_multiplication(self):
        url = reverse('calculate')
        data = {'num1': 5.5, 'operator': '*', 'num2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 11.0)

    def test_calculation_api_view_division(self):
        url = reverse('calculate')
        data = {'num1': -7.5, 'operator': '/', 'num2': 2.5}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -3.0)

    def test_calculation_api_view_division_by_zero(self):
        url = reverse('calculate')
        data = {'num1': 10.0, 'operator': '/', 'num2': 0.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['non_field_errors'], ['Cannot divide by zero.'])

    def test_calculation_api_view_invalid_operator(self):
        url = reverse('calculate')
        data = {'num1': 10.0, 'operator': '$', 'num2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_last_result_success(self):
        Calculation.objects.create(num1=10.0, operator='+', num2=5.0, result=15.0)
        url = reverse('last_result')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

    def test_get_last_result_no_calculations(self):
        url = reverse('last_result')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(response.data['message'], "No calculations found yet.")

    def test_clear_calculations(self):
        Calculation.objects.create(num1=10.0, operator='+', num2=5.0, result=15.0)
        url = reverse('clear_calculations')
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_history(self):
        Calculation.objects.create(num1=10.0, operator='+', num2=5.0, result=15.0)
        Calculation.objects.create(num1=5.0, operator='*', num2=2.0, result=10.0)
        url = reverse('calculation_history')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]['result'], 10.0) #last entry
        self.assertEqual(response.data[1]['result'], 15.0) #first entry