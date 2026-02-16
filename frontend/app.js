(function () {
  'use strict';

  var API_BASE = 'http://127.0.0.1:8000';
  var OPTION_LETTERS = ['a', 'b', 'c', 'd'];

  var screens = {
    welcome: document.getElementById('welcome'),
    loading: document.getElementById('loading'),
    error: document.getElementById('error'),
    quiz: document.getElementById('quiz'),
    results: document.getElementById('results')
  };

  var elements = {
    startBtn: document.getElementById('start-btn'),
    retryBtn: document.getElementById('retry-btn'),
    errorMessage: document.getElementById('error-message'),
    apiUrl: document.getElementById('api-url'),
    progress: document.getElementById('progress'),
    questionText: document.getElementById('question-text'),
    optionsList: document.getElementById('options'),
    feedback: document.getElementById('feedback'),
    feedbackText: document.getElementById('feedback-text'),
    nextBtn: document.getElementById('next-btn'),
    scoreText: document.getElementById('score-text'),
    restartBtn: document.getElementById('restart-btn')
  };

  var state = {
    questions: [],
    currentIndex: 0,
    score: 0
  };

  function showScreen(name) {
    Object.keys(screens).forEach(function (key) {
      screens[key].classList.toggle('hidden', key !== name);
    });
  }

  function showError(message) {
    elements.errorMessage.textContent = message || 'Could not load questions.';
    if (elements.apiUrl) {
      elements.apiUrl.textContent = API_BASE;
    }
    showScreen('error');
  }

  function fetchQuestions() {
    return fetch(API_BASE + '/api/questions')
      .then(function (res) {
        if (!res.ok) {
          throw new Error('API returned ' + res.status);
        }
        return res.json();
      });
  }

  function checkAnswer(questionId, choice) {
    return fetch(API_BASE + '/api/questions/' + questionId + '/check', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ choice: choice })
    }).then(function (res) {
      if (!res.ok) {
        throw new Error('Check failed: ' + res.status);
      }
      return res.json();
    });
  }

  function renderQuestion() {
    var q = state.questions[state.currentIndex];
    var total = state.questions.length;
    var num = state.currentIndex + 1;

    elements.progress.textContent = 'Question ' + num + ' of ' + total;
    elements.questionText.textContent = q.question;
    elements.optionsList.innerHTML = '';
    elements.feedback.classList.add('hidden');

    q.options.forEach(function (opt, i) {
      var letter = OPTION_LETTERS[i] || String(i + 1);
      var li = document.createElement('li');
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'option-btn';
      btn.setAttribute('data-choice', letter);
      btn.textContent = letter + ') ' + opt;
      btn.addEventListener('click', function () {
        onOptionSelect(letter, btn);
      });
      li.appendChild(btn);
      elements.optionsList.appendChild(li);
    });
  }

  function disableOptions() {
    var buttons = elements.optionsList.querySelectorAll('.option-btn');
    buttons.forEach(function (btn) {
      btn.disabled = true;
    });
  }

  function onOptionSelect(choice, button) {
    disableOptions();
    button.classList.add('selected');

    var questionId = state.questions[state.currentIndex].id;
    checkAnswer(questionId, choice)
      .then(function (data) {
        if (data.correct) {
          state.score += 1;
        }
        elements.feedbackText.textContent = data.feedback;
        elements.feedback.classList.remove('hidden');
        elements.feedback.classList.toggle('correct', data.correct);
        elements.feedback.classList.toggle('incorrect', !data.correct);
      })
      .catch(function () {
        elements.feedbackText.textContent = 'Something went wrong. Try again.';
        elements.feedback.classList.remove('hidden');
        elements.feedback.classList.remove('correct');
        elements.feedback.classList.add('incorrect');
      });
  }

  function onNext() {
    state.currentIndex += 1;
    if (state.currentIndex >= state.questions.length) {
      elements.scoreText.textContent =
        'You got ' + state.score + ' out of ' + state.questions.length + ' correct.';
      showScreen('results');
    } else {
      renderQuestion();
    }
  }

  function startQuiz() {
    showScreen('loading');
    state.questions = [];
    state.currentIndex = 0;
    state.score = 0;

    fetchQuestions()
      .then(function (questions) {
        state.questions = questions;
        showScreen('quiz');
        renderQuestion();
      })
      .catch(function (err) {
        showError(err.message);
      });
  }

  function init() {
    elements.startBtn.addEventListener('click', startQuiz);
    elements.retryBtn.addEventListener('click', startQuiz);
    elements.nextBtn.addEventListener('click', onNext);
    elements.restartBtn.addEventListener('click', function () {
      showScreen('welcome');
    });
  }

  init();
})();
