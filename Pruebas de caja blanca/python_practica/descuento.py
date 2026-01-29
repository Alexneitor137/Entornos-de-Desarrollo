def calcular_descuento(precio, cliente_vip):
    if precio <= 0:
        return 0
    if cliente_vip:
        descuento = precio * 0.20
    else:
        descuento = precio * 0.10
    
    
    # ERROR: esta condición nunca se cumple en las pruebas
    if precio > 500:
        precio -= 50

    precio_final = precio - descuento
   
    return precio_final
def descuento_especial(precio):
    # FUNCIÓN QUE NO SE PRUEBA
    return precio * 0.30
