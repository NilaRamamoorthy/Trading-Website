from django.shortcuts import render, redirect
from django.contrib.auth import login
from .models import Logo, RegistrationPageImage, About, PartnerBenefit
from .forms import RegisterForm, LoginForm
from .models import Banner, RealTimeUser, CommunityImage


def home(request):
    logo = Logo.objects.first()
    banner = Banner.objects.first()  # assuming only one banner
    users = RealTimeUser.objects.all()
    community_images = CommunityImage.objects.all()[:5] 
    return render(request, 'trade/home.html', {'logo': logo,'banner': banner, 'users': users,'community_images': community_images})

from .models import About, Logo, AboutHero

def about(request):
    logo = Logo.objects.first()
    about_content = About.objects.first()
    about_hero = AboutHero.objects.first()
    return render(request, 'trade/about.html', {
        'logo': logo,
        'about': about_content,
        'hero': about_hero
    })




# views.py

from django.shortcuts import render
from .models import Logo, MainCategory, BlogType
from .models import BlogHeroSection

def blogs(request):
    logo = Logo.objects.first()
    categories = MainCategory.objects.all().prefetch_related('types')
    hero = BlogHeroSection.objects.first()
    return render(request, 'trade/blogs.html', {
        'logo': logo,
        'categories': categories,
        'hero': hero
    })




from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import Logo, PartnerBenefit, PartnerInfo

def partner(request):
    logo = Logo.objects.first()
    benefits = PartnerBenefit.objects.all()
    partner_info = PartnerInfo.objects.first()  # 👈 new: image, phone, email data

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode")

        subject = "Welcome to TRACO Partnership"
        message = f"""
        Hi {name},

        We are glad to have you on board with TRACO.
        Our team will contact you soon for a detailed session.

        Warm Regards,
        TRACO Partner Team
        """
        send_mail(subject, message, settings.EMAIL_HOST_USER, [email], fail_silently=False)

    return render(request, "trade/partner.html", {
        "logo": logo,
        "benefits": benefits,
        "partner_info": partner_info,
    })


# Registration

def login_view(request):
    image = RegistrationPageImage.objects.last()
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form, 'image': image})

def register_view(request):
    image = RegistrationPageImage.objects.last()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form, 'image': image})
