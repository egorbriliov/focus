from decimal import Decimal

from django.db import models
from django.contrib.auth import get_user_model

user = get_user_model()


class Currency(models.Model):
    """Model representing a currency, with a unique code and a name."""
    code = models.CharField(max_length=3,
                            unique=True,
                            verbose_name='Currency Code')
    name = models.CharField(max_length=50,
                            verbose_name='Currency Name')

    def __str__(self):
        """Return a string representation of the currency, showing
        its code and name."""
        return f'{self.code} | {self.name}'


class Group(models.Model):
    """Model representing a financial group, which can have multiple wallets
    and transactions."""
    title = models.CharField(max_length=100,
                             verbose_name='Group Title')
    owner = models.ForeignKey(user,
                              on_delete=models.CASCADE,
                              verbose_name='Group Owner')

    def balance(self):
        """Calculate and return the current balance of the group by summing
        all transactions associated with the group's wallets."""
        transactions = Transaction.objects.filter(wallet__group=self)
        balance = Decimal('0.00')
        for transaction in transactions:
            if transaction.transaction_type == 'INCOME':
                balance += transaction.amount
            else:
                balance -= transaction.amount
        return balance

    def __str__(self):
        """Return a string representation of the group, showing its title and
        current balance."""
        return f"{self.title} ({self.balance} руб.)"


class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('INCOME', 'Доход'),
        ('EXPENSE', 'Расход'),
    ]

    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, verbose_name="Счет")
    category = models.CharField(max_length=100, verbose_name="Категория (Еда, Работа, Спорт)")
    
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сумма")
    transaction_type = models.CharField(max_length=7, choices=TRANSACTION_TYPES, verbose_name="Тип")
    
    comment = models.CharField(max_length=255, blank=True, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата операции")

    def __str__(self):
        """Return a string representation of the transaction, showing its type,
        amount, and category."""
        sign = "+" if self.transaction_type == 'INCOME' else "-"
        return f"{sign}{self.amount} ({self.category})"
