from django.db import models

# Create your models here.

class Operacion(models.Model):
    operacion = models.CharField(max_length=200)
    
    resultado = models.CharField(max_length=200)
    
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.operacion
    


