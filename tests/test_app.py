from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

from app import create_app
from app.models import Component, Order, ReadyBuild, User, db
from app.seed import seed_data
from app.services.autopicker import recommend_build
from app.services.compatibility import check_compatibility


class PCConfiguratorTestCase(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self._prev_db_url = os.environ.get('DATABASE_URL')
        self._prev_secret = os.environ.get('SECRET_KEY')
        db_path = Path(self._tmpdir.name) / 'test.db'
        os.environ['DATABASE_URL'] = f'sqlite:///{db_path.as_posix()}'
        os.environ['SECRET_KEY'] = 'test-secret-key'
        self.app = create_app()
        self.app.config['TESTING'] = True
        with self.app.app_context():
            db.create_all()
            seed_data()
        self.client = self.app.test_client()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.engine.dispose()
        if self._prev_db_url is None:
            os.environ.pop('DATABASE_URL', None)
        else:
            os.environ['DATABASE_URL'] = self._prev_db_url
        if self._prev_secret is None:
            os.environ.pop('SECRET_KEY', None)
        else:
            os.environ['SECRET_KEY'] = self._prev_secret
        self._tmpdir.cleanup()

    def _login(self, username: str, password: str):
        return self.client.post(
            '/auth/login',
            data={'username': username, 'password': password},
            follow_redirects=True,
        )

    def test_seed_counts_and_main_routes(self):
        with self.app.app_context():
            self.assertEqual(Component.query.count(), 338)
            self.assertEqual(ReadyBuild.query.count(), 30)
            self.assertIsNotNone(User.query.filter_by(username='admin').first())
            self.assertIsNotNone(User.query.filter_by(username='student').first())

        for url in ('/', '/catalog/', '/builder/', '/autopick/', '/shop/ready-builds', '/shop/cart'):
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f'Expected 200 for {url}')

    def test_compatibility_and_autopick(self):
        with self.app.app_context():
            rec = recommend_build(budget=120000, profile='gaming', priority='balance', resolution='1080p', platform='any')
            self.assertIsNotNone(rec)
            self.assertLessEqual(rec.total, 120000)
            self.assertTrue(rec.is_ok, rec.messages)

            ok, issues = check_compatibility({})
            self.assertFalse(ok)
            self.assertEqual(len(issues), 7)

    def test_guest_cart_merges_on_login_and_order_success_idor_blocked(self):
        with self.app.app_context():
            comp = Component.query.first()
            comp_id = comp.id

        self.client.post(f'/shop/cart/add-component/{comp_id}', follow_redirects=True)
        self._login('student', 'student123')
        cart_resp = self.client.get('/shop/cart')
        self.assertEqual(cart_resp.status_code, 200)
        self.assertIn('Оформить заказ', cart_resp.get_data(as_text=True))

        # Place order as student
        checkout_resp = self.client.post(
            '/shop/checkout',
            data={
                'customer_name': 'Иван Тестов',
                'phone': '79991234567',
                'email': 'student@example.com',
                'delivery_address': 'ул. Тестовая, 1',
                'payment_method': 'Оплата картой',
                'note': 'Проверка',
            },
            follow_redirects=False,
        )
        self.assertEqual(checkout_resp.status_code, 302)
        with self.app.app_context():
            order = Order.query.first()
            self.assertIsNotNone(order)
            order_id = order.id

        # Owner can view confirmation
        self.assertEqual(self.client.get(f'/shop/order-success/{order_id}').status_code, 200)

        # Fresh anonymous client cannot view student's order confirmation
        anon = self.app.test_client()
        denied = anon.get(f'/shop/order-success/{order_id}', follow_redirects=False)
        self.assertEqual(denied.status_code, 302)

    def test_builder_and_autopick_validation(self):
        resp = self.client.post('/builder/', data={'category': 'bad', 'component_id': 'abc'}, follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        resp = self.client.post('/autopick/', data={'budget': 'nan'}, follow_redirects=True)
        self.assertEqual(resp.status_code, 200)

    def test_admin_validation_and_safe_delete(self):
        self._login('admin', 'admin123')
        bad = self.client.post(
            '/admin/add',
            data={'name': 'Test', 'category': 'cpu', 'brand': 'AMD', 'price': '-5', 'image_url': '/static/x.png'},
        )
        self.assertEqual(bad.status_code, 400)

        with self.app.app_context():
            used = Component.query.join(
                db.Table('ready_build_items', db.metadata, autoload_with=db.engine)
            ).first()
            used_id = used.id
        del_resp = self.client.get(f'/admin/delete/{used_id}', follow_redirects=True)
        self.assertEqual(del_resp.status_code, 200)
        with self.app.app_context():
            self.assertIsNotNone(db.session.get(Component, used_id))


if __name__ == '__main__':
    unittest.main()
