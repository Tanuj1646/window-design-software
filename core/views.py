from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import WindowForm
from .models import Window

import openpyxl
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


# ---------------- HOME ----------------
def home(request):
    result = None
    bars = None

    if request.method == 'POST':
        form = WindowForm(request.POST)
        if form.is_valid():
            window = form.save()

            result = calculate_material(window)

            lengths = [
                window.width,
                window.height,
                window.width,
                window.height
            ]

            bars = optimize_bars(lengths)
    else:
        form = WindowForm()

    return render(request, 'home.html', {
        'form': form,
        'result': result,
        'bars': bars
    })


# ---------------- CALCULATION ----------------
def calculate_material(window):
    perimeter = 2 * (window.width + window.height)

    profile_length = perimeter
    glass_area = window.width * window.height

    cost = (profile_length * 2) + (glass_area * 5)

    # smarter logic
    if window.typology == "Sliding":
        cost += 500
    elif window.typology == "Casement":
        cost += 300

    return {
        "profile_length": profile_length,
        "glass_area": glass_area,
        "cost": cost
    }


# ---------------- OPTIMIZATION ----------------
def optimize_bars(lengths, stock_length=6000):
    bars = []
    current_bar = []
    current_sum = 0

    for length in sorted(lengths, reverse=True):
        if current_sum + length <= stock_length:
            current_bar.append(length)
            current_sum += length
        else:
            bars.append(current_bar)
            current_bar = [length]
            current_sum = length

    if current_bar:
        bars.append(current_bar)

    return bars


# ---------------- PDF ----------------
def generate_pdf(request, id):
    window = Window.objects.get(id=id)
    result = calculate_material(window)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="report.pdf"'

    doc = SimpleDocTemplate(response)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph(f"Window Code: {window.code}", styles['Normal']))
    content.append(Paragraph(f"Width: {window.width}", styles['Normal']))
    content.append(Paragraph(f"Height: {window.height}", styles['Normal']))
    content.append(Paragraph(f"Profile Length: {result['profile_length']}", styles['Normal']))
    content.append(Paragraph(f"Glass Area: {result['glass_area']}", styles['Normal']))
    content.append(Paragraph(f"Cost: {result['cost']}", styles['Normal']))

    doc.build(content)
    return response


# ---------------- EXCEL ----------------
def generate_excel(request, id):
    window = Window.objects.get(id=id)
    result = calculate_material(window)

    wb = openpyxl.Workbook()
    ws = wb.active

    ws['A1'] = "Field"
    ws['B1'] = "Value"

    ws.append(["Code", window.code])
    ws.append(["Width", window.width])
    ws.append(["Height", window.height])
    ws.append(["Profile Length", result['profile_length']])
    ws.append(["Glass Area", result['glass_area']])
    ws.append(["Cost", result['cost']])

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="report.xlsx"'

    wb.save(response)
    return response