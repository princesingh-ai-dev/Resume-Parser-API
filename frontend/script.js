const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const uploadSection = document.getElementById('upload-section');
const resultsSection = document.getElementById('results-section');
const processingState = document.getElementById('processing-state');
const errorMessage = document.getElementById('error-message');
const browseBtn = document.querySelector('.browse-btn');

// Drag & Drop Handlers
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    if (e.dataTransfer.files.length) {
        handleFile(e.dataTransfer.files[0]);
    }
});

browseBtn.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length) {
        handleFile(e.target.files[0]);
    }
});

document.getElementById('new-upload').addEventListener('click', () => {
    resultsSection.classList.add('hidden');
    uploadSection.classList.remove('hidden');
    dropZone.classList.remove('hidden');
    processingState.classList.add('hidden');
    fileInput.value = ''; // Reset input
});

let currentResumeData = null;

document.getElementById('download-json').addEventListener('click', () => {
    if (!currentResumeData) return;
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(currentResumeData, null, 2));
    const downloadAnchorNode = document.createElement('a');
    downloadAnchorNode.setAttribute("href", dataStr);
    downloadAnchorNode.setAttribute("download", `${currentResumeData.full_name || 'resume'}.json`);
    document.body.appendChild(downloadAnchorNode);
    downloadAnchorNode.click();
    downloadAnchorNode.remove();
});

async function handleFile(file) {
    if (file.type !== 'application/pdf') {
        showError('Please upload a PDF file.');
        return;
    }

    // UI Updates
    dropZone.classList.add('hidden');
    processingState.classList.remove('hidden');

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('/api/v1/parse', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to parse resume');
        }

        const data = await response.json();
        currentResumeData = data;
        renderResults(data);

    } catch (error) {
        console.error(error);
        showError(error.message);
        // Reset UI
        dropZone.classList.remove('hidden');
        processingState.classList.add('hidden');
    }
}

function renderResults(data) {
    // Hide upload, show results
    uploadSection.classList.add('hidden');
    resultsSection.classList.remove('hidden');

    // Helper safely get string
    const safe = (val) => val || '';

    // Header logic
    document.getElementById('r-name').textContent = safe(data.full_name) || 'Unknown Candidate';
    
    // Attempt to deduce role from first experience or summary, else standard
    let role = 'Candidate';
    if (data.experience && data.experience.length > 0) {
        role = data.experience[0].title;
    }
    document.getElementById('r-title').textContent = role;

    document.getElementById('initials').textContent = (safe(data.full_name).split(' ').map(n=>n[0]).join('') || '??').substring(0,2).toUpperCase();
    
    // Contacts
    updateLink('r-email', data.email ? `mailto:${data.email}` : null, data.email);
    updateLink('r-phone', data.phone ? `tel:${data.phone}` : null, data.phone);
    updateLink('r-linkedin', data.linkedin_url, 'LinkedIn Profile');

    // Summary
    document.getElementById('r-summary').textContent = safe(data.summary) || 'No summary extracted.';

    // Skills
    const skillsContainer = document.getElementById('r-skills');
    skillsContainer.innerHTML = '';
    (data.skills || []).forEach(skill => {
        const tag = document.createElement('span');
        tag.className = 'skill-tag';
        tag.textContent = skill;
        skillsContainer.appendChild(tag);
    });

    // Education
    const eduContainer = document.getElementById('r-education');
    eduContainer.innerHTML = '';
    (data.education || []).forEach(edu => {
        const item = document.createElement('div');
        item.className = 'timeline-item';
        item.innerHTML = `
            <div class="timeline-title">${safe(edu.degree)}</div>
            <div class="timeline-subtitle">
                <span><i class="fa-solid fa-university"></i> ${safe(edu.institution)}</span>
                <span><i class="fa-regular fa-calendar"></i> ${safe(edu.year)}</span>
            </div>
        `;
        eduContainer.appendChild(item);
    });

    // Experience
    const expContainer = document.getElementById('r-experience');
    expContainer.innerHTML = '';
    (data.experience || []).forEach(exp => {
        const item = document.createElement('div');
        item.className = 'timeline-item';
        item.innerHTML = `
            <div class="timeline-title">${safe(exp.title)}</div>
            <div class="timeline-subtitle">
                <span><i class="fa-solid fa-building"></i> ${safe(exp.company)}</span>
                <span><i class="fa-regular fa-calendar"></i> ${safe(exp.duration)}</span>
            </div>
            <div class="timeline-desc">${safe(exp.description)}</div>
        `;
        expContainer.appendChild(item);
    });

    // Projects
    const projContainer = document.getElementById('r-projects');
    projContainer.innerHTML = '';
    (data.projects || []).forEach(proj => {
        const card = document.createElement('div');
        card.className = 'project-card';
        card.innerHTML = `
            <div class="project-title">${safe(proj.name)}</div>
            <div class="timeline-desc">${safe(proj.description)}</div>
            <div class="project-tech">
                ${(proj.technologies || []).map(t => `<span class="tech-tag">${t}</span>`).join('')}
            </div>
        `;
        projContainer.appendChild(card);
    });
}

function updateLink(id, href, text) {
    const el = document.getElementById(id);
    if (href && text) {
        el.href = href;
        el.style.display = 'flex';
    } else {
        el.style.display = 'none';
    }
}

function showError(msg) {
    const errorText = document.getElementById('error-text');
    errorText.textContent = msg;
    errorMessage.classList.remove('hidden');
    setTimeout(() => {
        errorMessage.classList.add('hidden');
    }, 4000);
}
