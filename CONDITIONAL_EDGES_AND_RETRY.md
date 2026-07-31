# Conditional Edges & Retry Mechanics - Complete Guide

Advanced LangChain patterns for building robust AI agents.

---

## 🔀 What are Conditional Edges?

**Conditional Edges** = Routes that depend on conditions (like if/else logic for workflows)

Think of it like decision trees:
```
User Query
    │
    ├─ Is it about eligibility? ──→ Use eligibility_check tool
    │
    ├─ Is it about documents? ──→ Use document_requirements tool
    │
    ├─ Is it about rates? ──→ Use interest_rates tool
    │
    └─ Is it general policy? ──→ Use policy_lookup tool
```

### Real Example in Your System

**Without Conditional Edges (Current):**
```python
# agent.py - currently simple
def process_query(self, query):
    # Always does same thing
    result = self.retriever.search(query)
    return formatted_response
```

**With Conditional Edges (Better):**
```python
def process_query(self, query):
    # Analyze query type
    query_type = self.classify_query(query)
    
    if query_type == "eligibility":
        # Use specialized tool
        result = self.tools_handler.check_eligibility(...)
    
    elif query_type == "documents":
        # Use different tool
        result = self.tools_handler.get_required_documents(...)
    
    elif query_type == "rates":
        # Use another tool
        result = self.tools_handler.get_interest_rates_and_fees(...)
    
    else:
        # Default fallback
        result = self.retriever.search(query)
    
    return formatted_response
```

---

## 🔁 What are Retry Mechanics?

**Retry Mechanics** = Automatic retry logic when things fail

Handles temporary failures gracefully:
```
Make API call
    │
    ├─ Success? ──→ Return result ✅
    │
    └─ Failed? ──→ Wait & Retry ↻
                    ├─ Try again
                    ├─ Wait longer
                    ├─ Try again
                    └─ Give up after N tries ❌
```

### Real Example - API Call Failures

**Without Retry Mechanics:**
```python
# One API call - if it fails, you're done
result = openai_client.embeddings.create(input=text)
# If network is slow → ERROR 💥
```

**With Retry Mechanics:**
```python
def call_with_retry(text, max_retries=3):
    for attempt in range(max_retries):
        try:
            result = openai_client.embeddings.create(input=text)
            return result  # Success! ✅
        except Exception as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Retry {attempt+1} after {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"Failed after {max_retries} attempts ❌")
                raise
```

---

## 🎯 Where to Use These in Your System

### Conditional Edges Opportunities

```
┌─────────────────────────────────────────────────────────┐
│  Agent Workflow with Conditional Edges                  │
└─────────────────────────────────────────────────────────┘

User Query: "Can I get a personal loan with 5 years employment?"
    │
    ▼
┌─────────────────┐
│ Analyze Query   │
│ Type & Intent   │
└────────┬────────┘
         │
    ┌────┴──────────────────────┬──────────────┐
    │                           │              │
    ▼                           ▼              ▼
Is it about        Is confidence    Is it asking for
eligibility?       low?             multiple things?
    │                 │                 │
   YES               YES               YES
    │                 │                 │
    ▼                 ▼                 ▼
Use              Escalate to      Break into
Eligibility      human review     subtasks
Tool             and log                │
    │                 │                 ├─ Check eligibility
    │                 │                 ├─ Get documents
    │                 │                 └─ Get rates
    │                 │                 │
    └─────────────────┴─────────────────┘
                      │
                      ▼
            Combine results
                      │
                      ▼
            Return to user
```

### Retry Mechanics Opportunities

```
Your System Calls External APIs:

1. OpenAI for embeddings (network call)
2. OpenAI for LLM responses (network call)
3. Vector DB lookups (could timeout)
4. Optional: External loan APIs

All these can temporarily fail → Need retry logic!
```

---

## 📝 Code Examples for Your System

### Example 1: Conditional Edges - Smart Tool Selection

```python
# Add to tools.py or agent.py

def classify_query_intent(query: str) -> str:
    """Determine what type of query this is"""
    query_lower = query.lower()
    
    # Check for eligibility keywords
    if any(word in query_lower for word in 
           ["eligible", "qualify", "requirement", "criteria"]):
        return "eligibility"
    
    # Check for document keywords
    if any(word in query_lower for word in 
           ["document", "proof", "kyc", "papers", "submit"]):
        return "documents"
    
    # Check for rate/fee keywords
    if any(word in query_lower for word in 
           ["rate", "interest", "fee", "charge", "cost", "price"]):
        return "rates"
    
    # Check for repayment keywords
    if any(word in query_lower for word in 
           ["emi", "repay", "tenure", "installment", "payment"]):
        return "repayment"
    
    # Default to general policy lookup
    return "general"


def process_query_with_conditions(self, query: str):
    """Process query using conditional edges"""
    
    # Step 1: Classify the query
    intent = classify_query_intent(query)
    
    # Step 2: Route based on intent
    if intent == "eligibility":
        # Extract loan type from query
        loan_type = self._extract_loan_type(query)
        result = self.tools_handler.check_eligibility(
            loan_type=loan_type,
            query=query
        )
    
    elif intent == "documents":
        loan_type = self._extract_loan_type(query)
        result = self.tools_handler.get_required_documents(loan_type)
    
    elif intent == "rates":
        loan_type = self._extract_loan_type(query)
        result = self.tools_handler.get_interest_rates_and_fees(loan_type)
    
    elif intent == "repayment":
        loan_type = self._extract_loan_type(query)
        result = self.tools_handler.get_repayment_guidelines(loan_type)
    
    else:  # "general"
        # Fall back to general policy lookup
        result = self.tools_handler.policy_lookup(query)
    
    # Step 3: Check confidence and potentially escalate
    if result.confidence < settings.MIN_CONFIDENCE_SCORE:
        self.tools_handler.escalate_for_human_review(
            reason=f"Low confidence ({result.confidence:.2f}) on {intent} query",
            query=query,
            tool_name=intent,
            confidence=result.confidence
        )
    
    return result
```

### Example 2: Retry Mechanics - API Calls with Backoff

```python
# Add to retriever.py or ingest.py

import time
from typing import Callable, TypeVar, Any

T = TypeVar('T')

def retry_with_backoff(
    func: Callable[..., T],
    max_retries: int = 3,
    initial_wait: int = 1,
    backoff_factor: float = 2.0,
    jitter: bool = True
) -> T:
    """
    Retry a function with exponential backoff
    
    Args:
        func: Function to retry
        max_retries: Maximum number of attempts
        initial_wait: Initial wait time (seconds)
        backoff_factor: Multiply wait time by this each retry
        jitter: Add randomness to avoid thundering herd
    
    Returns:
        Result of function call
    
    Raises:
        Exception: If all retries fail
    """
    import random
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Attempt {attempt + 1}/{max_retries}")
            return func()
        
        except Exception as e:
            if attempt < max_retries - 1:
                # Calculate wait time
                wait_time = initial_wait * (backoff_factor ** attempt)
                
                # Add jitter (randomness)
                if jitter:
                    wait_time = wait_time * (0.5 + random.random())
                
                logger.warning(
                    f"Attempt {attempt + 1} failed: {str(e)}\n"
                    f"Retrying in {wait_time:.1f}s..."
                )
                time.sleep(wait_time)
            else:
                logger.error(f"All {max_retries} attempts failed")
                raise


# Usage in retriever.py

class PolicyRetriever:
    def search_with_retry(self, query: str):
        """Search with automatic retry on failure"""
        
        def _search():
            # This is the actual search logic
            return self.vectorstore.similarity_search_with_score(query)
        
        # Wrap with retry logic
        results = retry_with_backoff(
            func=_search,
            max_retries=3,
            initial_wait=1,
            backoff_factor=2.0
        )
        
        return results
```

### Example 3: Retry Mechanics - Embedding API Calls

```python
# In ingest.py when creating embeddings

from langchain_openai import OpenAIEmbeddings
import time

class DocumentIngestionPipeline:
    def embed_chunks_with_retry(self, chunks: List[Document]):
        """Embed documents with retry logic"""
        
        def _embed():
            # Call OpenAI embeddings API
            embeddings = OpenAIEmbeddings(
                model=settings.EMBEDDING_MODEL,
                api_key=settings.OPENAI_API_KEY
            )
            # Generate embeddings for all chunks
            return embeddings.embed_documents([c.page_content for c in chunks])
        
        try:
            # Retry up to 3 times with backoff
            embedded_results = retry_with_backoff(
                func=_embed,
                max_retries=3,
                initial_wait=2  # Start with 2 second wait
            )
            logger.info(f"Successfully embedded {len(embedded_results)} chunks")
            return embedded_results
        
        except Exception as e:
            logger.error(f"Failed to embed after retries: {e}")
            raise
```

### Example 4: Full Agent with Conditional Edges + Retry

```python
# Enhanced agent.py

class LoanAdvisorAgent:
    def process_query(self, query: str):
        """Process query with conditions and retries"""
        
        try:
            # Step 1: Classify query intent
            intent = self._classify_intent(query)
            logger.info(f"Query classified as: {intent}")
            
            # Step 2: Route to appropriate tool with retry
            if intent == "eligibility":
                result = retry_with_backoff(
                    lambda: self.tools_handler.check_eligibility(...),
                    max_retries=2
                )
            
            elif intent == "documents":
                result = retry_with_backoff(
                    lambda: self.tools_handler.get_required_documents(...),
                    max_retries=2
                )
            
            else:
                # General policy lookup
                result = retry_with_backoff(
                    lambda: self.retriever.search(query),
                    max_retries=3  # More retries for general search
                )
            
            # Step 3: Check confidence
            if result.confidence < settings.MIN_CONFIDENCE_SCORE:
                logger.warning(f"Low confidence: {result.confidence}")
                result = self._escalate(result)
            
            return result
        
        except Exception as e:
            logger.error(f"Query processing failed: {e}")
            return self._error_response(str(e))
```

---

## 🛠️ Building Blocks

### Pattern 1: Try/Except with Retry

```python
def simple_retry(func, retries=3):
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            if i == retries - 1:
                raise
            wait = 2 ** i  # Exponential backoff
            time.sleep(wait)
```

### Pattern 2: Conditional Routing

```python
def route_by_type(query, type_classifier):
    query_type = type_classifier(query)
    
    routes = {
        "type_a": handler_a,
        "type_b": handler_b,
        "type_c": handler_c,
    }
    
    handler = routes.get(query_type, default_handler)
    return handler(query)
```

### Pattern 3: Fallback Chain

```python
def try_multiple_approaches(query):
    approaches = [
        lambda: specialized_tool(query),
        lambda: general_tool(query),
        lambda: escalate_to_human(query),
    ]
    
    for approach in approaches:
        try:
            return approach()
        except Exception:
            continue
    
    raise Exception("All approaches failed")
```

---

## 📊 When to Use What

| Situation | Use Conditional Edges | Use Retry Mechanics |
|-----------|----------------------|-------------------|
| Different query types | ✅ Yes | ❌ Not needed |
| API failures | ❌ Not needed | ✅ Yes |
| Network timeouts | ❌ Not needed | ✅ Yes |
| Smart routing | ✅ Yes | ❌ Not needed |
| Rate limiting | ❌ Not needed | ✅ Yes |
| Low confidence | ✅ Yes (escalate) | ❌ Not needed |
| Multiple tools | ✅ Yes | Maybe |

---

## 🚀 Implementation Roadmap

### Phase 1: Add Conditional Edges (Easy)
```python
# Estimated: 1-2 hours
# Add to agent.py:
1. Query classification function
2. Intent-based routing
3. Specialized tool selection
```

### Phase 2: Add Retry Mechanics (Medium)
```python
# Estimated: 2-3 hours
# Add to retriever.py and ingest.py:
1. Retry decorator/wrapper
2. Exponential backoff logic
3. Jitter to prevent thundering herd
4. Logging for debugging
```

### Phase 3: Combine Both (Advanced)
```python
# Estimated: 3-4 hours
# Enhance agent.py:
1. Use conditional edges for routing
2. Add retry to each route
3. Add fallback chains
4. Comprehensive logging
```

---

## 💡 Benefits

### Conditional Edges
- ✅ Smarter query routing
- ✅ Better use of specialized tools
- ✅ Higher confidence scores
- ✅ Faster responses (shorter context)

### Retry Mechanics
- ✅ Handles network hiccups gracefully
- ✅ Higher success rate (fewer errors)
- ✅ Better user experience
- ✅ Production reliability

### Combined
- ✅ Robust agent that handles errors smartly
- ✅ Routes queries intelligently
- ✅ Retries failed requests
- ✅ Escalates when needed

---

## ⚠️ Gotchas & Best Practices

### Don't:
```python
# ❌ Infinite retry loop
while True:
    try_api_call()  # Bad!

# ❌ No backoff (bombards server)
for i in range(10):
    try_api_call()  # Bad!

# ❌ Retry on non-transient errors
for error in [ValueError, TypeError]:
    try:
        do_something()
    except:
        retry()  # Bad! Won't fix logic errors
```

### Do:
```python
# ✅ Limited retries with backoff
retry_with_backoff(func, max_retries=3, backoff_factor=2)

# ✅ Handle specific errors
try:
    api_call()
except ConnectionError:  # Transient
    retry()
except ValueError:  # Logic error
    raise()  # Don't retry

# ✅ Log all attempts
for attempt in range(max_retries):
    try:
        logger.info(f"Attempt {attempt}")
        return func()
    except Exception as e:
        logger.warning(f"Failed: {e}")
```

---

## 🎓 Learning Path

1. **Understand Conditional Logic**
   - Read: /ARCHITECTURE.md (data flow section)
   - Concept: if/else routing

2. **Understand Retry Patterns**
   - Read: This guide
   - Concept: Exponential backoff

3. **Implement Conditional Edges**
   - Add query classification
   - Test with different query types

4. **Implement Retry Mechanics**
   - Add decorator/wrapper function
   - Test with simulated failures

5. **Combine and Refactor**
   - Integrate both patterns
   - Monitor in production

---

## 📚 Reference Implementations

### LangChain's Approach
- Uses `AgentExecutor` with conditional routing
- Built-in retry logic for tool calls
- Fallback mechanisms

### Your System Could Use
- Conditional edges in `agent.py`
- Retry decorator for API calls
- Fallback chains for robustness

---

## Quick Start: Add to Your System

**Step 1:** Copy retry decorator to agent.py

**Step 2:** Add query classification function

**Step 3:** Update process_query to use conditions

**Step 4:** Test with different query types

**Time to implement:** 2-3 hours

---

## Summary

**Conditional Edges** = Smart routing based on query type
- Better accuracy
- Faster responses
- More intelligent

**Retry Mechanics** = Handle failures gracefully
- Network resilience
- Higher uptime
- Better UX

**Both together** = Production-ready agent! ✅
