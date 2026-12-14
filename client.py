import os
import sys
import requests
from getpass import getpass

BASE_URL = os.getenv("OLLAMAMESH_URL", "https://ollamamesh.onrender.com").rstrip("/")
API_KEY = os.getenv("OLLAMAMESH_API_KEY", "")

def headers():
    return {"Authorization": f"Bearer {API_KEY}"}

def get_models():
    r = requests.get(f"{BASE_URL}/api/models", headers=headers(), timeout=30)
    r.raise_for_status()
    return r.json().get("models", [])

def ask_model(model, messages):
    r = requests.post(
        f"{BASE_URL}/api/chat",
        headers=headers(),
        json={"model": model, "messages": messages, "temperature": 0.7},
        timeout=240,
    )
    r.raise_for_status()
    return r.json()["response"]["message"]["content"]

def main():
    global API_KEY
    print("\n=== OLLAMAMESH PYTHON CLIENT ===")
    print("Gateway:", BASE_URL)
    if not API_KEY:
        API_KEY = getpass("Enter your OllamaMesh API key: ").strip()
    if not API_KEY:
        print("API key required.")
        return

    try:
        models = get_models()
    except requests.RequestException as e:
        print("Could not fetch models:", e)
        return

    if not models:
        print("No models online. Check your laptop agent and Ollama.")
        return

    while True:
        print("\nAvailable models:")
        for i, item in enumerate(models, 1):
            print(f"{i}. {item['id']} (node: {item['node_id']})")
        choice = input("Select model number, or q to quit: ").strip()
        if choice.lower() == "q":
            break
        if not choice.isdigit() or not 1 <= int(choice) <= len(models):
            print("Invalid selection.")
            continue

        model = models[int(choice) - 1]["id"]
        messages = []
        print(f"\nChatting with {model}. Type /switch or /exit.\n")
        while True:
            prompt = input("You: ").strip()
            if not prompt:
                continue
            if prompt.lower() == "/exit":
                return
            if prompt.lower() == "/switch":
                break

            messages.append({"role": "user", "content": prompt})
            try:
                answer = ask_model(model, messages)
                print(f"\nAI: {answer}\n")
                messages.append({"role": "assistant", "content": answer})
            except requests.HTTPError as e:
                messages.pop()
                print("API error:", e.response.text if e.response is not None else str(e))
            except requests.RequestException as e:
                messages.pop()
                print("Network error:", e)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nClient stopped.")
