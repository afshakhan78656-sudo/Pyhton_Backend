from django.shortcuts import render, redirect
from .models import *
from django.core.mail import send_mail
from django.conf import settings
from django.db import transaction
import random
import razorpay


def index(request):
    return render(request, 'index.html')


def menu(request):

    MENU_DATA = [
        {
            'category': 'All Time Favourites',
            'items': [
                {'name': 'French Fries', 'price': 106},
                {'name': 'Chilli Cheese Toast', 'price': 115},
                {'name': 'Chilli Cheese Garlic Toast', 'price': 115},
                {'name': 'Garlic Bread', 'price': 98},
                {'name': 'Garlic Bread with Cheese', 'price': 110},
            ]
        },
        {
            'category': 'Starters',
            'items': [
                {'name': 'Paneer Tikka', 'price': 180},
                {'name': 'Hara Bhara Kebab', 'price': 165},
                {'name': 'Mushroom 65', 'price': 175},
                {'name': 'Crispy Corn', 'price': 145},
                {'name': 'Veg Spring Rolls', 'price': 155},
            ]
        },
        {
            'category': 'Mains',
            'items': [
                {'name': 'Dal Makhani', 'price': 195},
                {'name': 'Palak Paneer', 'price': 210},
                {'name': 'Kadai Paneer', 'price': 220},
                {'name': 'Veg Biryani', 'price': 230},
                {'name': 'Butter Naan', 'price': 55},
            ]
        },
        {
            'category': 'Beverages',
            'items': [
                {'name': 'Masala Chai', 'price': 60},
                {'name': 'Cold Coffee', 'price': 120},
                {'name': 'Fresh Lime Soda', 'price': 80},
                {'name': 'Mango Lassi', 'price': 110},
                {'name': 'Filter Coffee', 'price': 75},
            ]
        },
        {
            'category': 'Desserts',
            'items': [
                {'name': 'Gulab Jamun', 'price': 90},
                {'name': 'Rasgulla', 'price': 85},
                {'name': 'Kulfi Falooda', 'price': 130},
                {'name': 'Chocolate Brownie', 'price': 145},
                {'name': 'Kheer', 'price': 95},
            ]
        },
        {
            'category': "Chef's Specials",
            'items': [
                {'name': 'Spice Haven Platter', 'price': 450},
                {'name': 'Signature Thali', 'price': 395},
                {'name': 'Saffron Pulao', 'price': 260},
                {'name': 'Dum Aloo', 'price': 230},
                {'name': 'Tandoori Roti Basket', 'price': 140},
            ]
        },
    ]

    if request.method == 'POST':

        if 'email' not in request.session:
            return redirect('login')

        user = User.objects.get(email=request.session['email'])

        cart_key = 'cart_' + str(user.id)
        cart = request.session.get(cart_key, {})

        name = request.POST.get('name')
        qty = int(request.POST.get('qty', 1))

        if qty < 1 or qty > 20:
            qty = 1

        price = 0

        for category in MENU_DATA:
            for item in category['items']:
                if item['name'] == name:
                    price = item['price']

        if price > 0:

            if name in cart:
                cart[name]['qty'] += qty
            else:
                cart[name] = {
                    'name': name,
                    'price': price,
                    'qty': qty
                }

            request.session[cart_key] = cart
            request.session.modified = True

        return redirect('mycart')

    return render(request, 'menu.html', {
        'categories': MENU_DATA
    })


def mycart(request):

    if 'email' not in request.session:
        return redirect('login')

    user = User.objects.get(email=request.session['email'])

    cart_key = 'cart_' + str(user.id)
    cart = request.session.get(cart_key, {})

    if request.method == 'POST':

        action = request.POST.get('action')

        if action == 'remove':

            name = request.POST.get('name')

            if name in cart:
                del cart[name]

            request.session[cart_key] = cart
            request.session.modified = True

            return redirect('mycart')

    cart_items = []
    cart_total = 0

    for name, item in cart.items():

        subtotal = item['price'] * item['qty']

        cart_items.append({
            'name': item['name'],
            'price': item['price'],
            'qty': item['qty'],
            'subtotal': subtotal
        })

        cart_total += subtotal

    context = {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'key': settings.RAZOR_KEY_ID
    }

    if cart_total > 0:

        client = razorpay.Client(
            auth=(
                settings.RAZOR_KEY_ID,
                settings.RAZOR_KEY_SECRET
            )
        )

        payment = client.order.create({
            'amount': int(cart_total * 100),
            'currency': 'INR',
            'payment_capture': 1
        })

        context['payment'] = payment

        request.session['razorpay_order_id'] = payment['id']

    return render(request, 'mycart.html', context)



def payment_success(request):

    if 'email' not in request.session:
        return redirect('login')

    if request.method in ['POST', 'GET']:

        user = User.objects.get(email=request.session['email'])

        cart_key = 'cart_' + str(user.id)
        cart = request.session.get(cart_key, {})

        # Payment details GET aur POST dono se lena
        payment_id = request.GET.get('payment_id') or request.POST.get('razorpay_payment_id')

        order_id = request.GET.get('order_id') or request.POST.get('razorpay_order_id')

        signature = request.GET.get('signature') or request.POST.get('razorpay_signature')

        if not cart or not payment_id or not order_id or not signature:
            return redirect('mycart')

        try:

            if request.session.get('razorpay_order_id') != order_id:
                return redirect('mycart')

            client = razorpay.Client(
                auth=(
                    settings.RAZOR_KEY_ID,
                    settings.RAZOR_KEY_SECRET
                )
            )

            # Signature verification
            client.utility.verify_payment_signature({
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            })

            payment = client.payment.fetch(payment_id)

            cart_total = 0

            for item in cart.values():
                cart_total += item['price'] * item['qty']

            if payment['order_id'] != order_id:
                return redirect('mycart')

            if payment['amount'] != cart_total * 100:
                return redirect('mycart')

            # Capture payment
            if payment['status'] == 'authorized':

                client.payment.capture(
                    payment_id,
                    cart_total * 100
                )

                payment = client.payment.fetch(payment_id)

            if payment['status'] != 'captured':
                return redirect('mycart')

            # Create restaurant and order
            with transaction.atomic():

                restaurant, created = Restaurants.objects.get_or_create(
                    name='Spice Haven',
                    defaults={
                        'location': 'Ahmedabad',
                        'desc': 'Spice Haven Restaurant',
                        'isactive': True
                    }
                )

                order = Order.objects.create(
                    user=user,
                    restaurant=restaurant,
                    total=cart_total,
                    status='paid'
                )

                for item in cart.values():

                    menuitem, created = MenuItem.objects.get_or_create(
                        restaurant=restaurant,
                        name=item['name'],
                        defaults={
                            'desc': item['name'],
                            'price': item['price'],
                            'isactive': True
                        }
                    )

                    menuitem.price = item['price']
                    menuitem.save()

                    OrderItem.objects.create(
                        order=order,
                        menuitem=menuitem,
                        qty=item['qty'],
                        price=item['price']
                    )

                order_items = OrderItem.objects.filter(order=order)

                # Clear cart
                request.session[cart_key] = {}
                request.session.modified = True

                del request.session['razorpay_order_id']

            # Show payment success page
            return render(request, 'payment_success.html', {
            'payment_id': payment_id,
            'order_id': order_id,
            'amount': cart_total,
            'order': order,
            'user': user,
            'order_items': order_items,
            'payment_status': payment['status']
        })

        except Exception as e:
            print("Payment Error:", str(e))
            return redirect('mycart')

    return redirect('mycart')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def signup(request):

    if request.method == 'POST':

        try:
            User.objects.get(email=request.POST['email'])

            msg = 'Email already exists!!'
            return render(request, 'signup.html', {'msg': msg})

        except User.DoesNotExist:

            if request.POST['password'] == request.POST['cpassword']:

                User.objects.create(
                    name=request.POST['name'],
                    email=request.POST['email'],
                    mobile=request.POST['mobile'],
                    password=request.POST['password'],
                    profile=request.FILES['profile'],
                )

                return redirect('login')

            else:
                msg = "Password and Confirm Password does not match!!"
                return render(request, 'signup.html', {'msg': msg})

    return render(request, 'signup.html')


def login(request):

    if request.method == 'POST':

        try:
            user = User.objects.get(email=request.POST['email'])

            if user.password == request.POST['password']:

                # Flush mat karna, warna cart delete ho jayega
                request.session['email'] = user.email

                if user.profile:
                    request.session['profile'] = user.profile.url

                if user.usertype == "customer":
                    return redirect('index')
                else:
                    return redirect('sindex')

            else:
                msg = "password does not match!!"
                return render(request, 'login.html', {'msg': msg})

        except User.DoesNotExist:

            msg = "Email does not exist!!"
            return render(request, 'login.html', {'msg': msg})

    return render(request, 'login.html')

def logout(request):

    if 'email' in request.session:
        del request.session['email']

    if 'profile' in request.session:
        del request.session['profile']

    return redirect('login')


def otp(request):

    try:
        uotp = int(request.POST['uotp'])
        otp = int(request.session['otp'])

        if otp == uotp:
            del request.session['otp']
            return redirect('newpass')
        else:
            msg = "Invalid OTP!!"
            return render(request, 'otp.html', {'msg': msg})

    except:
        return render(request, 'otp.html')


def fpass(request):

    if request.method == "POST":

        try:
            user = User.objects.get(email=request.POST['email'])

            otp = random.randint(1001, 9999)

            subject = 'OTP for forget-password'
            message = 'Hi,' + user.name + ' your OTP is ' + str(otp)

            email_from = settings.EMAIL_HOST_USER
            recipient_list = [user.email]

            send_mail(subject, message, email_from, recipient_list)

            request.session['email'] = user.email
            request.session['otp'] = otp

            return render(request, 'otp.html')

        except User.DoesNotExist:

            msg = "Email does not exist!!"
            return render(request, 'fpass.html', {'msg': msg})

    return render(request, 'fpass.html')


def newpass(request):

    if request.method == "POST":

        try:
            user = User.objects.get(email=request.session['email'])

            if request.POST['password'] == request.POST['cpassword']:

                user.password = request.POST['password']
                user.save()

                request.session.flush()

                return redirect('login')

            else:
                msg = "New Password & Confirm Password does not match!!"
                return render(request, 'newpass.html', {'msg': msg})

        except:
            pass

    return render(request, 'newpass.html')


def uprofile(request):

    user = User.objects.get(email=request.session['email'])

    if request.method == "POST":

        user.name = request.POST['name']
        user.mobile = request.POST['mobile']

        try:
            user.profile = request.FILES['profile']
            user.save()
            request.session['profile'] = user.profile.url
        except:
            pass

        user.save()

        if user.usertype == "customer":
            return redirect('index')
        else:
            return redirect('sindex')

    if user.usertype == "customer":
        return render(request, 'uprofile.html', {'user': user})
    else:
        return render(request, 'suprofile.html', {'user': user})


def changepass(request):

    if request.method == "POST":

        try:
            user = User.objects.get(email=request.session['email'])

            if user.password == request.POST['oldpassword']:

                if request.POST['password'] == request.POST['cpassword']:

                    user.password = request.POST['password']
                    user.save()

                    request.session.flush()

                    msg = "Password Change Successfully!!"
                    return render(request, 'login.html', {'msg': msg})

                else:
                    msg = "Password and Confirm Password does not match!!"
                    return render(request, 'changepass.html', {'msg': msg})

            else:
                msg = "Current Password is incorrect!!"
                return render(request, 'changepass.html', {'msg': msg})

        except:
            pass

    return render(request, "changepass.html")


def myorders(request):

    if 'email' not in request.session:
        return redirect('login')

    user = User.objects.get(email=request.session['email'])

    orders = Order.objects.filter(user=user).order_by('-ttime')

    return render(request, 'myorders.html', {
        'orders': orders
    })
