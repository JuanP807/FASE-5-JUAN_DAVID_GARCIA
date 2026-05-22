class Afiliado:
    def __init__(self, tipo_id, num_id, nombre, ingresos, servicio, modalidad, tarifa, fecha):
        self.tipo_identificacion = tipo_id
        self.numero_identificacion = num_id
        self.nombre = nombre
        self.ingresos = float(ingresos)
        self.servicio_deseado = servicio
        self.modalidad_empleo = modalidad
        self.tarifa_afiliacion = float(tarifa)
        self.fecha_afiliacion = fecha

    def __str__(self):
        return f"{self.tipo_identificacion}-{self.numero_identificacion} | {self.nombre} | ${self.tarifa_afiliacion}"