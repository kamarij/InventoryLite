from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class InventoryItem(db.Model):
    __tablename__ = "InventoryItems"

    ItemID = db.Column(
        db.Integer,
        primary_key=True
    )

    ItemName = db.Column(
        db.String(100),
        nullable=False
    )

    Description = db.Column(
        db.String(255)
    )

    Quantity = db.Column(
        db.Integer,
        nullable=False
    )

    ReorderLevel = db.Column(
        db.Integer,
        nullable=False
    )

    DateAdded = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    def is_low_stock(self):
        return self.Quantity <= self.ReorderLevel