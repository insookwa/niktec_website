from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    name = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, max_length=300)
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, help_text="Price in UGX")
    sale_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    image = models.ImageField(upload_to='shop/', blank=True, null=True)
    image_url = models.URLField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    specifications = models.TextField(blank=True, help_text="Key: Value pairs, one per line")
    whatsapp_order = models.BooleanField(default=True, help_text="Allow WhatsApp ordering")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url

    def current_price(self):
        return self.sale_price if self.sale_price else self.price

    def on_sale(self):
        return bool(self.sale_price and self.sale_price < self.price)

    def get_specs(self):
        specs = []
        for line in self.specifications.splitlines():
            if ':' in line:
                key, val = line.split(':', 1)
                specs.append((key.strip(), val.strip()))
        return specs

    def whatsapp_url(self):
        msg = f"Hello Niktec Uganda, I am interested in: {self.name} (UGX {self.current_price():,})"
        return f"https://wa.me/256772627002?text={msg.replace(' ', '%20')}"
