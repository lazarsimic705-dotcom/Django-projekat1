from io import BytesIO

from django.core.files.base import ContentFile
from django.db import models
from django.core.validators import FileExtensionValidator, MinLengthValidator
from django.core.exceptions import ValidationError
from PIL import Image
from io import BytesIO
from django.core.files.base import ContentFile


class Categories(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = 'categories'

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=200, validators=[MinLengthValidator(3)])
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE, null=True)
    image = models.ImageField(upload_to="products/",
                              null=True,
                              validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])])
    amount = models.PositiveIntegerField(default=0)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)

    class Meta:
        db_table = 'product'

    def __str__(self):
        return self.title

    def clean(self):
        if self.discounted_price and self.price:
            if self.discounted_price > self.price:
                raise ValidationError({
                    'discounted_price': 'Discounted price must be lower than the price',
                })

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(
        upload_to="products/",
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])],
    )

    # SLIKA
    def save(self, *args, **kwargs):
        if self.image:
            img = Image.open(self.image)                            # OTVARAMO SLIKU

            if img.mode in ('RGBA', 'P'):                           # Ako se slika nalazi u ovim modovima
                img = img.convert('RGB')                            # Pretvaramo je u RGB koji nema providnost

            max_size = (800, 800)                                   # Velicina slike
            if img.width > max_size[0] or img.height > max_size[1]: # Ako je veca od zadate velicine
                img.thumbnail((max_size[0], Image.LANCZOS))         # Resajz slike


            buffer = BytesIO()

            img.save(buffer, format='WEBP', quality=80)
            buffer.seek(0)

            self.image.save(f'{self.image.name.split('.')[0]}.webp', ContentFile(buffer.read()), save=False)

        super().save(*args, **kwargs)


    def __str__(self):
        return f'Image for {self.product.title}'

