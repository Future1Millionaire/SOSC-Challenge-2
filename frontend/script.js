// Select form elements
const form = document.getElementById('issue-form');
const urlInput = document.getElementById('issue-url');
const button = document.getElementById('simplify-btn');

// Handle form submission
form.addEventListener('submit', async function(event) {
    event.preventDefault();

    // Prevent duplicate submissions
    if (button.disabled) {
        return;
    }

    const urlValue = urlInput.value.trim();

    // Validate input
    if (urlValue === '') {
        displayError('Please enter a valid GitHub issue URL.');
        return;
    }

    // Disable button while processing
    button.disabled = true;
    button.textContent = 'Simplifying...';

    displayLoading();

    let response;

    try {
        // Send request to FastAPI backend
        response = await fetch('http://127.0.0.1:8000/simplify-issue/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ url: urlValue })
        });

        const data = await response.json();

        // Handle backend errors
        if (!response.ok) {
            displayError(
                typeof data.detail === 'string'
                    ? data.detail
                    : 'Unable to process your request.'
            );
            return;
        }

        // Display simplified explanation
        const simplifiedExplanationDiv = document.getElementById(
            'simplified-explanation'
        );

        simplifiedExplanationDiv.textContent = data.simplified_explanation;

        // Display technical terms
        const technicalTermsList = document.getElementById('technical-terms');
        technicalTermsList.innerHTML = '';

        const technicalTerms = data.technical_terms;

        for (const [term, meaning] of Object.entries(technicalTerms)) {
            const dt = document.createElement('dt');
            dt.textContent = term;

            const dd = document.createElement('dd');
            dd.textContent = meaning;

            technicalTermsList.appendChild(dt);
            technicalTermsList.appendChild(dd);
        }

        // Display required skills
        const requiredSkillsContainer = document.getElementById(
            'required-skills'
        );

        requiredSkillsContainer.innerHTML = '';

        const requiredSkills = data.required_skills;

        requiredSkills.forEach(skill => {
            const skillDiv = document.createElement('div');

            skillDiv.className = 'skill-tag';
            skillDiv.textContent = skill;

            requiredSkillsContainer.appendChild(skillDiv);
        });

        // Display suggested starting steps
        const startingStepsList = document.getElementById('starting-steps');
        startingStepsList.innerHTML = '';

        const suggestedStartingSteps = data.suggested_starting_steps;

        suggestedStartingSteps.forEach(step => {
            const li = document.createElement('li');
            const label = document.createElement('label');

            const checkbox = document.createElement('input');
            checkbox.type = 'checkbox';

            const span = document.createElement('span');
            span.textContent = step;

            label.appendChild(checkbox);
            label.appendChild(span);

            li.appendChild(label);
            startingStepsList.appendChild(li);
        });

        // Display results
        showResults();

    } catch (error) {
        // Handle connection and unexpected errors
        if (!response) {
            displayError(
                'Unable to connect to the server. Please try again later.'
            );
        } else {
            displayError(
                'Something went wrong while processing the response.'
            );
        }

        console.error(error);

    } finally {
        // Restore button after success or failure
        button.disabled = false;
        button.textContent = 'Simplify Issue';
    }
});

// Display error messages
function displayError(message) {
    const errorMessages = document.getElementById('error-messages');

    errorMessages.textContent = message;
    errorMessages.hidden = false;

    document.getElementById('loading-indicator').hidden = true;
    document.getElementById('result-container').hidden = true;
}

// Display loading indicator
function displayLoading() {
    document.getElementById('error-messages').hidden = true;
    document.getElementById('loading-indicator').hidden = false;
    document.getElementById('result-container').hidden = true;
}

// Display generated results
function showResults() {
    document.getElementById('loading-indicator').hidden = true;
    document.getElementById('error-messages').hidden = true;
    document.getElementById('result-container').hidden = false;
}
