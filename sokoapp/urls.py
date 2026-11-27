from django.contrib import admin
from django.urls import path
from sokoapp import views


urlpatterns = [
    path('admin/', admin.site.urls),

    path('error/', views.error, name='error'),
    path('blog/', views.blog, name='blog'),
    path('index/', views.index, name='index'),
    path('service/', views.service, name='service'),
    path('details/', views.details, name='details'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('starter/', views.starter, name='starter'),
    path('show/', views.show, name='show'),
    path('delete/<int:id>', views.delete),
    path('edit/<int:id>', views.edit),
    path('', views.register, name='register'),
    path('login/', views.login_user, name='login_user'),
    path('login/', views.login, name='login'),
    path('add-contact/', views.add_contact, name='add_contact'),
    path('contact-update/<int:id>/', views.contact_update, name='contact_update'),


]








