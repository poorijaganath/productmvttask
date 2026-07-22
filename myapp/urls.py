from django.urls import path
from myapp import views

urlpatterns=[
    path('',views.ProductList.as_view(),name='ProductList'),
    path('create/',views.CreateProduct.as_view(),name='create'),
    path('edit/<int:pk>/',views.UpdateProduct.as_view(),name='edit'),
    path('details/<int:pk>/',views.ProductDetails.as_view(),name='details'),
    path('delete/<int:pk>/',views.DeleteProduct.as_view(),name='delete'),
]

