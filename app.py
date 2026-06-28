from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = '_secret_key'

PRODUCTS = [
    {"id": 1, "name": "Mechanical Keyboard", "price": 4500, "img": "https://images.unsplash.com/photo-1618384887929-16ec33fab9ef?w=400"},
    {"id": 2, "name": "Wireless Mouse", "price": 1800, "img": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=400"},
    {"id": 3, "name": "Gaming Headset", "price": 6500, "img": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=400"},
    {"id": 4, "name": "24\" IPS Monitor", "price": 38000, "img": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=400"},
    {"id": 5, "name": "RGB Mousepad", "price": 2500, "img": "https://cdn.mos.cms.futurecdn.net/v2/t:0,l:429,cw:1142,ch:857,q:80,w:1142/yhduExDMUz9pgEeQTDyoAm.jpg"},
    {"id": 6, "name": "1080p Web Camera", "price": 8500, "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRieBxN0ZYtefUDJIq7OQAa8GbLTLYZ8vtffEEnm0ji5A&s=10"},
    {"id": 7, "name": "USB Microphone", "price": 12000, "img": "https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=400"},
    {"id": 8, "name": "Ergonomic Desk Chair", "price": 45000, "img": "https://images.unsplash.com/photo-1505797149-43b0069ec26b?w=400"},
    {"id": 9, "name": "Aluminum Laptop Stand", "price": 4200, "img":"https://cellucity.co.za/wp-content/uploads/2022/06/Aluminium-Laptop-stand.jpg"}
]

@app.route('/')
def home():
    return render_template('index.html', store_items=PRODUCTS)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session['cart']
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1
        
    session['cart'] = cart
    return redirect(url_for('home'))

@app.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    items_in_cart = []
    grand_total = 0
    
    for product in PRODUCTS:
        product_id_str = str(product['id'])
        if product_id_str in cart:
            quantity = cart[product_id_str]
            total_item_price = product['price'] * quantity
            grand_total += total_item_price
            
            items_in_cart.append({
                "name": product['name'],
                "quantity": quantity,
                "total_item_price": total_item_price
            })
            
    return render_template('cart.html', items_in_cart=items_in_cart, grand_total=grand_total)


@app.route('/clear_cart', methods=['POST'])
def clear_cart():
    if 'cart' in session:
        session.pop('cart') 
    return redirect(url_for('view_cart'))


@app.route('/checkout', methods=['POST'])
def checkout():
    
    if 'cart' in session:
        session.pop('cart')
    return render_template('cart.html', items_in_cart=[], grand_total=0, order_success=True)

if __name__ == '__main__':
    app.run(debug=True)