from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import permissions, status
from .models import Payment

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def daraja_callback(request):
    # In production, validate signature and payload
    data = request.data
    # Find related payment by metadata or store raw callback
    # For demo we just create a payment record if amount present
    amount = data.get('Amount') or data.get('amount')
    if amount:
        Payment.objects.create(trip_id=None, amount=float(amount), method='mpesa', provider_txn_id=data.get('MpesaReceiptNumber',''), status='completed')
        return Response({'status':'ok'})
    return Response({'status':'ignored'}, status=status.HTTP_400_BAD_REQUEST)