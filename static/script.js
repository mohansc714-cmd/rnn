document.addEventListener('DOMContentLoaded', () => {
    const classifyBtn = document.getElementById('classify-btn');
    const resumeInput = document.getElementById('resume-input');
    const resultCard = document.getElementById('result-card');
    const predictedCategory = document.getElementById('predicted-category');
    const confidenceBar = document.getElementById('confidence-bar');
    const confidenceText = document.getElementById('confidence-text');
    const loader = classifyBtn.querySelector('.loader');
    const btnText = classifyBtn.querySelector('.btn-text');

    classifyBtn.addEventListener('click', async () => {
        const text = resumeInput.value.trim();
        
        if (!text) {
            alert('Please paste some resume text first!');
            return;
        }

        // Show loading state
        classifyBtn.disabled = true;
        loader.classList.remove('hidden');
        btnText.textContent = 'Analyzing...';
        resultCard.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ resume: text })
            });

            const data = await response.json();

            if (data.error) {
                alert(data.error);
            } else {
                // Update UI with results
                predictedCategory.textContent = data.category;
                const confidence = (data.confidence * 100).toFixed(1);
                
                resultCard.classList.remove('hidden');
                
                // Animate progress bar
                setTimeout(() => {
                    confidenceBar.style.width = `${confidence}%`;
                    confidenceText.textContent = `${confidence}% Match`;
                }, 100);

                // Scroll to result
                resultCard.scrollIntoView({ behavior: 'smooth' });
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred while classifying the resume. Is the server running?');
        } finally {
            // Reset loading state
            classifyBtn.disabled = false;
            loader.classList.add('hidden');
            btnText.textContent = 'Classify Resume';
        }
    });
});
