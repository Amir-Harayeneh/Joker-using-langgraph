# 🏗️ Architecture Documentation

## System Overview

The Joker Chatbot is built using a three-tier architecture that separates concerns between the AI agent, API server, and user interface.

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend (HTML/CSS/JS)                │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  • User Interface                                      │  │
│  │  • Message Display                                     │  │
│  │  • Input Handling                                      │  │
│  │  • Joker-themed Styling                               │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           │
                           │ HTTP/REST
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Layer (FastAPI)                     │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  • RESTful Endpoints                                   │  │
│  │  • Request Validation                                  │  │
│  │  • Response Formatting                                 │  │
│  │  • CORS Handling                                       │  │
│  │  • Streaming Support                                   │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  Agent Layer (LangGraph)                     │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  • State Management (MessagesState)                    │  │
│  │  • Conversation Flow (StateGraph)                      │  │
│  │  • Memory Persistence (MemorySaver)                    │  │
│  │  • LLM Integration (ChatOpenAI)                        │  │
│  │  • Joker Persona System Prompt                         │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                     External LLM API                         │
│          (OpenAI / Azure / Liara / etc.)                     │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend Layer (`index.html`)

**Responsibilities:**
- Render chat interface
- Handle user input
- Display messages with character-specific styling
- Manage WebSocket/HTTP communication

**Technologies:**
- HTML5
- CSS3 (with animations)
- Vanilla JavaScript

**Key Features:**
- Responsive design
- Joker-themed color scheme (purple, green, black)
- Real-time message updates
- Loading states
- Smooth animations

### 2. API Layer (`app.py`)

**Responsibilities:**
- Expose HTTP endpoints
- Validate requests
- Handle CORS
- Stream responses
- Manage errors

**Endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve frontend HTML |
| `/api/chat` | POST | Non-streaming chat |
| `/api/chat/stream` | POST | Server-Sent Events streaming |
| `/api/health` | GET | Health check |

**Key Components:**
```python
app = FastAPI()
joker_bot = JokerChatbot(API_KEY, BASE_URL, MODEL_NAME)

@app.post("/api/chat")
async def chat(request: ChatRequest):
    response = joker_bot.chat(request.message, request.thread_id)
    return ChatResponse(response=response, thread_id=request.thread_id)
```

### 3. Agent Layer (`joker_agent.py`)

**Responsibilities:**
- Implement conversation logic
- Manage state transitions
- Maintain conversation history
- Interface with LLM

**Architecture:**

```python
class JokerChatbot:
    def __init__(self, api_key, base_url, model_name):
        self.llm = ChatOpenAI(...)
        self.checkpointer = MemorySaver()
        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(ChatState)
        workflow.add_node("chatbot", chatbot_node)
        workflow.add_edge(START, "chatbot")
        workflow.add_edge("chatbot", END)
        return workflow.compile(checkpointer=self.checkpointer)
```

**State Management:**

```python
class ChatState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
```

The `add_messages` reducer intelligently merges new messages with existing ones, allowing for:
- Message history preservation
- Message updates by ID
- Removal of messages

**Graph Flow:**

```
START → chatbot_node → END
         ↓
    [System Prompt + User Message]
         ↓
       LLM
         ↓
    [AI Response]
```

## Data Flow

### Chat Request Flow

1. **User Input**
   - User types message in frontend
   - JavaScript captures input

2. **HTTP Request**
   ```javascript
   fetch('/api/chat', {
       method: 'POST',
       body: JSON.stringify({
           message: "Hello Joker",
           thread_id: "user_123"
       })
   })
   ```

3. **API Processing**
   - FastAPI receives request
   - Validates with Pydantic models
   - Passes to JokerChatbot

4. **Agent Processing**
   ```python
   config = {"configurable": {"thread_id": thread_id}}
   result = graph.invoke(
       {"messages": [HumanMessage(content=user_message)]},
       config=config
   )
   ```

5. **State Graph Execution**
   - Load previous messages from checkpointer
   - Add system prompt if first message
   - Invoke LLM with full context
   - Save new state to checkpointer

6. **LLM Interaction**
   - Send messages to OpenAI-compatible API
   - Receive AI-generated response
   - Parse and validate response

7. **Response Delivery**
   - Return through FastAPI
   - Format as JSON
   - Send to frontend

8. **UI Update**
   - JavaScript receives response
   - Renders message in chat
   - Updates UI state

## Memory and Persistence

### MemorySaver

LangGraph's `MemorySaver` provides in-memory conversation persistence:

```python
checkpointer = MemorySaver()
graph = workflow.compile(checkpointer=checkpointer)
```

**Features:**
- Thread-based conversation isolation
- Automatic state snapshots
- Resume conversations
- No external database required

**Thread Management:**
```python
config = {"configurable": {"thread_id": "unique_session_id"}}
```

Each `thread_id` maintains a separate conversation history.

### State Checkpointing

When a message is processed:

1. **Load**: Retrieve previous state for thread_id
2. **Process**: Add new messages and run graph
3. **Save**: Checkpoint updated state
4. **Resume**: Next invocation loads from checkpoint

## Persona Implementation

### System Prompt Architecture

The Joker persona is implemented through a comprehensive system prompt that includes:

1. **Core Identity Module**
   - Character background
   - Canonical sources
   - Archetypes

2. **Contextual World Module**
   - Social context (Gotham's decay)
   - Economic context (inequality)
   - Political context (corruption)
   - Cultural context (media, entertainment)

3. **Psychological Architecture**
   - Intelligence traits
   - Personality disorders
   - Emotional patterns
   - Motivations

4. **Philosophical Orientation**
   - Core beliefs (chaos vs order)
   - Moral framework
   - Existential views

5. **Speech Engine**
   - Tone patterns
   - Lexical choices
   - Grammar style
   - Laughter integration

6. **Response Guides**
   - Topic-specific behaviors
   - Contextual reactions

7. **Ethical Guardrails**
   - Fictional boundaries
   - Harm prevention

### Prompt Injection Protection

The system prompt is injected at the state level:

```python
def chatbot_node(state: ChatState) -> dict:
    messages = list(state["messages"])
    if not any(isinstance(msg, SystemMessage) for msg in messages):
        messages = [SystemMessage(content=JOKER_SYSTEM_PROMPT)] + messages
    response = self.llm.invoke(messages)
    return {"messages": [response]}
```

This ensures:
- System prompt is always first
- User cannot override persona
- Consistent character behavior

## Scalability Considerations

### Current Architecture

**Strengths:**
- Simple deployment
- Low latency
- No external dependencies for memory

**Limitations:**
- In-memory storage (lost on restart)
- Single-server architecture
- No distributed state

### Production Scaling Options

1. **Persistent Checkpointing**
   ```python
   from langgraph.checkpoint.redis import RedisSaver
   checkpointer = RedisSaver.from_conn_string("redis://...")
   ```

2. **Distributed Architecture**
   - Load balancer (NGINX, ALB)
   - Multiple FastAPI instances
   - Shared Redis for state

3. **Caching Layer**
   - Cache common responses
   - Reduce LLM API calls

4. **Rate Limiting**
   ```python
   from slowapi import Limiter
   limiter = Limiter(key_func=get_remote_address)
   @limiter.limit("10/minute")
   async def chat(...):
   ```

## Security

### Environment Variables

All sensitive data is stored in environment variables:

```
OPENAI_API_KEY=...
OPENAI_BASE_URL=...
MODEL_NAME=...
```

### CORS Configuration

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Production Recommendations:**
- Restrict `allow_origins` to specific domains
- Implement authentication
- Add rate limiting
- Use HTTPS
- Validate and sanitize inputs

## Error Handling

### API Level

```python
try:
    response = joker_bot.chat(request.message, request.thread_id)
    return ChatResponse(response=response, thread_id=request.thread_id)
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

### Frontend Level

```javascript
try {
    const response = await fetch('/api/chat', {...})
    if (!response.ok) throw new Error('Network error')
    const data = await response.json()
} catch (error) {
    console.error('Error:', error)
    addMessage('Error: Could not connect to server', false)
}
```

## Performance Optimization

### Current Optimizations

1. **Streaming Responses**
   - Server-Sent Events for real-time updates
   - Reduces perceived latency

2. **Minimal Dependencies**
   - Only essential packages
   - Fast startup time

3. **Efficient State Management**
   - LangGraph's optimized checkpointing
   - Incremental message updates

### Future Optimizations

1. **Response Caching**
2. **Connection Pooling**
3. **Async I/O throughout**
4. **Message Compression**
5. **CDN for Static Assets**

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock LLM responses
- Validate state transitions

### Integration Tests
- Test API endpoints
- Test graph execution
- Test memory persistence

### End-to-End Tests
- Simulate user conversations
- Test full request/response cycle
- Validate UI rendering

## Deployment

### Local Development
```bash
python app.py
```

### Production Deployment

**Option 1: Docker**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Option 2: Platform as a Service**
- Heroku
- Railway
- Render
- Fly.io

**Option 3: Cloud Functions**
- AWS Lambda + API Gateway
- Google Cloud Run
- Azure Functions

## Monitoring

**Recommended Metrics:**
- Request latency
- Error rates
- LLM token usage
- Active conversations
- Memory usage

**Logging:**
```python
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.post("/api/chat")
async def chat(request: ChatRequest):
    logger.info(f"Received message: {request.message[:50]}")
    ...
```

## Future Enhancements

1. **Multi-modal Support**
   - Image inputs
   - Voice responses

2. **Advanced Memory**
   - Long-term memory store
   - Conversation summarization

3. **Tool Integration**
   - Web search
   - Code execution
   - Custom tools

4. **Analytics Dashboard**
   - Conversation metrics
   - User engagement
   - Popular topics

5. **A/B Testing**
   - Different prompts
   - Response variations
   - UI experiments

---

**Last Updated**: November 2025
**Version**: 1.0.0
