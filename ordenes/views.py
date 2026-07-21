from django.shortcuts import render, redirect, get_object_or_404
from .models import OrdenServicio
from .forms import OrdenServicioForm


def inicio(request):
    ordenes = OrdenServicio.objects.all()
    return render(request, "inicio.html", {"ordenes": ordenes})


def agregar(request):
    if request.method == "POST":
        form = OrdenServicioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = OrdenServicioForm()

    return render(request, "agregar.html", {"form": form})


def editar(request, id):
    orden = get_object_or_404(OrdenServicio, id=id)

    if request.method == "POST":
        form = OrdenServicioForm(request.POST, instance=orden)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = OrdenServicioForm(instance=orden)

    return render(request, "agregar.html", {"form": form})


def eliminar(request, id):
    orden = get_object_or_404(OrdenServicio, id=id)
    orden.delete()
    return redirect("inicio")