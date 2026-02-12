# Text Limiter Demo - Matrix Style

A Matrix-themed interactive demonstration of text limiting functions for RE1016 Computing assignment.

## Features

- 🟢 Matrix rain background effect
- 📱 QR code for mobile access
- ⚡ Real-time character limiting (160 chars)
- 📝 Real-time word limiting (20 words)
- 💻 Code viewer with syntax highlighting
- 🎨 Fully themed with Matrix aesthetics

## Quick Deploy to Vercel

### Option 1: Deploy via Vercel CLI (Fastest)

1. Install Vercel CLI (if you haven't already):
```bash
npm install -g vercel
```

2. Navigate to this directory in your terminal:
```bash
cd "/Users/winstonyang/Desktop/NTU/Y1S2/RE1016 Computing/Tutorials/T3Q2"
```

3. Run the deploy command:
```bash
vercel
```

4. Follow the prompts:
   - Login to your Vercel account (or create one)
   - Confirm the project settings (just press Enter for defaults)
   - Your site will be deployed instantly!

### Option 2: Deploy via Vercel Dashboard (No CLI needed)

1. Push this folder to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. Go to [vercel.com](https://vercel.com)
3. Click "Add New Project"
4. Import your GitHub repository
5. Click "Deploy" (no configuration needed!)

### Option 3: Drag & Drop Deploy

1. Go to [vercel.com](https://vercel.com)
2. Drag and drop this entire folder onto the Vercel dashboard
3. Done! Your site is live!

## Local Development

To run locally:

```bash
# Using Python
python -m http.server 8000

# Then open http://localhost:8000 in your browser
```

## Project Structure

```
.
├── index.html      # Main application file
├── t3q2.py         # Original Python implementation
├── vercel.json     # Vercel configuration
├── package.json    # Project metadata
└── README.md       # This file
```

## Technologies Used

- Pure HTML/CSS/JavaScript (no build step required)
- Canvas API for Matrix rain effect
- QRCode.js for QR code generation
- Highlight.js for Python syntax highlighting
- Tailwind CSS for styling

## Notes

- The QR code automatically generates based on the deployed URL
- All dependencies are loaded via CDN (works offline too!)
- No server-side code required - fully static site
- Mobile responsive design

---

Made for RE1016 Computing Tutorial T3Q2
