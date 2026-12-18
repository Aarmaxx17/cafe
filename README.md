☕ Aroma & Brew — Cafe Management System

A full-stack Cafe Menu Management Web Application built with Python and Django, designed to manage cafe food and beverage items with real-time Veg / Non-Veg dietary filtering and full CRUD (Create, Read, Update, Delete) functionality.

✨ Key Features

• Dietary Categorization & Filtering: Filter menu items dynamically across All, Veg, and Non-Veg tabs with live item counts.
• Full CRUD Operations:
	• Add Item: Add new dishes with name, price (₹), and dietary category via an interactive modal popup.
	• Edit Item: Update existing dish names, prices, or categories in place.
	• Delete Item: Remove discontinued items safely with confirmation prompts.
• Responsive & Lightweight UI: Built with custom HTML5, CSS3, and vanilla JavaScript using Django template inheritance (base.html and menu_list.html) for fast load times without heavy external dependencies.
• Serverless Cloud Ready: Configured to run seamlessly on Vercel using a writable /tmp SQLite fallback for cloud deployments.

🛠️ Tech Stack

• Backend: Python 3, Django (MVT Architecture)
• Frontend: HTML5, CSS3, Vanilla JavaScript
• Database: SQLite3
• Deployment: GitHub & Vercel

📂 Project Structure

Show Code
Download diagram SVG

🚀 Getting Started (Local Setup)

Follow these steps to run the project locally on your machine:

1. Clone the Repository

bash
git clone https://github.com/Aarmaxx17/Cafe_Mgmt.git
cd Cafe_Mgmt
Use code with caution.

2. Create and Activate a Virtual Environment

Windows (PowerShell):
powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Use code with caution.
macOS / Linux:
bash
python3 -m venv .venv
source .venv/bin/activate
Use code with caution.

3. Install Dependencies

bash
pip install -r requirements.txt
Use code with caution.

4. Apply Database Migrations

bash
python manage.py migrate
Use code with caution.

5. Run the Development Server

bash
python manage.py runserver
Use code with caution.
Open your browser and visit: http://127.0.0.1:8000/

☁️ Deployment (Vercel)

This project is configured for zero-config deployment on Vercel:
1. Push the repository to GitHub.
2. Import the repository in Vercel (select Django preset).
3. settings.py automatically detects the VERCEL environment variable and routes SQLite operations to /tmp/db.sqlite3 so live CRUD operations work smoothly on Vercel's read-only filesystem.

🔮 Future Enhancements

• Integration with a persistent cloud PostgreSQL database (e.g., Neon or Supabase).
• Staff login and role-based authentication.
• Customer cart and GST bill/invoice generator.
