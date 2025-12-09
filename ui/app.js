console.log("App.js loaded");
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const filePreview = document.getElementById('filePreview');
const uploadBtn = document.getElementById('uploadBtn');
let selectedFile = null;

// Drag & Drop
dropZone.addEventListener('click', () => fileInput.click());

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--primary)';
});

dropZone.addEventListener('dragleave', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--card-border)';
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--card-border)';
    if (e.dataTransfer.files.length) {
        handleFileSelect(e.dataTransfer.files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length) {
        handleFileSelect(e.target.files[0]);
    }
});

function handleFileSelect(file) {
    selectedFile = file;
    filePreview.textContent = `Selected: ${file.name}`;
    uploadBtn.disabled = false;
}

// Ingestion Logic
async function ingestText() {
    console.log("ingestText called");
    const content = document.getElementById('textContent').value;
    if (!content) return;

    appendMessage('user', `Ingesting text...`);

    try {
        const res = await fetch('/ingest/text', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ content: content, metadata: { source: 'ui' } })
        });
        const data = await res.json();
        appendMessage('system', `Text ingested successfully (ID: ${data.segment_id})`);
        document.getElementById('textContent').value = '';
    } catch (e) {
        appendMessage('system', `Error ingesting text: ${e}`);
    }
}

async function ingestImage() {
    if (!selectedFile) return;

    appendMessage('user', `Uploading image: ${selectedFile.name}...`);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const res = await fetch('/ingest/image', {
            method: 'POST',
            body: formData
        });
        const data = await res.json();
        appendMessage('system', `Image ingested successfully (ID: ${data.segment_id})`);
        selectedFile = null;
        filePreview.textContent = '';
        uploadBtn.disabled = true;
    } catch (e) {
        appendMessage('system', `Error uploading image: ${e}`);
    }
}

// Query Logic
async function dispatchQuery() {
    const queryInput = document.getElementById('queryInput');
    const query = queryInput.value;
    if (!query) return;

    appendMessage('user', query);
    queryInput.value = '';

    // Add loading state
    const loadingId = appendMessage('system', 'Agents are thinking...');

    try {
        const res = await fetch(`/dispatch?query=${encodeURIComponent(query)}`, {
            method: 'POST'
        });
        const data = await res.json();

        // Remove loading message (simulated by replacing logic or just appending new one)
        // For simplicity, just append new one
        appendMessage('agent', data.content);
    } catch (e) {
        appendMessage('system', `Error processing query: ${e}`);
    }
}

function appendMessage(role, text) {
    const chatWindow = document.getElementById('chatWindow');
    const div = document.createElement('div');
    div.className = `message ${role}`;
    div.innerHTML = `<p>${text}</p>`;
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
    return div;
}

// Enter key support
document.getElementById('queryInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') dispatchQuery();
});
