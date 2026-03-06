from django.urls import path
from . import views

urlpatterns = [
    path('TodoApp/', views.ToDoListCreate.as_view(), name='list'),
    path('TodoApp/<int:pk>', views.ToDoRetrieveUpdateDestroy.as_view()), 
] 
