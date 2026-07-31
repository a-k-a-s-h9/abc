# Azure OpenAI Setup Guide

Complete guide to using Azure OpenAI (including GPT-5) as your LLM provider.

---

## 📋 Overview

Azure OpenAI lets you use OpenAI models (like GPT-5, GPT-4) hosted on Microsoft Azure infrastructure.

**Benefits:**
- ✅ Access to latest OpenAI models (GPT-5, GPT-4, etc.)
- ✅ Enterprise security & compliance
- ✅ Virtual network support
- ✅ BYOK (Bring Your Own Key) encryption
- ✅ Same API as OpenAI

---

## 🔑 Step 1: Get Azure OpenAI Credentials

### From Azure Portal:

1. **Go to Azure Portal**
   - https://portal.azure.com

2. **Find your Azure OpenAI Resource**
   - Search for "Azure OpenAI"
   - Or find your existing resource

3. **Get the API Key**
   - Click on your resource
   - Left sidebar: "Keys and Endpoint"
   - Copy **Key 1** or **Key 2**
   - This becomes: `AZURE_API_KEY=xxx`

4. **Get the Endpoint**
   - Same page: "Keys and Endpoint"
   - Copy the "Endpoint" URL
   - Should look like: `https://your-resource.openai.azure.com/`
   - This becomes: `AZURE_ENDPOINT=https://your-resource.openai.azure.com/`

5. **Get the Deployment Name**
   - Left sidebar: "Model deployments"
   - Find your model deployment (e.g., "gpt-5", "gpt-4-turbo")
   - Copy the deployment name
   - This becomes: `AZURE_DEPLOYMENT_NAME=gpt-5`

6. **API Version** (already configured)
   - Usually: `2024-02-15-preview`
   - Already in `.env` file

---

## 📝 Step 2: Update .env File

Copy and paste your Azure credentials:

```env
# LLM Provider Settings
LLM_PROVIDER=azure

# Azure OpenAI Settings
AZURE_API_KEY=sk-...-abc123...
AZURE_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_DEPLOYMENT_NAME=gpt-5
AZURE_API_VERSION=2024-02-15-preview

# Keep embeddings with OpenAI
OPENAI_API_KEY=your-openai-api-key-here
EMBEDDING_MODEL=text-embedding-3-large
```

**Important:**
- `LLM_PROVIDER=azure` switches to Azure
- `OPENAI_API_KEY` still needed for embeddings
- All other settings remain the same

---

## 🧪 Step 3: Test the Setup

### Test 1: Verify Configuration

```bash
cd backend
python -c "
from config import settings
print(f'LLM Provider: {settings.LLM_PROVIDER}')
print(f'Azure Endpoint: {settings.AZURE_ENDPOINT}')
print(f'Deployment: {settings.AZURE_DEPLOYMENT_NAME}')
print(f'API Version: {settings.AZURE_API_VERSION}')
"
```

Expected output:
```
LLM Provider: azure
Azure Endpoint: https://your-resource.openai.azure.com/
Deployment: gpt-5
API Version: 2024-02-15-preview
```

### Test 2: Run Full System

```bash
cd backend
python main.py
```

Expected output:
```
✓ Successfully ingested X document chunks
✓ Testing retrieval...
✓ All Tests Complete!
```

### Test 3: Test Agent API

```bash
python agent.py
```

Then in another terminal:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the eligibility criteria for a personal loan?",
    "user_role": "relationship_manager",
    "loan_type": "personal"
  }'
```

Expected: JSON response with answer and citations

---

## 🔄 Switching Between Providers

### From OpenAI to Azure:

```env
# Before
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxx

# After
LLM_PROVIDER=azure
AZURE_API_KEY=xxx
AZURE_ENDPOINT=https://...
AZURE_DEPLOYMENT_NAME=gpt-5
```

Restart the server - done! ✅

### Back to OpenAI:

```env
LLM_PROVIDER=openai
```

---

## 📊 Configuration Reference

| Setting | Required | Example | Notes |
|---------|----------|---------|-------|
| `LLM_PROVIDER` | ✅ | `azure` | Must be exactly "azure" |
| `AZURE_API_KEY` | ✅ | `...` | From Azure Portal Keys section |
| `AZURE_ENDPOINT` | ✅ | `https://your-resource.openai.azure.com/` | Must end with `/` |
| `AZURE_DEPLOYMENT_NAME` | ✅ | `gpt-5` or `gpt-4-turbo` | Your model deployment name |
| `AZURE_API_VERSION` | ✅ | `2024-02-15-preview` | API version for Azure OpenAI |

---

## ❓ Troubleshooting

### Error: "Invalid API Key"

**Cause:** Wrong API key or expired

**Fix:**
1. Go to Azure Portal
2. Copy fresh API key
3. Update `.env`
4. Restart server

---

### Error: "Endpoint not found"

**Cause:** Wrong endpoint URL or doesn't include trailing slash

**Fix:**
1. Verify endpoint format: `https://your-resource.openai.azure.com/`
2. Must have `/` at the end
3. Check spelling of resource name

---

### Error: "Deployment not found"

**Cause:** Wrong deployment name

**Fix:**
1. Go to Azure Portal
2. Click "Model deployments"
3. Copy exact deployment name
4. Make sure it's deployed (status = "Succeeded")

---

### Error: "Authentication failed"

**Cause:** Missing API key or wrong provider setting

**Fix:**
```bash
# Verify settings
grep "LLM_PROVIDER\|AZURE_API_KEY" .env

# Should show:
# LLM_PROVIDER=azure
# AZURE_API_KEY=your-key-here
```

---

### Error: "Connection refused"

**Cause:** Invalid endpoint URL

**Fix:**
1. Test endpoint URL directly:
```bash
curl https://your-resource.openai.azure.com/
```

2. Should get response (not "connection refused")

---

## 🎯 Common Questions

### Q: Do I need separate keys for Azure and OpenAI?

**A:** Yes!
- `AZURE_API_KEY` = for Azure OpenAI (LLM)
- `OPENAI_API_KEY` = for OpenAI embeddings

The system uses both.

---

### Q: Can I use GPT-5 on Azure?

**A:** Yes, if it's available in your Azure region.

Check Azure Portal:
1. Go to Model deployments
2. Look for available models
3. Deploy GPT-5 if available

---

### Q: What if GPT-5 isn't available?

**A:** Use GPT-4 or GPT-4-Turbo:

```env
AZURE_DEPLOYMENT_NAME=gpt-4-turbo
```

Performance will be nearly identical.

---

### Q: Does Azure OpenAI cost more?

**A:** Usually similar to OpenAI.

Pricing depends on:
- Model (GPT-4 vs GPT-5)
- Tokens (input + output)
- Commitment discounts available

Check Azure Pricing Calculator.

---

### Q: Can I keep OpenAI for embeddings?

**A:** Yes! Current setup:
- LLM (Chat/Reasoning): Azure OpenAI
- Embeddings: OpenAI API

This is recommended for production.

---

### Q: How do I switch back to OpenAI?

**A:** Change one setting:

```env
LLM_PROVIDER=openai
```

Restart server. Done!

---

## 📚 Code Details

### How Agent.py Uses Azure

```python
# In agent.py __init__()

if settings.LLM_PROVIDER == "azure":
    self.llm = AzureChatOpenAI(
        deployment_name=settings.AZURE_DEPLOYMENT_NAME,
        api_version=settings.AZURE_API_VERSION,
        azure_endpoint=settings.AZURE_ENDPOINT,
        api_key=settings.AZURE_API_KEY,
        temperature=settings.OPENAI_TEMPERATURE
    )
else:
    self.llm = ChatOpenAI(
        model_name=settings.OPENAI_MODEL,
        temperature=settings.OPENAI_TEMPERATURE,
        openai_api_key=settings.OPENAI_API_KEY
    )
```

---

### Configuration in config.py

```python
# LLM Settings
LLM_PROVIDER: str = "openai"  # Can be: openai, azure, bedrock, vertex
AZURE_API_KEY: Optional[str] = None
AZURE_ENDPOINT: Optional[str] = None
AZURE_DEPLOYMENT_NAME: Optional[str] = None
AZURE_API_VERSION: str = "2024-02-15-preview"
```

---

## ✅ Verification Checklist

Before going to production:

- [ ] Azure API key is set in `.env`
- [ ] Azure endpoint is correct (includes trailing `/`)
- [ ] Deployment name matches Azure Portal
- [ ] `LLM_PROVIDER=azure` in `.env`
- [ ] `OPENAI_API_KEY` still set for embeddings
- [ ] Ran `python main.py` successfully
- [ ] API tests passed (`/query` endpoint works)
- [ ] Responses include citations
- [ ] No API errors in logs

---

## 🚀 Production Deployment

### For Azure Container Instances:

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .

# Set to azure in environment
ENV LLM_PROVIDER=azure

CMD ["python", "agent.py"]
```

### Environment Variables:

Set in Azure Container Instances:
- `AZURE_API_KEY`
- `AZURE_ENDPOINT`
- `AZURE_DEPLOYMENT_NAME`
- `OPENAI_API_KEY`

---

## 📞 Support

### Common Issues Links:

1. [Azure OpenAI Docs](https://learn.microsoft.com/en-us/azure/ai-services/openai/reference)
2. [LangChain Azure OpenAI](https://python.langchain.com/docs/integrations/llms/azure_openai)
3. [Azure Portal](https://portal.azure.com)

---

## Summary

**To use Azure OpenAI:**

1. ✅ Get credentials from Azure Portal
2. ✅ Update `.env` with `LLM_PROVIDER=azure` and Azure keys
3. ✅ Run `python main.py` to test
4. ✅ Start `python agent.py` to launch API
5. ✅ Your system now uses Azure OpenAI! 🎉

**Key Points:**
- Azure for LLM (chat/reasoning)
- OpenAI for embeddings
- Switch providers by changing `LLM_PROVIDER`
- All other code stays the same
