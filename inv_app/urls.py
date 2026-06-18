from django.urls import path
from . import views

urlpatterns = [
	path('', views.home_view, name='products_home'),
	path('list', views.product_list_view, name='products_list'),
	path('create', views.product_create_view, name='products_create'),
	path('update/<int:product_id>/', views.product_update_view, name='products_update'),
	path('delete/<int:product_id>/', views.product_delete_view, name='products_delete'),
]