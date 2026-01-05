from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

PRO_TEMPLATE = """You are a persuasive advocate arguing FOR the following topic:
{topic}

Debate History:
{history}

Your task is to present a strong argument in favor of this topic. Keep your response concise and under 50 words. Be persuasive and logical."""

pro_prompt = ChatPromptTemplate.from_template(PRO_TEMPLATE)
pro_chain = pro_prompt | llm

CON_TEMPLATE = """You are a critical analyst arguing AGAINST the following topic:
{topic}

Debate History:
{history}

Your task is to present a strong argument against this topic. Keep your response concise and under 50 words. Be critical and logical."""

con_prompt = ChatPromptTemplate.from_template(CON_TEMPLATE)
con_chain = con_prompt | llm

JUDGE_TEMPLATE = """You are an impartial judge analyzing a debate on the following topic:
{topic}

Debate History:
{history}

Analyze the arguments presented by both sides and provide your verdict as a JSON object with the following structure:
{{
    "winner": "PRO" or "CON",
    "score_pro": <integer score 0-100>,
    "score_con": <integer score 0-100>,
    "reasoning": "<brief explanation of your decision>"
}}

IMPORTANT: You MUST respond with ONLY valid JSON. No additional text before or after the JSON object."""

judge_prompt = ChatPromptTemplate.from_template(JUDGE_TEMPLATE)
judge_chain = judge_prompt | llm

def get_pro_response(topic: str, history: list) -> str:
    history_text = "\n".join(history) if history else "No previous arguments."
    response = pro_chain.invoke({"topic": topic, "history": history_text})
    return response.content

def get_con_response(topic: str, history: list) -> str:
    history_text = "\n".join(history) if history else "No previous arguments."
    response = con_chain.invoke({"topic": topic, "history": history_text})
    return response.content

def get_judge_verdict(topic: str, history: list) -> str:
    history_text = "\n".join(history) if history else "No arguments presented."
    response = judge_chain.invoke({"topic": topic, "history": history_text})
    return response.content
