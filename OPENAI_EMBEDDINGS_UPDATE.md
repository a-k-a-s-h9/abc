# ✅ Updated to OpenAI Embeddings

## What Changed

Switched from **HuggingFace local embeddings** to **OpenAI embeddings API**.

### Why?
- System restrictions prevent using local HuggingFace models
- OpenAI embeddings are available and work well with GPT-4

### What's Different?

| Aspect | Before | Now |
|--------|--------|-----|
| Embedding Model | sentence-transformers (local) | OpenAI text-embedding-3 (API) |
| Dimension | 384 | 1536 (large) or 384 (small) |
| Cost | Free (local) | ~$0.02 per million tokens |
| Speed | Slower (local) | Faster (API) |
| Dependencies | HuggingFaceEmbeddings | OpenAIEmbeddings (already in requirements.txt) |

---

## Files Updated

✅ **config.py**
```python
EMBEDDING_MODEL = "text-embedding-3-large"  # Changed from HuggingFace model
EMBEDDING_DIMENSION = 1536  # Changed from 384
```

✅ **ingest.py**
```python
from langchain_openai import OpenAIEmbeddings  # Changed import
self.embeddings = OpenAIEmbeddings(
    model=settings.EMBEDDING_MODEL,
    api_key=settings.OPENAI_API_KEY
)
```

✅ **retriever.py**
```python
from langchain_openai import OpenAIEmbeddings  # Changed import
self.embeddings = OpenAIEmbeddings(
    model=settings.EMBEDDING_MODEL,
    api_key=settings.OPENAI_API_KEY
)
```

✅ **.env.example**
- Updated to show OpenAI embeddings configuration
- Added comments about model options

---

## How to Use

### 1. Set Your API Key

Edit `.env` file:
```env
OPENAI_API_KEY=sk-your-actual-api-key-here
EMBEDDING_MODEL=text-embedding-3-large
```

### 2. Choose Embedding Model

In `.env`:
```env
# Option 1: Larger embeddings (better quality)
EMBEDDING_MODEL=text-embedding-3-large
# Cost: ~$0.02 per 1M tokens

# Option 2: Smaller embeddings (faster, cheaper)
EMBEDDING_MODEL=text-embedding-3-small
# Cost: ~$0.02 per 1M tokens
```

### 3. Run Setup (First Time Only)

```bash
cd backend
python main.py
```

This will:
- Use OpenAI API to embed your documents
- Create vector store with OpenAI embeddings
- Test the retrieval system

### 4. Start the Server

```bash
python agent.py
```

---

## Embedding Model Options

### text-embedding-3-large (Recommended)
- **Dimension:** 1536
- **Quality:** Excellent (state-of-the-art)
- **Cost:** ~$0.02 per 1M tokens
- **Use for:** Production systems, high accuracy needed

### text-embedding-3-small
- **Dimension:** 384
- **Quality:** Good
- **Cost:** ~$0.02 per 1M tokens (same as large)
- **Use for:** Cost optimization (same price!), testing

**Recommendation:** Use `text-embedding-3-large` - same price as small but better quality.

---

## Cost Estimation

### Embedding Costs
- First ingestion (~500 chunks): ~$0.01-0.02
- Per query (search only): ~$0.00001 (negligible)
- Per month (1000 queries): ~$0.01

### LLM Costs (GPT-4)
- Much higher than embeddings
- Budget accordingly in `.env`

---

## Verification

After updating, verify everything works:

```bash
cd backend

# 1. Test ingestion
python main.py
# Should show: ✓ Loaded embeddings from OpenAI
#              ✓ Created ~500 chunks
#              ✓ Stored in vector store

# 2. Start API
python agent.py
# Should show: ✓ Agent initialized with OpenAI embeddings
#              ✓ FastAPI server running

# 3. Test query
curl -X GET "http://localhost:8000/health"
# Should return: {"status": "healthy", "agent_initialized": true}
```

---

## Troubleshooting

### Error: "API key not found"
```bash
# Check .env file
cat .env | grep OPENAI_API_KEY

# If missing:
cp .env.example .env
# Edit .env and add your key
```

### Error: "Invalid API key"
```bash
# Verify your API key is correct
# It should start with "sk-"
# Check at: https://platform.openai.com/api-keys
```

### Error: "Rate limit exceeded"
```bash
# Wait a minute and retry
# Or upgrade your OpenAI account
```

### Slow embedding generation
```bash
# Normal - OpenAI API may take a few seconds per batch
# First run will be slower due to network latency
```

---

## Next Steps

1. ✅ Update embeddings to OpenAI (DONE)
2. Test the system with `python main.py`
3. Create Streamlit frontend
4. Add monitoring/logging
5. Deploy to cloud

---

## Reference

**OpenAI Embeddings Documentation:**
https://platform.openai.com/docs/guides/embeddings

**LangChain OpenAI Integration:**
https://python.langchain.com/docs/integrations/providers/openai/

**Embedding Model Comparison:**
https://platform.openai.com/docs/guides/embeddings/what-are-embeddings
