from . import views
from django.urls import path

urlpatterns=[
    path('',views.Medicine_list,name='medicine_list'),
    path('add/',views.Medicine_create,name='medicine_create'),
    path('<int:pk>edit/',views.Medicine_update,name='medicine_update'),
    path('<int:pk>delete/',views.Medicine_delete,name='medicine_delete')
]