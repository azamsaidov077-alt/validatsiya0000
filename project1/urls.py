from django.contrib import admin
from django.urls import path
from app1 import views
from app1.views import add_category, add_product
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('category/', views.category, name='category_list'),
    path('category/<int:pk>/', views.category, name='category_detail'),
    path('category/add/',add_category,name='add_category'),
    path('', views.home, name='home'),
    path('product/add/',add_product,name='add_product'),
    path('product/',views.products_list,name='product_list'),
    path('supplier/add/',views.add_supplier,name='add_supplier'),
    path('suppliers/', views.suppliers_list, name='suppliers_list'),
    path('orders/',views.order_list, name='order_list'),
    path('orders/add/',views.add_order, name='add_order'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)