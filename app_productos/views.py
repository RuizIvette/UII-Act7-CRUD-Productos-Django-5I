from django.shortcuts import render, redirect
from .models import Producto
from decimal import Decimal, InvalidOperation # ¡Importante para manejar decimales y errores!
# Create your views here.
# 1. Vista para Listar todos los productos
def index(request):
    productos = Producto.objects.all()
    return render(request, 'listar_productos.html', {'productos': productos})

# 2. Vista para Ver los detalles de un solo producto
def ver_producto(request, id):
    try:
        producto = Producto.objects.get(id=id)
    except Producto.DoesNotExist:
        # Si el producto no se encuentra, redirige al listado
        return redirect('inicio')
    return render(request, 'ver_producto.html', {'producto': producto})

# 3. Vista para Agregar un nuevo producto
def agregar_producto(request):
    if request.method == 'POST':
        nombre_producto = request.POST['nombre_producto']
        categoria = request.POST['categoria']
        descripcion = request.POST['descripcion']

        # --- Manejo y conversión de Precio y Stock (PREVENCIÓN DE InvalidOperation) ---
        try:
            # Obtiene el valor del formulario, si está vacío usa '0.00' o '0' por defecto.
            # Convierte a Decimal o int.
            precio_str = request.POST.get('precio', '0.00')
            precio = Decimal(precio_str) if precio_str else Decimal('0.00')

            stock_str = request.POST.get('stock', '0')
            stock = int(stock_str) if stock_str else 0

        except (ValueError, InvalidOperation):
            # Si hay un error de conversión (ej. texto en campo numérico),
            # renderiza la misma página con un mensaje de error.
            return render(request, 'agregar_producto.html', {'error': 'El Precio o Stock ingresado no es un número válido.'})
        # --- Fin del manejo y conversión ---

        Producto.objects.create(
            nombre_producto=nombre_producto,
            categoria=categoria,
            precio=precio,
            stock=stock,
            descripcion=descripcion
        )
        return redirect('inicio') # Redirige al listado de productos
    return render(request, 'agregar_producto.html')

# 4. Vista para Editar un producto existente
def editar_producto(request, id):
    try:
        producto = Producto.objects.get(id=id)
    except Producto.DoesNotExist:
        return redirect('inicio')

    if request.method == 'POST':
        producto.nombre_producto = request.POST['nombre_producto']
        producto.categoria = request.POST['categoria']
        producto.descripcion = request.POST['descripcion']

        # --- Manejo y conversión de Precio y Stock (PREVENCIÓN DE InvalidOperation) ---
        try:
            precio_str = request.POST.get('precio', '0.00')
            producto.precio = Decimal(precio_str) if precio_str else Decimal('0.00')

            stock_str = request.POST.get('stock', '0')
            producto.stock = int(stock_str) if stock_str else 0

        except (ValueError, InvalidOperation):
            # Si hay un error de conversión, renderiza la misma página con un mensaje de error.
            return render(request, 'editar_producto.html', {'producto': producto, 'error': 'El Precio o Stock ingresado no es un número válido.'})
        # --- Fin del manejo y conversión ---

        producto.save()
        return redirect('inicio')
    return render(request, 'editar_producto.html', {'producto': producto})

# 5. Vista para Borrar un producto
def borrar_producto(request, id):
    try:
        producto = Producto.objects.get(id=id)
    except Producto.DoesNotExist:
        return redirect('inicio')

    if request.method == 'POST':
        producto.delete()
        return redirect('inicio')
    return render(request, 'borrar_producto.html', {'producto': producto})