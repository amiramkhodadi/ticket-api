from django.http import Http404
from django.shortcuts import get_object_or_404, render
from rest_framework import generics, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.views import APIView

from .models import Ticket
from .serializers import TicketSerializer


@api_view(http_method_names=["get"])
def hello(request):
    return Response("hello world ")


@api_view()
def drfRoute(request):
    return Response({"message": "REST API designed by Django REST Framework"})


@api_view()
def api_root(request):
    return Response(
        {
            "hello/": reverse("hello", request=request),
            "drf/": reverse("drf", request=request),
            "tickets/": reverse("tickets", request=request),
        }
    )

    # @api_view(["GET", "POST"])
    # def ticket_list(request):
    #     if request.method == "GET":
    #         tickets = Ticket.objects.all()
    #         serialized_tickets = TicketSerializer(
    #             tickets,
    #             many=True,
    #             context={"request": request},
    #         )
    #         return Response(serialized_tickets.data)
    #     if request.method == "POST":
    #         serialized_ticket = TicketSerializer(
    #             data=request.data, context={"request": request}
    #         )
    #         serialized_ticket.is_valid(raise_exception=True)
    #         serialized_ticket.save()
    #         return Response(serialized_ticket.validated_data, status.HTTP_201_CREATED)

    # @api_view(http_method_names=["get", "delete", "put"])
    # def ticket_detail(request, pk):
    #   ticket = get_object_or_404(Ticket, id=pk)
    #   if request.method == "GET":
    #         serializered_ticket = TicketSerializer(ticket, context={"request": request})
    #         return Response(serializered_ticket.data)

    #     elif request.method == "DELETE":
    #         ticket.delete()
    #         return Response(status=status.HTTP_204_NO_CONTENT)

    #     elif request.method == "PUT":
    #         ticket.flight_number = request.data["flight_number"]
    #         ticket.save()
    #         serialized_ticket = TicketSerializer(ticket, context={"request": request})
    #         return Response(serialized_ticket.data, status=400)


# use  as APIView  for  creating  views :

# class TicketListView(APIView):
#     def get(self, request):
#         tickets = Ticket.objects.all()
#         serialized_tickets = TicketSerializer(
#             tickets, many=True, context={"request": request}
#         )
#         return Response(serialized_tickets.data)

#     def post(self, request):
#         serialized_ticket = TicketSerializer(
#             data=request.data, context={"request": request}
#         )
#         serialized_ticket.is_valid(raise_exception=True)
#         serialized_ticket.save()
#         return Response(serialized_ticket.validated_data, status.HTTP_201_CREATED)


# class TicketDetailView(APIView):
#     def get_object(self, pk):
#         try:
#             return Ticket.objects.get(pk=pk)
#         except Ticket.DoesNotExist:
#             raise Http404

#     def get(self, request, pk, format=None):
#         ticket = self.get_object(pk)
#         serializer = TicketSerializer(ticket, context={"request": request})
#         return Response(serializer.data)

#     def put(self, request, pk, format=None):
#         ticket = self.get_object(pk)
#         serializer = TicketSerializer(
#             ticket, data=request.data, context={"request": request}
#         )
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk, format=None):
#         ticket = self.get_object(pk)
#         ticket.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# use as generics  for  creating  views :

# class TicketListView(generics.ListCreateAPIView):
#     queryset = Ticket.objects.all()
#     serializer_class = TicketSerializer


# class TicketDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Ticket.objects.all()
#     serializer_class = TicketSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]


@api_view()
@permission_classes([IsAuthenticated])
def authenticated_view(request):
    return Response({"message": "Hello, This is a protected view"})
