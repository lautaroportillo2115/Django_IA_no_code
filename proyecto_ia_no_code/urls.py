from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Ruta principal (Landing Page)
    path('', views.index, name='index'),
    
    # Vistas nativas de Django para el login y logout
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='index'), name='logout'),
    
    # Ruta protegida con el contenido
    path('dashboard/', views.dashboard, name='dashboard'),
]
