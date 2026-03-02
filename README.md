# Strands Agent Demo

A demo project showcasing the Strands Agents SDK with Amazon Bedrock.

## Setup

```bash
pip install -r requirements.txt
export AWS_BEDROCK_API_KEY=your_bedrock_api_key
```

## Run

```bash
python src/agent_example.py
```

The agent uses two custom tools (weather lookup and tip calculator) and demonstrates
multi-turn conversation with automatic context retention.
