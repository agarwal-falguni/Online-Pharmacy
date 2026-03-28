from flask import Flask, render_template, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

# ✅ Data
medicines = [
    {"id": 1, "name": "Paracetamol", "price": 50},
    {"id": 2, "name": "Aspirin", "price": 30},
    {"id": 3, "name": "Cough Syrup", "price": 120},
    {"id": 4, "name": "Vitamin Tablets", "price": 80},
    {"id": 5, "name": "Antibiotic Capsules", "price": 150}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/products')
def products():
    return render_template('products.html', medicines=medicines)

@app.route('/add/<int:id>')
def add_to_cart(id):
    if 'cart' not in session:
        session['cart'] = []

    session['cart'].append(id)
    return redirect('/products')

@app.route('/cart')
def cart():
    cart_items = []
    if 'cart' in session:
        for item_id in session['cart']:
            for med in medicines:
                if med['id'] == item_id:
                    cart_items.append(med)

    return render_template('cart.html', items=cart_items)

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/clear')
def clear():
    session.clear()
    return redirect('/cart')

if __name__ == '__main__':
    app.run(debug=True)