from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from .models import Pokemon
from .serializers import PokemonSerializer

class Home(APIView):
  def get(self, request):
    content = {'message': 'Welcome to the pokemon-collector api home route!'}
    return Response(content)

class PokemonList(generics.ListCreateAPIView):
  queryset = Pokemon.objects.all()
  serializer_class = PokemonSerializer

class PokemonDetail(generics.RetrieveUpdateDestroyAPIView):
  queryset = Pokemon.objects.all()
  serializer_class = PokemonSerializer
  lookup_field = 'id'