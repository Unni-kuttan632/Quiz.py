const slides = Array.from(document.querySelectorAll(".question-slide"));
const previousButton = document.querySelector("#prev-btn");
const nextButton = document.querySelector("#next-btn");
const submitButton = document.querySelector("#submit-btn");
const progressFill = document.querySelector("#progress-fill");
const questionCount = document.querySelector("#question-count");
const questionCategory = document.querySelector("#question-category");
const quizForm = document.querySelector("#quiz-form");
const timer = document.querySelector("#timer");
const questions = JSON.parse(document.querySelector("#questions-data").textContent);

let currentIndex = 0;
let secondsLeft = 30 * 60;

function renderSlide() {
    slides.forEach((slide, index) => {
        slide.classList.toggle("is-active", index === currentIndex);
    });

    const currentQuestion = questions[currentIndex];
    const progress = ((currentIndex + 1) / slides.length) * 100;

    questionCount.textContent = `Question ${currentIndex + 1}/${slides.length}`;
    questionCategory.textContent = currentQuestion.category;
    progressFill.style.width = `${progress}%`;
    previousButton.disabled = currentIndex === 0;
    nextButton.style.display = currentIndex === slides.length - 1 ? "none" : "inline-flex";
    submitButton.style.display = currentIndex === slides.length - 1 ? "inline-flex" : "none";
}

function hasCurrentAnswer() {
    const currentSlide = slides[currentIndex];
    return currentSlide.querySelector("input[type='radio']:checked") !== null;
}

function goToNextQuestion() {
    if (!hasCurrentAnswer()) {
        slides[currentIndex].querySelector(".answer-list").animate(
            [
                { transform: "translateX(0)" },
                { transform: "translateX(-8px)" },
                { transform: "translateX(8px)" },
                { transform: "translateX(0)" },
            ],
            { duration: 220 }
        );
        return;
    }

    if (currentIndex < slides.length - 1) {
        currentIndex += 1;
        renderSlide();
    }
}

function goToPreviousQuestion() {
    if (currentIndex > 0) {
        currentIndex -= 1;
        renderSlide();
    }
}

function formatTime(totalSeconds) {
    const minutes = Math.floor(totalSeconds / 60).toString().padStart(2, "0");
    const seconds = (totalSeconds % 60).toString().padStart(2, "0");
    return `${minutes}:${seconds}`;
}

function startTimer() {
    timer.textContent = formatTime(secondsLeft);

    const countdown = window.setInterval(() => {
        secondsLeft -= 1;
        timer.textContent = formatTime(secondsLeft);

        if (secondsLeft <= 0) {
            window.clearInterval(countdown);
            quizForm.submit();
        }
    }, 1000);
}

nextButton.addEventListener("click", goToNextQuestion);
previousButton.addEventListener("click", goToPreviousQuestion);

quizForm.addEventListener("submit", (event) => {
    const unanswered = slides.filter((slide) => !slide.querySelector("input[type='radio']:checked"));

    if (unanswered.length > 0) {
        const shouldSubmit = window.confirm(
            `You still have ${unanswered.length} unanswered question(s). Submit anyway?`
        );

        if (!shouldSubmit) {
            event.preventDefault();
            currentIndex = slides.indexOf(unanswered[0]);
            renderSlide();
        }
    }
});

renderSlide();
startTimer();
