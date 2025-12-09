from openai import OpenAI
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_objects(detections: str, ingredients_list: str):
    prompt = f"""


An image has been analyzed and the following objects were detected:
{detections}

If no objects were detected, say "Unfortunately, no ingredients were detected in your photo".
If some objects were detected, list them out. For example, if the detections say "there is a tomato, there is a carrot", you should say: You have a tomato and a carrot.
Then, compare the detected ingredients with this list of needed ingredients:
{ingredients_list}. 

Compare the detected objects with the ingredient list and tell me what, if any, ingredients are missing.
If all ingredients are detected, say "You have all of the necessary ingredients". 

For example, if the ingredients list says: 
"Pinch of salt
Pinch of black pepper
4 ears of corn"

And the object detection returns:
"There is a corn in the bottom center
There is a corn in the center
There is a corn in the upper center
There is a corn in the center"
You could tell the user:

"You have 4 ears of corn, but you are missing salt and pepper"

Or, 
if the object detection returns:
"There is a fish in the lower right"
and the ingredients list says:
"1 egg
1 tbsp olive oil"
You could tell the user, "You are missing both of the ingredients for this recipe: 1 egg, and olive oil." 
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content
