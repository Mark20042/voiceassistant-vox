# Voice Assistant - VOX

A modern, AI-powered voice assistant with a beautiful web interface. This project combines a Python FastAPI backend for AI processing with a React + Three.js frontend for an immersive user experience.

## 🚀 Features

- Real-time voice interaction with AI
- Beautiful 3D animated UI with dark/light mode
- Speech recognition and text-to-speech
- WebSocket-based communication
- Document processing (PDF, DOCX, Excel)
- Modern, responsive design

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Node.js 16+** and **npm** - [Download here](https://nodejs.org/)
- **Git** - [Download here](https://git-scm.com/)

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd voiceassistant
```

### 2. Backend Setup (Python)

#### Create Virtual Environment

Navigate to the project root and create a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

> **Note**: You should see `(venv)` in your terminal prompt when the virtual environment is activated.

#### Install Backend Dependencies

```bash
# Navigate to backend directory
cd backend

# Install required packages
pip install -r requirements.txt

# Return to project root
cd ..
```

#### Special Setup for PyAudio (Windows)

If you encounter errors installing `pyaudio`, you may need to install it separately:

```bash
# Download the appropriate wheel file from:
# https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

# Install using pip (replace with your downloaded file):
pip install PyAudio-0.2.11-cp311-cp311-win_amd64.whl
```

### 3. Frontend Setup (React + Vite)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Return to project root
cd ..
```

## 🚀 Running the Application

### Option 1: Using the Batch Script (Windows)

The easiest way to run the entire system:

```bash
# Make sure you're in the project root
run_system.bat
```

This will start both the backend and frontend servers automatically.

### Option 2: Manual Start

#### Start Backend Server

```bash
# Activate virtual environment
venv\Scripts\activate

# Run the FastAPI server
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`

#### Start Frontend Development Server

In a new terminal:

```bash
# Navigate to frontend
cd frontend

# Start Vite dev server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📦 Building for Production

### Backend Production

```bash
# Activate virtual environment
venv\Scripts\activate

# Run with production settings
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend Production

```bash
cd frontend

# Build optimized production bundle
npm run build

# Preview production build
npm run preview
```

The production files will be in `frontend/dist/`

## 🌐 Deployment

### Backend Deployment Options

- **Heroku**: Use `Procfile` with `web: uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
- **Railway**: Connect your GitHub repo and set build command
- **AWS EC2**: Install dependencies and run with systemd
- **Docker**: Create a Dockerfile for containerized deployment

### Frontend Deployment Options

- **Vercel**: Connect GitHub repo, set build command to `npm run build`, output directory to `dist`
- **Netlify**: Same as Vercel, drag-and-drop the `dist` folder
- **GitHub Pages**: Use `gh-pages` package
- **AWS S3 + CloudFront**: Upload `dist` folder to S3 bucket

### Environment Variables

Create a `.env` file in the backend directory for sensitive configuration:

```env
# API Keys (if needed)
AI_API_KEY=your_api_key_here
PORT=8000
```

## 🔧 Troubleshooting

### Virtual Environment Issues

**Q: "venv\Scripts\activate" not recognized**
```bash
# Try using PowerShell instead of CMD
# Or use: venv\Scripts\activate.bat
```

**Q: Virtual environment activation fails due to execution policy**
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### PyAudio Installation Issues

If you get errors with PyAudio:
1. Download the wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
2. Install with: `pip install <downloaded-wheel-file.whl>`

### Frontend Issues

**Q: npm install fails**
```bash
# Clear npm cache
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Port Already in Use

**Backend (Port 8000):**
```bash
# Windows - Find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Frontend (Port 5173):**
```bash
# Change port in vite.config.js or kill the process
```

## 📁 Project Structure

```
voiceassistant/
├── backend/              # Python FastAPI backend
│   ├── ai_service.py    # AI processing logic
│   ├── main.py          # FastAPI application
│   └── requirements.txt # Python dependencies
├── frontend/            # React + Vite frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   └── main.jsx    # Entry point
│   ├── package.json    # NPM dependencies
│   └── vite.config.js  # Vite configuration
├── venv/               # Python virtual environment (not in git)
├── run_system.bat      # Windows startup script
└── README.md          # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 💬 Support

For issues and questions, please open an issue on GitHub.

---

**Made with ❤️ using Python, React, and Three.js**
