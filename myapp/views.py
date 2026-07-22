from django.views.generic import *
from myapp.models import Product
from django.urls import reverse_lazy

# Create your views here.
class ProductList(ListView):
    model=Product
    field='__all__'

class CreateProduct(CreateView):
    model=Product
    fields='__all__'

class UpdateProduct(UpdateView):
    model=Product
    fields='__all__'

class ProductDetails(DetailView):
    model=Product
    fields='__all__'

class DeleteProduct(DeleteView):
    model=Product
    success_url=reverse_lazy('ProductList')