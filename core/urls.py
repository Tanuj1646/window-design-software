
from django.urls import path
from .views import home, generate_pdf, generate_excel

urlpatterns = [
    path('', home, name='home'),
    path('pdf/<int:id>/', generate_pdf, name='pdf'),
    path('excel/<int:id>/', generate_excel, name='excel'),
]