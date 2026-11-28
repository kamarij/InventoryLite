from flask import Flask, render_template
from flask import request, redirect, url_for

from models import db
from models import InventoryItem

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventory.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def index():
    items = InventoryItem.query.all()

    return render_template(
        "index.html",
        items=items
    )


@app.route("/add", methods=["GET", "POST"])
def add_item():

    if request.method == "POST":

        quantity = int(
            request.form["quantity"]
        )

        if quantity < 0:
            return "Quantity cannot be negative."

        item = InventoryItem(
            ItemName=request.form["name"],
            Description=request.form["description"],
            Quantity=quantity,
            ReorderLevel=int(
                request.form["reorder"]
            )
        )

        db.session.add(item)
        db.session.commit()

        return redirect(
            url_for("index")
        )

    return render_template(
        "add_item.html"
    )

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_item(id):

    item = InventoryItem.query.get_or_404(id)

    if request.method == "POST":

        quantity = int(
            request.form["quantity"]
        )

        if quantity < 0:
            return "Quantity cannot be negative."

        item.ItemName = request.form["name"]
        item.Description = request.form["description"]
        item.Quantity = quantity
        item.ReorderLevel = int(
            request.form["reorder"]
        )

        db.session.commit()

        return redirect(
            url_for("index")
        )

    return render_template(
        "edit_item.html",
        item=item
    )
    
@app.route("/delete/<int:id>")
def delete_item(id):

    item = InventoryItem.query.get_or_404(id)

    db.session.delete(item)
    db.session.commit()

    return redirect(
        url_for("index")
    )


if __name__ == "__main__":
    app.run(debug=True)