import base64
import hashlib
import hmac
import json
import urllib.parse
import urllib.request
from django.conf import settings
from django.urls import reverse

EPOINT_URL = 'https://epoint.az/api/1/request'


def sign(private_key, data):
    raw = hashlib.sha1((private_key + data + private_key).encode()).digest()
    return base64.b64encode(raw).decode()


class TestProvider:
    name = 'test'

    def start(self, request, order):
        return reverse('pay_mock', args=[order.reference])


class ManualProvider:
    name = 'manual'

    def start(self, request, order):
        return reverse('pay_result', args=[order.reference])


class EpointProvider:
    name = 'epoint'

    def __init__(self):
        cfg = settings.PAYMENT
        self.public, self.private = cfg['epoint_public_key'], cfg['epoint_private_key']

    def start(self, request, order):
        result = request.build_absolute_uri(reverse('pay_result', args=[order.reference]))
        payload = {
            'public_key': self.public, 'amount': float(order.amount), 'currency': 'AZN', 'language': 'az',
            'order_id': order.reference, 'description': 'CyberIT Academy: ' + order.plan,
            'success_redirect_url': result, 'error_redirect_url': result,
            'result_url': request.build_absolute_uri(reverse('pay_callback')),
        }
        data = base64.b64encode(json.dumps(payload).encode()).decode()
        body = urllib.parse.urlencode({'data': data, 'signature': sign(self.private, data)}).encode()
        with urllib.request.urlopen(urllib.request.Request(EPOINT_URL, data=body), timeout=20) as r:
            resp = json.loads(r.read().decode())
        if resp.get('status') != 'success' or not resp.get('redirect_url'):
            raise RuntimeError('Ödəniş sistemi sorğunu qəbul etmədi')
        return resp['redirect_url']

    def parse_callback(self, data, signature):
        if not hmac.compare_digest(sign(self.private, data), signature or ''):
            raise ValueError('imza yanlışdır')
        return json.loads(base64.b64decode(data).decode())


def get_provider():
    name = settings.PAYMENT['provider']
    return {'epoint': EpointProvider, 'manual': ManualProvider}.get(name, TestProvider)()
