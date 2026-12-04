from sslcommerz_lib import SSLCOMMERZ
from django.conf import settings
import time

def initiate_sslcommerz_payment(order, user, request):
    base_url = f"{request.scheme}://{request.get_host()}"

    
    ssl_settings = {
        'store_id': 'perso6ad3bcc305c8d',                
        'store_pass': 'pElsyagk52yk', 
        'issandbox': True
    }
    sslcz = SSLCOMMERZ(ssl_settings)

    
    unique_tran_id = f"TXN-{order.id}-{int(time.time())}"

    post_body = {
        'total_amount': float(order.total_price),
        'currency': "BDT",
        'tran_id': unique_tran_id,
        'success_url': f"{base_url}/api/v1/payments/success/",
        'fail_url': f"{base_url}/api/v1/payments/fail/",
        'cancel_url': f"{base_url}/api/v1/payments/cancel/",
        'cus_name': user.username,
        'cus_email': user.email if user.email else "user@example.com",
        'cus_add1': "Dhaka",
        'cus_city': "Dhaka",
        'cus_country': "Bangladesh",
        'cus_phone': "01700000000",
        'shipping_method': "NO",
        'product_name': f"Order #{order.id}",
        'product_category': "Ecommerce",
        'product_profile': "general"
    }

    response = sslcz.createSession(post_body)
    
    
    print("SSLCommerz Raw Response:", response)

    
    if isinstance(response, dict) and response.get('status') == 'SUCCESS':
        return response.get('GatewayPageURL')
    elif isinstance(response, dict) and 'GatewayPageURL' in response:
        return response.get('GatewayPageURL')
    
    return None