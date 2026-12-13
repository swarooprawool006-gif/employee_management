from django.urls import path
from .views import (
    employee_create,
    employee_update,
    employee_delete,
    EmployeeListView,
    EmployeeDetailView
)

urlpatterns = [
    path(
        'add/',
        employee_create,
        name='employee_add'
    ),
    path(
        '',
        EmployeeListView.as_view(),
        name='employee_list'
    ),
    path(
        '<int:pk>/',
        EmployeeDetailView.as_view(),
        name='employee_detail'
    ),
    path(
        '<int:pk>/edit/',
        employee_update,
        name='employee_update'
    ),
    path(
        '<int:pk>/delete/',
        employee_delete,
        name='employee_delete'
    ),
]