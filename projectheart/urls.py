from django.contrib import admin
from django.urls import path
from appadmin import views as admin_views
from appmain import views as main_views
from appuser import views as user_views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),

    # main_view
    path('', main_views.home, name="home"),
    path('admin-page/', main_views.admin, name="admin"),  # ⚠️ renamed to avoid conflict
    path('about/', main_views.about, name="about"),
    path('contact/', main_views.contact, name="contact"),

    # user_views
    path('login/', user_views.login, name="login"),
    path('register/', user_views.register, name="register"),
    path('dashboard/', user_views.dashboard, name="dashboard"),
    path('predict/', user_views.predict, name="predict"),
    path('profile/', user_views.profile, name="profile"),
    path('result/', user_views.result, name="result"),
    path('userlogout/', user_views.userlogout, name='userlogout'),
    path('download-pdf/', user_views.download_pdf, name='download_pdf'),

    # admin_view
    path('admindashboard/', admin_views.admindashboard, name="admindashboard"),
    path('pendingusers/', admin_views.pendingusers, name="pendingusers"),
    path('allusers/', admin_views.allusers, name="allusers"),
    path('viewdataset/', admin_views.viewdataset, name="viewdataset"),
    path('viewdatasetbtn/<int:id>/', admin_views.viewdatasetbtn, name="viewdatasetbtn"),
    path('uploaddataset/', admin_views.uploaddataset, name="uploaddataset"),
    path('randomforestalgo/', admin_views.randomforestalgo, name="randomforestalgo"),
    path('decisiontreealgo/', admin_views.decisiontreealgo, name="decisiontreealgo"),
    path('logisticregessionalgo/', admin_views.logisticregessionalgo, name="logisticregessionalgo"),
    path('svmalgo/', admin_views.svmalgo, name="svmalgo"),
    path('naivebayesalgo/', admin_views.naivebayesalgo, name="naivebayesalgo"),
    path('knnalgo/', admin_views.knnalgo, name="knnalgo"),
    path('comparisiongraph/', admin_views.cgraph, name="comparisiongraph"),
    path('adminlogout/', admin_views.adminlogout, name="adminlogout"),

    path('accept/<int:id>/', admin_views.accept, name="accept"),
    path('reject/<int:idd>/', admin_views.reject, name="reject"),
    path('delete_user/<int:id3>/', admin_views.delete_user, name="delete_user"),
    path('delete_dataset/<int:id5>/', admin_views.delete_dataset, name="delete_dataset"),
    path('change_status/<int:id4>/', admin_views.change_status, name="change_status"),
    path('view_dataset/<int:id6>/', admin_views.view_dataset, name="view_dataset"),
    path('randombtn/', admin_views.randombtn, name="randombtn"),
    path('decisionbtn/', admin_views.decisionbtn, name="decisionbtn"),
    path('logisticbtn/', admin_views.logisticbtn, name="logisticbtn"),
    path('svmalgobtn/', admin_views.svmalgobtn, name="svmalgobtn"),
    path('naivebtn/', admin_views.naivebtn, name="naivebtn"),
    path('knnbtn/', admin_views.knnbtn, name="knnbtn"),
    path('view_dataset_btn/', admin_views.view_dataset_btn, name="view_dataset_btn"),
    path('view_view/', admin_views.view_view, name="view_view"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) \
  + static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS)