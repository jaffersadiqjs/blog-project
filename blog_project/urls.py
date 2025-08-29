from django.contrib import admin
from django.urls import path, include
from blog.views import home
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # FBV homepage
    path('blog/', include(('blog.urls', 'blog'), namespace='blog')),

    # Auth (using Django built-ins)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
