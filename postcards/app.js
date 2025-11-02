/**
 * Postcard Creator Application
 * A comprehensive tool for designing custom 4x6 postcards
 */

// ===========================
// State Management
// ===========================

const state = {
    currentView: 'front', // 'front' or 'back'
    orientation: 'landscape', // 'landscape' or 'portrait'
    photo: {
        src: null,
        scale: 100,
        x: 0,
        y: 0
    },
    textOverlay: {
        enabled: false,
        text: '',
        fontSize: 24,
        fontFamily: 'Arial, sans-serif',
        color: '#ffffff',
        bgStyle: 'none', // 'none', 'solid', 'shadow'
        bgColor: '#000000',
        position: 'bottom' // 'top', 'center', 'bottom'
    },
    message: {
        text: '',
        fontSize: 14,
        fontFamily: "'Trebuchet MS', sans-serif"
    },
    address: {
        recipientName: '',
        streetAddress: '',
        cityStateZip: '',
        fontSize: 14
    }
};

// ===========================
// DOM Elements
// ===========================

const elements = {
    // Views
    frontEditor: document.getElementById('frontEditor'),
    backEditor: document.getElementById('backEditor'),
    frontPostcard: document.getElementById('frontPostcard'),
    backPostcard: document.getElementById('backPostcard'),

    // Main controls
    orientationRadios: document.querySelectorAll('input[name="orientation"]'),
    toggleViewBtn: document.getElementById('toggleView'),
    toggleViewText: document.getElementById('toggleViewText'),
    downloadPdfBtn: document.getElementById('downloadPdf'),
    printBtn: document.getElementById('printPostcard'),

    // Photo controls
    photoUpload: document.getElementById('photoUpload'),
    uploadPlaceholder: document.getElementById('uploadPlaceholder'),
    uploadedPhoto: document.getElementById('uploadedPhoto'),
    photoContainer: document.getElementById('photoContainer'),
    removePhotoBtn: document.getElementById('removePhoto'),
    changePhotoBtn: document.getElementById('changePhoto'),
    removePhotoBtnControl: document.getElementById('removePhotoBtn'),
    photoScale: document.getElementById('photoScale'),
    photoScaleValue: document.getElementById('photoScaleValue'),
    photoX: document.getElementById('photoX'),
    photoY: document.getElementById('photoY'),
    photoControls: document.getElementById('photoControls'),
    photoPositionControls: document.getElementById('photoPositionControls'),

    // Text overlay controls
    textOverlay: document.getElementById('textOverlay'),
    frontText: document.getElementById('frontText'),
    toggleTextOverlay: document.getElementById('toggleTextOverlay'),
    textOverlayControls: document.getElementById('textOverlayControls'),
    fontSize: document.getElementById('fontSize'),
    fontFamily: document.getElementById('fontFamily'),
    textColor: document.getElementById('textColor'),
    textBgStyle: document.getElementById('textBgStyle'),
    bgColorControl: document.getElementById('bgColorControl'),
    textBgColor: document.getElementById('textBgColor'),
    textPosition: document.getElementById('textPosition'),

    // Back side controls
    messageText: document.getElementById('messageText'),
    messageFontSize: document.getElementById('messageFontSize'),
    messageFontFamily: document.getElementById('messageFontFamily'),
    recipientName: document.getElementById('recipientName'),
    streetAddress: document.getElementById('streetAddress'),
    cityStateZip: document.getElementById('cityStateZip'),
    addressFontSize: document.getElementById('addressFontSize')
};

// ===========================
// Initialization
// ===========================

function init() {
    setupEventListeners();
    updateOrientation();
}

// ===========================
// Event Listeners
// ===========================

function setupEventListeners() {
    // Orientation change
    elements.orientationRadios.forEach(radio => {
        radio.addEventListener('change', handleOrientationChange);
    });

    // View toggle
    elements.toggleViewBtn.addEventListener('click', toggleView);

    // Photo upload
    elements.uploadPlaceholder.addEventListener('click', () => {
        elements.photoUpload.click();
    });

    elements.photoUpload.addEventListener('change', handlePhotoUpload);

    // Drag and drop for photo
    elements.photoContainer.addEventListener('dragover', handleDragOver);
    elements.photoContainer.addEventListener('drop', handleDrop);

    // Photo controls
    elements.removePhotoBtn.addEventListener('click', removePhoto);
    elements.changePhotoBtn.addEventListener('click', () => {
        elements.photoUpload.click();
    });
    elements.removePhotoBtnControl.addEventListener('click', removePhoto);

    elements.photoScale.addEventListener('input', handlePhotoScale);
    elements.photoX.addEventListener('input', handlePhotoPosition);
    elements.photoY.addEventListener('input', handlePhotoPosition);

    // Text overlay controls
    elements.toggleTextOverlay.addEventListener('change', toggleTextOverlay);
    elements.fontSize.addEventListener('change', updateTextStyle);
    elements.fontFamily.addEventListener('change', updateTextStyle);
    elements.textColor.addEventListener('input', updateTextStyle);
    elements.textBgStyle.addEventListener('change', handleTextBgStyleChange);
    elements.textBgColor.addEventListener('input', updateTextStyle);
    elements.textPosition.addEventListener('change', updateTextPosition);

    elements.frontText.addEventListener('input', () => {
        state.textOverlay.text = elements.frontText.textContent;
    });

    // Back side controls
    elements.messageFontSize.addEventListener('change', updateMessageStyle);
    elements.messageFontFamily.addEventListener('change', updateMessageStyle);
    elements.addressFontSize.addEventListener('change', updateAddressStyle);

    elements.messageText.addEventListener('input', () => {
        state.message.text = elements.messageText.textContent;
    });

    // Address inputs
    elements.recipientName.addEventListener('input', (e) => {
        state.address.recipientName = e.target.value;
    });
    elements.streetAddress.addEventListener('input', (e) => {
        state.address.streetAddress = e.target.value;
    });
    elements.cityStateZip.addEventListener('input', (e) => {
        state.address.cityStateZip = e.target.value;
    });

    // Export/Print
    elements.downloadPdfBtn.addEventListener('click', downloadAsPDF);
    elements.printBtn.addEventListener('click', printPostcard);
}

// ===========================
// Orientation Management
// ===========================

function handleOrientationChange(e) {
    state.orientation = e.target.value;
    updateOrientation();
}

function updateOrientation() {
    const isLandscape = state.orientation === 'landscape';

    // Update both postcards
    [elements.frontPostcard, elements.backPostcard].forEach(postcard => {
        if (isLandscape) {
            postcard.classList.remove('portrait');
            postcard.classList.add('landscape');
        } else {
            postcard.classList.remove('landscape');
            postcard.classList.add('portrait');
        }
    });
}

// ===========================
// View Management
// ===========================

function toggleView() {
    if (state.currentView === 'front') {
        state.currentView = 'back';
        elements.frontEditor.classList.remove('active');
        elements.backEditor.classList.add('active');
        elements.toggleViewText.textContent = 'View Front Side';
    } else {
        state.currentView = 'front';
        elements.backEditor.classList.remove('active');
        elements.frontEditor.classList.add('active');
        elements.toggleViewText.textContent = 'View Back Side';
    }
}

// ===========================
// Photo Management
// ===========================

function handlePhotoUpload(e) {
    const file = e.target.files[0];
    if (file && file.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onload = function(event) {
            loadPhoto(event.target.result);
        };
        reader.readAsDataURL(file);
    }
}

function handleDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    e.dataTransfer.dropEffect = 'copy';
}

function handleDrop(e) {
    e.preventDefault();
    e.stopPropagation();

    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onload = function(event) {
            loadPhoto(event.target.result);
        };
        reader.readAsDataURL(file);
    }
}

function loadPhoto(src) {
    state.photo.src = src;
    elements.uploadedPhoto.src = src;
    elements.uploadedPhoto.style.display = 'block';
    elements.uploadPlaceholder.style.display = 'none';
    elements.removePhotoBtn.style.display = 'flex';

    // Enable controls
    elements.changePhotoBtn.disabled = false;
    elements.removePhotoBtnControl.disabled = false;
    elements.photoControls.style.display = 'block';
    elements.photoPositionControls.style.display = 'block';

    // Reset photo transformations
    state.photo.scale = 100;
    state.photo.x = 0;
    state.photo.y = 0;
    elements.photoScale.value = 100;
    elements.photoX.value = 0;
    elements.photoY.value = 0;
    updatePhotoTransform();
}

function removePhoto() {
    state.photo = { src: null, scale: 100, x: 0, y: 0 };
    elements.uploadedPhoto.style.display = 'none';
    elements.uploadedPhoto.src = '';
    elements.uploadPlaceholder.style.display = 'flex';
    elements.removePhotoBtn.style.display = 'none';
    elements.photoUpload.value = '';

    // Disable controls
    elements.changePhotoBtn.disabled = true;
    elements.removePhotoBtnControl.disabled = true;
    elements.photoControls.style.display = 'none';
    elements.photoPositionControls.style.display = 'none';
}

function handlePhotoScale(e) {
    state.photo.scale = parseInt(e.target.value);
    elements.photoScaleValue.textContent = state.photo.scale + '%';
    updatePhotoTransform();
}

function handlePhotoPosition() {
    state.photo.x = parseInt(elements.photoX.value);
    state.photo.y = parseInt(elements.photoY.value);
    updatePhotoTransform();
}

function updatePhotoTransform() {
    const scale = state.photo.scale / 100;
    const translateX = state.photo.x;
    const translateY = state.photo.y;

    elements.uploadedPhoto.style.transform =
        `scale(${scale}) translate(${translateX}%, ${translateY}%)`;
}

// ===========================
// Text Overlay Management
// ===========================

function toggleTextOverlay(e) {
    state.textOverlay.enabled = e.target.checked;

    if (state.textOverlay.enabled) {
        elements.textOverlay.style.display = 'block';
        elements.textOverlayControls.style.display = 'block';
        updateTextPosition();
        updateTextStyle();
    } else {
        elements.textOverlay.style.display = 'none';
        elements.textOverlayControls.style.display = 'none';
    }
}

function updateTextStyle() {
    state.textOverlay.fontSize = parseInt(elements.fontSize.value);
    state.textOverlay.fontFamily = elements.fontFamily.value;
    state.textOverlay.color = elements.textColor.value;
    state.textOverlay.bgStyle = elements.textBgStyle.value;
    state.textOverlay.bgColor = elements.textBgColor.value;

    // Apply styles
    elements.frontText.style.fontSize = state.textOverlay.fontSize + 'px';
    elements.frontText.style.fontFamily = state.textOverlay.fontFamily;
    elements.frontText.style.color = state.textOverlay.color;

    // Remove previous background classes
    elements.textOverlay.classList.remove('text-bg-solid', 'text-shadow');
    elements.frontText.style.background = '';
    elements.frontText.style.textShadow = '';

    if (state.textOverlay.bgStyle === 'solid') {
        elements.textOverlay.classList.add('text-bg-solid');
        elements.frontText.style.background = state.textOverlay.bgColor;
    } else if (state.textOverlay.bgStyle === 'shadow') {
        elements.frontText.style.textShadow = '2px 2px 4px rgba(0, 0, 0, 0.7)';
    }
}

function handleTextBgStyleChange(e) {
    const style = e.target.value;

    if (style === 'solid') {
        elements.bgColorControl.style.display = 'block';
    } else {
        elements.bgColorControl.style.display = 'none';
    }

    updateTextStyle();
}

function updateTextPosition() {
    state.textOverlay.position = elements.textPosition.value;

    // Remove all position classes
    elements.textOverlay.classList.remove('position-top', 'position-center', 'position-bottom');

    // Add the selected position class
    elements.textOverlay.classList.add('position-' + state.textOverlay.position);
}

// ===========================
// Back Side Management
// ===========================

function updateMessageStyle() {
    state.message.fontSize = parseInt(elements.messageFontSize.value);
    state.message.fontFamily = elements.messageFontFamily.value;

    elements.messageText.style.fontSize = state.message.fontSize + 'px';
    elements.messageText.style.fontFamily = state.message.fontFamily;
}

function updateAddressStyle() {
    state.address.fontSize = parseInt(elements.addressFontSize.value);

    const addressInputs = [
        elements.recipientName,
        elements.streetAddress,
        elements.cityStateZip
    ];

    addressInputs.forEach(input => {
        input.style.fontSize = state.address.fontSize + 'px';
    });
}

// ===========================
// PDF Generation
// ===========================

async function downloadAsPDF() {
    try {
        // Disable button during generation
        elements.downloadPdfBtn.disabled = true;
        elements.downloadPdfBtn.textContent = 'Generating PDF...';

        const { jsPDF } = window.jspdf;

        // Create PDF with 4x6 dimensions
        const isLandscape = state.orientation === 'landscape';
        const orientation = isLandscape ? 'landscape' : 'portrait';

        // PDF dimensions in inches
        const pdf = new jsPDF({
            orientation: orientation,
            unit: 'in',
            format: [4, 6] // 4x6 inches
        });

        // Capture front side
        const frontCanvas = await html2canvas(elements.frontPostcard, {
            scale: 3, // High quality (900 DPI equivalent)
            useCORS: true,
            backgroundColor: '#ffffff',
            logging: false
        });

        // Add front side to PDF
        const frontImgData = frontCanvas.toDataURL('image/jpeg', 1.0);
        if (isLandscape) {
            pdf.addImage(frontImgData, 'JPEG', 0, 0, 6, 4);
        } else {
            pdf.addImage(frontImgData, 'JPEG', 0, 0, 4, 6);
        }

        // Add new page for back side
        pdf.addPage([4, 6], orientation);

        // Capture back side
        const backCanvas = await html2canvas(elements.backPostcard, {
            scale: 3,
            useCORS: true,
            backgroundColor: '#ffffff',
            logging: false
        });

        const backImgData = backCanvas.toDataURL('image/jpeg', 1.0);
        if (isLandscape) {
            pdf.addImage(backImgData, 'JPEG', 0, 0, 6, 4);
        } else {
            pdf.addImage(backImgData, 'JPEG', 0, 0, 4, 6);
        }

        // Save PDF
        const fileName = `postcard_${state.orientation}_${Date.now()}.pdf`;
        pdf.save(fileName);

        // Re-enable button
        elements.downloadPdfBtn.disabled = false;
        elements.downloadPdfBtn.textContent = 'Download as PDF';

        showNotification('PDF downloaded successfully!', 'success');
    } catch (error) {
        console.error('Error generating PDF:', error);
        elements.downloadPdfBtn.disabled = false;
        elements.downloadPdfBtn.textContent = 'Download as PDF';
        showNotification('Error generating PDF. Please try again.', 'error');
    }
}

// ===========================
// Print Functionality
// ===========================

function printPostcard() {
    // Save current view state
    const previousView = state.currentView;

    // Make both sides visible for printing
    elements.frontEditor.style.display = 'block';
    elements.backEditor.style.display = 'block';

    // Trigger print
    window.print();

    // Restore view state after print dialog closes
    setTimeout(() => {
        if (previousView === 'front') {
            elements.frontEditor.classList.add('active');
            elements.backEditor.classList.remove('active');
        } else {
            elements.frontEditor.classList.remove('active');
            elements.backEditor.classList.add('active');
        }

        // Reset display based on active class
        elements.frontEditor.style.display = '';
        elements.backEditor.style.display = '';
    }, 100);
}

// ===========================
// Utility Functions
// ===========================

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'success' ? '#28A745' : type === 'error' ? '#DC3545' : '#4A90E2'};
        color: white;
        border-radius: 6px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        z-index: 10000;
        font-weight: 500;
        animation: slideIn 0.3s ease-out;
    `;

    document.body.appendChild(notification);

    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Add animation styles
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// ===========================
// Initialize App
// ===========================

// Wait for DOM to be fully loaded
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}

// Export state for debugging (in production, this would be removed)
window.postcardState = state;
