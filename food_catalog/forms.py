
from django import forms
from django.utils import timezone
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'description',
            'price',
            'quantity',
            'expiration_date',
            'category',
            'manufacturer',
            'is_available',
        ]

        widgets = {
            'expiration_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                'Название должно содержать минимум 2 символа.'
            )

        return name

    def clean_expiration_date(self):
        expiration_date = self.cleaned_data[
            'expiration_date'
        ]

        if expiration_date < timezone.localdate():
            raise forms.ValidationError(
                'Срок годности не может быть в прошлом.'
            )

        return expiration_date

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                'Цена должна быть больше нуля.'
            )

        return price
