from django.urls import path,include
from . import views


urlpatterns=[
    path('',views.home),
    path('add/',views.add),
    path('addtask/',views.addtask),
    path('edit/<int:property_id>/',views.edit),
    path('edittask/<int:property_id>/',views.edittask),
    path('delete/<int:property_id>/',views.delete),
]
