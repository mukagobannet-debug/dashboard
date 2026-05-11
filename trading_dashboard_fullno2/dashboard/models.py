
from django.db import models
from django.contrib.auth.models import User

class TradingAccount(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='trading_account')
    initial_balance = models.DecimalField(max_digits=15,decimal_places=2,default=10000)
    current_balance = models.DecimalField(max_digits=15,decimal_places=2,default=10000)
    total_pnl = models.DecimalField(max_digits=15,decimal_places=2,default=0)

class Trade(models.Model):
    TRADE_TYPE_CHOICES=[('LONG','Long'),('SHORT','Short')]
    STATUS_CHOICES=[('OPEN','Open'),('CLOSED','Closed')]

    account=models.ForeignKey(TradingAccount,on_delete=models.CASCADE,related_name='trades')
    symbol=models.CharField(max_length=20)
    trade_type=models.CharField(max_length=10,choices=TRADE_TYPE_CHOICES)
    entry_price=models.DecimalField(max_digits=15,decimal_places=5)
    exit_price=models.DecimalField(max_digits=15,decimal_places=5,null=True,blank=True)
    quantity=models.DecimalField(max_digits=15,decimal_places=2,default=1)
    pnl=models.DecimalField(max_digits=15,decimal_places=2,null=True,blank=True)
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='OPEN')

    def calculate_pnl(self):
        if self.exit_price:
            if self.trade_type=='LONG':
                self.pnl=(self.exit_price-self.entry_price)*self.quantity
            else:
                self.pnl=(self.entry_price-self.exit_price)*self.quantity
        return self.pnl
