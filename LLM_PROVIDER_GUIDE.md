# LLM Provider Settings - Complete Guide

## What is an LLM Provider?

An **LLM Provider** is a company or service that gives you access to Large Language Models (AI models that generate text).

Think of it like this:
```
Your App → "Give me an answer to this question" → LLM Provider
         ↓
    LLM Provider processes your request using AI
         ↓
    "Here's the answer..." ← Returns response
```

---

## Three LLM Providers Available

Your system can use ANY of these providers - just change the configuration!

### 1️⃣ OpenAI (Currently Configured)

**What it is:**
- Creator of ChatGPT
- State-of-the-art models
- Most popular for production

**Available Models:**
- `gpt-4-turbo-preview` - Most capable, latest reasoning
- `gpt-4` - Stable, powerful
- `gpt-3.5-turbo` - Faster, cheaper

**Configuration:**
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_TEMPERATURE=0.7
```

**Cost Estimate:**
- GPT-4: ~$0.03-0.06 per query (depends on query length)
- GPT-3.5: ~$0.001 per query (cheaper)

**Best For:**
- High accuracy needed
- Complex reasoning
- Production systems

**Get Started:**
1. Go to https://platform.openai.com/api-keys
2. Create API key
3. Add to .env: `OPENAI_API_KEY=sk-...`

---

### 2️⃣ AWS Bedrock

**What it is:**
- Amazon's AI model hosting service
- Access to multiple models: Claude, Llama, etc.
- Good for AWS users

**Available Models:**
- `anthropic.claude-3-sonnet-20240229-v1:0` - Fast, balanced
- `anthropic.claude-3-opus-20240229-v1:0` - Most capable
- `meta.llama2-70b-chat-v1` - Llama model

**Configuration:**
```env
LLM_PROVIDER=bedrock
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
OPENAI_TEMPERATURE=0.7
```

**Cost Estimate:**
- Claude 3: ~$0.003-0.015 per query (cheaper than GPT-4)
- Llama 2: Even cheaper

**Best For:**
- AWS users
- Cost optimization
- Already using AWS infrastructure

**Get Started:**
1. Set up AWS account
2. Enable Bedrock service
3. Add AWS credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
4. Update .env with AWS settings

---

### 3️⃣ Google Vertex AI

**What it is:**
- Google's enterprise AI platform
- Access to Gemini and other models
- Best for Google Cloud users

**Available Models:**
- `gemini-pro` - Latest Google model
- `gemini-1.5-pro` - Newest (if available)
- `text-bison` - Older model

**Configuration:**
```env
LLM_PROVIDER=vertex
GOOGLE_PROJECT_ID=your-gcp-project-id
VERTEX_LOCATION=us-central1
VERTEX_MODEL=gemini-pro
```

**Cost Estimate:**
- Gemini: ~$0.005-0.015 per query (competitive)

**Best For:**
- Google Cloud users
- Already using GCP infrastructure
- Multi-modal needs (Gemini can handle images)

**Get Started:**
1. Set up Google Cloud project
2. Enable Vertex AI API
3. Create service account and download credentials
4. Update .env with project ID

---

## How LLM Providers Work in Your System

```
┌─────────────────────────────────────────────┐
│  User asks a question                       │
└────────────┬────────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────┐
│  agent.py receives query                    │
│  Reads: LLM_PROVIDER setting                │
└────────────┬────────────────────────────────┘
             │
    ┌────────┴─────────┬──────────────┐
    │                  │              │
    ▼                  ▼              ▼
┌─────────┐      ┌─────────┐     ┌────────────┐
│ OpenAI  │      │ Bedrock │     │ Vertex AI  │
│         │      │         │     │            │
│GPT-4    │      │Claude   │     │Gemini      │
└────┬────┘      └────┬────┘     └─────┬──────┘
     │                │               │
     └────────────────┼───────────────┘
                      │
                      ▼
            LLM generates answer
                      │
                      ▼
            Return to user with citations
```

---

## Comparing the Three Providers

| Feature | OpenAI | Bedrock | Vertex AI |
|---------|--------|---------|-----------|
| **Best Model** | GPT-4 | Claude 3 | Gemini |
| **Cost** | $$ | $ | $$ |
| **Speed** | Fast | Fast | Fast |
| **Setup** | Easiest | Moderate (need AWS) | Moderate (need GCP) |
| **Quality** | Excellent | Excellent | Excellent |
| **When to Use** | Production | AWS users | GCP users |

---

## What Each Setting Does

### LLM_PROVIDER
```env
LLM_PROVIDER=openai  # Which provider to use
```
**Options:** `openai`, `bedrock`, `vertex`

This tells your system which AI provider to connect to.

### OPENAI_API_KEY (if using OpenAI)
```env
OPENAI_API_KEY=sk-your-key-here
```
**Format:** Starts with `sk-`
**Where to get:** https://platform.openai.com/api-keys

This is your authentication - like a password for OpenAI's service.

### OPENAI_MODEL (if using OpenAI)
```env
OPENAI_MODEL=gpt-4-turbo-preview
```
**Options:** 
- `gpt-4-turbo-preview` - Latest, most capable
- `gpt-4` - Stable version
- `gpt-3.5-turbo` - Cheaper, faster

This specifies which model version to use.

### OPENAI_TEMPERATURE
```env
OPENAI_TEMPERATURE=0.7
```
**Range:** 0.0 to 2.0

Controls how "creative" the model is:
- `0.0` = Always same answer (deterministic)
- `0.7` = Balanced (default)
- `2.0` = Very creative (might be inaccurate)

For loan advisor (factual info), 0.7 is good.

---

## How to Switch Providers

### Scenario 1: Switch from OpenAI to Bedrock

**Step 1:** Edit `.env`
```env
# OLD
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...

# NEW
LLM_PROVIDER=bedrock
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
```

**Step 2:** Restart server
```bash
cd backend
python agent.py
```

**That's it!** Your system now uses Claude via Bedrock.

---

## Understanding Temperature

```
TEMPERATURE=0.0
├─ Question: "How old must I be for a personal loan?"
├─ Answer 1: "Age 21-65"
├─ Answer 2: "Age 21-65"
├─ Answer 3: "Age 21-65"
└─ All answers IDENTICAL (good for facts)

TEMPERATURE=0.7
├─ Question: "How old must I be for a personal loan?"
├─ Answer 1: "Must be between 21 and 65 years old"
├─ Answer 2: "Age requirement is 21-65 years"
├─ Answer 3: "You must be aged 21-65 years"
└─ Slightly different wording (good for variety)

TEMPERATURE=2.0
├─ Question: "How old must I be for a personal loan?"
├─ Answer 1: "Probably around 20 years old"
├─ Answer 2: "Maybe 30-80 range"
├─ Answer 3: "Young adults, probably"
└─ Very different, often WRONG (bad for facts!)
```

**Recommendation for Loan Advisor:** `0.3 - 0.7` (more conservative, factual)

---

## Cost Comparison

### Per Query Costs

**OpenAI GPT-4:**
- Input: ~$0.01 per 1000 tokens
- Output: ~$0.03 per 1000 tokens
- Typical query: ~$0.02-0.05

**AWS Bedrock Claude 3 Sonnet:**
- Input: ~$0.003 per 1000 tokens
- Output: ~$0.015 per 1000 tokens
- Typical query: ~$0.006-0.015 (3-4x cheaper!)

**Google Vertex AI Gemini:**
- Input: ~$0.005 per 1000 tokens
- Output: ~$0.015 per 1000 tokens
- Typical query: ~$0.010-0.025

### Monthly Cost (1000 queries)

| Provider | Cost |
|----------|------|
| OpenAI GPT-4 | ~$20-50 |
| Bedrock Claude | ~$6-15 |
| Vertex AI Gemini | ~$10-25 |

**Cheapest:** AWS Bedrock

---

## Quick Decision Guide

### Choose OpenAI if:
- ✅ You want the best model available
- ✅ You need the easiest setup
- ✅ Budget isn't a concern
- ✅ You're already using OpenAI

```bash
# Setup: 2 minutes
1. Get API key from openai.com
2. Add to .env
3. Done!
```

### Choose Bedrock if:
- ✅ You use AWS already
- ✅ You want to save money
- ✅ Claude model fits your needs
- ✅ You prefer Amazon ecosystem

```bash
# Setup: 15 minutes
1. Enable Bedrock in AWS
2. Configure AWS credentials
3. Update .env
4. Done!
```

### Choose Vertex AI if:
- ✅ You use Google Cloud already
- ✅ You want enterprise support
- ✅ You need multi-modal (images, etc.)
- ✅ You prefer Google ecosystem

```bash
# Setup: 15 minutes
1. Enable Vertex AI in GCP
2. Create service account
3. Update .env
4. Done!
```

---

## In Your Current Setup

```env
# Currently configured:
LLM_PROVIDER=openai
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_TEMPERATURE=0.7
```

This means:
- ✅ You're using OpenAI
- ✅ Model is GPT-4 Turbo (latest)
- ✅ Balanced creativity (0.7)
- ✅ Ready for production

**To make it work:**
Just set your actual API key in `.env`:
```bash
OPENAI_API_KEY=sk-your-real-key-from-openai-com
```

---

## Advanced: How Agent.py Uses LLM Provider

```python
# In agent.py
if settings.LLM_PROVIDER == "openai":
    self.llm = ChatOpenAI(
        model_name=settings.OPENAI_MODEL,
        temperature=settings.OPENAI_TEMPERATURE,
        api_key=settings.OPENAI_API_KEY
    )

elif settings.LLM_PROVIDER == "bedrock":
    self.llm = Bedrock(
        model_id=settings.BEDROCK_MODEL_ID,
        region_name=settings.AWS_REGION
    )

elif settings.LLM_PROVIDER == "vertex":
    self.llm = VertexAI(
        project_id=settings.GOOGLE_PROJECT_ID,
        location=settings.VERTEX_LOCATION
    )
```

The system automatically selects the right provider based on your `.env` setting!

---

## Summary

**LLM Provider Settings tell your system:**
1. Which AI company to use (OpenAI, AWS, Google)
2. Which model from that company
3. How to authenticate
4. How creative the responses should be

**You can:**
- Switch providers by changing one line in `.env`
- Mix providers for different purposes
- Compare quality and cost
- Start with OpenAI, switch later if needed

**Current Best Practice:**
```env
LLM_PROVIDER=openai
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_TEMPERATURE=0.7
```

This gives you the best balance of quality, cost, and ease of setup! ✅
