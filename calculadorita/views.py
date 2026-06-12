from django.shortcuts import render
from django.shortcuts import get_list_or_404
from .models import Operacion

from .operaciones import (
    sumar,
    restar,
    multiplicar,
    dividir,
    potencia,
    raiz
)

# historial = []
historial = Operacion.objects.all().order_by('-fecha')


def lista_operaciones(request):
    
    operaciones = Operacion.objects.all().order_by('-fecha')
    
    return render(
        request,
        "operaciones/lista.html",
        {
            "operaciones": operaciones
        }
    )
    
    
def detalle_operacion(request, id):
    
    # operacion = Operacion.objects.get(id=id)
    
    operacion = get_list_or_404(
        Operacion,
        id=id
    )
    
    return render(
        request,
        "operaciones/detalle.html",
        {
            "operacion": operacion
        }
    )
    


def inicio(request):

    resultado = None

    if request.method == "POST":

        numero1 = request.POST.get("numero1")
        numero2 = request.POST.get("numero2")
        operacion = request.POST.get("operacion")

        numero1 = float(numero1)

        if operacion != "raiz":
            numero2 = float(numero2)

        if operacion == "sumar":

            resultado = sumar(numero1, numero2)

            texto = f"{numero1} + {numero2} = {resultado}"

        elif operacion == "restar":

            resultado = restar(numero1, numero2)

            texto = f"{numero1} - {numero2} = {resultado}"

        elif operacion == "multiplicar":

            resultado = multiplicar(numero1, numero2)

            texto = f"{numero1} * {numero2} = {resultado}"

        elif operacion == "dividir":

            resultado = dividir(numero1, numero2)

            texto = f"{numero1} / {numero2} = {resultado}"

        elif operacion == "potencia":

            resultado = potencia(numero1, numero2)

            texto = f"{numero1} ^ {numero2} = {resultado}"

        elif operacion == "raiz":

            resultado = raiz(numero1)

            texto = f"√{numero1} = {resultado}"

        # historial.append(texto)
        Operacion.objects.create(
            operacion=texto,
            resultado=str(resultado)
        )

    return render(request, "index.html", {
        "resultado": resultado,
        "historial": historial
    })
            
    
    
    
