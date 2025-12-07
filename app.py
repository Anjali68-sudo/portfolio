from flask import Flask, render_template, request

app = Flask(__name__)

# Route for Home page
@app.route('/')
def home():
    return render_template('home.html', title="Home")

# Route for About page
@app.route('/about')
def about():
    return render_template('about.html', title="About Me")

# Route for Skills page
@app.route('/skills')
def skills():
    return render_template('skills.html', title="My Skills")

# Route for Projects page
@app.route('/projects')
def projects():
    return render_template('projects.html', title="Projects")

# Route for Certifications page
@app.route('/certifications')
def certifications():
    return render_template('certifications.html', title="Certifications")

# Route for Contact page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # In a real app, you would handle email sending here.
        # For this portfolio, we will just display the submitted data or a thank you message.
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        return render_template('contact.html', title="Contact", success=True, name=name)
    return render_template('contact.html', title="Contact")

if __name__ == '__main__':
    app.run(debug=True)
