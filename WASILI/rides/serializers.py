from rest_framework import serializers
from .models import Trip

class LocationField(serializers.Field):
    def to_internal_value(self, data):
        if not isinstance(data, dict) or 'lat' not in data or 'lng' not in data:
            raise serializers.ValidationError('Location must be an object with lat and lng')
        return data

    def to_representation(self, value):
        return {'lat': value.get('lat', None), 'lng': value.get('lng', None)}

class TripSerializer(serializers.ModelSerializer):
    pickup = LocationField(write_only=True, required=True)
    destination = LocationField(write_only=True, required=True)

    class Meta:
        model = Trip
        fields = ['id','rider','driver','status','pickup','destination','pickup_lat','pickup_lng','drop_lat','drop_lng','fare_estimate','fare_final','created_at']
        read_only_fields = ['id', 'created_at', 'status', 'driver']

    def create(self, validated_data):
        # move lat/lng into fields
        pickup = validated_data.pop('pickup')
        dest = validated_data.pop('destination')
        validated_data['pickup_lat'] = pickup['lat']
        validated_data['pickup_lng'] = pickup['lng']
        validated_data['drop_lat'] = dest['lat']
        validated_data['drop_lng'] = dest['lng']
        return super().create(validated_data)