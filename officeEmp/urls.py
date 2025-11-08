from django.urls import path
from officeEmp import views
urlpatterns = [
    path("", views.index, name="index"),
    path("allemp/", views.allemp, name="allemp"),
    path("addemp/", views.addemp, name="addemp"),
    path("removeemp/", views.removeemp, name="removeemp"),               # list page
    path("removeemp/<int:emp_id>/", views.removeemp, name="removeemp_by_id"),  # delete specific emp
    path("filteremp/", views.filteremp, name="filteremp"),
]
