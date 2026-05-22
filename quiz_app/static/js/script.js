// Quiz Application JavaScript

// Get CSRF token from cookie
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Submit answer via AJAX
function submitAnswer() {
    const selectedOption = document.querySelector('input[name="answer"]:checked');
    
    if (!selectedOption) {
        showFeedback('Please select an answer before proceeding!', 'danger');
        return;
    }
    
    const answer = selectedOption.value;
    const csrftoken = getCookie('csrftoken');
    
    // Disable submit button during request
    const submitBtn = document.getElementById('submitBtn');
    submitBtn.disabled = true;
    
    fetch('/api/submit-answer/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken
        },
        body: JSON.stringify({
            question_id: questionId,
            answer: answer
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Show feedback
            const feedbackClass = data.is_correct ? 'success' : 'danger';
            const feedbackText = data.is_correct 
                ? `✓ Correct! ${data.explanation ? 'Explanation: ' + data.explanation : ''}` 
                : `✗ Wrong! The correct answer is ${data.correct_answer}. ${data.explanation ? 'Explanation: ' + data.explanation : ''}`;
            
            showFeedback(feedbackText, feedbackClass);
            
            // Disable all options
            disableAllOptions();
            
            // Update button text and redirect after delay
            setTimeout(() => {
                if (currentQuestion === totalQuestions) {
                    window.location.href = '/results/';
                } else {
                    window.location.href = '/quiz/';
                }
            }, 2000);
        } else {
            showFeedback('Error: ' + (data.error || 'Unknown error occurred'), 'danger');
            submitBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showFeedback('Error submitting answer. Please try again.', 'danger');
        submitBtn.disabled = false;
    });
}

// Show feedback message
function showFeedback(message, type) {
    const feedbackDiv = document.getElementById('feedback');
    feedbackDiv.innerHTML = message;
    feedbackDiv.className = `alert alert-${type}`;
    feedbackDiv.style.display = 'block';
    feedbackDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Disable all options
function disableAllOptions() {
    const options = document.querySelectorAll('.form-check-input');
    options.forEach(option => {
        option.disabled = true;
    });
}

// Initialize quiz page
document.addEventListener('DOMContentLoaded', function() {
    // Add click handlers to question navigator
    const navBtns = document.querySelectorAll('.question-nav-btn');
    navBtns.forEach((btn, index) => {
        if (index + 1 === currentQuestion) {
            btn.classList.add('active');
            btn.style.backgroundColor = '#007bff';
            btn.style.color = 'white';
        }
        
        btn.addEventListener('click', function() {
            // Only allow navigation if answer is submitted
            const selectedOption = document.querySelector('input[name="answer"]:checked');
            if (!selectedOption) {
                alert('Please select an answer before moving to another question!');
                return;
            }
        });
    });
    
    // Add keyboard support
    document.addEventListener('keydown', function(event) {
        if (event.key === 'Enter') {
            const submitBtn = document.getElementById('submitBtn');
            if (submitBtn && !submitBtn.disabled) {
                submitAnswer();
            }
        }
    });
    
    // Highlight selected option
    const options = document.querySelectorAll('.form-check-input');
    options.forEach(option => {
        option.addEventListener('change', function() {
            document.querySelectorAll('.option-box').forEach(box => {
                box.classList.remove('selected');
            });
            this.closest('.option-box').classList.add('selected');
        });
    });
});

// Timer function (optional - can be enhanced further)
function initializeTimer(durationMinutes = 30) {
    let totalSeconds = durationMinutes * 60;
    
    function updateTimer() {
        const hours = Math.floor(totalSeconds / 3600);
        const minutes = Math.floor((totalSeconds % 3600) / 60);
        const seconds = totalSeconds % 60;
        
        const timerDisplay = document.getElementById('timer');
        if (timerDisplay) {
            timerDisplay.textContent = `${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
        }
        
        if (totalSeconds > 0) {
            totalSeconds--;
            setTimeout(updateTimer, 1000);
        } else {
            // Time's up - submit the quiz
            alert('Time is up! Your quiz will be submitted now.');
            window.location.href = '/results/';
        }
    }
    
    updateTimer();
}

// Print results functionality
function printResults() {
    window.print();
}

// Share results functionality
function shareResults() {
    const text = `I scored on the Tech Quiz Master! Check my score: ${document.querySelector('.display-4').textContent}`;
    const url = window.location.href;
    
    if (navigator.share) {
        navigator.share({
            title: 'Tech Quiz Master',
            text: text,
            url: url
        });
    } else {
        // Fallback
        alert(`Share this: ${text}\n${url}`);
    }
}
