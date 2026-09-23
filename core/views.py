from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ContactForm, RegisterForm
from .models import Plot, InteriorDesign

SERVICES = [
    {"title": "Plots, sites & land", "text": "Search available land by location, size and budget.", "url_name": "plots"},
    {"title": "Contractors", "text": "Browse verified builders by location, skill and availability.", "url_name": "designs"},
    {"title": "Interior design", "text": "Explore curated interior styles for your space.", "url_name": "designs"},
    {"title": "Furniture", "text": "Filter furniture by style and room.", "url_name": "designs"},
    {"title": "Appliances", "text": "Compare appliances by style, price and reviews.", "url_name": "designs"},
    {"title": "Advisers", "text": "Get expert guidance on build, design and furnishing.", "url_name": "contact"},
]

FEATURES = [
    {"title": "Carting system", "text": "Add, review and check out land, services and goods in one cart."},
    {"title": "Meet advisors", "text": "Connect with advisers for guidance tailored to your build."},
    {"title": "Track progress", "text": "Set milestones and follow real-time status across the build."},
    {"title": "Chat live", "text": "Message contractors and advisers directly."},
]


def _cart(request):
    return request.session.setdefault("cart", [])


def home(request):
    return render(request, "core/home.html", {"services": SERVICES, "features": FEATURES})


def design_list(request):
    designs = InteriorDesign.objects.all()
    if request.method == "POST":
        design = get_object_or_404(InteriorDesign, pk=request.POST.get("design_id"))
        cart = _cart(request)
        cart.append({"name": design.name, "price": design.price})
        request.session.modified = True
        messages.success(request, f"Added “{design.name}” to your cart.")
        return redirect("designs")
    return render(request, "core/designs.html", {"designs": designs})


def plot_list(request):
    location = request.GET.get("location", "all")
    plots = Plot.objects.all()
    if location != "all":
        plots = plots.filter(location=location)
    if request.method == "POST":
        plot = get_object_or_404(Plot, pk=request.POST.get("plot_id"))
        cart = _cart(request)
        cart.append({"name": f"Plot — {plot.location}", "price": plot.price})
        request.session.modified = True
        messages.success(request, f"Added the {plot.location} plot to your cart.")
        return redirect(f"/plots/?location={location}")
    locations = Plot.objects.values_list("location", flat=True).distinct()
    return render(request, "core/plots.html", {"plots": plots, "locations": locations, "selected": location})


def cart_view(request):
    cart = _cart(request)
    if request.method == "POST":
        index = int(request.POST.get("index"))
        if 0 <= index < len(cart):
            cart.pop(index)
            request.session.modified = True
        return redirect("cart")
    total = sum(item["price"] for item in cart)
    return render(request, "core/cart.html", {"cart": cart, "total": total})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent — a VisionBuild adviser will reach out shortly.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {"form": form})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to VisionBuild!")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})
