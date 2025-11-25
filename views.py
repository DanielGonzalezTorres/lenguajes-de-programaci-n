
# Create your views here.
from django.shortcuts import render  # Importa la función 'render'

def formulario(request):
    return render(request, 'formulario.html')  # Renderiza el archivo 'formulario.html'
