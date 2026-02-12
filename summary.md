# Text Limiter Demo - Project Summary

## Overview
An interactive Matrix-themed web application demonstrating text limiting functions for RE1016 Computing Tutorial T3Q2. The project showcases Python string manipulation through a visually engaging cyberpunk interface with real-time processing.

---

## Core Python Functions (t3q2.py)

### 1. `limit_by_characters(message, limit=160)`
**Location:** t3q2.py:3-19

Truncates text to maximum character count.

**Features:**
- Default limit: 160 characters (SMS length)
- Input validation: null checks, type checking, negative limit handling
- Returns first N characters using slice notation: `message[:limit]`

**Example:**
```python
limit_by_characters("Hello World!", 5)  # Returns: "Hello"
```

### 2. `limit_by_words(message, limit=20)`
**Location:** t3q2.py:26-49

Limits text to maximum word count.

**Features:**
- Default limit: 20 words
- Uses regex `r"\b\w+\b"` to extract words (alphanumeric sequences)
- Preserves original message if under limit
- Returns space-joined words if over limit

**Example:**
```python
limit_by_words("The quick brown fox", 2)  # Returns: "The quick"
```

**Regex Breakdown:**
- `\b` = word boundary
- `\w+` = one or more word characters (letters, digits, underscore)
- Pattern matches complete words only

---

## Front-End Architecture

### Design System

**Theme:** Matrix/Cyberpunk Aesthetic
- **Primary Colors:** Neon green (#00ff00) on black (#000)
- **Alert Mode:** Neon red (#ff0000) when limits exceeded
- **Typography:** 'Share Tech Mono' monospace font
- **Effects:** Glitch animations, blinking cursors, glowing borders

### Visual Components

#### 1. Matrix Rain Background
**Location:** index.html:407-443

Animated canvas displaying falling characters.

**Technical Details:**
- HTML5 Canvas API
- Japanese katakana characters (Unicode 0x30A0+)
- 35ms refresh interval (~28 FPS)
- Color adapts to alert mode
- Responsive to window resizing

#### 2. Alert Mode System
**Location:** index.html:28-52, 475-490

Dynamic theme switcher triggered when limits exceeded.

**Activation Conditions:**
- Character count > 160 OR
- Word count > 20

**Visual Changes:**
- Green → Red color scheme
- Background flash animation (0.5s interval)
- Text opacity pulsing
- All UI elements update simultaneously

#### 3. Interactive UI Elements

**Input Section:**
- Multi-line textarea with Matrix styling
- Real-time character/word counting
- Dual output displays showing limited text

**QR Code Generator:**
- Auto-generates from current URL
- 200×200px, black/white
- Enables mobile device access

**Code Modal:**
- Overlay with syntax highlighting (Highlight.js)
- Python source code display
- Animated close button
- Click-outside-to-close

### Layout Structure

**Responsive Design:**
- Tailwind CSS utility classes
- Max-width: 4xl container (56rem)
- Mobile-first approach
- Adaptive padding: 2rem → 1rem (mobile)
- Two-column grid (stacks on small screens)

---

## JavaScript Implementation

### Real-Time Processing
**Location:** index.html:455-508

JavaScript mirrors Python functions for browser execution.

```javascript
function limitByCharacters(message, limit = 160) {
    return message.slice(0, limit);
}

function limitByWords(message, limit = 20) {
    const words = message.match(/\b\w+\b/g) || [];
    if (words.length <= limit) return message;
    return words.slice(0, limit).join(" ");
}
```

### Event Handling

**Input Listener:**
1. Captures textarea input events
2. Processes both character and word limits simultaneously
3. Updates output displays in real-time
4. Checks thresholds for alert mode activation

**Alert Mode Logic:**
```javascript
if (chars > 160 || words > 20) {
    document.body.classList.add('alert-mode');
    isAlertMode = true;
} else {
    document.body.classList.remove('alert-mode');
    isAlertMode = false;
}
```

---

## Technical Stack

### Dependencies (CDN)
- **Tailwind CSS:** Utility-first styling framework
- **Highlight.js:** Syntax highlighting (Atom One Dark theme)
- **QRCode.js:** QR code generation

### Deployment
- **Platform:** Vercel-ready (vercel.json configured)
- **Type:** Fully static site
- **Build:** No build process required
- **Local Dev:** Python HTTP server (`python -m http.server 8000`)

### Browser Technologies
- HTML5 Canvas API
- CSS3 Animations & Transitions
- Vanilla JavaScript (ES6+)
- Regular Expressions

---

## Key Features

### Educational
- ✅ Embeds source code within demo
- ✅ Side-by-side Python/JavaScript comparison
- ✅ Visual demonstration of text processing concepts
- ✅ Real-time feedback for learning

### User Experience
- ✅ Mobile-responsive design
- ✅ QR code for cross-device access
- ✅ Immersive Matrix aesthetic
- ✅ Visual alerts for limit violations
- ✅ No page reloads required

### Technical
- ✅ Pure frontend (no server required)
- ✅ Works offline after initial load
- ✅ Efficient canvas rendering
- ✅ Input validation on both frontend/backend

---

## File Structure

```
T3Q2/
├── index.html      # Main application (HTML/CSS/JS)
├── t3q2.py         # Python implementation
├── vercel.json     # Deployment configuration
├── package.json    # Project metadata
├── README.md       # Documentation
└── summary.md      # This file
```

---

## How It Works

### User Flow
1. User enters text in textarea
2. Input triggers event listener
3. JavaScript processes text through both limiters
4. Displays are updated with limited versions
5. Counters show current vs. maximum values
6. Alert mode activates if thresholds exceeded
7. User can view Python source via modal

### Data Flow
```
User Input (textarea)
    ↓
Event Listener
    ↓
├─→ limitByCharacters() → Character Output Display
└─→ limitByWords() → Word Output Display
    ↓
Threshold Check
    ↓
Alert Mode Toggle (if needed)
```

---

## Design Patterns

### Progressive Enhancement
- Core functionality works without JavaScript
- Enhanced experience with animations/effects
- Graceful degradation for older browsers

### Responsive Architecture
- Mobile-first CSS approach
- Touch-friendly button sizes
- Adaptive layouts for all screen sizes

### Performance Optimization
- Targeted DOM updates (no full re-renders)
- Efficient canvas animation frame rate
- Minimal CSS reflows/repaints

---

## Learning Objectives Demonstrated

1. **String Manipulation:** Character and word-based slicing
2. **Regular Expressions:** Word boundary detection
3. **Input Validation:** Type checking, error handling
4. **Frontend/Backend Parity:** Equivalent logic in Python/JavaScript
5. **User Interface Design:** Responsive, accessible, visually engaging
6. **Real-time Processing:** Event-driven programming
7. **Canvas Animation:** Graphics programming fundamentals

---

## Use Cases

- **SMS Character Limiting:** 160-character constraint
- **Twitter-style Word Limits:** Short-form content
- **Form Validation:** Real-time user feedback
- **Educational Demos:** Teaching text processing concepts
- **Accessibility:** Preventing overwhelming content length

---

## Browser Compatibility

**Minimum Requirements:**
- ES6+ JavaScript support
- CSS3 animations
- Canvas API
- Modern regex engine

**Tested Browsers:**
- Chrome/Edge (Chromium)
- Firefox
- Safari
- Mobile browsers (iOS/Android)

---

**Project Type:** Educational Web Application
**Course:** RE1016 Computing
**Assignment:** Tutorial T3Q2
**License:** MIT
