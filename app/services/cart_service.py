from __future__ import annotations

import json
from typing import Any
from flask import session
from flask_login import current_user

from app.models import CartItem, Component, ReadyBuild, db
from app.services.compatibility import calculate_total, check_compatibility

BASE_CART_KEY = 'cart_items_guest'


def _guest_items() -> list[dict[str, Any]]:
    session.setdefault(BASE_CART_KEY, [])
    return session[BASE_CART_KEY]


def _serialize_cart_item(item: CartItem) -> dict[str, Any]:
    payload = {
        'id': item.id,
        'kind': item.kind,
        'component_id': item.component_id,
        'ready_build_id': item.ready_build_id,
        'title': item.title,
        'price': item.price,
        'image_url': item.image_url,
        'category': item.category,
        'details': item.details,
        'compatibility_ok': item.compatibility_ok,
    }
    if item.components_json:
        try:
            payload['components'] = json.loads(item.components_json)
        except json.JSONDecodeError:
            payload['components'] = {}
    return payload


def _create_db_item(payload: dict[str, Any]) -> None:
    if not current_user.is_authenticated:
        return
    db.session.add(CartItem(
        user_id=current_user.id,
        kind=payload.get('kind', 'component'),
        component_id=payload.get('component_id'),
        ready_build_id=payload.get('ready_build_id'),
        title=payload.get('title', ''),
        price=float(payload.get('price', 0)),
        image_url=payload.get('image_url', ''),
        category=payload.get('category', ''),
        details=payload.get('details', ''),
        components_json=json.dumps(payload.get('components', {}), ensure_ascii=False) if payload.get('components') else '',
        compatibility_ok=bool(payload.get('compatibility_ok', True)),
    ))


def merge_guest_cart_to_user() -> None:
    if not current_user.is_authenticated:
        return
    guest_items = session.pop(BASE_CART_KEY, [])
    for payload in guest_items:
        _create_db_item(payload)
    if guest_items:
        db.session.commit()
        session.modified = True


def cart_count() -> int:
    if current_user.is_authenticated:
        return CartItem.query.filter_by(user_id=current_user.id).count()
    return len(session.get(BASE_CART_KEY, []))


def clear_cart() -> None:
    if current_user.is_authenticated:
        CartItem.query.filter_by(user_id=current_user.id).delete()
        db.session.commit()
    else:
        session.pop(BASE_CART_KEY, None)
        session.modified = True


def _add_payload(payload: dict[str, Any]) -> None:
    if current_user.is_authenticated:
        _create_db_item(payload)
        db.session.commit()
    else:
        _guest_items().append(payload)
        session.modified = True


def add_component(component_id: int) -> None:
    component = db.session.get(Component, component_id)
    if not component:
        return
    _add_payload({
        'kind': 'component',
        'component_id': component.id,
        'title': component.name,
        'price': component.price,
        'image_url': component.image_url,
        'category': component.category,
        'details': component.description,
    })


def add_ready_build(ready_build_id: int) -> None:
    ready_build = db.session.get(ReadyBuild, ready_build_id)
    if not ready_build:
        return
    details = ', '.join(
        f'{item.category}: {item.component.name}'
        for item in ready_build.items
        if item.component
    )
    _add_payload({
        'kind': 'ready_build',
        'ready_build_id': ready_build.id,
        'title': ready_build.title,
        'price': ready_build.budget,
        'image_url': ready_build.image_url,
        'category': ready_build.purpose,
        'details': details,
    })


def add_custom_build(selected_components: dict) -> tuple[bool, list[str]]:
    selected_payload = {}
    for category, component in selected_components.items():
        if component:
            selected_payload[category] = {
                'component_id': component.id,
                'name': component.name,
                'price': component.price,
            }
    total = calculate_total(selected_components)
    is_ok, messages = check_compatibility(selected_components)
    _add_payload({
        'kind': 'custom_build',
        'title': 'Пользовательская сборка ПК',
        'price': total,
        'image_url': '/static/images/builds/01.jpg',
        'category': 'Сборка ПК',
        'details': '; '.join(f'{cat}: {data["name"]}' for cat, data in selected_payload.items()),
        'components': selected_payload,
        'compatibility_ok': is_ok,
    })
    return is_ok, messages


def remove_at(index: int) -> None:
    if current_user.is_authenticated:
        items = CartItem.query.filter_by(user_id=current_user.id).order_by(CartItem.created_at.asc(), CartItem.id.asc()).all()
        if 0 <= index < len(items):
            db.session.delete(items[index])
            db.session.commit()
    else:
        items = _guest_items()
        if 0 <= index < len(items):
            items.pop(index)
            session.modified = True


def get_cart_items() -> list[dict[str, Any]]:
    if current_user.is_authenticated:
        items = CartItem.query.filter_by(user_id=current_user.id).order_by(CartItem.created_at.asc(), CartItem.id.asc()).all()
        return [_serialize_cart_item(item) for item in items]
    return list(session.get(BASE_CART_KEY, []))


def cart_total() -> float:
    return round(sum(float(item.get('price', 0)) for item in get_cart_items()), 2)
