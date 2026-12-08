from django.urls import path
from . import views

urlpatterns=[
    path('home/', views.home, name='student_home'),
    path('about/', views.about, name='about'),
    path('list/', views.student_list, name='student_list'),
    path('create/', views.student_create, name='student_create'),
    path('<int:pk>/', views.student_detail, name='student_detail'),
    path('<int:pk>/edit/', views.student_update, name='student_update'),
    path('<int:pk>/delete/', views.student_delete, name='student_delete'),
]
