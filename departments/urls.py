from django.urls import path
from . import views

urlpatterns = [
    path('', views.department_list, name='department_list'),
    path('create/', views.department_create, name='department_create'),
    path('update/<int:pk>/', views.department_update, name='department_update'),
    path('delete/<int:pk>/', views.department_delete, name='department_delete'),
    path('toggle-status/<int:pk>/', views.department_toggle_status, name='department_toggle_status'
),
]