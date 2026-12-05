from flask import Flask, render_template

app = Flask(__name__)


# Home Page
@app.route('/')
def home():
    return render_template('home.html')


# Login Page
@app.route('/login')
def login():
    return render_template('login.html')


# Register Page
@app.route('/register')
def register():
    return render_template('register.html')


# Browse Items Page
@app.route('/browse')
def browse():
    return render_template('browse.html')


# Report Item Page
@app.route('/report')
def report():
    return render_template('report.html')


# Student Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


# Admin Dashboard
@app.route('/admin')
def admin():
    return render_template('admin.html')


# Item Details Page
@app.route('/item/<int:item_id>')
def item_details(item_id):
    return render_template('item.html', item_id=item_id)


# Notifications Page
@app.route('/notifications')
def notifications():
    return render_template('notifications.html')


# My Matches Page
@app.route('/matches')
def matches():
    return render_template('matches.html')


# FAQ Page
@app.route('/faq')
def faq():
    return render_template('faq.html')


# Contact Us Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    return render_template('contact.html')


# Student Profile Page
@app.route('/profile')
def profile():
    return render_template('profile.html')


# Run Application
if __name__ == '__main__':
    app.run(debug=True)