from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from . import views
from .views import TicketViewSet

# urlpatterns = [
#     path("", views.api_root, name="api-root"),
#     path("hello/", views.hello, name="hello"),
#     path("drf/", views.drfRoute, name="drf"),
#     # function base  view   :
#     # path("tickets/", views.ticket_list, name="ticket-list"),
#     # path("ticket/<int:pk>/", views.ticket_detail, name="ticket-detail"),
#     # .
#     # class base  view  :
# path("tickets/", views.TicketListView.as_view(), name="ticket-list"),
# path("ticket/<int:pk>/", views.TicketDetailView.as_view(), name="ticket-detail"),
# ]


router = DefaultRouter()
router.register("tickets", TicketViewSet)
urlpatterns = router.urls

# in khat  code  paiin braye  test token base  authentication  ast
urlpatterns += [
    path("secured/", views.authenticated_view),
    path("api-token/", obtain_auth_token),
]
