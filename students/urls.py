from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('api/students/', views.student_list),
    path('api/add/', views.add_student),
    path('api/delete/<int:id>/', views.delete_student),
    path('api/update/<int:id>/', views.update_student),
]