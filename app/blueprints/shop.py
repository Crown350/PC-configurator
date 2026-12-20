from __future__ import annotations

from datetime import datetime
import re
from urllib.parse import urlparse
import uuid

from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import current_user

from app.models import db, Component, ReadyBuild, Order, OrderItem
from app.services import cart_service

shop_bp = Blueprint('shop', __name__, url_prefix='/shop')
ALLOWED_PAYMENT_METHODS = {'Оплата картой', 'Наличными при получении', 'Безналичный расчёт'}


def _safe_redirect_target(fallback_url: str) -> str:
    ref = request.referrer
    if not ref:
        return fallback_url
    parsed_ref = urlparse(ref)
    parsed_host = urlparse(request.host_url)
    if (parsed_ref.scheme in ('', 'http', 'https') and parsed_ref.netloc in ('', parsed_host.netloc)):
        path = parsed_ref.path or '/'
        if parsed_ref.query:
            path += '?' + parsed_ref.query
        return path
    return fallback_url


@shop_bp.route('/ready-builds')
def ready_builds_index():
    purpose = request.args.get('purpose', '').strip()
    performance = request.args.get('performance', '').strip()
    max_budget = request.args.get('max_budget', type=float)

    query = ReadyBuild.query
    if purpose:
        query = query.filter(ReadyBuild.purpose.ilike(f'%{purpose}%'))
    if performance:
        query = query.filter(ReadyBuild.performance_level.ilike(f'%{performance}%'))
    if max_budget:
        query = query.filter(ReadyBuild.budget <= max_budget)

    builds = query.order_by(ReadyBuild.budget.asc()).all()
    purposes = sorted({b.purpose for b in ReadyBuild.query.all()})
    performance_levels = sorted({b.performance_level for b in ReadyBuild.query.all()})
    return render_template(
        'ready_builds.html',
        builds=builds,
        purposes=purposes,
        performance_levels=performance_levels,
    )


@shop_bp.route('/ready-builds/<int:build_id>')
def ready_build_detail(build_id: int):
    build = db.session.get(ReadyBuild, build_id)
    if not build:
        flash('Готовая сборка не найдена.', 'danger')
        return redirect(url_for('shop.ready_builds_index'))
    return render_template('ready_build_detail.html', build=build)


@shop_bp.route('/cart')
def cart_page():
    return render_template('cart.html', cart_items=cart_service.get_cart_items(), total=cart_service.cart_total())


@shop_bp.route('/cart/add-component/<int:component_id>', methods=['POST'])
def add_component_to_cart(component_id: int):
    component = db.session.get(Component, component_id)
    if not component:
        flash('Товар не найден.', 'danger')
        return redirect(url_for('catalog.catalog_index'))
    cart_service.add_component(component_id)
    flash(f'Товар «{component.name}» добавлен в корзину.', 'success')
    return redirect(_safe_redirect_target(url_for('catalog.catalog_index')))


@shop_bp.route('/cart/add-ready-build/<int:build_id>', methods=['POST'])
def add_ready_build_to_cart(build_id: int):
    build = db.session.get(ReadyBuild, build_id)
    if not build:
        flash('Готовая сборка не найдена.', 'danger')
        return redirect(url_for('shop.ready_builds_index'))
    cart_service.add_ready_build(build_id)
    flash(f'Готовый ПК «{build.title}» добавлен в корзину.', 'success')
    return redirect(_safe_redirect_target(url_for('shop.ready_build_detail', build_id=build_id)))


@shop_bp.route('/cart/add-current-build', methods=['POST'])
def add_current_build_to_cart():
    from app.blueprints.builder import _get_selected_components

    selected = _get_selected_components()
    if not any(selected.values()):
        flash('Сначала сформируйте сборку ПК.', 'warning')
        return redirect(url_for('builder.builder_home'))
    is_ok, messages = cart_service.add_custom_build(selected)
    category = 'success' if is_ok else 'warning'
    flash('Сборка добавлена в корзину. ' + ' '.join(messages), category)
    return redirect(url_for('shop.cart_page'))


@shop_bp.route('/cart/remove/<int:index>', methods=['POST'])
def remove_from_cart(index: int):
    cart_service.remove_at(index)
    flash('Позиция удалена из корзины.', 'info')
    return redirect(url_for('shop.cart_page'))


@shop_bp.route('/cart/clear', methods=['POST'])
def clear_cart():
    cart_service.clear_cart()
    flash('Корзина очищена.', 'warning')
    return redirect(url_for('shop.cart_page'))


@shop_bp.route('/checkout', methods=['GET', 'POST'])
def checkout():
    cart_items = cart_service.get_cart_items()
    total = cart_service.cart_total()
    if not cart_items:
        flash('Корзина пуста.', 'warning')
        return redirect(url_for('shop.cart_page'))

    if request.method == 'POST':
        customer_name = request.form.get('customer_name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        delivery_address = request.form.get('delivery_address', '').strip()
        payment_method = request.form.get('payment_method', '').strip()
        note = request.form.get('note', '').strip()

        if not customer_name or not email or not delivery_address:
            flash('Заполните ФИО, email и адрес доставки.', 'danger')
            return redirect(url_for('shop.checkout'))

        if payment_method not in ALLOWED_PAYMENT_METHODS:
            flash('Выберите корректный способ оплаты.', 'danger')
            return redirect(url_for('shop.checkout'))

        if not re.fullmatch(r'\d{6,20}', phone):
            flash('В поле телефона разрешены только цифры.', 'danger')
            return redirect(url_for('shop.checkout'))

        order = Order(
            order_number=f'PC-{datetime.utcnow().strftime("%Y%m%d")}-{uuid.uuid4().hex[:6].upper()}',
            customer_name=customer_name,
            phone=phone,
            email=email,
            delivery_address=delivery_address,
            payment_method=payment_method,
            total_price=total,
            note=note,
            user_id=current_user.id if current_user.is_authenticated else None,
        )
        db.session.add(order)
        db.session.flush()

        for item in cart_items:
            order_item = OrderItem(
                order_id=order.id,
                item_type=item['kind'],
                title=item['title'],
                category=item.get('category', ''),
                price=float(item.get('price', 0)),
                quantity=1,
                details=item.get('details', ''),
                component_id=item.get('component_id'),
                ready_build_id=item.get('ready_build_id'),
            )
            db.session.add(order_item)

        db.session.commit()
        session['last_order_id'] = order.id
        cart_service.clear_cart()
        flash(f'Заказ {order.order_number} оформлен. Способ оплаты: {payment_method}.', 'success')
        return redirect(url_for('shop.order_success', order_id=order.id))

    return render_template('checkout.html', cart_items=cart_items, total=total)


@shop_bp.route('/order-success/<int:order_id>')
def order_success(order_id: int):
    order = db.session.get(Order, order_id)
    if not order:
        flash('Заказ не найден.', 'danger')
        return redirect(url_for('main.index'))

    is_session_owner = session.get('last_order_id') == order.id
    is_user_owner = current_user.is_authenticated and (current_user.is_admin or order.user_id == current_user.id)
    if not (is_session_owner or is_user_owner):
        flash('Нет доступа к просмотру этого заказа.', 'danger')
        return redirect(url_for('main.index'))

    return render_template('order_success.html', order=order)
