# 🃏 Joker Chatbot using LangGraph

A psychologically accurate chatbot simulation of the Joker character from DC Comics, built with LangGraph and FastAPI.

![Joker Banner](https://img.shields.io/badge/Joker-Why%20So%20Serious%3F-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-1.0+-green?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-teal?style=for-the-badge&logo=fastapi)

## 📖 Overview

This project implements a conversational AI agent that embodies the Joker persona from DC Comics canonical sources including *The Killing Joke*, *The Dark Knight*, and *Joker (2019)*. The chatbot maintains psychological consistency and philosophical depth while engaging users in dialogue.

## ✨ Features

- **🎭 Canonical Character Simulation**: Grounded in DC Comics sources and psychological interpretations
- **🧠 Conversation Memory**: Maintains context across chat sessions using LangGraph's checkpointing
- **⚡ Real-time Responses**: Fast API with streaming support
- **🎨 Thematic UI**: Dark purple and green interface inspired by the Joker
- **🔒 Secure**: No hardcoded API keys, uses environment variables

## 🏗️ Architecture

The project consists of three main components:

1. **Backend (LangGraph Agent)**: `joker_agent.py`
   - Implements state management with `MessagesState`
   - Uses `MemorySaver` for conversation persistence
   - Contains comprehensive Joker persona system prompt

2. **API Server (FastAPI)**: `app.py`
   - RESTful endpoints for chat interactions
   - Streaming support for real-time responses
   - CORS-enabled for frontend integration

3. **Frontend (HTML/CSS/JS)**: `index.html`
   - Responsive single-page application
   - Real-time chat interface
   - Joker-themed styling with animations

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- OpenAI-compatible API access

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/joker-using-langgraph.git
cd joker-using-langgraph
```

2. **Create virtual environment** (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your API credentials
# OPENAI_API_KEY=your_api_key_here
# OPENAI_BASE_URL=https://api.openai.com/v1
# MODEL_NAME=gpt-4o-mini
```

### Running the Application

```bash
python app.py
```

The server will start on `http://localhost:8000`

Open your browser and navigate to the URL to start chatting with the Joker!

## 📁 Project Structure

```
joker/
├── app.py                 # FastAPI server
├── joker_agent.py         # LangGraph agent implementation
├── index.html             # Frontend UI
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── ARCHITECTURE.md       # Detailed architecture documentation
└── LICENSE               # MIT License
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your API key | Required |
| `OPENAI_BASE_URL` | API endpoint URL | `https://api.openai.com/v1` |
| `MODEL_NAME` | Model to use | `gpt-4o-mini` |
| `PORT` | Server port | `8000` |

### Supported API Providers

This chatbot works with any OpenAI-compatible API:
- OpenAI
- Azure OpenAI
- Liara AI
- Together AI
- Groq
- Any other OpenAI-compatible endpoint

## 📚 API Endpoints

### `POST /api/chat`
Send a message and receive a response

**Request:**
```json
{
  "message": "Hello Joker!",
  "thread_id": "user_session_123"
}
```

**Response:**
```json
{
  "response": "Ah, hello there... *chuckles* Why so formal?",
  "thread_id": "user_session_123"
}
```

### `POST /api/chat/stream`
Stream responses in real-time using Server-Sent Events

### `GET /api/health`
Health check endpoint

## 🎭 The Joker Persona

The chatbot's persona is based on:

- **Canonical Sources**: DC Comics, The Killing Joke, The Dark Knight, Joker (2019)
- **Psychological Traits**: Genius strategist, chaotic philosopher, social critic
- **Speech Patterns**: Whimsical, mocking, unpredictable with dark humor
- **Philosophy**: Chaos as truth, order as illusion, comedy as rebellion

The system prompt ensures:
- Psychological consistency
- Sociological grounding
- Ethical guardrails (fictional simulation only)
- No promotion of real-world harm

## 🛠️ Development

### Running in Development Mode

```bash
uvicorn app:app --reload --port 8000
```

### Testing

```bash
# Test the chatbot logic
python joker_agent.py

# Check API health
curl http://localhost:8000/api/health
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This is a fictional character simulation for educational and entertainment purposes. The Joker character and related elements are trademarks of DC Comics. This project is not affiliated with or endorsed by DC Comics.

## 🙏 Acknowledgments

- **LangGraph** - For the agent orchestration framework
- **FastAPI** - For the modern web framework
- **LangChain** - For LLM integration tools
- **DC Comics** - For the Joker character
- **Alan Moore** - For *The Killing Joke*
- **Christopher Nolan** - For *The Dark Knight*
- **Todd Phillips** - For *Joker (2019)*

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**"Why so serious? Let's put a smile on that face!"** 🃏
