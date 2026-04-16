from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from services.forms import DesignerProfileForm, PostForm
from services.models import Order, Post, DesignerProfile
from .forms import ExtendedRegistrationForm
from .models import Profile


def register(request):
    if request.method == "POST":
        form = ExtendedRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = "designer" if form.cleaned_data.get("is_designer") else "customer"
            Profile.objects.create(user=user, role=role)
            messages.success(request, "Акаунт створено! Тепер ви можете увійти.")
            return redirect("login")
    else:
        form = ExtendedRegistrationForm()

    return render(request, "users/register.html", {"form": form})


@login_required
def designer_dashboard(request):
    try:
        profile = request.user.designer_profile
    except DesignerProfile.DoesNotExist:
        profile = None

    if request.method == "POST":
        if profile is None:
            profile_form = DesignerProfileForm(request.POST, request.FILES)
            if profile_form.is_valid():
                new_profile = profile_form.save(commit=False)
                new_profile.user = request.user
                if not DesignerProfile.objects.filter(user=request.user).exists():
                    new_profile.save()

                return redirect("designer_dashboard")
            post_form = None
        else:
            post_form = PostForm(request.POST, request.FILES)
            if post_form.is_valid():
                post = post_form.save(commit=False)
                post.designer = profile
                post.save()
                return redirect("designer_dashboard")
            profile_form = None
    else:
        profile_form = DesignerProfileForm() if profile is None else None
        post_form = PostForm() if profile is not None else None

    posts = Post.objects.filter(designer=profile).order_by("-created_at") if profile else []

    return render(
        request,
        "users/designer_dashboard.html",
        {
            "profile": profile,
            "profile_form": profile_form,
            "post_form": post_form,
            "posts": posts,
        },
    )



@login_required
def customer_dashboard(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "users/customer_dashboard.html", {"orders": orders})


@login_required
def cabinet_redirect(request):
    profile = getattr(request.user, "profile", None)
    if profile and profile.role == "designer":
        return redirect("designer_dashboard")
    return redirect("dashboard")


@login_required
def switch_role(request):
    profile = request.user.profile
    if profile.role == "customer":
        profile.role = "designer"
        request.session["is_designer_mode"] = True
    else:
        profile.role = "customer"
        request.session["is_designer_mode"] = False
    profile.save()
    return redirect("home")


@login_required
def designer_panel(request):
    return redirect("designer_dashboard")
