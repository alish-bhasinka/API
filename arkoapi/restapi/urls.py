from django.contrib import admin
from django.urls import path,include
from . import views
from .views import PersonApi,PeopleModeview
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'std', PeopleModeview,basename='std')
urlpatterns=router.urls

urlpatterns = [
    path('',views.apinew,name="apinew"),
    path('login/',views.login,name="login"),
    path('apiview/',PersonApi.as_view()),
    path('',include(router.urls))


]

