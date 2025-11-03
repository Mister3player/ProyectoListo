# products/urls.py
from django.urls import path
from . import views

# Asumo que esta es la configuración de tu aplicación 'products'
app_name = 'products'

urlpatterns = [
    # Rutas del Front-End (Estas son las que necesita tu usuario)
    path('', views.home_view, name='home'),             # Mapea la raíz de la app a home_view
    path('menu/', views.menu_view, name='menu'),        # Mapea /menu/ a menu_view (con categorías)
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('services/', views.services_view, name='services'),

    # Rutas del Admin/CRUD (Las que ya tenías)
    path('productos/list/', views.ProductListView.as_view(), name='product_list'),
    path('productos/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('productos/create/', views.ProductCreateView.as_view(), name='product_create'),
    path('productos/<int:pk>/update/', views.ProductUpdateView.as_view(), name='product_update'),
    path('productos/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
]