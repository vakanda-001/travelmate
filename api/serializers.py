from rest_framework import serializers
from api.models import TestModel,TripDetails


class Testserializer(serializers.ModelSerializer):
    class Meta:
        model = TestModel
        fields = "__all__"

class TripSerializer(serializers.ModelSerializer):
    class Meta :
        model = TripDetails
        fields = "__all__"

    def validate(self, attrs):
        start_date = attrs.get("start_date", getattr(self.instance, "start_date", None))
        end_date = attrs.get("end_date", getattr(self.instance, "end_date", None))

        if start_date and end_date and start_date > end_date:
            raise serializers.ValidationError({
                "end_date": "End date must be after the start date."
            })

        return attrs