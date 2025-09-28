from django.shortcuts import render
from rest_framework import generics,permissions
from .models import *
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class parkingCL(generics.ListCreateAPIView):
    queryset=parking.objects.all()
    serializer_class=parkingSerializer
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filterset_fields='__all__'
    search_fields = ['=slot']
    ordering_fields = '__all__'
    permission_classes=[IsAuthenticated]


class parkingRUD(generics.RetrieveUpdateDestroyAPIView):
    queryset=parking.objects.all()
    serializer_class=parkingSerializer