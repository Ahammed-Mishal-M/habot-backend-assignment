from rest_framework import viewsets
from .models import Employee
from .serializers import EmployeeSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    
    # Enable Filtering
    filter_backends = [DjangoFilterBackend, SearchFilter]
    
    # Requirement: Filter by department and role
    filterset_fields = ['department', 'role']
    
    # Bonus: Search by name or email (Good practice)
    search_fields = ['name', 'email']
