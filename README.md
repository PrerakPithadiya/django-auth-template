# Django Auth Template

A minimalist Django authentication template featuring a custom user model, secure signup/login/logout functionalities, a clean, professional UI, and theme-switching capabilities (light/dark mode). Perfect as a boilerplate for new Django projects requiring robust user management.

![Screenshot of the login page](https://i.imgur.com/your-image-url.png) <!-- It's highly recommended to add a screenshot of your project here. -->

## Key Features

- **Custom User Model**: Built from `AbstractBaseUser` for full control and scalability.
- **Complete Authentication Flow**: Secure user signup, login, and logout functionality.
- **Professional UI**: A clean, minimalist, and responsive design for all pages.
- **Theme Switching**: A theme switcher with `localStorage` persistence allows users to choose between Light and Dark modes.
- **Show/Hide Password**: JavaScript-powered password visibility toggle for better user experience.
- **Secure by Default**: Uses Django's built-in security features for password hashing and form protection.

## Technologies Used

- **Backend**: Django, Python
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite (default)

## Project Setup

To get this project up and running on your local machine, follow these steps.

### 1. Prerequisites

- Python 3.8+
- pip (Python package installer)

### 2. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/django-auth-template.git
    cd django-auth-template
    ```

2.  **Create and activate a virtual environment:**
    *   On Windows:
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    *   On macOS/Linux:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install dependencies:**
    *(Note: Make sure you have created a `requirements.txt` file by running `pip freeze > requirements.txt`)*
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply database migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Create a superuser:**
    Follow the prompts to create an administrator account.
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

The application will be available at `http://127.0.0.1:8000/`. You can log in with your superuser credentials or create a new account via the signup page.

---
*This project was bootstrapped with the help of the Gemini AI assistant.*
