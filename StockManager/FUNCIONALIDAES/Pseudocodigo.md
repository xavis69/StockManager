Pseudocódigo:

INICIO

    Cargar inventario desde el archivo JSON

    REPETIR
        Mostrar menú principal
        Leer opción del usuario

        SEGÚN opción HACER

            CASO 1:
                Registrar producto

            CASO 2:
                Consultar inventario

            CASO 3:
                Buscar producto

            CASO 4:
                Modificar producto

            CASO 5:
                Eliminar producto

            CASO 6:
                Consultar productos con stock bajo

            CASO 7:
                Generar reportes

            CASO 8:
                Guardar inventario
                Mostrar mensaje de despedida

            DE OTRO MODO:
                Mostrar "Opción no válida"

        FIN SEGÚN

    HASTA QUE opción = 8

FIN


1. Pseudocódigo: Registrar producto

INICIO

    Solicitar código del producto

    Verificar si el código ya existe

    SI el código ya existe ENTONCES
        Mostrar "El producto ya está registrado"
    SINO
        Solicitar nombre del producto
        Solicitar precio del producto
        Solicitar cantidad disponible
        Solicitar stock mínimo

        Validar los datos ingresados

        SI los datos son correctos ENTONCES
            Registrar producto en el inventario
            Mostrar "Producto registrado correctamente"
        SINO
            Mostrar "Error: los datos ingresados no son válidos"
        FIN SI

    FIN SI

FIN


2. Siguiente: Consultar inventario

INICIO

    SI el inventario está vacío ENTONCES
        Mostrar "No existen productos registrados"
    SINO
        PARA cada producto del inventario HACER
            Mostrar código
            Mostrar nombre
            Mostrar precio
            Mostrar cantidad disponible
            Mostrar stock mínimo
        FIN PARA
    FIN SI

FIN


3. Pseudocódigo: Buscar producto por código

INICIO

    Solicitar código del producto que desea buscar

    Buscar el código en el inventario

    SI el producto existe ENTONCES
        Mostrar código
        Mostrar nombre
        Mostrar precio
        Mostrar cantidad disponible
        Mostrar stock mínimo
    SINO
        Mostrar "Producto no encontrado"
    FIN SI

FIN


4. Pseudocódigo: Modificar producto

INICIO

    Solicitar código del producto que desea modificar

    Buscar el producto en el inventario

    SI el producto existe ENTONCES

        Mostrar los datos actuales del producto

        Solicitar nuevo nombre
        Solicitar nuevo precio
        Solicitar nueva cantidad disponible
        Solicitar nuevo stock mínimo

        Validar los nuevos datos

        SI los datos son correctos ENTONCES
            Actualizar información del producto
            Mostrar "Producto modificado correctamente"
        SINO
            Mostrar "Error: los datos ingresados no son válidos"
        FIN SI

    SINO
        Mostrar "Producto no encontrado"
    FIN SI

FIN


5. Pseudocódigo: Eliminar producto

INICIO

    Solicitar código del producto que desea eliminar

    Buscar el producto en el inventario

    SI el producto existe ENTONCES

        Mostrar los datos del producto

        Solicitar confirmación para eliminar

        SI el usuario confirma ENTONCES
            Eliminar producto del inventario
            Mostrar "Producto eliminado correctamente"
        SINO
            Mostrar "Operación cancelada"
        FIN SI

    SINO
        Mostrar "Producto no encontrado"
    FIN SI

FIN


6. Pseudocódigo: Consultar productos con stock bajo

INICIO

    Verificar los productos registrados en el inventario

    SI el inventario está vacío ENTONCES
        Mostrar "No existen productos registrados"
    SINO

        PARA cada producto del inventario HACER

            SI la cantidad disponible es menor o igual al stock mínimo ENTONCES
                Mostrar código del producto
                Mostrar nombre del producto
                Mostrar cantidad disponible
                Mostrar stock mínimo
            FIN SI

        FIN PARA

    FIN SI

FIN


7. Pseudocódigo: Generar reportes

INICIO

    Verificar si existen productos registrados

    SI el inventario está vacío ENTONCES
        Mostrar "No existen productos para generar reportes"
    SINO

        Inicializar total de productos en 0
        Inicializar valor total del inventario en 0

        PARA cada producto del inventario HACER

            Sumar 1 al total de productos

            Calcular subtotal = precio * cantidad

            Sumar subtotal al valor total del inventario

        FIN PARA

        Mostrar "Cantidad total de productos registrados"
        Mostrar total de productos

        Mostrar "Valor económico total del inventario"
        Mostrar valor total del inventario

    FIN SI

FIN


8. Pseudocódigo: Guardar inventario en archivo JSON

INICIO

    Abrir o crear el archivo inventario.json

    Convertir los datos del inventario a formato JSON

    Guardar los datos en el archivo

    Cerrar el archivo

    Mostrar "Inventario guardado correctamente"

FIN


9. Pseudocódigo: Cargar inventario desde archivo JSON

INICIO

    Verificar si existe el archivo inventario.json

    SI el archivo existe ENTONCES

        Abrir el archivo

        Leer los datos almacenados

        Convertir los datos JSON a una estructura de inventario

        Cerrar el archivo

        Mostrar "Inventario cargado correctamente"

    SINO

        Crear un inventario vacío

        Mostrar "No existe un inventario previo. Se creará uno nuevo"

    FIN SI

FIN


10. Pseudocódigo: Validar datos del producto

INICIO

    Verificar que el código no esté vacío

    Verificar que el nombre no esté vacío

    Verificar que el precio sea mayor que 0

    Verificar que la cantidad sea mayor o igual a 0

    Verificar que el stock mínimo sea mayor o igual a 0

    SI todas las condiciones se cumplen ENTONCES
        Retornar "Datos válidos"
    SINO
        Retornar "Datos no válidos"
    FIN SI

FIN