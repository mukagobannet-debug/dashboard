
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import TradingAccount, Trade

@login_required
def dashboard(request):
    account, _ = TradingAccount.objects.get_or_create(user=request.user)
    trades = Trade.objects.filter(account=account)
    return render(request,'dashboard/dashboard.html',{'trades':trades,'account':account})

@login_required
def add_trade(request):
    if request.method == 'POST':
        account = request.user.trading_account
        trade = Trade.objects.create(
            account=account,
            symbol=request.POST['symbol'],
            trade_type=request.POST['trade_type'],
            entry_price=request.POST['entry_price'],
            exit_price=request.POST.get('exit_price') or None,
            quantity=request.POST['quantity'],
            status='CLOSED'
        )
        trade.calculate_pnl()
        trade.save()
        account.current_balance += trade.pnl or 0
        account.save()
        return redirect('/')
