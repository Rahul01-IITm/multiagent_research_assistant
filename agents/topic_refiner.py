from openai import OpenAI

from config.settings import OPENROUTER_API_KEY
client = OpenAI(api_key=OPENROUTER_API_KEY,
                base_url="https://openrouter.ai/api/v1")

def refine_topic(user_topic: str) -> str:
    """ convert a vague research topic into
    an academic search query.
    """

    prompt = f"""
    you are a research assistant. 
    Convert the following user topic into a precise
    academic research query suitable for searching arXiv. 

    User Topic:
    {user_topic}
    Return ONLY the refined topic.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,

    )
    return response.choices[0].message.content.strip()