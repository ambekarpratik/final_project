from django.contrib import admin
from django.urls import path,include

from.import views

urlpatterns = [
    path('', views.home),
    path('about',views.about),
    path('register', views.register),
    path('formsave',views.formsave),
    path('viewdata',views.viewdata),
    path('delete',views.delete),
    path('update',views.update),
    path('form_update',views.form_update),




]
