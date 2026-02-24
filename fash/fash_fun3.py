def gpt4V_fashion_webapp(base_64_encoded_image):
    import os
    import base64
    from dotenv import load_dotenv
    from fash.SetAppVars import endpoint, deployment, api_version
    from openai import AzureOpenAI

    # Load environment variables
    load_dotenv()
    subscription_key = os.getenv("OPENAI_API_KEY")

    # Initialize Azure OpenAI client
    client = AzureOpenAI(
        api_key=subscription_key,
        api_version=api_version,
        azure_endpoint=endpoint,
    )

    # Context (system message)
    context = """ 
    You are a fashion expert, familiar with identifying features of fashion articles from images.
    A user will upload an image and asks you to describe one particular piece in the shot: jacket, shoes, pants, watches, etc.
    """

    # Prompt (user message)
    prompt = """
    Please analyze the uploaded image and respond with the following details:

    1. ITEM'S TYPE
    2. BRAND
    3. COLOR
    4. PATTERN
    5. MATERIAL
    6. FEATURES
    7. ITEM TYPE SPECIFIC
    8. MISC
    9. SIZE
    10. ITEM SUMMARY
    11. ITEM CLASSIFICATION
    12. ITEM TAGS
    13. STORIES
    14. TWITTER PUBLICATION
    15. ECOMMERCE AD
    16. FRENCH ECOMMERCE AD

    Format the response as a numbered list with a blank line between sections.
    """

    # Construct message payload for GPT-4.1 (vision)
    messages = [
        {"role": "system", "content": context},
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {
                    "type": "image_url",
                    "image_url": f"data:image/jpeg;base64,{base_64_encoded_image}"
                },
            ],
        },
    ]

    # Send request
    response = client.chat.completions.create(
        model=deployment,  # your deployed GPT-4.1 vision model name
        messages=messages,
        max_tokens=1500,
    )

    # Extract and return content
    result = response.choices[0].message.content
    return result
