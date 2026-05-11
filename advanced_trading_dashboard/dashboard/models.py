
from django.db import models
from django.contrib.auth.models import User

class TradingAccount(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=10000)

class Trade(models.Model):
    account = models.ForeignKey(TradingAccount,on_delete=models.CASCADE)
    symbol = models.CharField(max_length=20)
    entry = models.FloatField()
    exit = models.FloatField(null=True, blank=True)
    pnl = models.FloatField(null=True, blank=True)

    def calculate(self):
        if self.exit:
            self.pnl = self.exit - self.entry
        return self.pnl

class TradePlan(models.Model):
    symbol = models.CharField(max_length=20)
    entry = models.FloatField()
    stop_loss = models.FloatField()
    take_profit = models.FloatField()

class Playbook(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='playbook/')
    description = models.TextField()
