from django.shortcuts import render, redirect
from .models import Clear, Resta, Suma

# Create your views here.

def inicio(request):

    return render(request, 'index.html')

def sumar (request):

    if request.method == "POST":
        
        n1 = int(request.POST.get('n1'))
        n2 = int(request.POST.get('n2'))
        resultado = n1 + n2

        Suma.objects.create(
            n1=n1,
            n2=n2,
            resultado=resultado
        )
        

    click = Suma.objects.all().order_by("-id")
        
    return render(request,"index.html", {'click':click})

def restar (request):
    if request.method == 'POST':
        n1 = int(request.POST.get('n1'))
        n2 = int(request.POST.get('n2'))
        resultado = n1 - n2

        Resta.objects.create(
            n1 = n1,
            n2 = n2,
            resultado = resultado
        )

    click = Resta.objects.all().order_by("-id")

    return render(request, "index.html", {'click': click})


def clear(request):
    if request.method == 'POST':                
        Suma.objects.all().delete()
        Resta.objects.all().delete()
    return redirect('index')


