def gpt4V_fashion_webapp(base_64_encoded_image):    
    import datetime
    import json
    import os
    import requests
    import sys    
    from dotenv import load_dotenv
    from fash.SetAppVars import endpoint,deployment,api_version
    from openai import AzureOpenAI
    import openai 
    
    load_dotenv()
    subscription_key = os.environ.get('OPENAI_API_KEY')

    """
    GPT4-Vision
    """
    # Endpoint
    base_url = f"{endpoint}openai/deployments/{deployment}"
    gpt4vision_endpoint = f"{base_url}/chat/completions?api-version={api_version}"
    
    print("ENDPOINT",gpt4vision_endpoint)
    

    # Header
    headers = {"Content-Type": "application/json", "api-key": subscription_key}
    
    
    context = """ 
    You are a fashion expert, familiar with identifying features of fashion articles from images.
    A user will upload an image and asks you to describe one particular piece in the shot: jacket, shoes, pants, \
    watches, etc.
    """

    prompt = """
    You respond with your analysis of the following fields:

    1. ITEM'S TYPE: Identify if it's a top, bottom, dress, outerwear, footwear, bag, jewelry...
    2. BRAND: identity the brand of the item.
    3. COLOR: Note the main color(s) and any secondary colors.
    4. PATTERN: Identify any visible patterns such as stripes, florals, animal print, or geometric designs.\
    Feel free to use any other patterns here.
    5. MATERIAL: Best guess at the material that the item is made from.
    6. FEATURES: Note any unique details or embellishments, like embroidery, sequins, studs, fringes, buttons,
    zippers...
    7. ITEM TYPE SPECIFIC: For each type of item, feel free to add any additional descriptions that are relevant \
    to help describe the item. For example, for a jacket you can include the neck and sleeve design, plus the length.
    8. MISC.: Anything else important that you notice.
    9. SIZE: Print the size of the item if you get it from the image.
    10. ITEM SUMMARY: Write a one line summary for this item.
    11. ITEM CLASSIFICATION: Classify this item into CLOTHES, BAG, SHOES, WATCH or OTHERS.
    12. ITEM TAGS: Generate 10 tags to describe this item. Each tags should be separated with a comma.
    13. STORIES: Write multiple stories about this product in 5 lines.
    14. TWEETER PUBLICATION: Write a tweeter ad for this item with some hashtags and emojis.
    15. ECOMMERCE AD: Generate an item description for a publication on a ecommerce website with a selling message.
    16. FRENCH ECOMMERCE AD: Generate an item description in French for a publication on a ecommerce website with \
    a selling message.

    The output should be a numbered bulleted list. Just print an empty line between each items starting at item 12.
    """

    # Prompt
    json_data = {
        "messages": [
            {"role": "system", "content": context},
            {"role": "user", "content": [prompt, {"image": base_64_encoded_image}]},
        ],
        "max_tokens": 4096,
        "temperature": 1.0,
        "top_p": 1.0
    }

    # Results
    response = requests.post(
        gpt4vision_endpoint, headers=headers, data=json.dumps(json_data)
    )

    if response.status_code == 200:
        resp = json.loads(response.text)["choices"][0]["message"]["content"]
        #resp = resp.replace("*", "")        
        #resp = resp.replace("\n", "<br>")
        return resp
        
         

    elif response.status_code == 429:
        msg1 = "[429 Error] Too many requests. Please wait a couple of seconds and try again."
        msg2 = msg1
        return msg1, msg2

    else:
        msg1 = str(response.status_code)
        msg2 = msg1
        return msg1, msg2