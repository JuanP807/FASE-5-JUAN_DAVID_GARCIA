from afiliado import Afiliado

class Pila:
    def __init__(self):
        self.datos = []
    
    def apilar(self, afiliado):
        self.datos.append(afiliado)
    
    def desapilar(self):
        if self.datos:
            return self.datos.pop()
        return None
    
    def suma_tarifas(self):
        return sum(a.tarifa_afiliacion for a in self.datos)
    
    def cantidad(self):
        return len(self.datos)

class Cola:
    def __init__(self):
        self.datos = []
    
    def encolar(self, afiliado):
        self.datos.append(afiliado)
    
    def desencolar(self):
        if self.datos:
            return self.datos.pop(0)
        return None
    
    def cantidad(self):
        return len(self.datos)

class Lista:
    def __init__(self):
        self.datos = []
    
    def agregar(self, afiliado):
        self.datos.append(afiliado)
    
    def eliminar_por_id(self, num_id):
        for i, afiliado in enumerate(self.datos):
            if afiliado.numero_identificacion == num_id:
                return self.datos.pop(i)
        return None
    
    def promedio_ingresos(self):
        if self.datos:
            return sum(a.ingresos for a in self.datos) / len(self.datos)
        return 0