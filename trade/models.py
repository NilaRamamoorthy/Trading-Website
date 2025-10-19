from django.db import models

class Logo(models.Model):
    image = models.ImageField(upload_to='logos/')

    def __str__(self):
        return f"Logo #{self.id}"

from django.db import models

class RegistrationPageImage(models.Model):
    image = models.ImageField(upload_to='registration_images/')

    def __str__(self):
        return f"Image {self.id}"
    
# Home
from django.db import models

class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    # main_text = models.TextField()
    boy_image = models.ImageField(upload_to='banners/')
    
    def __str__(self):
        return self.title


class RealTimeUser(models.Model):
    name = models.CharField(max_length=100)
    profile_image = models.ImageField(upload_to='users/')
    
    def __str__(self):
        return self.name


class CommunityImage(models.Model):
    image = models.ImageField(upload_to='community/')


# About Models

class AboutHero(models.Model):
    image = models.ImageField(upload_to='about_hero/')

    def __str__(self):
        return "About Hero Image"

class About(models.Model):
    heading = models.CharField(max_length=100)
    subheading = models.TextField()
    description = models.TextField()

    mission_title = models.CharField(max_length=100)
    mission_description = models.TextField()

    vision_title = models.CharField(max_length=100)
    vision_description = models.TextField()

    image = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.heading

# Blog
class BlogHeroSection(models.Model):
    image = models.ImageField(upload_to='hero_section/')
    # Optionally, you can add text fields if you want dynamic text later


class MainCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class BlogType(models.Model):
    main_category = models.ForeignKey(MainCategory, on_delete=models.CASCADE, related_name='types')
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='blog_images/')
    read_time = models.CharField(max_length=50)
    publish_date = models.DateField()

    def __str__(self):
        return self.title


# Partner
class PartnerBenefit(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='benefits/')  # store in MEDIA folder
    background_color = models.CharField(max_length=20, default="#0d0f10")

    def __str__(self):
        return self.title


class PartnerInfo(models.Model):
    image = models.ImageField(upload_to='partner/')
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.email

