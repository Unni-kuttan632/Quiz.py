# Tech Quiz Master - Django Quiz Application

A fully-functional online quiz web application built with Python Django. Test your technical knowledge with 30 beginner-to-intermediate level multiple-choice questions across various tech categories.

## Features

✅ **30 Tech MCQ Questions** - Covering:
- Programming (Python, Java, C basics)
- Web Development (HTML, CSS, JavaScript)
- Computer Fundamentals
- Networking basics
- DBMS basics

✅ **Quiz Functionality**
- Multiple-choice questions (4 options each)
- One question per page for better UX
- Real-time score tracking
- Progress indicator showing question count
- Immediate feedback on answers
- Display of correct answers after submission
- Explanations for each answer

✅ **User-Friendly Interface**
- Modern, clean, responsive design
- Bootstrap-powered responsive layout
- Smooth animations and transitions
- Mobile-friendly design
- Question navigation panel
- Performance assessment based on score

✅ **Additional Features**
- Restart quiz option
- Score percentage display
- Detailed results page
- Review all answers with explanations
- Session-based user tracking

## Project Structure

```
quiz_project/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── db.sqlite3                        # SQLite database (created after setup)
├── quiz_project/                     # Main project settings
│   ├── __init__.py
│   ├── settings.py                   # Django settings
│   ├── urls.py                       # URL routing
│   └── wsgi.py                       # WSGI configuration
└── quiz_app/                         # Quiz application
    ├── migrations/                   # Database migrations
    ├── templates/
    │   ├── index.html               # Home page
    │   ├── quiz.html                # Quiz page
    │   └── results.html             # Results page
    ├── static/
    │   ├── css/
    │   │   └── style.css            # Application stylesheet
    │   └── js/
    │       └── script.js            # JavaScript functionality
    ├── __init__.py
    ├── admin.py                      # Django admin configuration
    ├── apps.py                       # App configuration
    ├── models.py                     # Database models
    ├── views.py                      # View functions
    └── urls.py                       # App URL routing
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual Environment (recommended)

### Step-by-Step Setup

#### 1. Clone/Download the Project
```bash
# Navigate to the project directory
cd quiz_project
```

#### 2. Create Virtual Environment (Recommended)

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Apply Migrations
```bash
python manage.py migrate
```

#### 5. Populate Questions in Database

You have two options:

**Option A: Automatic Population (Recommended)**
```bash
python manage.py runserver
```
Then visit: `http://localhost:8000/api/populate-questions/`

**Option B: Manual Population**
```bash
python manage.py shell
```
Inside the shell, run:
```python
from quiz_app.views import populate_questions
from django.http import HttpRequest

# Create a mock request object
request = HttpRequest()
request.session = {}

# Call the function
result = populate_questions(request)
print(result.content)

# Exit
exit()
```

#### 6. Create Superuser (Admin Account) - Optional
To access Django admin panel:
```bash
python manage.py createsuperuser
# Follow the prompts to create admin account
```

#### 7. Run Development Server
```bash
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

#### 8. Access the Application

Open your web browser and navigate to:
- **Homepage:** `http://localhost:8000/`
- **Admin Panel:** `http://localhost:8000/admin/` (if superuser created)

## Usage

### Taking a Quiz

1. **Visit Homepage** → Click "Start Quiz Now"
2. **Answer Questions** → Select an option and click "Next Question"
3. **Review Feedback** → See if your answer is correct
4. **View Results** → Get your final score and percentage
5. **Review Answers** → See explanations for all questions
6. **Retake Quiz** → Click "Retake Quiz" to start again

### Admin Panel

1. Visit `http://localhost:8000/admin/`
2. Login with superuser credentials
3. Manage questions and user answers
4. Add/Edit/Delete questions as needed

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Homepage |
| `/start/` | POST | Initialize new quiz |
| `/quiz/` | GET | Display current question |
| `/api/submit-answer/` | POST | Submit answer for current question |
| `/results/` | GET | Display quiz results |
| `/api/populate-questions/` | GET | Populate database with 30 MCQs |
| `/admin/` | GET | Django admin panel |

## Database Models

### Question Model
- `question_text`: The MCQ question
- `category`: Category (Programming, Web Dev, etc.)
- `difficulty`: Beginner or Intermediate
- `option_a/b/c/d`: Four answer options
- `correct_answer`: Correct option (A, B, C, or D)
- `explanation`: Why the answer is correct
- `created_at`: Timestamp

### UserAnswer Model
- `question`: Foreign key to Question
- `selected_answer`: User's selected option
- `is_correct`: Boolean flag
- `answered_at`: Timestamp
- `session_key`: User session identifier

## Customization

### Add More Questions
Edit `quiz_app/views.py` in the `populate_questions()` function to add more questions.

### Modify Styling
Edit `quiz_app/static/css/style.css` to change colors, fonts, and layout.

### Change Quiz Duration
In `quiz_app/static/js/script.js`, modify the timer duration in `initializeTimer()`.

### Update Categories
Modify `CATEGORY_CHOICES` in `quiz_app/models.py`.

## Technologies Used

- **Backend**: Python 3, Django 4.2
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: SQLite3
- **Styling**: Bootstrap 5, Custom CSS
- **Architecture**: MVC (Model-View-Controller)

## Troubleshooting

### Problem: "No module named 'django'"
**Solution:** Install Django using `pip install -r requirements.txt`

### Problem: Port 8000 already in use
**Solution:** Use a different port:
```bash
python manage.py runserver 8001
```

### Problem: No questions appearing in quiz
**Solution:** Populate questions using `http://localhost:8000/api/populate-questions/`

### Problem: Static files not loading
**Solution:** Collect static files:
```bash
python manage.py collectstatic --noinput
```

### Problem: Database errors
**Solution:** Reset database:
```bash
# Delete db.sqlite3 and migrations (except __init__.py)
python manage.py migrate
python manage.py runserver
# Visit populate-questions endpoint
```

## Performance Tips

- Use `http://localhost:8000/` for local testing
- Disable debug mode in production by setting `DEBUG = False` in settings.py
- Use a production database (PostgreSQL, MySQL) instead of SQLite
- Implement caching for frequently accessed data
- Use CSS compression and JavaScript minification

## Security Notes

- Change `SECRET_KEY` in `settings.py` before production
- Set `ALLOWED_HOSTS` appropriately
- Use HTTPS in production
- Implement user authentication for user-specific scores
- Add rate limiting to prevent abuse

## Future Enhancements

- [ ] User authentication & profiles
- [ ] Leaderboard functionality
- [ ] Certificate generation
- [ ] Multiple quizzes
- [ ] Time-limited quiz mode
- [ ] Difficulty filter
- [ ] Category-specific quizzes
- [ ] Mobile app version
- [ ] API for third-party integrations

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please contact the development team or create an issue in the repository.

## Author

Created as a comprehensive Django learning project.

---

**Enjoy the Quiz! Good luck! 🚀**
