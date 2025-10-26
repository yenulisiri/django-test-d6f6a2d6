from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework import permissions
from rest_framework.decorators import api_view, permission_classes

class CalculationAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            operator = serializer.validated_data['operator']
            num2 = serializer.validated_data['num2']

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2
            else:
                return Response({"error": "Invalid operator"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.save(result=result)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_last_result(request):
    """
    Retrieve the last calculation result.
    """
    try:
        last_calculation = Calculation.objects.latest('timestamp')
        serializer = CalculationSerializer(last_calculation)
        return Response(serializer.data)
    except Calculation.DoesNotExist:
        return Response({"message": "No calculations found yet."}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
@permission_classes([permissions.AllowAny])
def clear_calculations(request):
    """
    Clear all calculation history.
    """
    Calculation.objects.all().delete()
    return Response({"message": "Calculation history cleared."}, status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def calculation_history(request):
    """
    Retrieve calculation history.
    """
    calculations = Calculation.objects.all().order_by('-timestamp')
    serializer = CalculationSerializer(calculations, many=True)
    return Response(serializer.data)