
# from django.contrib import admin
# from django.urls import path
# from django.conf import settings
# from django.conf.urls.static import static
# from core import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.user_home, name='user'),
#     path('adopt/', views.adopt, name='adopt'),
#     path('hire/', views.hire, name='hire'),
#     path('register/', views.register_view, name='register'),
#     path('login/', views.login_view, name='login'),
#     path('logout/', views.logout_view, name='logout'),
#     path('apply/', views.apply_view, name='apply_form'),
#     path('applycontroller/', views.static_page, {'template_name':'applycontroller.html'}, name='page_applycontroller'),
#     path('controller/', views.static_page, {'template_name':'controller.html'}, name='page_controller'),
#     path('logincontroller/', views.static_page, {'template_name':'logincontroller.html'}, name='page_logincontroller'),
#     path('registercontroller/', views.static_page, {'template_name':'registercontroller.html'}, name='page_registercontroller'),
#     path('servicecontroller/', views.static_page, {'template_name':'servicecontroller.html'}, name='page_servicecontroller'),
#     path('appserviceprovider/', views.static_page, {'template_name':'appserviceprovider.html'}, name='page_appserviceprovider'),
#     path('app/', views.static_page, {'template_name':'app.html'}, name='page_app'),
#     path('providers/', views.static_page, {'template_name':'providers.html'}, name='page_providers'),
#     path('auth/', views.static_page, {'template_name':'auth.html'}, name='page_auth'),
#     path('cache/', views.static_page, {'template_name':'cache.html'}, name='page_cache'),
#     path('database/', views.static_page, {'template_name':'database.html'}, name='page_database'),
#     path('filesystems/', views.static_page, {'template_name':'filesystems.html'}, name='page_filesystems'),
#     path('logging/', views.static_page, {'template_name':'logging.html'}, name='page_logging'),
#     path('mail/', views.static_page, {'template_name':'mail.html'}, name='page_mail'),
#     path('queue/', views.static_page, {'template_name':'queue.html'}, name='page_queue'),
#     path('services/', views.static_page, {'template_name':'services.html'}, name='page_services'),
#     path('session/', views.static_page, {'template_name':'session.html'}, name='page_session'),
#     path('userfactory/', views.static_page, {'template_name':'userfactory.html'}, name='page_userfactory'),
#     path('0001_01_01_000000_create_users_table/', views.static_page, {'template_name':'0001_01_01_000000_create_users_table.html'}, name='page_0001_01_01_000000_create_users_table'),
#     path('0001_01_01_000001_create_cache_table/', views.static_page, {'template_name':'0001_01_01_000001_create_cache_table.html'}, name='page_0001_01_01_000001_create_cache_table'),
#     path('0001_01_01_000002_create_jobs_table/', views.static_page, {'template_name':'0001_01_01_000002_create_jobs_table.html'}, name='page_0001_01_01_000002_create_jobs_table'),
#     path('databaseseeder/', views.static_page, {'template_name':'databaseseeder.html'}, name='page_databaseseeder'),
#     path('console/', views.static_page, {'template_name':'console.html'}, name='page_console'),
#     path('web/', views.static_page, {'template_name':'web.html'}, name='page_web'),
#     path('testcase/', views.static_page, {'template_name':'testcase.html'}, name='page_testcase'),
#     path('exampletest/', views.static_page, {'template_name':'exampletest.html'}, name='page_exampletest'),
# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    # -----------------------------
    # 🔹 Admin Panel
    # -----------------------------
    path('admin/', admin.site.urls),

    # -----------------------------
    # 🔹 Core Website Pages
    # -----------------------------
    path('', views.user_home, name='user'),                 # Home page
    path('adopt/', views.adopt, name='adopt'),              # Buy / Adopt page
    path('hire/', views.hire, name='hire'),                 # Hire services page
    path('register/', views.register_view, name='register'),# Register page
    path('login/', views.login_view, name='login'),         # Login page
    path('logout/', views.logout_view, name='logout'),      # Logout route
    path('apply/', views.apply_view, name='apply_form'),    # Apply as plumber page

    # -----------------------------
    # 🔹 Optional Static Pages (if you add them)
    # -----------------------------
    path('about/', views.static_page, {'template_name': 'about.html'}, name='page_about'),
    path('contact/', views.static_page, {'template_name': 'contact.html'}, name='page_contact'),
]

# -----------------------------
# 🔹 Static & Media Configuration (for development)
# -----------------------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
