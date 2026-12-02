from django.shortcuts import render, redirect, get_object_or_404
from .forms import  PlatilloForm, RegistroForm
from .models import Platillo

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
import datetime
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q

# Create your views here.

@login_required
def create_platillo(request):
    if request.method == 'POST':
        form = PlatilloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('platillo_list')
    else:
        form = PlatilloForm()
    return render(request, 'platillos/platillo_form.html', {'form': form})

def platillo_list(request):
    query = request.GET.get("q")
    if query:
        platillos = Platillo.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )
    else:
        platillos = Platillo.objects.all()
    return render(request, 'platillos/platillo_list.html', {'platillos': platillos})


@login_required
def delete_platillo(request, pk):
    platillo = get_object_or_404(Platillo, pk=pk)
    if request.method == 'POST':
        platillo.delete()
        return redirect('platillo_list')
    return render(request, 'platillos/platillo_confirm_delete.html', {'platillo': platillo})


@login_required
def update_platillo(request, pk):
    platillo = get_object_or_404(Platillo, pk=pk)
    if request.method == 'POST':
        form = PlatilloForm(request.POST, instance=platillo)
        if form.is_valid():
            form.save()
            return redirect('platillo_list')
    else:
        form = PlatilloForm(instance=platillo)
    return render(request, 'platillos/platillo_form.html', {'form': form, 'platillo':platillo})

def generar_pdf_chef(request):
    response = HttpResponse(content_type= 'application/pdf')
    response['Content-Disposition'] = 'inline; filename= "chef.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle("Reporte de Chefs")

    width, height = letter
    pdf.setFont("Helvetica-Bold",16)
    texto ="Lista de Chefs"
    pdf.drawString(100, height-40, texto)

    #Encabezados de la tabla
    encabezados = ["Nombre", "Apellido", "Fecha de nac."]
    x_inicial = 100
    y = height - 80
    pdf.setFont("Helvetica-Bold", 12)
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial+i * 150, y, encabezado)

    y-=10
    pdf.line(100, y, width-100, y)

    y-=20
    query = request.GET.get("q")
    if query:
        platillos = Platillo.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
            )
    else:
        platillos = Platillo.objects.all()
    pdf.setFont("Helvetica", 12)
    for platillo in platillos:
        pdf.drawString(100, y, platillo.nombre)
        pdf.drawString(250, y, platillo.apellidos)
        pdf.drawString(400, y, platillo.fecha_nac.strftime("%d/%m/%Y"))

        y-=15
    fecha_generacion = datetime.date.today().strftime("%d/%m/%Y")
    pdf.drawString(30,20, f"Fecha de generación: {fecha_generacion}")
    
    pdf.setFont("Helvetica", 8)
    pdf.drawString(250, 10, "Reporte generado el " + fecha_generacion)
    
    pdf.showPage()
    pdf.save()
    return response

def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def index(request):
    return render(request, 'platillos/index.html')