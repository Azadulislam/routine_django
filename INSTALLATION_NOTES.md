# Installation Notes for PDF Processing

## Poppler-Utils Requirement

The routine upload feature supports PDF files for routine extraction. However, PDF processing requires **poppler-utils** to be installed on your system.

### Installation Instructions

#### Windows
1. Download from: https://github.com/oschwartz10612/poppler-windows/releases/
2. Extract to a folder (e.g., `C:\poppler`)
3. Add to system PATH or use Chocolatey:
   ```bash
   choco install poppler
   ```

#### macOS
```bash
brew install poppler
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get install poppler-utils
```

#### Linux (Fedora/RHEL)
```bash
sudo dnf install poppler-utils
```

### Verification
Test if poppler is installed correctly:
```bash
pdftoimage -version
```

### Workaround (Without Poppler)
If you cannot install poppler, use **JPG or PNG images** instead of PDFs for routine extraction. The system will work identically for image files.

## Dependencies Summary

### Required (for all features)
- Python 3.10+
- Django 5.2.6
- djangorestframework 3.16.1
- opencv-python 4.8.1.78
- numpy 1.24.3
- pytesseract
- pdf2image 1.17.1

### System Dependencies
- Tesseract-OCR (for text extraction)
- Poppler-utils (for PDF conversion, optional for JPG/PNG support)

### Optional
- pdf2image (only if processing PDFs)

## Testing

### Test Image Upload
```bash
curl -X POST \
  -F "file=@path/to/routine.jpg" \
  http://localhost:8000/api/routine/upload/
```

### Test PDF Upload
```bash
curl -X POST \
  -F "file=@path/to/routine.pdf" \
  http://localhost:8000/api/routine/upload/
```

## Troubleshooting

### Error: "Unable to get page count. Is poppler installed and in PATH?"
**Solution:** Install poppler-utils (see instructions above)

### Error: "pytesseract.TesseractNotFoundError"
**Solution:** Install Tesseract-OCR from https://github.com/UB-Mannheim/tesseract/wiki

### Error: "pdf2image library not installed"
**Solution:** 
```bash
pip install pdf2image
```

### PDF processing very slow
**Workaround:** Convert PDF to JPG/PNG and upload image instead
