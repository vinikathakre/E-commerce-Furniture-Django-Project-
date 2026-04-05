"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path 
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.landing,name='landing'),
    path('add/',views.add,name='add'),
    
    path('product_detail/',views.product_detail,name='product_detail'),
    path('sort_alphabetically/', views.sort_alphabetically, name='sort_alphabetically'),
    path('below_499/',views.below_499,name='below_499'),
    path('filter_500_to_999',views.filter_500_to_999,name='filter_500_to_999'),
    path('filter_1000_to_1999',views.filter_1000_to_1999,name='filter_1000_to_1999'),
    path('filter_above_2000',views.filter_above_2000,name='filter_above_2000'),
    path('item/', views.item, name='item'),
    path('edit/',views.edit, name='edit'),
    path('delete/',views.delete, name='delete'),
    path('enquiry/',views.enquiry, name='enquiry')
    
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
