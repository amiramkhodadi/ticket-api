from rest_framework import serializers

from .models import Ticket

# class TicketSerializer(serializers.Serializer):
#     flight_number = serializers.CharField(max_length=10)
#     passenger_name = serializers.CharField(max_length=100)
#     departure_time = serializers.DateTimeField()
#     seat_number = serializers.CharField(max_length=5)


# class TicketSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Ticket
#         fields = "__all__"
#         # exclude


class TicketSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Ticket
        fields = [
            "url",
            "flight_number",
            "passenger_name",
            "departure_time",
            "seat_number",
        ]
        extra_kwargs = {"url": {"view_name": "ticket-detail", "lookup_field": "pk"}}
