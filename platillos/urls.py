from django.urls import path
from platillos import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.platillo_list, name='platillo_list'),
    path('new/', views.create_platillo, name='create_platillo'),
    path('delete/<int:pk>/', views.delete_platillo, name='delete_platillo'),
    path('editar/<int:pk>/', views.update_platillo, name='update_platillo'),
    path('generar_pdf', views.generar_pdf_chef, name='generar_pdf_chef'),

    #rutas para login
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
]