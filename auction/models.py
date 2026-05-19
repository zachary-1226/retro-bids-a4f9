from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    CATEGORY_CHOICES = [
        ('festmény', '绘画'),
        ('ékszer', '珠宝'),
        ('porcelán', '瓷器'),
    ]

    name = models.CharField("拍品名称", max_length=100)
    starting_price = models.DecimalField("起拍价格 (HUF)", max_digits=10, decimal_places=0)
    auction_time = models.DateTimeField("拍卖展示时间")
    category = models.CharField("拍品分类", max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='item_images/', null=True, blank=True)

    is_active = models.BooleanField(default=False)
    is_closed = models.BooleanField(default=False)
    current_price = models.DecimalField(max_digits=10, decimal_places=0, null=True, blank=True)
    winner = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.name
