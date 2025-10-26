from django import forms
from .models import *

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["category_name", "description", "image"]
        widgets = {
            'category_name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def clean_category_name(self):
        name = self.cleaned_data['category_name']
        if not name[0].isupper():
            raise forms.ValidationError("birinchi harf katta bilan bolishi kerak")
        if any(ch.isdigit() for ch in name):
            raise forms.ValidationError("category name da raqam bolmasin")
        return name

class ProductForm(forms.ModelForm):
    class Meta:
        model=Products
        fields=['product_name','category_id','unit_price','discounted','image']
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control'}),
            'category_id': forms.Select(attrs={'class': 'form-control'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'discounted': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
    def clean_product_name(self):
        name=self.cleaned_data["product_name"]
        if any(ch.isdigit() for ch in name):
            raise forms.ValidationError("mahsulot nomida raqam bolmasin")
        if not name.isalpha():
            raise forms.ValidationError("mahsulot boshjoy va tinish belgilari bolmasin")
        return name
    def clean_unit_price(self):
        price=self.cleaned_data["unit_price"]
        if price <1or price>10:
            raise forms.ValidationError("1 dan kichik 10 dan katta bolmasin")
        return price
class SupplierForm(forms.ModelForm):
    class Meta:
        model=Suppliers
        fields=["company_name","contact_name","address","city"]
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
        }
    def clean_company_nane(self):
        name=self.cleaned_data["company_name"]
        if any(ch.isdigit() for ch in name):
            raise forms.ValidationError("name nomida raqam bolmasin")
        return name
    def clean_contact_name(self):
        name=self.cleaned_data["contact_name"]
        if not name.isalpha():
            raise forms.ValidationError("name nomida raqam bolmasin")
        return name
    def clean_city(self):
        city=self.cleaned_data["city"]
        if not city[0].isupper():
            raise forms.ValidationError("shahar nomi bosh harf bilan bolsin")
        return city
class OrderForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['customer_name', 'order_date', 'required_date', 'shipped_date']
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'order_date': forms.DateInput(attrs={'class': 'form-control'}),
            'required_date': forms.DateInput(attrs={'class': 'form-control'}),
            'shipped_date': forms.DateInput(attrs={'class': 'form-control'}),

        }