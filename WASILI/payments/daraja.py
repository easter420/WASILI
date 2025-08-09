# Sample Daraja (M-Pesa) integration snippets
# NOTE: This is a template showing how you would integrate Daraja.
# For real integration, secure credentials and HTTPS endpoint required.

import base64
import requests
from datetime import datetime
from django.conf import settings

DAR_AUHT_URL = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
DAR_PUSH_URL = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest'

def get_access_token(consumer_key, consumer_secret):
    r = requests.get(DAR_AUHT_URL, auth=(consumer_key, consumer_secret))
    r.raise_for_status()
    return r.json().get('access_token')

def initiate_stk_push(business_short_code, lipa_na_mpesa_passkey, amount, phone_number, callback_url, account_reference='WASILI', transaction_desc='Payment'):
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    password = base64.b64encode((business_short_code + lipa_na_mpesa_passkey + timestamp).encode()).decode()
    payload = {
        "BusinessShortCode": business_short_code,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": str(amount),
        "PartyA": phone_number,
        "PartyB": business_short_code,
        "PhoneNumber": phone_number,
        "CallBackURL": callback_url,
        "AccountReference": account_reference,
        "TransactionDesc": transaction_desc
    }
    # Use access token in headers
    # r = requests.post(DAR_PUSH_URL, json=payload, headers={'Authorization': f'Bearer {access_token}'})
    # return r.json()
    return payload