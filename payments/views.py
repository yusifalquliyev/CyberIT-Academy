from decimal import Decimal
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import Order, PLAN_DAYS, PLAN_NAMES, mark_paid
from .providers import get_provider, EpointProvider


def _price(plan):
    return Decimal(str(settings.SITE['price_month' if plan == 'month' else 'price_year']))


@login_required
def checkout(request, plan):
    if plan not in PLAN_DAYS:
        raise Http404
    provider = get_provider()
    if request.method == 'POST':
        order = Order.objects.create(user=request.user, plan=plan, amount=_price(plan), provider=provider.name)
        try:
            return redirect(provider.start(request, order))
        except Exception:
            order.status = 'failed'
            order.save()
            messages.error(request, 'Ödəniş səhifəsi açıla bilmədi. Bir az sonra yenidən cəhd et.')
            return redirect('premium')
    return render(request, 'payments/checkout.html', {
        'plan': plan, 'plan_name': PLAN_NAMES[plan], 'days': PLAN_DAYS[plan], 'amount': _price(plan),
        'provider': provider.name, 'test_mode': provider.name == 'test'})


@login_required
def result(request, reference):
    order = get_object_or_404(Order, reference=reference, user=request.user)
    plan_name = PLAN_NAMES.get(order.plan, order.plan)
    code = order.reference[:8].upper()
    tg_text = (f'Salam! {plan_name} ({order.amount} AZN) almaq istəyirəm. '
               f'İstifadəçi adım: {request.user.username}. Sifariş kodu: {code}')
    return render(request, 'payments/result.html', {'order': order, 'plan_name': plan_name, 'code': code, 'tg_text': tg_text})


@csrf_exempt
@require_POST
def callback(request):
    """Ödəniş sistemi bu ünvana imzalı nəticə göndərir. İmza yoxlanmadan heç nə qəbul edilmir."""
    if settings.PAYMENT['provider'] != 'epoint':
        return HttpResponse(status=404)
    try:
        info = EpointProvider().parse_callback(request.POST.get('data', ''), request.POST.get('signature', ''))
        order = Order.objects.get(reference=info.get('order_id', ''))
    except Exception:
        return HttpResponse('OK')
    amount_ok = 'amount' not in info or Decimal(str(info['amount'])) == order.amount
    if info.get('status') == 'success' and amount_ok:
        mark_paid(order, str(info.get('transaction', '')))
    elif order.status == 'pending':
        order.status = 'failed'
        order.save()
    return HttpResponse('OK')


@login_required
def mock(request, reference):
    """Yalnız sınaq rejimində (DEBUG + provider=test): real pul çəkilmir, kart məlumatı istənmir."""
    if not (settings.DEBUG and settings.PAYMENT['provider'] == 'test'):
        raise Http404
    order = get_object_or_404(Order, reference=reference, user=request.user, status='pending')
    if request.method == 'POST':
        if request.POST.get('r') == 'ok':
            mark_paid(order, 'TEST-' + order.reference[:8])
        else:
            order.status = 'failed'
            order.save()
        return redirect('pay_result', reference=order.reference)
    return render(request, 'payments/mock.html', {'order': order})
