from django.urls import path
from accounts.views import (
    home,
    text_sms,
    api1,
    redirect_home,
    post_example,
    file_view,
    handling_users,
    login_page,
    login_token,
)

urlpatterns = [
    path("", home, name="home"),
    path("ex1/", text_sms, name="text_sms"),
    path("api1/", api1, name="api1"),
    path("redirect/", redirect_home, name="redirect_home"),
    path("api2/", post_example, name="post_example"),
    path("image", file_view, name="file_view"),
    path("auth/", handling_users, name="handling_users"),
    path("login", login_page, name="login"),
    path("token/", login_token, name="token"),
]
