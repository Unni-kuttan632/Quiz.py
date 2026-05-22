from django.db import migrations


QUESTIONS = [
    {
        "text": "Which keyword is used to define a function in Python?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "Python functions are declared with the def keyword.",
        "answers": [("func", False), ("def", True), ("function", False), ("method", False)],
    },
    {
        "text": "Which data type is immutable in Python?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "Tuples cannot be changed after creation.",
        "answers": [("List", False), ("Dictionary", False), ("Tuple", True), ("Set", False)],
    },
    {
        "text": "What is the output of len('Django') in Python?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "The string Django contains six characters.",
        "answers": [("5", False), ("6", True), ("7", False), ("Error", False)],
    },
    {
        "text": "Which Java method is the starting point of a standard console application?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "Java applications begin execution from public static void main(String[] args).",
        "answers": [("start()", False), ("run()", False), ("main()", True), ("init()", False)],
    },
    {
        "text": "Which C symbol is used to end most statements?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "Most C statements end with a semicolon.",
        "answers": [("Colon", False), ("Comma", False), ("Semicolon", True), ("Period", False)],
    },
    {
        "text": "In C, which function is commonly used to print text to the console?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "printf is the standard formatted output function in C.",
        "answers": [("print()", False), ("printf()", True), ("echo()", False), ("console.log()", False)],
    },
    {
        "text": "Which Python structure stores key-value pairs?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "A dictionary maps keys to values.",
        "answers": [("List", False), ("Tuple", False), ("Dictionary", True), ("String", False)],
    },
    {
        "text": "What does OOP stand for?",
        "category": "Programming",
        "difficulty": "Beginner",
        "explanation": "OOP means Object-Oriented Programming.",
        "answers": [
            ("Object-Oriented Programming", True),
            ("Open Office Program", False),
            ("Original Output Process", False),
            ("Object Output Protocol", False),
        ],
    },
    {
        "text": "Which HTML tag creates the largest default heading?",
        "category": "Web Development",
        "difficulty": "Beginner",
        "explanation": "h1 is the highest-level and largest default heading.",
        "answers": [("<h6>", False), ("<head>", False), ("<h1>", True), ("<title>", False)],
    },
    {
        "text": "Which HTML attribute is used to provide alternate text for an image?",
        "category": "Web Development",
        "difficulty": "Beginner",
        "explanation": "The alt attribute describes an image for accessibility and fallback display.",
        "answers": [("src", False), ("alt", True), ("href", False), ("title", False)],
    },
    {
        "text": "Which CSS property changes the text color?",
        "category": "Web Development",
        "difficulty": "Beginner",
        "explanation": "The color property controls foreground text color.",
        "answers": [("font-color", False), ("text-style", False), ("color", True), ("background", False)],
    },
    {
        "text": "Which CSS layout module is designed for one-dimensional layouts?",
        "category": "Web Development",
        "difficulty": "Intermediate",
        "explanation": "Flexbox is primarily one-dimensional: row or column.",
        "answers": [("Flexbox", True), ("Grid", False), ("Float", False), ("Position fixed", False)],
    },
    {
        "text": "Which JavaScript keyword declares a block-scoped variable?",
        "category": "Web Development",
        "difficulty": "Beginner",
        "explanation": "let and const are block-scoped; let allows reassignment.",
        "answers": [("var", False), ("let", True), ("global", False), ("static", False)],
    },
    {
        "text": "Which JavaScript method selects the first matching CSS selector?",
        "category": "Web Development",
        "difficulty": "Intermediate",
        "explanation": "document.querySelector returns the first element matching a selector.",
        "answers": [("getAll()", False), ("querySelector()", True), ("selectFirst()", False), ("findElement()", False)],
    },
    {
        "text": "What does DOM stand for?",
        "category": "Web Development",
        "difficulty": "Beginner",
        "explanation": "The DOM is the Document Object Model used by browsers to represent pages.",
        "answers": [
            ("Data Object Manager", False),
            ("Document Object Model", True),
            ("Display Output Mode", False),
            ("Digital Object Map", False),
        ],
    },
    {
        "text": "Which HTTP method is commonly used to submit form data that changes server state?",
        "category": "Web Development",
        "difficulty": "Intermediate",
        "explanation": "POST is commonly used for state-changing form submissions.",
        "answers": [("GET", False), ("POST", True), ("HEAD", False), ("OPTIONS", False)],
    },
    {
        "text": "What does CPU stand for?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "CPU stands for Central Processing Unit.",
        "answers": [
            ("Central Processing Unit", True),
            ("Computer Primary Utility", False),
            ("Central Program Unit", False),
            ("Control Processing User", False),
        ],
    },
    {
        "text": "Which memory is typically volatile?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "RAM loses its contents when power is removed.",
        "answers": [("ROM", False), ("SSD", False), ("RAM", True), ("Hard disk", False)],
    },
    {
        "text": "Which number system uses only 0 and 1?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "Binary uses base 2, represented by 0 and 1.",
        "answers": [("Decimal", False), ("Binary", True), ("Hexadecimal", False), ("Octal", False)],
    },
    {
        "text": "Which device is primarily used for permanent data storage?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "An SSD stores data persistently.",
        "answers": [("RAM", False), ("Cache", False), ("SSD", True), ("Register", False)],
    },
    {
        "text": "What is an operating system responsible for?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "An operating system manages hardware, software resources, files, memory, and processes.",
        "answers": [
            ("Managing system resources", True),
            ("Only browsing websites", False),
            ("Only writing code", False),
            ("Only storing passwords", False),
        ],
    },
    {
        "text": "Which unit is equal to 1024 bytes?",
        "category": "Computer Fundamentals",
        "difficulty": "Beginner",
        "explanation": "In common binary measurement, 1024 bytes equals 1 kilobyte.",
        "answers": [("1 bit", False), ("1 kilobyte", True), ("1 megabyte", False), ("1 gigabyte", False)],
    },
    {
        "text": "What does IP stand for in networking?",
        "category": "Networking",
        "difficulty": "Beginner",
        "explanation": "IP stands for Internet Protocol.",
        "answers": [
            ("Internet Protocol", True),
            ("Internal Program", False),
            ("Input Process", False),
            ("Internet Provider", False),
        ],
    },
    {
        "text": "Which protocol is commonly used to transfer web pages securely?",
        "category": "Networking",
        "difficulty": "Beginner",
        "explanation": "HTTPS is HTTP over TLS for encrypted web traffic.",
        "answers": [("FTP", False), ("HTTP", False), ("HTTPS", True), ("SMTP", False)],
    },
    {
        "text": "Which device forwards data packets between different networks?",
        "category": "Networking",
        "difficulty": "Beginner",
        "explanation": "A router connects networks and forwards packets between them.",
        "answers": [("Router", True), ("Monitor", False), ("Keyboard", False), ("Printer", False)],
    },
    {
        "text": "Which command is often used to test basic network connectivity?",
        "category": "Networking",
        "difficulty": "Beginner",
        "explanation": "ping sends ICMP echo requests to test whether a host can be reached.",
        "answers": [("copy", False), ("ping", True), ("mkdir", False), ("format", False)],
    },
    {
        "text": "Which port is the default for HTTP?",
        "category": "Networking",
        "difficulty": "Intermediate",
        "explanation": "HTTP uses port 80 by default.",
        "answers": [("21", False), ("25", False), ("80", True), ("443", False)],
    },
    {
        "text": "What does DBMS stand for?",
        "category": "DBMS",
        "difficulty": "Beginner",
        "explanation": "DBMS stands for Database Management System.",
        "answers": [
            ("Database Management System", True),
            ("Data Backup Machine Service", False),
            ("Database Memory Storage", False),
            ("Digital Binary Management Software", False),
        ],
    },
    {
        "text": "Which SQL command is used to retrieve data from a database?",
        "category": "DBMS",
        "difficulty": "Beginner",
        "explanation": "SELECT retrieves rows from database tables.",
        "answers": [("INSERT", False), ("SELECT", True), ("UPDATE", False), ("DELETE", False)],
    },
    {
        "text": "Which database key uniquely identifies each row in a table?",
        "category": "DBMS",
        "difficulty": "Beginner",
        "explanation": "A primary key uniquely identifies records in a table.",
        "answers": [("Foreign key", False), ("Primary key", True), ("Candidate note", False), ("Sort key", False)],
    },
]


def seed_questions(apps, schema_editor):
    Question = apps.get_model("quiz_app", "Question")
    Answer = apps.get_model("quiz_app", "Answer")

    for item in QUESTIONS:
        question, _ = Question.objects.get_or_create(
            text=item["text"],
            defaults={
                "category": item["category"],
                "difficulty": item["difficulty"],
                "explanation": item["explanation"],
            },
        )
        if not question.answers.exists():
            Answer.objects.bulk_create(
                [
                    Answer(question=question, text=answer_text, is_correct=is_correct)
                    for answer_text, is_correct in item["answers"]
                ]
            )


def remove_seed_questions(apps, schema_editor):
    Question = apps.get_model("quiz_app", "Question")
    Question.objects.filter(text__in=[item["text"] for item in QUESTIONS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("quiz_app", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_questions, remove_seed_questions),
    ]
