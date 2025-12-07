# Portfolio Website - Chigurukoti Anjali

A modern, responsive personal portfolio website built with Python (Flask) and HTML/CSS.

## Project Structure
- `app.py`: The main Flask application.
- `templates/`: HTML files for all pages (Home, About, Skills, Projects, Certifications, Contact).
- `static/css/style.css`: Main stylesheet containing the dark theme and responsive styles.

## How to Run

1.  **Install Flask**:
    ```bash
    pip install flask
    ```

2.  **Run the Application**:
    ```bash
    python app.py
    ```

3.  **View in Browser**:
    Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your web browser.

## Customization Instructions

### 1. Spline 3D Animation (Hero Section)
To verify the 3D animation:
- Go to `templates/home.html`.
- Locate the `<iframe src="...">` tag inside `.hero-visual`.
- Replace the `src` URL with your own Spline Public URL.
  *(Currently set to a placeholder)*.

### 2. Social Media Links
- Go to `templates/base.html` (Footer) and `templates/contact.html`.
- Replace `href="#"` with your actual LinkedIn and GitHub profile URLs.

### 3. Personal Information
- Edit `templates/about.html` to update your Bio or Phone number.
- Edit `templates/skills.html` or `templates/projects.html` to add more content.

## Features
- **Responsive Design**: Works on Mobile, Tablet, and Desktop.
- **Dark Theme**: Modern aesthetic with gradients.
- **Flask Backend**: Easy to extend with more routes or logic.
