from rest_framework import viewsets, filters, pagination
from .models import Todo
from .serializers import TodoSerializer

# Define a small pagination class
class StandardResultsSetPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all().order_by('-created_at')
    serializer_class = TodoSerializer
    
    # 1. Search is active here
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description']
    
    # 2. Add this line for Pagination
    pagination_class = StandardResultsSetPagination