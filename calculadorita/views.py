from django.shortcuts import render

from .operaciones import (
    sumar,
    restar,
    multiplicar,
    dividir,
    potencia,
    raiz
)

historial = []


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

        historial.append(texto)

    return render(request, "index.html", {
        "resultado": resultado,
        "historial": historial
    })
            
    
    
    
