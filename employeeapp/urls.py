from django.urls import path
from . import views
urlpatterns=[
    path('',views.add_employee,name='add_employee'),
    path('employees/',views.employee_list,name='employee_list'),
    path('edit-employee/<int:id>/',views.edit_employee,name='edit_employee'),
    path('delete-employee/<int:id>/',views.delete_employee,name='delete_employee'),

]

