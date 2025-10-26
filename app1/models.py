from django.db import models

class Category(models.Model):
    category_id=models.AutoField(primary_key=True)
    category_name=models.CharField(max_length=100)
    description=models.TextField(blank=True,null=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    def __str__(self):
        return self.category_name
class Products(models.Model):
    product_id=models.AutoField(primary_key=True)
    product_name=models.CharField(max_length=100)
    category_id=models.ForeignKey(Category,on_delete=models.CASCADE)
    unit_price=models.DecimalField(decimal_places=2,max_digits=10)
    discounted=models.BooleanField(default=False)
    image=models.ImageField(upload_to='products/', blank=True, null=True)
    def __str__(self):
        return self.product_name
class Suppliers(models.Model):
    supplier_id=models.AutoField(primary_key=True)
    company_name=models.CharField(max_length=100)
    contact_name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    def __str__(self):
        return self.company_name
class Orders(models.Model):
    order_id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=100, blank=True, null=True)
    order_date = models.DateField()
    required_date = models.DateField()
    shipped_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"Order {self.order_id} - {self.customer_name}"

