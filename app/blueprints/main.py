
from flask import Blueprint, render_template
from app.models import Component, ReadyBuild
from app.constants import CATEGORY_ORDER, CATEGORY_LABELS

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    stats = {
        'components': Component.query.count(),
        'ready_builds': ReadyBuild.query.count(),
        'categories': len(CATEGORY_ORDER),
        'brands': len({c.brand for c in Component.query.all()}),
    }
    ready_builds = ReadyBuild.query.order_by(ReadyBuild.budget.asc()).limit(4).all()
    categories = [(key, CATEGORY_LABELS[key]) for key in CATEGORY_ORDER]
    return render_template('index.html', stats=stats, ready_builds=ready_builds, categories=categories)
