from llm import open_router

def load_prompt(filepath):
    with open(filepath, 'r') as f:
        return f.read()
    
def getPromptFilePath(grade : int):
    return f"prompts/grade_{grade}.txt"

def generate_question(grade : int):
    prompt = load_prompt(getPromptFilePath(grade))
    models =  ["qwen/qwen3-coder:free", "google/gemma-3n-e2b-it:free","nex-agi/deepseek-v3.1-nex-n1:free"]
    responses = []
    for m in models:
        responses.append(open_router.call(prompt=prompt, model_id=m))

    print(responses)  

generate_question(1)          