TOOLS = [
    {
        "type": "function",
        "name": "search",
        "description": "Search scientific articles on a platform.",
        "parameters": {
            "type": "object",
            "properties": {
                "platform": {"type": "string"},
                "query": {"type": "string"},
                "limit": {"type": "integer"}
            },
            "required": ["platform", "query"]
        }
    },
    {
        "type": "function",
        "name": "extract_fulltext",
        "description": "Extract full text from article.",
        "parameters": {
            "type": "object",
            "properties": {
                "platform": {"type": "string"},
                "url": {"type": "string"}
            },
            "required": ["platform", "url"]
        }
    }
]