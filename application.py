from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to My DevOps Mini Project - E-commerce App!"

@app.route('/products')
def products():
    return "Here are some products: Laptop, Mobile, Headphones"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)