from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib import messages
from main.models import Halls, Booking, MenuChoices,Dress
from django.contrib.auth.decorators import login_required
from django.db.models import Count

User = get_user_model()

# ==========================================
# الصفحة الرئيسية
# ==========================================
def index(request):
    halls = Halls.objects.annotate(
        bookings_count=Count('booking')
    ).order_by('-bookings_count')[:6]  # أفضل 6 قاعات
    return render(request, 'index.html', {'halls': halls})

# ==========================================
# تسجيل حساب جديد
# ==========================================
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone = request.POST.get('phone')
        service_type = request.POST.get('service_type')
        city = request.POST.get('city')

        if not username or not password or not confirm_password:
            messages.error(request, 'املأ كل الحقول')
            return redirect('signup')

        if password != confirm_password:
            messages.error(request, 'كلمة المرور غير متطابقة')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'اليوزر مستخدم بالفعل')
            return redirect('signup')

        User.objects.create_user(username=username, password=password)
        messages.success(request, 'تم إنشاء الحساب بنجاح! سجل دخولك الآن.')
        return redirect('login')

    return render(request, 'signup.html')

# ==========================================
# تسجيل الدخول
# ==========================================
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'اسم المستخدم أو كلمة المرور غلط')
            return redirect('login')

    return render(request, 'login.html')

# ==========================================
# تسجيل الخروج
# ==========================================
def user_logout(request):
    logout(request)
    return redirect('login')

# ==========================================
# عرض جميع القاعات
# ==========================================
def halls(request):
    halls = Halls.objects.all()

    search = request.GET.get('search')
    location = request.GET.get('location')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if search:
        halls = halls.filter(name__icontains=search)

    if location:
        halls = halls.filter(location__icontains=location)

    if min_price:
        halls = halls.filter(price__gte=min_price)

    if max_price:
        halls = halls.filter(price__lte=max_price)

    return render(request, 'halls.html', {'halls': halls})

# ==========================================
# حجز القاعة
# ==========================================
@login_required
def book_hall(request, id):
    hall = get_object_or_404(Halls, id=id)

    # الأيام المحجوزة مسبقًا
    booked_dates = Booking.objects.filter(hall=hall).values_list('date', flat=True)
    booked_dates = [date.strftime("%Y-%m-%d") for date in booked_dates]

    if request.method == 'POST':
        date = request.POST.get('date')
        menu = request.POST.get('menus')
        number = request.POST.get('number')
        phone_number = request.POST.get('phone_number')
        menu = request.POST.get('menus')

        if Booking.objects.filter(hall=hall, date=date).exists():
            messages.error(request, 'القاعة محجوزة في هذا اليوم ❌')
            return redirect('book_hall', id=hall.id)
        if not menu:
           messages.error(request, 'اختر قائمة الطعام')
           return redirect('book_hall', id=hall.id)

        Booking.objects.create(
            user=request.user,
            hall=hall,
            date=date,
            menu=menu,
            number=number,
            phone_number=phone_number
        )
        messages.success(request, 'سيتم التواصل معك قريبا شكرا لاستخدامك تقريب.نت✅')
        return redirect('index')

    menus = MenuChoices.choices
    return render(request, 'book.html', {
        'hall': hall,
        'booked_dates': booked_dates,
        'menus': menus
    })
@login_required
def add_hall(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        location = request.POST.get('location')
        capacity = request.POST.get('capacity')
        img = request.FILES.get('img')
        

        Halls.objects.create(
            owner=request.user,
            name=name,
            price=price,
            location=location,
            img=img,
            description=description,
            capacity=capacity
        )

        messages.success(request, 'تم إضافة القاعة بنجاح ✅')
        return redirect('halls')

    return render(request, 'add_hall.html')

# dress
def dress(request):
    all_dresses = Dress.objects.all()
    return render(request, 'dress.html', {'dress': all_dresses}) 