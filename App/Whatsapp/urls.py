from django.urls import path 
from .import views
urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.student_list, name='student_list'), 
    path('add/', views.add_student, name='add_student'),
    path('edit/<int:pk>/', views.edit_student, name='edit_student'),
    path('delete/<int:pk>/', views.delete_student, name='delete_student'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
    path('settings/', views.settings_page, name='settings'), 
]
