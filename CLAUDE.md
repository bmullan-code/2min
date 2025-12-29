# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Google ADK (Agent Development Kit) example project that demonstrates a multi-agent system for stock information retrieval. The project uses Google's Gemini 2.5 Flash model to power agents that fetch stock prices, research companies, and retrieve news headlines.

## Setup

1. Install dependencies:
   ```bash
   pip install -r parallel/requirements.txt
   ```

2. Configure environment variables based on `parallel/env.template`:
   - Set `GOOGLE_GENAI_USE_VERTEXAI` (0 for ML Dev backend, 1 for Vertex AI)
   - For ML Dev: Set `GOOGLE_API_KEY`
   - For Vertex AI: Set `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`

## Architecture

### Agent Hierarchy

The system uses a hierarchical agent structure defined in `parallel/agent.py`:

1. **root_agent (conv_agent)**: Top-level conversational agent that routes user questions. Delegates stock-related questions to the summary_agent.

2. **summary_agent (SequentialAgent)**: Orchestrates three sub-agents that run sequentially:
   - **stock_agent**: Fetches real-time stock prices from Yahoo Finance API using async `get_stock_price` tool
   - **research_agent**: Provides one-line company summaries
   - **news_agent**: Uses `google_search` tool to retrieve the last 3 relevant headlines

All agents use the `gemini-2.5-flash` model.

### Key Design Patterns

- **Async operations**: The `get_stock_price` function uses `aiohttp` for async HTTP requests (note: there's a commented-out synchronous version using `requests`)
- **Sequential agent composition**: The `SequentialAgent` runs sub-agents in order, passing context between them
- **Tool delegation**: Agents are given specific tools relevant to their task (e.g., stock_agent gets `get_stock_price`, news_agent gets `google_search`)

## Dependencies

- **google-adk**: Google's Agent Development Kit framework
- **requests**: HTTP library (legacy, currently unused)
- **aiohttp**: Async HTTP client for stock price fetching
