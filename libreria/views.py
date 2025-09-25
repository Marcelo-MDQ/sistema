from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Capitulo
from .models import Actor
from .models import Invitado
from .models import Frase
from .models import Muerto

def inicio(request):
    return render (request, 'paginas/inicio.html')

def reseniaCapitulo(request, id):
    capitulos = Capitulo.objects.get(id_capitulo=id)
    invitados = Invitado.objects.filter(id_capitulo=id).all()
    return render(request, 'paginas/reseniaCapitulo.html', {
        'capitulos': capitulos,
        'invitados': invitados,
        })

def capitulos(request):
    capitulos = Capitulo.objects.all().order_by('id_capitulo')
    cantidad = len(capitulos)
    print(cantidad)
    return render(request, 'paginas/capitulos.html', {'capitulos': capitulos, 'cantidad': cantidad})
    
def buscarInvitado(request, invitado):
    capitulos = []
    capitulos = Capitulo.objects.filter(id_capitulo=1).all() 

    invitados = []
    invitados = Invitado.objects.filter(nombreinvitado=invitado).all() 
    return render(request, 'paginas/buscador.html', {
        'capitulos': capitulos,
        'invitado': invitado, 'invitados': invitados})