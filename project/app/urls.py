from django.urls import path
from .import views

urlpatterns = [
    
    path('',views.movieticket,name='movieticket'),
    path('showticket/',views.showticket,name='showticket'),
    # path('delete/<int:pk>/',views.delete,name='deletedata'),
    # path('edit/<int:pk>/',views.edit,name='edit')
]