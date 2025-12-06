from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt
import json
from accounts.models import CustomUser
from django.contrib.auth import authenticate, login
from django.contrib import messages
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response

"""
handles the request and response cycle and the business logic of how the data should 
structure and returned as a response to frontend or api calls
"""
# Create your views here.


# creating first view to display a html page using render function
def home(request):
    return render(request, "base.html")


def text_sms(request):
    # plain text/html responsne
    return HttpResponse("a base text response")


# creating a api with json response
def api1(request):
    data = {"name": "John", "age": 30, "city": "New York"}
    return JsonResponse(data)


# redirecting to home page
def redirect_home(request):
    return redirect("home")


# first post request handling view


@csrf_exempt
def post_example(request):
    if request.method == "POST":
        # process the post data
        data = json.loads(request.body)
        print("received data", data)
        print("path of the request", request.path)
        print("user of the request ", request.user)
        response_data = {"message": "Data received", "data": data}
        return JsonResponse(response_data)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=400)


@csrf_exempt
def file_view(request):
    file_path = "9_what python can do.jpeg"
    # visualizing an image in the browser
    # return FileResponse(open(file_path, "rb"), content_type="image/jpeg")

    # downloading the file from the browser
    return FileResponse(open(file_path, "rb"), as_attachment=True, filename="image.jpg")


# crud operations on the customuser table
@csrf_exempt
def handling_users(request):
    if request.method == "POST":
        data = json.loads(request.body)
        print("data received for user creation", data)
        user = CustomUser.objects.create_user(
            email=data["email"],
            username=data["username"],
            full_name=data.get("full_name", ""),
            phone=data.get("phone", ""),
            address=data.get("address", ""),
        )
        # encrypted password setting
        user.set_password(data["password"])
        return JsonResponse(
            {"message": "User created", "user_id": user.id, "email": user.email}
        )

    elif request.method == "PUT":
        data = json.loads(request.body)
        print("received payload for updation", data)
        user_id = data.get("user_id")
        try:
            user = CustomUser.objects.get(id=user_id)
            user.full_name = data.get("full_name", user.full_name)
            user.phone = data.get("phone", user.phone)
            user.address = data.get("address", user.address)
            user.username = data.get("username", user.username)
            user.save()
            return JsonResponse(
                {"message": "User updated", "user_id": user.id, "email": user.email}
            )
        except CustomUser.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)
    elif request.method == "DELETE":
        data = json.loads(request.body)
        user_id = data.get("user_id")
        try:
            user = CustomUser.objects.get(id=user_id)
            user.delete()
            return JsonResponse({"message": "User deleted"})
        except CustomUser.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)


# html login page
@csrf_exempt
def login_page(request):
    if request.method == "POST":
        # retrive data from html form
        email = request.POST.get("email")
        password = request.POST.get("password")
        # authenticate user as well as login user and return the data process the data to base.html
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "welcome back  " + user.email)
            return redirect("home")
        else:
            messages.error(request, "invalid credentials, please try again")
            return redirect("login")
    return render(request, "login.html")


@api_view(["GET", "POST"])
def login_token(request):
    email = request.data.get("email")
    password = request.data.get("password")
    # authenticate user as well as login user and return the data process the data to base.html
    user = authenticate(request, email=email, password=password)
    if user is not None:
        login(request, user)
        token = Token.objects.create(user=user)
        return Response({"auth_token ": token.key})
    else:
        return Response({"error": "Invalid credentials"})
