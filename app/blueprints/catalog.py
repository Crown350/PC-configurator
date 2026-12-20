
from flask import Blueprint, render_template, request
from app.models import Component
from app.constants import CATEGORY_ORDER

catalog_bp = Blueprint('catalog', __name__, url_prefix='/catalog')


@catalog_bp.route('/')
def catalog_index():
    category = request.args.get('category', '').strip()
    brand = request.args.get('brand', '').strip()
    search = request.args.get('search', '').strip()
    max_price = request.args.get('max_price', type=float)
    source = request.args.get('source', '').strip()

    query = Component.query

    if category:
        query = query.filter_by(category=category)
    if brand:
        query = query.filter(Component.brand.ilike(f'%{brand}%'))
    if search:
        query = query.filter((Component.name.ilike(f'%{search}%')) | (Component.model.ilike(f'%{search}%')))
    if max_price:
        query = query.filter(Component.price <= max_price)
    if source:
        query = query.filter(Component.source_name.ilike(f'%{source}%'))

    components = query.order_by(Component.category.asc(), Component.price.asc()).all()
    brands = sorted({c.brand for c in Component.query.all()})
    sources = sorted({c.source_name for c in Component.query.all() if c.source_name})
    return render_template('catalog.html', components=components, brands=brands, categories=CATEGORY_ORDER, sources=sources)
