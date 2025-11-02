# 📮 Postcard Creator

A professional, feature-rich web application for designing custom 4×6 postcards. Create beautiful, print-ready postcards with photos, text overlays, and personalized messages—all from your browser.

## ✨ Features

### 🎨 Design Capabilities

- **Dual Orientation Support**
  - Landscape format (6" × 4")
  - Portrait format (4" × 6")
  - One-click switching between orientations

- **Front Side Customization**
  - Upload photos via click or drag-and-drop
  - Image scaling (50% - 200%)
  - Precise image positioning controls
  - Optional text overlay with multiple customization options:
    - Font size (Small, Medium, Large, Extra Large)
    - Font family selection (7 different fonts)
    - Custom text color
    - Background styles (None, Solid, Text Shadow)
    - Position control (Top, Center, Bottom)

- **Back Side Layout**
  - Standard USPS-compliant postcard back
  - Left side: Custom message area with adjustable formatting
  - Right side: Recipient address fields
  - Stamp placeholder indicator
  - Vertical divider line (horizontal in portrait mode)

### 🖨️ Print & Export

- **PDF Download**
  - High-quality PDF generation
  - Accurate 4×6 inch dimensions
  - 300 DPI equivalent quality (3x scale factor)
  - Separate pages for front and back
  - Ready for professional printing

- **Direct Browser Printing**
  - Print-optimized CSS stylesheets
  - Exact 4×6 inch print dimensions
  - Both sides print on separate pages
  - Compatible with standard inkjet/laser printers

### 📱 Modern Interface

- **Responsive Design**
  - Works on desktop, tablet, and mobile devices
  - Adaptive postcard preview scaling
  - Touch-friendly controls

- **User Experience**
  - Real-time preview
  - Intuitive controls
  - Clean, professional interface
  - Visual feedback and notifications

## 🚀 Getting Started

### Installation

No installation required! Simply open `index.html` in a modern web browser.

```bash
# Clone or download this repository
cd postcards

# Option 1: Open directly in browser
# Double-click index.html or drag it into your browser

# Option 2: Use a local server (recommended for development)
python -m http.server 8000
# Then visit: http://localhost:8000

# Option 3: Use Node.js http-server
npx http-server -p 8000
```

### Browser Requirements

- Modern web browser with ES6+ support
- Recommended browsers:
  - Chrome 90+
  - Firefox 88+
  - Safari 14+
  - Edge 90+

### Dependencies

All dependencies are loaded from CDN (no npm install needed):

- **jsPDF** v2.5.1 - PDF generation
- **html2canvas** v1.4.1 - Canvas rendering

## 📖 User Guide

### Creating Your First Postcard

#### 1. Choose Orientation

At the top of the page, select either:
- **Landscape** (6" × 4") - Traditional postcard orientation
- **Portrait** (4" × 6") - Vertical postcard orientation

#### 2. Design the Front Side

**Upload a Photo:**
1. Click the upload area or drag and drop an image
2. Supported formats: JPG, PNG, GIF, WebP

**Adjust the Photo:**
- Use the **Size** slider to zoom in/out (50% - 200%)
- Use **Position X** and **Position Y** sliders to pan the image
- Click **Change Photo** to upload a different image
- Click **Remove Photo** to start over

**Add Text Overlay (Optional):**
1. Check **"Add Text Overlay"**
2. Click the text area on the postcard and type your message
3. Customize:
   - **Font Size**: Choose from Small to Extra Large
   - **Font Family**: Select from 7 different fonts
   - **Text Color**: Pick any color using the color picker
   - **Background**:
     - None (transparent)
     - Solid (with custom color)
     - Text Shadow (adds depth)
   - **Position**: Top, Center, or Bottom

#### 3. Design the Back Side

Click **"View Back Side"** button.

**Write Your Message:**
1. Click the left side text area
2. Type your personal message
3. Adjust font size and family as needed

**Add Recipient Address:**
1. Fill in the three address fields:
   - Recipient Name
   - Street Address
   - City, State ZIP
2. Adjust font size if needed

**Note:** The stamp placeholder is for visual reference—add a real stamp when printing.

#### 4. Export Your Postcard

**Download as PDF (Recommended):**
1. Click **"Download as PDF"**
2. PDF includes both front and back on separate pages
3. Print at 100% scale (no scaling) for accurate 4×6 size

**Print Directly:**
1. Click **"Print Postcard"**
2. In the print dialog:
   - Set orientation to match your design
   - Set scale to 100% (Actual Size)
   - Ensure "Print backgrounds" is enabled
3. Use high-quality paper (cardstock recommended)

## 🎯 Use Cases

- **Personal Correspondence**: Send unique, custom postcards to friends and family
- **Business Marketing**: Create branded promotional postcards
- **Event Invitations**: Design custom save-the-dates or party invitations
- **Travel Memories**: Add vacation photos with personalized messages
- **Thank You Cards**: Create custom appreciation cards
- **Real Estate**: Property showcase postcards

## 🔧 Technical Details

### Postcard Specifications

**Dimensions:**
- Standard USPS postcard size: 4" × 6"
- Landscape: 6" wide × 4" tall
- Portrait: 4" wide × 6" tall

**Screen Preview:**
- Landscape: 600px × 400px (1.5:1 ratio)
- Portrait: 400px × 600px
- Responsive scaling on smaller screens

**Print/PDF Output:**
- Exact dimensions: 4" × 6"
- Resolution: 300 DPI equivalent
- Scale factor: 3x for high quality
- Format: JPEG embedded in PDF

### File Structure

```
postcards/
├── index.html      # Main application HTML
├── styles.css      # Complete stylesheet with print media queries
├── app.js          # JavaScript application logic
└── README.md       # This file
```

### Architecture

**Frontend Stack:**
- Pure HTML5, CSS3, JavaScript (ES6+)
- No build tools or bundlers required
- No server-side processing needed

**Key Technologies:**
- CSS Grid & Flexbox for responsive layouts
- CSS Custom Properties for theming
- CSS Print Media Queries for accurate printing
- HTML5 File API for image uploads
- HTML5 Drag & Drop API
- Canvas API (via html2canvas) for rendering
- jsPDF for PDF generation

**State Management:**
- Simple JavaScript object for application state
- Event-driven updates
- Real-time preview synchronization

### Browser APIs Used

- FileReader API (image upload)
- Drag and Drop API (photo upload)
- ContentEditable (text editing)
- Canvas API (via html2canvas)
- Print API (window.print)

## 🎨 Design Decisions

### Why These Features?

**Photo Positioning & Scaling:**
- Users often have photos in different aspect ratios
- Ability to crop and position within the postcard frame
- Professional framing without external editing software

**Text Overlay Options:**
- Flexibility for different photo backgrounds
- Text shadow helps with light/dark photo contrast
- Solid backgrounds ensure readability

**Standard Back Layout:**
- Follows USPS postcard regulations
- Familiar layout users expect
- Clear separation between message and address

**PDF vs. Direct Print:**
- PDF: Better for professional printing services
- Direct Print: Convenient for home printers
- Both options provided for flexibility

### Print Quality Considerations

**300 DPI Output:**
- Professional print quality standard
- Clear text and sharp images
- Suitable for commercial printing

**Exact Dimensions:**
- CSS inches for print media
- Prevents scaling issues
- Ensures USPS compliance

**Color Profiles:**
- RGB color space (standard for digital)
- Print-color-adjust: exact (preserves backgrounds)
- High-quality JPEG encoding

## 🐛 Troubleshooting

### Photo Won't Upload
- **Solution**: Ensure file is a valid image format (JPG, PNG, GIF, WebP)
- Check file size (very large files may take time to load)
- Try a different browser

### PDF Download Issues
- **Solution**: Ensure pop-ups are not blocked
- Check browser console for errors
- Try using Chrome or Firefox
- Disable browser extensions temporarily

### Print Size Incorrect
- **Solution**: In print dialog, set scale to 100% or "Actual Size"
- Ensure "Fit to page" is disabled
- Check printer settings for custom paper size
- Use borderless printing if available

### Text Overlay Not Showing
- **Solution**: Ensure "Add Text Overlay" checkbox is checked
- Try changing text color for contrast
- Add a solid background or shadow
- Type some text in the editable area

### Colors Look Different When Printed
- **Solution**: Enable "Print backgrounds" in browser print settings
- Use RGB color values for consistency
- Consider color calibration for professional prints
- Test print on plain paper first

## 📝 Tips & Best Practices

### Photo Selection
- Use high-resolution images (1800×1200px minimum)
- Landscape photos work best for landscape postcards
- Consider composition and focal points
- Test print quality before bulk printing

### Text Overlay
- Keep text concise and readable
- Use contrasting colors against photo
- Add background for better legibility
- Consider font sizes for older recipients

### Printing
- Use cardstock paper (65-110 lb / 176-300 gsm)
- Print on glossy or matte finish cardstock
- Test print on regular paper first
- Use high-quality printer settings
- Allow ink to dry completely

### Professional Printing
- Download as PDF for print shops
- Specify "4×6 postcards, no scaling"
- Request 100 lb cardstock or higher
- Consider UV coating for durability
- Order test prints before bulk orders

## 🔐 Privacy & Security

- **No Data Collection**: All processing happens in your browser
- **No Server Upload**: Images and data never leave your device
- **No Tracking**: No analytics or tracking scripts
- **Local Storage**: Application doesn't use cookies or local storage
- **Offline Capable**: Works without internet (after initial load)

## 🚀 Future Enhancements

Potential features for future versions:

- [ ] Multiple photo layouts (collage mode)
- [ ] Pre-designed templates library
- [ ] Custom background colors/patterns for front
- [ ] Image filters and effects
- [ ] Save/load postcard designs
- [ ] QR code integration
- [ ] Batch postcard creation
- [ ] Custom fonts via Google Fonts
- [ ] Image cropping tool
- [ ] Undo/redo functionality

## 📄 License

This project is provided as-is for personal and commercial use.

## 🤝 Contributing

This is a standalone application. Feel free to fork and customize for your needs.

## 📞 Support

For issues or questions, please refer to the troubleshooting section above.

---

**Created with ❤️ for postcard enthusiasts**

*Compatible with services like Postables, Shutterfly, and other postcard printing services*
