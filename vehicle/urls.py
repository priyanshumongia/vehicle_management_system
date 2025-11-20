
from django.urls import path
from . import views

urlpatterns = [
 
    path('',views.vehicle_list,name="vehicle_list"),
    path('add_vehicle/',views.add_vehicle,name="add_vehicle"),
    path('edit_vehicle/<int:id>/',views.edit_vehicle,name="edit_vehicle"),
    path('delete_vehicle/<int:id>/',views.delete_vehicle,name="delete_vehicle"),
    path('register/',views.register,name="register"),
    path('login/',views.login,name="login"),
    path("logout/", views.logout, name="logout"),
    path("download-excel/", views.download_excel, name="download_excel"),





    
]