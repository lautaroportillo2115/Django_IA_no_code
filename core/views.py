from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def index(request):
    # Muestra la landing page pública
    return render(request, 'index.html')

@login_required
def dashboard(request):
    # Muestra el contenido teórico de IA solo si iniciaste sesión
    return render(request, 'dashboard.html')