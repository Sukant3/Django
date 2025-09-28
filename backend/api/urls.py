
from django.urls import path
from . import views
urlpatterns = [
   path('parking',views.parkingCL.as_view(),name='parking'),
    path('parking/<int:pk>',views.parkingRUD.as_view(),name='parking'),

]