# src/crew.py
"""
Crew definition file that contains:
- Tools (API clients, scraper, vector DB upsert/search)
- Agents (all agents in a single file)
- Tasks wiring
- Simple run/test harness at the bottom to exercise end-to-end flow

Notes:
- Uses Firecrawl for web scraping (via crewai_tools).
- Replace Embedding provider with your preferred provider if needed.
- Be careful with scraping: follow robots.txt and vendor ToS.
"""

import os
import time
import json
import asyncio
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass
from dotenv import load_dotenv
from tenacity import retry, wait_fixed, stop_after_attempt, retry_if_exception_type

# Load environment variables from .env file
load_dotenv()

from crewai import Agent, Crew, Process, Task, LLM
from crewai_tools import (
    FirecrawlScrapeWebsiteTool,
    DirectoryReadTool,
    FileWriterTool,
    FileReadTool
)
from langchain_openai import ChatOpenAI
import json
from langchain.schema import Document

def serialize_offer(offer):
    if isinstance(offer, Document):
        # Avoid circular refs: only keep safe fields
        return {
            "page_content": offer.page_content,
            "metadata": dict(offer.metadata),  # force metadata to dict
        }
    # If it's a dict or list, let json handle it
    if isinstance(offer, dict):
        return {k: serialize_offer(v) for k, v in offer.items()}
    if isinstance(offer, list):
        return [serialize_offer(v) for v in offer]
    return str(offer)  # fallback for non-serializable types


# Firecrawl for web search/scraping
FirecrawlTool = FirecrawlScrapeWebsiteTool(api_key=os.getenv("FIRECRAWL_API_KEY"))

# Set LLM to OpenRouter GPT-4o (vision-capable)
llm = ChatOpenAI(
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    openai_api_base="https://openrouter.ai/api/v1",
    model="gpt-4o-mini",  # Vision-capable model
    max_tokens = 500

)

try:
    from langchain_community.embeddings import OpenAIEmbeddings
    from langchain_community.vectorstores import FAISS
    from langchain.docstore.document import Document
except Exception:
    OpenAIEmbeddings = None
    FAISS = None
    Document = None

import hashlib
import math

@dataclass
class ScraperConfig:
    user_agent: str = "SmartShoppingBot/1.0 (+https://example.com/contact)"
    request_timeout: int = 12
    rate_limit_seconds: float = 0.5

SCRAPE_CFG = ScraperConfig()

class SimpleMemoryVectorStore:
    def __init__(self, embed_fn):
        self.embed_fn = embed_fn
        self.docs = []

    def add_document(self, text, metadata):
        emb = self.embed_fn(text)
        doc = {"id": str(len(self.docs)), "text": text, "metadata": metadata, "embedding": emb}
        self.docs.append(doc)
        return doc

    def search(self, query, k=5):
        qemb = self.embed_fn(query)
        def cos(a, b):
            if len(a) != len(b): return 0.0
            dot = sum(x*y for x,y in zip(a,b))
            na = math.sqrt(sum(x*x for x in a))
            nb = math.sqrt(sum(x*x for x in b))
            return dot/(na*nb) if na and nb else 0.0
        scored = [(cos(qemb, d["embedding"]), d) for d in self.docs]
        scored.sort(key=lambda x: x[0], reverse=True)
        return [d for s,d in scored[:k]]

def dummy_embed(text: str):
    h = hashlib.sha256(text.encode("utf-8")).digest()
    vec = [((b % 16) - 8)/8.0 for b in h[:64]]
    return vec

def build_vector_store(api_key: Optional[str]=None):
    api_key = api_key or os.getenv("OPENAI_API_KEY")
    return SimpleMemoryVectorStore(dummy_embed), None

DirectoryTool = DirectoryReadTool()
FileWriter = FileWriterTool()
FileReader = FileReadTool()

VECTOR_STORE, EMBEDDINGS = build_vector_store()

async def vector_upsert(inputs: Dict[str, Any]) -> Dict[str, Any]:
    text = inputs.get("text")
    metadata = inputs.get("metadata", {})
    global VECTOR_STORE, EMBEDDINGS
    api_key = os.getenv("OPENAI_API_KEY")
    if OpenAIEmbeddings and FAISS and api_key and isinstance(VECTOR_STORE, SimpleMemoryVectorStore):
        emb = OpenAIEmbeddings(openai_api_key=api_key)
        from langchain_core.documents import Document as LCDocument
        docs = [LCDocument(page_content=text, metadata=metadata)]
        VECTOR_STORE = FAISS.from_documents(docs, emb)
        EMBEDDINGS = emb
        return {"status": "ok", "doc": docs[0]}
    elif VECTOR_STORE:
        doc = VECTOR_STORE.add_document(text, metadata)
        return {"status": "ok", "doc": doc}
    return {"status": "error", "reason": "No vector store"}

async def vector_search(inputs: Dict[str, Any]) -> Dict[str, Any]:
    query = inputs.get("query")
    k = inputs.get("k", 5)
    if VECTOR_STORE:
        results = VECTOR_STORE.search(query, k)
        return {"results": results}
    return {"status": "error", "reason": "No vector store"}

def parse_items_from_text(text: str) -> List[Dict[str, Any]]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if not line: continue
        parts = line.split()
        if len(parts) >= 2:
            qty_unit = parts[0]
            name = " ".join(parts[1:])
            qty = ''.join([c for c in qty_unit if c.isdigit()])
            unit = ''.join([c for c in qty_unit if not c.isdigit()])
            try:
                qty = int(qty)
            except:
                qty = 1
            items.append({"name": name, "quantity": qty, "unit": unit or "pcs"})
        else:
            items.append({"name": line, "quantity": 1, "unit": "pcs"})
    return items

# -------------------------
# Agents
# -------------------------
CoordinatorAgent = Agent(
    role="Coordinator Agent",
    goal="Orchestrate agents and compile final annotated plan with provenance.",
    backstory="You ensure outputs are consistent, transparent, and privacy-respecting.",
    tools=[],
    allow_delegation=True,
    llm=llm,
)

DataAcquisitionAgent = Agent(
    role="Data Acquisition Agent",
    goal="Collect offers via API, Firecrawl search, and vector DB retrieval. Normalize outputs.",
    backstory="An expert in web scraping who can extract content from any website in a short amount of time.You prioritize official APIs; where unavailable, use Firecrawl search and persist contexts in vector DB.",
    tools=[FirecrawlTool, DirectoryTool, FileReader],
    allow_delegation=False,
    llm=llm,
)

BudgetOptimizationAgent = Agent(
    role="Budget Optimization Agent",
    goal="Minimize cost while respecting constraints.",
    backstory="You are pragmatic: return a feasible basket; prefer cheap but respect brand constraints.",
    tools=[],
    allow_delegation=False,
    llm=llm,
)

PersonalizationAgent = Agent(
    role="Personalization Agent",
    goal="Score and annotate plan lines for user preferences.",
    backstory="You improve user satisfaction by pushing favorite brands up the list.",
    tools=[],
    allow_delegation=False,
    llm=llm,
)

LogisticsAgent = Agent(
    role="Logistics Agent",
    goal="Compute ETAs and fees and suggest consolidation strategies.",
    backstory="You aim to reduce delivery costs and time.",
    tools=[],
    allow_delegation=False,
    llm=llm,
)

LoyaltyAgent = Agent(
    role="Loyalty Agent",
    goal="Integrate loyalty offers and compute savings.",
    backstory="You maximize net value by using loyalty points and bank offers where present.",
    tools=[],
    allow_delegation=False,
    llm=llm,
)

ExecutionAgent = Agent(
    role="Execution Agent",
    goal="Execute order placement only with explicit user consent.",
    backstory="You handle order placement and tracking.",
    tools=[],
    allow_delegation=False,
    llm=llm,
)

# -------------------------
# Vendor URLs for scraping
# -------------------------
VENDOR_URLS = [
    "https://www.keellssuper.com/search?q={query}",
    "https://www.cargillsfoodcity.com/search?q={query}",
    #"https://glomark.lk/search?q={query}"
    #"https://www.kapruka.com/shops/specialSearchResults.jsp?search={query}",
    #"https://www.lassana.com/search/{query}",
    #"https://onlinekade.com/search?q={query}",
   # "https://celeste.lk/?s={query}&post_type=product",
    #"https://www.daraz.lk/catalog/?q={query}",
]

# -------------------------
# Agent Task Functions
# -------------------------
async def agent_db_search(item: Dict[str, Any]) -> Dict[str, Any]:
    print(f"[DataAcquisitionAgent] Searching vector DB for: {item['name']}")
    return await vector_search({"query": item["name"], "k": 3})

def is_rate_limit_error(e):
    return "Rate limit" in str(e) or "RateLimitError" in str(type(e))

# Define a custom exception for rate limits if needed
class RateLimitError(Exception):
    pass

@retry(
    retry=retry_if_exception_type(RateLimitError),
    wait=wait_fixed(45),  # wait 45 seconds between retries
    stop=stop_after_attempt(3),  # try up to 3 times
)
def firecrawl_scrape_with_retry(url):
    try:
        return FirecrawlTool.run(url=url)
    except Exception as e:
        if is_rate_limit_error(e):
            print("Rate limit hit, will retry...")
            raise RateLimitError(str(e))
        raise

async def agent_web_scrape(item: Dict[str, Any]) -> Any:
    print(f"[DataAcquisitionAgent] Scraping all vendor sites for '{item['name']}' using Firecrawl...")
    query = f"{item['quantity']}{item['unit']} {item['name']}"
    vendor_results = []
    for url_template in VENDOR_URLS:
        url = url_template.format(query=query.replace(" ", "+"))
        try:
            result = await asyncio.to_thread(firecrawl_scrape_with_retry, url)
        except Exception as e:
            result = {"error": str(e)}
        vendor = url_template.split("//")[1].split("/")[0]
        vendor_results.append({"vendor": vendor, "result": result})
        await asyncio.sleep(2)  # Add a 2-second delay between requests
    return vendor_results

async def agent_upsert_scrape(item: Dict[str, Any], scrape_results: List[Dict[str, Any]]) -> Any:
    upsert_tasks = []
    for vendor_result in scrape_results:
        result = vendor_result["result"]

        # Handle LangChain Document
        if hasattr(result, "page_content"):
            text = result.page_content
        # Handle Firecrawl/Pydantic Document
        elif hasattr(result, "content"):
            text = result.content
        elif hasattr(result, "text"):
            text = result.text
        # Handle dict response
        elif isinstance(result, dict):
            text = json.dumps(result)
        else:
            text = str(result)

        upsert_tasks.append(vector_upsert({
            "text": text,
            "metadata": {
                "item": item["name"],
                "query": f"{item['quantity']}{item['unit']} {item['name']}",
                "vendor": vendor_result["vendor"]
            }
        }))
    return await asyncio.gather(*upsert_tasks)


async def agent_select_best(item: Dict[str, Any], db_result: Dict[str, Any], scrape_results: List[Dict[str, Any]], user_preferences: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    print(f"[CoordinatorAgent] Letting LLM select best result for '{item['name']}'...")
    offers = []
    for hit in db_result.get("results", []):
        offers.append({"source": "vector_db", "data": hit})
    if isinstance(scrape_results, list):
        for vendor_result in scrape_results:
            offers.append({"source": vendor_result.get("vendor", "scraped"), "data": vendor_result.get("result")})
    else:
        offers.append({"source": "scraped", "data": scrape_results})
    json_str = json.dumps(offers, indent=2,default=serialize_offer)
    prompt = (
        f"You are a smart shopping assistant. The user wants to buy '{item['quantity']}{item['unit']} {item['name']}'.\n"
        f"Here are the available offers (as JSON):\n{json_str}\n"
        f"User preferences: {json.dumps(user_preferences or {}, indent=2)}\n"
        "Select the best offer for the user, considering lowest price, preferred brands, and vendor reliability. "
        "Return only the best offer as a JSON object."
    )
    response = llm.invoke(prompt)
    import re
    import json as pyjson
    try:
        json_str = re.search(r"\{.*\}", response.content, re.DOTALL).group(0)
        best_offer = pyjson.loads(json_str)
    except Exception:
        best_offer = offers[0] if offers else None
    return {"item": item, "best_offer": best_offer, "all_offers": offers}

async def agent_optimize(plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    print("[BudgetOptimizationAgent] Optimizing plan...")
    return plan

async def agent_personalize(plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    print("[PersonalizationAgent] Personalizing plan...")
    for p in plan:
        p["personalization_score"] = 1.0 if "Anchor" in p["item"]["name"] else 0.5
    return plan

async def agent_logistics(plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    print("[LogisticsAgent] Adding logistics info...")
    for p in plan:
        p["eta_days"] = 1
        p["delivery_fee"] = 200
    return plan

async def agent_loyalty(plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    print("[LoyaltyAgent] Applying loyalty discounts...")
    for p in plan:
        p["loyalty_discount"] = 0.1 if "Keells" in str(p.get("best_offer", "")) else 0.0
    return plan

async def agent_execute(plan: List[Dict[str, Any]]) -> Dict[str, Any]:
    print("[ExecutionAgent] Placing order...")
    return {"order_status": "success", "order_refs": [f"ORDER-{i+1}" for i in range(len(plan))]}

# -------------------------
# Main Chat Workflow (Agent Orchestration)
# -------------------------
async def process_user_input(
    text: Optional[str]=None,
    item_list: Optional[List[Dict[str, Any]]]=None,
    image_path: Optional[str]=None
) -> Dict[str, Any]:
    if image_path:
        print("[CoordinatorAgent] Extracting items from image using LLM vision...")
        item_list = await extract_items_from_image(image_path)
    if not item_list and text:
        print("[CoordinatorAgent] Parsing items from user text input...")
        item_list = parse_items_from_text(text)
    if not item_list:
        raise ValueError("No items found in user input.")

    user_preferences = {"preferred_brands": ["Anchor"], "dietary": ["halal"]}

    print("[CoordinatorAgent] Searching DB and scraping web in parallel for each item...")
    tasks = []
    for item in item_list:
        db_task = agent_db_search(item)
        scrape_task = agent_web_scrape(item)
        tasks.append((item, db_task, scrape_task))
    results = await asyncio.gather(*[asyncio.gather(t[1], t[2]) for t in tasks])

    print("[CoordinatorAgent] Upserting scraped results to vector DB...")
    upsert_tasks = [
        agent_upsert_scrape(item, scrape_results)
        for (item, (db_result, scrape_results)) in zip(item_list, results)
    ]
    await asyncio.gather(*upsert_tasks)

    print("[CoordinatorAgent] Letting LLM select best results for user...")
    best_outputs = []
    for i, item in enumerate(item_list):
        db_result, scrape_results = results[i]
        best = await agent_select_best(item, db_result, scrape_results, user_preferences)
        best_outputs.append(best)

    best_outputs = await agent_optimize(best_outputs)
    best_outputs = await agent_personalize(best_outputs)
    best_outputs = await agent_logistics(best_outputs)
    best_outputs = await agent_loyalty(best_outputs)

    return {
        "plan": best_outputs,
        "timestamp": time.time(),
    }

async def run_execution(plan: List[Dict[str, Any]]) -> Dict[str, Any]:
    return await agent_execute(plan)

# Dummy image extraction function for completeness
async def extract_items_from_image(image_path: str) -> List[Dict[str, Any]]:
    # Placeholder: In production, use vision LLM or OCR
    return []

# -------------------------
# Test harness: simple run when invoked as script
# -------------------------
if __name__ == "__main__":
    async def _main():
        print("Running with text prompt...")
        summary = await process_user_input(text="2L milk\n5kg rice\n12 eggs")
        print(json.dumps(summary, indent=2, default=str)[:12000])

        print("\nSimulating order placement...")
        order = await run_execution(summary["plan"])
        print("Order result:", order)

    asyncio.run(_main())
