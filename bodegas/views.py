from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Bodega, Producto, Solicitud, DetalleSolicitud

# --- FUNCIÓN DE SEGURIDAD (Chequea si es admin) ---
def es_admin(user):
    return user.is_staff

# --- SECCIÓN 1: AUTENTICACIÓN ---

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lista')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

# --- SECCIÓN 2: SOLICITUDES (ACCESO PARA TODOS) ---

@login_required
def lista_mis_solicitudes(request):
    mis_solicitudes = Solicitud.objects.filter(usuario=request.user).order_by('-fecha_creacion')
    return render(request, 'lista.html', {'solicitudes': mis_solicitudes})

@login_required
def nueva_solicitud(request):
    if request.method == 'POST':
        bodega_id = request.POST.get('bodega')
        producto_id = request.POST.get('producto')
        cantidad_str = request.POST.get('cantidad')
        
        if not cantidad_str or not cantidad_str.isdigit():
             messages.error(request, "La cantidad debe ser un número válido.")
             return redirect('nueva')
        cantidad = int(cantidad_str)

        producto = get_object_or_404(Producto, id=producto_id)

        if cantidad > producto.stock:
            messages.error(request, f"¡Error! No hay suficiente stock. Solo quedan {producto.stock} unidades.")
            return redirect('nueva')
        
        nueva_sol = Solicitud.objects.create(usuario=request.user, bodega_id=bodega_id)
        DetalleSolicitud.objects.create(solicitud=nueva_sol, producto_id=producto_id, cantidad=cantidad)
        
        producto.stock = producto.stock - cantidad
        producto.save()

        messages.success(request, "Solicitud creada exitosamente.")
        return redirect('lista')

    bodegas = Bodega.objects.all()
    productos = Producto.objects.filter(stock__gt=0)
    return render(request, 'crear.html', {'bodegas': bodegas, 'productos': productos})

# --- SECCIÓN 3: GESTIÓN DE BODEGAS (SOLO ADMIN) ---

@login_required
@user_passes_test(es_admin) # <--- CANDADO DE SEGURIDAD
def lista_bodegas(request):
    bodegas = Bodega.objects.all()
    return render(request, 'lista_bodegas.html', {'bodegas': bodegas})

@login_required
@user_passes_test(es_admin)
def crear_bodega(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        direccion = request.POST.get('direccion')
        Bodega.objects.create(nombre=nombre, direccion=direccion)
        return redirect('lista_bodegas')
    return render(request, 'crear_bodega.html')

@login_required
@user_passes_test(es_admin)
def editar_bodega(request, id):
    bodega = get_object_or_404(Bodega, id=id) 
    if request.method == 'POST':
        bodega.nombre = request.POST.get('nombre')
        bodega.direccion = request.POST.get('direccion')
        bodega.save()
        return redirect('lista_bodegas') 
    return render(request, 'editar_bodega.html', {'bodega': bodega})

@login_required
@user_passes_test(es_admin)
def borrar_bodega(request, id):
    bodega = get_object_or_404(Bodega, id=id)
    bodega.delete()
    return redirect('lista_bodegas')

# --- SECCIÓN 4: GESTIÓN DE PRODUCTOS (SOLO ADMIN) ---

@login_required
@user_passes_test(es_admin) # <--- CANDADO DE SEGURIDAD
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'lista_productos.html', {'productos': productos})

@login_required
@user_passes_test(es_admin)
def crear_producto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        stock = request.POST.get('stock')
        Producto.objects.create(nombre=nombre, descripcion=descripcion, stock=stock)
        return redirect('lista_productos')
    return render(request, 'crear_producto.html')

@login_required
@user_passes_test(es_admin)
def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.descripcion = request.POST.get('descripcion')
        producto.stock = request.POST.get('stock')
        producto.save()
        return redirect('lista_productos')
    return render(request, 'editar_producto.html', {'producto': producto})

@login_required
@user_passes_test(es_admin)
def borrar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('lista_productos')