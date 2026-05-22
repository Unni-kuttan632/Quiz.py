# Quick Start Guide - Tech Quiz Master

## Fastest Way to Get Started (3 Steps)

### 1. Open PowerShell in the project directory
```powershell
cd c:\Users\User\Desktop\quiz\quiz_project
```

### 2. Create and Activate Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# If you get execution policy error, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Install Dependencies & Run
```powershell
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 4. Populate Questions
- Open browser: http://localhost:8000/api/populate-questions/
- You should see: "Successfully created 30 questions"

### 5. Start Taking Quiz!
- Go to: http://localhost:8000/
- Click "Start Quiz Now"

---

## What's Included

✅ **30 Tech MCQ Questions** across 5 categories
✅ **Full Django Application** with models, views, and templates
✅ **Modern UI** with Bootstrap 5 and custom CSS
✅ **JavaScript Interactivity** for smooth user experience
✅ **Session Tracking** for user scores
✅ **Detailed Results** with answer review
✅ **Admin Panel** for managing questions
✅ **Responsive Design** for mobile and desktop

---

## Features Breakdown

### Question Categories (6 questions each)
1. **Programming** - Python, Java, C basics, algorithms
2. **Web Development** - HTML, CSS, JavaScript
3. **Computer Fundamentals** - CPU, memory, BIOS
4. **Networking** - IP, DNS, TCP/IP, firewalls
5. **DBMS** - Databases, SQL, normalization, indexes

### Quiz Features
- One question per page
- Immediate feedback
- Correct answer display
- Answer explanations
- Progress percentage bar
- Question navigator
- Final score with percentage
- Review all answers

---

## File Structure

```
quiz_project/
├── manage.py                    # Django CLI
├── requirements.txt             # Dependencies
├── README.md                    # Full documentation
├── QUICKSTART.md               # This file
├── .gitignore                  # Git ignore rules
│
├── quiz_project/               # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── quiz_app/                   # Main application
    ├── migrations/             # Database migrations
    ├── templates/
    │   ├── index.html         # Homepage
    │   ├── quiz.html          # Quiz page
    │   └── results.html       # Results page
    ├── static/
    │   ├── css/style.css      # Styling
    │   └── js/script.js       # Interactive features
    ├── models.py              # Database models
    ├── views.py               # View logic
    ├── urls.py                # URL routes
    └── admin.py               # Admin configuration
```

---

## Common Commands

```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install packages
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver

# Access admin panel
# http://localhost:8000/admin/

# Populate questions (do this first!)
# http://localhost:8000/api/populate-questions/

# Deactivate virtual environment
deactivate
```

---

## Troubleshooting

### Virtual Environment Issues
```powershell
# If activation fails, try:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate again:
.\venv\Scripts\Activate.ps1
```

### Port Already in Use
```powershell
python manage.py runserver 8001
# Then go to: http://localhost:8001/
```

### Database Issues
```powershell
# Delete db.sqlite3 and re-run:
python manage.py migrate
python manage.py runserver
```

### Missing Questions
- Make sure to visit: `http://localhost:8000/api/populate-questions/`
- You should see: "Successfully created 30 questions"

---

## Next Steps

1. ✅ Set up and run the project
2. ✅ Populate questions via API endpoint
3. ✅ Take the quiz
4. ✅ Review results
5. 📚 Explore the code and customize it!

---

## Customization Ideas

- Add more questions
- Change colors/themes
- Add authentication (login/register)
- Track user progress
- Create multiple quizzes
- Add certificate generation
- Deploy to production

---

## Support Resources

- Django Docs: https://docs.djangoproject.com/
- Bootstrap Docs: https://getbootstrap.com/docs/
- Python Docs: https://docs.python.org/3/
- SQLite Docs: https://www.sqlite.org/docs.html

---

**Ready? Let's go! Start with Step 1 above.** 🚀
