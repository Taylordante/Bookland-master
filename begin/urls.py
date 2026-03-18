from django.urls import path
# Added register_view to the import list below
from .views import mainpage, home, aboutus, service, contact, register_view

app_name = 'begin'

urlpatterns = [
    path('', mainpage, name='index'),
    path('home/', mainpage, name='home'),
    path('about-us/', aboutus, name='about-us'),
    path('service/', service, name='service'),
    path('contact/', contact, name='contact'),
    path('register/', register_view, name='register'), # Now this will work!
]