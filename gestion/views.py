from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Entidad1, Entidad2
from .forms import Entidad1Form, Entidad2Form

def entidad1_list(request):
    q = request.GET.get("q", "").strip()
    objetos = Entidad1.objects.select_related("relacionado")
    if q:
        objetos = objetos.filter(
            Q(campo1__icontains=q) |
            Q(campo2__icontains=q) |
            Q(campo3__icontains=q) |
            Q(relacionado__nombre__icontains=q)
        )
    return render(request, "gestion/entidad1_list.html", {"objetos": objetos, "q": q})

def entidad1_create(request):
    if request.method == "POST":
        form = Entidad1Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect("gestion:entidad1_list")
    else:
        form = Entidad1Form()
    return render(request, "gestion/entidad1_form.html", {"form": form, "accion": "Crear Entidad1"})

def entidad1_update(request, pk):
    obj = get_object_or_404(Entidad1, pk=pk)
    if request.method == "POST":
        form = Entidad1Form(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("gestion:entidad1_list")
    else:
        form = Entidad1Form(instance=obj)
    return render(request, "gestion/entidad1_form.html", {"form": form, "accion": "Editar Entidad1"})

def entidad1_delete(request, pk):
    obj = get_object_or_404(Entidad1, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("gestion:entidad1_list")
    return render(request, "gestion/entidad1_confirm_delete.html", {"obj": obj})

def entidad2_list(request):
    objetos = Entidad2.objects.all()
    return render(request, "gestion/entidad2_list.html", {"objetos": objetos})

def entidad2_create(request):
    if request.method == "POST":
        form = Entidad2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect("gestion:entidad2_list")
    else:
        form = Entidad2Form()
    return render(request, "gestion/entidad2_form.html", {"form": form, "accion": "Crear Entidad2"})

def entidad2_update(request, pk):
    obj = get_object_or_404(Entidad2, pk=pk)
    if request.method == "POST":
        form = Entidad2Form(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("gestion:entidad2_list")
    else:
        form = Entidad2Form(instance=obj)
    return render(request, "gestion/entidad2_form.html", {"form": form, "accion": "Editar Entidad2"})

def entidad2_delete(request, pk):
    obj = get_object_or_404(Entidad2, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("gestion:entidad2_list")
    return render(request, "gestion/entidad2_confirm_delete.html", {"obj": obj})

def entidad2_detail(request, pk):
    obj = get_object_or_404(Entidad2, pk=pk)
    relacionados = obj.entidad1s.all()
    return render(request, "gestion/entidad2_detail.html", {"obj": obj, "relacionados": relacionados})
