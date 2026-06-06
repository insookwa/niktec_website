from django.db import models
from django.utils import timezone


class Service(models.Model):
    icon = models.CharField(max_length=100, help_text="Font Awesome icon class e.g. fas fa-camera")
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Portfolio(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/', blank=True, null=True)
    image_url = models.URLField(blank=True)
    category = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url


class Project(models.Model):
    category = models.CharField(max_length=100)
    client = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    image_url = models.URLField(blank=True)
    date_completed = models.DateField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.client} - {self.category}"

    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url


class TeamMember(models.Model):
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    photo_url = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name

    def get_photo(self):
        if self.photo:
            return self.photo.url
        return self.photo_url or '/static/img/default-avatar.png'


class ProjectUpdate(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    project_name = models.CharField(max_length=200)
    date = models.DateTimeField(default=timezone.now)
    image = models.ImageField(upload_to='updates/', blank=True, null=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    organisation = models.CharField(max_length=200)
    content = models.TextField()
    rating = models.IntegerField(default=5)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.organisation}"
