def validar_producto(producto):

    if not producto["codigo"].strip():
        return False

    if not producto["nombre"].strip():
        return False

    if producto["precio"] <= 0:
        return False

    if producto["cantidad"] < 0:
        return False

    if producto["stock_minimo"] < 0:
        return False

    return True