from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from decimal import Decimal

from .models import Item


class AuctionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="user1", password="testpassword123")

        self.item = Item.objects.create(
            name="测试绘画拍品",
            category="festmény",
            starting_price=Decimal("10000"),
            auction_time=timezone.now(),
        )

    def test_items_page_loads(self):
        """测试拍品展示页面是否正常加载。"""
        url = reverse("items")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "拍卖展示的艺术拍品")

    def test_bid_requires_login(self):
        """测试未登录用户无法出价（应被重定向至登录页面）。"""
        self.item.is_active = True
        self.item.current_price = self.item.starting_price
        self.item.save()

        url = reverse("bid", args=[self.item.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.url)

    def test_valid_bid_updates_price_and_winner(self):
        """测试有效竞价会更新拍品价格并设置获胜者。"""
        self.item.is_active = True
        self.item.current_price = self.item.starting_price
        self.item.save()

        self.client.login(username="user1", password="testpassword123")

        url = reverse("bid", args=[self.item.id])
        response = self.client.post(url, {"amount": "15000"})
        self.assertEqual(response.status_code, 302)

        self.item.refresh_from_db()
        self.assertEqual(self.item.current_price, Decimal("15000"))
        self.assertEqual(self.item.winner, self.user)
