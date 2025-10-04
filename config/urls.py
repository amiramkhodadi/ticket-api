"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.contrib import admin
from django.urls import include, path

urlpatterns = [path("admin/", admin.site.urls), path("myapis/", include("myapis.urls"))]

# in khat code  paiin  braye  ma  miad  login logout  misaze  k  ma  b sadedegi faqat betonim  test  anjam  bedim
# v baid htmn dobare  piade  sazi  beshan  v in khat  code zir  pak konim
# dar  vaqe  yek  login logout movaqati kar rah andaz misaze


urlpatterns += [
    path("", include("rest_framework.urls")),
]
