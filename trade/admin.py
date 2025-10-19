from django.contrib import admin
from .models import Logo, RegistrationPageImage, PartnerBenefit, MainCategory, BlogType, About, BlogHeroSection, AboutHero
from django.utils.html import format_html

@admin.register(Logo)
class LogoAdmin(admin.ModelAdmin):
    list_display = ('id', 'logo_preview')

    def logo_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;" />', obj.image.url)
        return "(No Image)"
    logo_preview.short_description = "Logo"

@admin.register(RegistrationPageImage)
class RegistrationPageImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;" />', obj.image.url)
        return "(No Image)"
    image_preview.short_description = "Image"


from django.contrib import admin
from .models import Banner, RealTimeUser, CommunityImage

admin.site.register(Banner)
admin.site.register(RealTimeUser)
admin.site.register(CommunityImage)



# About
admin.site.register(About)
admin.site.register(AboutHero)


# Blog
admin.site.register(BlogHeroSection)
admin.site.register(MainCategory)
admin.site.register(BlogType)


# Partner
@admin.register(PartnerBenefit)
class PartnerBenefitAdmin(admin.ModelAdmin):
    list_display = ('title', 'background_color')
    search_fields = ('title', 'description')

from .models import PartnerInfo

@admin.register(PartnerInfo)
class PartnerInfoAdmin(admin.ModelAdmin):
    list_display = ('email', 'phone')


