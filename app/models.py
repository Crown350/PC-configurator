from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app.security import EncryptedText


db = SQLAlchemy()


class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    builds = db.relationship('SavedBuild', backref='user', lazy=True, cascade='all, delete-orphan')
    orders = db.relationship('Order', backref='user', lazy=True)

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Component(db.Model):
    __tablename__ = 'components'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    category = db.Column(db.String(50), nullable=False, index=True)
    brand = db.Column(db.String(80), nullable=False, index=True)
    model = db.Column(db.String(120), default='')
    price = db.Column(db.Float, nullable=False, default=0)
    image_url = db.Column(db.String(500), nullable=False)
    description = db.Column(db.Text, default='')
    source_name = db.Column(db.String(80), default='seed')
    source_url = db.Column(db.String(500))
    source_item_id = db.Column(db.String(120))
    last_synced_at = db.Column(db.DateTime)

    socket = db.Column(db.String(50))
    chipset = db.Column(db.String(50))
    ram_type = db.Column(db.String(30))
    ram_capacity = db.Column(db.Integer)
    speed_mhz = db.Column(db.Integer)
    storage_type = db.Column(db.String(30))
    storage_capacity = db.Column(db.Integer)
    wattage = db.Column(db.Integer)
    form_factor = db.Column(db.String(30))
    gpu_memory = db.Column(db.Integer)
    tdp = db.Column(db.Integer)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class SavedBuild(db.Model):
    __tablename__ = 'saved_builds'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    total_price = db.Column(db.Float, default=0)
    compatibility_note = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    items = db.relationship('SavedBuildItem', backref='build', lazy=True, cascade='all, delete-orphan')


class SavedBuildItem(db.Model):
    __tablename__ = 'saved_build_items'

    id = db.Column(db.Integer, primary_key=True)
    build_id = db.Column(db.Integer, db.ForeignKey('saved_builds.id'), nullable=False)
    component_id = db.Column(db.Integer, db.ForeignKey('components.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    component = db.relationship('Component')


class CartItem(db.Model):
    __tablename__ = 'cart_items'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    kind = db.Column(db.String(50), nullable=False)
    component_id = db.Column(db.Integer, db.ForeignKey('components.id'))
    ready_build_id = db.Column(db.Integer, db.ForeignKey('ready_builds.id'))
    title = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Float, nullable=False, default=0)
    image_url = db.Column(db.String(500), default='')
    category = db.Column(db.String(80), default='')
    details = db.Column(db.Text, default='')
    components_json = db.Column(db.Text, default='')
    compatibility_ok = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('cart_items', lazy=True, cascade='all, delete-orphan'))
    component = db.relationship('Component')
    ready_build = db.relationship('ReadyBuild')


class BuildDraftItem(db.Model):
    __tablename__ = 'build_draft_items'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)
    component_id = db.Column(db.Integer, db.ForeignKey('components.id'), nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('draft_items', lazy=True, cascade='all, delete-orphan'))
    component = db.relationship('Component')

class ReadyBuild(db.Model):
    __tablename__ = 'ready_builds'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    purpose = db.Column(db.String(120), nullable=False)
    usage_class = db.Column(db.String(120), nullable=False, default='универсальный')
    performance_level = db.Column(db.String(120), nullable=False, default='средний')
    budget = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, default='')
    component_summary = db.Column(db.Text, default='')
    image_url = db.Column(db.String(500), default='https://images.unsplash.com/photo-1587202372616-b43abea06c2a?auto=format&fit=crop&w=1200&q=80')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    items = db.relationship('ReadyBuildItem', backref='ready_build', lazy=True, cascade='all, delete-orphan')


class ReadyBuildItem(db.Model):
    __tablename__ = 'ready_build_items'

    id = db.Column(db.Integer, primary_key=True)
    ready_build_id = db.Column(db.Integer, db.ForeignKey('ready_builds.id'), nullable=False)
    component_id = db.Column(db.Integer, db.ForeignKey('components.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    component = db.relationship('Component')


class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(40), unique=True, nullable=False)
    customer_name = db.Column(EncryptedText, nullable=False)
    phone = db.Column(EncryptedText, nullable=False)
    email = db.Column(EncryptedText, nullable=False)
    delivery_address = db.Column(EncryptedText, nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), default='Создан')
    total_price = db.Column(db.Float, default=0)
    note = db.Column(EncryptedText, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')


class OrderItem(db.Model):
    __tablename__ = 'order_items'

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    item_type = db.Column(db.String(50), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(80), default='')
    price = db.Column(db.Float, nullable=False, default=0)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    details = db.Column(db.Text, default='')
    component_id = db.Column(db.Integer, db.ForeignKey('components.id'))
    ready_build_id = db.Column(db.Integer, db.ForeignKey('ready_builds.id'))

    component = db.relationship('Component')
    ready_build = db.relationship('ReadyBuild')


class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('notifications', lazy=True, cascade='all, delete-orphan'))
