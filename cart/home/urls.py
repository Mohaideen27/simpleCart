from django.urls import path
from . import views

urlpatterns = [
    path("",views.loadProduct,name='home'),
    path("add/<int:p_id>/", views.addProducts,name='addItem'),
    path("remove/<int:p_id>/", views.removeProduct,name='removeItem'),
    path("clear/",views.removeAll)
]
