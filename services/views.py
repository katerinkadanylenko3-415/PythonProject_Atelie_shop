from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OrderForm
from .models import (
    Category,
    DesignerProfile,
    Discount,
    GalleryItem,
    Order,
    Post,
    Service,
    Subscription,
)


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    services_list = Service.objects.filter(category=category)
    form = OrderForm(request.POST or None, request.FILES or None)
    form.fields["service"].queryset = services_list

    if request.method == "POST" and form.is_valid():
        order = form.save(commit=False)
        if request.user.is_authenticated:
            order.user = request.user
        order.save()
        return render(request, "services/order_success.html")

    return render(
        request,
        "services/category_detail.html",
        {
            "category": category,
            "form": form,
            "services_list": services_list,
        },
    )


def home(request):
    categories = Category.objects.all()
    top_designers = DesignerProfile.objects.all()[:3]
    return render(
        request,
        "services/home.html",
        {
            "categories": categories,
            "designers": top_designers,
        },
    )


def faq_view(request):
    return render(request, "services/faq.html")


def gallery_view(request):
    items = GalleryItem.objects.all().order_by("-created_at")
    return render(request, "services/gallery.html", {"gallery_items": items})


@login_required
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order.delete()
    return redirect("dashboard")


def about_view(request):
    return render(request, "services/about.html")


def contacts_view(request):
    return render(request, "services/contacts.html")


def instagram_feed(request):
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "services/instagram_feed.html", {"posts": posts})


def discount_list(request):
    discounts = Discount.objects.filter(is_active=True)
    return render(request, "services/discounts.html", {"discounts": discounts})


def designers_list(request):
    top_designers = DesignerProfile.objects.annotate(
        num_followers=Count("followers")
    ).order_by("-num_followers")[:20]
    return render(
        request,
        "services/designer_list.html",
        {"designers": top_designers},
    )


@login_required
def toggle_subscribe(request, designer_id):
    designer = get_object_or_404(DesignerProfile, id=designer_id)
    subscription, created = Subscription.objects.get_or_create(
        user=request.user,
        designer=designer,
    )

    if created:
        subscribed = True
    else:
        subscription.delete()
        subscribed = False

    return JsonResponse(
        {
            "subscribed": subscribed,
            "followers_count": designer.designer_followers_set.count(),
        }
    )


def chat_bot_view(request):
    return render(
        request,
        "services/chat_bot.html",
        {
            "question": request.GET.get("question"),
            "answer": request.GET.get("answer"),
        },
    )


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user) # Забрати лайк
    else:
        post.likes.add(request.user) # Поставити лайк
    return redirect('instagram_feed') # Або куди тобі потрібно повернутися


@login_required
def designer_panel(request):
    return redirect("designer_dashboard")


def switch_to_designer(request):
    request.session["is_designer_mode"] = True
    request.session["role_selected"] = "designer"
    return redirect("home")


def switch_to_client(request):
    request.session["is_designer_mode"] = False
    request.session["role_selected"] = "client"
    return redirect("home")


@login_required
def dashboard(request):
    if request.session.get("is_designer_mode"):
        return redirect("designer_dashboard")

    orders = Order.objects.filter(user=request.user)
    return render(request, "services/dashboard.html", {"orders": orders})


def switch_to_customer(request):
    request.session["is_designer_mode"] = False
    request.session["role_selected"] = "client"
    return redirect("dashboard")


def set_role_client(request):
    request.session["role_selected"] = "client"
    request.session["is_designer_mode"] = False
    return redirect("home")


def reset_role(request):
    request.session["role_selected"] = None
    request.session["is_designer_mode"] = False
    return redirect("home")


from django.shortcuts import get_object_or_404


def designer_detail(request, slug):
    # Шукаємо профіль за слагом
    designer = get_object_or_404(DesignerProfile, slug=slug)
    # Отримуємо всі пости цього автора
    posts = Post.objects.filter(designer=designer).order_by('-created_at')

    return render(request, 'services/designer_detail.html', {
        'designer': designer,
        'posts': posts
    })