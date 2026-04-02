#!/usr/bin/env python3
"""
Mini ChatGPT CLI - Ultimate Edition
Cross-platform terminal AI assistant with:
  - Custom Personas
  - Web Search Integration
  - File Q&A (txt, pdf, csv, json)
  - Voice Input/Output
  - Image Analysis (GPT-4 Vision)
  - Data Analysis Mode
Works on Linux, macOS, and Windows
"""

import os
import sys
import json
import base64
import datetime
import platform
import tempfile

# ─── Dependency check ────────────────────────────────────────────────────────
def check_and_import(package, install_name=None):
    import importlib
    try:
        return importlib.import_module(package)
    except ImportError:
        name = install_name or package
        print(f"Missing dependency: {name}. Run: pip install {name}")
        sys.exit(1)

try:
    from openai import OpenAI
except ImportError:
    print("Missing dependency: openai. Run: pip install openai")
    sys.exit(1)

try:
    from colorama import Fore, Back, Style, init as colorama_init
except ImportError:
    print("Missing dependency: colorama. Run: pip install colorama")
    sys.exit(1)

try:
    from dotenv import load_dotenv
except ImportError:
    print("Missing dependency: python-dotenv. Run: pip install python-dotenv")
    sys.exit(1)

colorama_init(autoreset=True)
load_dotenv()

# ─── Optional imports (graceful fallback) ────────────────────────────────────
try:
    from duckduckgo_search import DDGS
    WEB_SEARCH_AVAILABLE = True
except ImportError:
    WEB_SEARCH_AVAILABLE = False

try:
    import fitz  # PyMuPDF
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

try:
    import speech_recognition as sr
    SPEECH_AVAILABLE = True
except ImportError:
    SPEECH_AVAILABLE = False

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

# ─── Constants ───────────────────────────────────────────────────────────────
VERSION = "2.0.0"
HISTORY_DIR = os.path.join(os.path.expanduser("~"), ".mini_chatgpt")
os.makedirs(HISTORY_DIR, exist_ok=True)

MODELS = {
    "1": "gpt-3.5-turbo",
    "2": "gpt-4",
    "3": "gpt-4o",
    "4": "gpt-4o-mini",
}

PERSONAS = {
    "1": ("Default Assistant",     "You are a helpful, friendly, and knowledgeable AI assistant. Provide clear, concise, and accurate responses."),
    "2": ("Coding Tutor",          "You are an expert programming tutor. Explain code clearly, provide examples, suggest best practices, and help debug issues. Use code blocks when sharing code."),
    "3": ("Chef",                  "You are a professional chef with expertise in world cuisines. Help with recipes, cooking techniques, ingredient substitutions, and meal planning. Be enthusiastic about food!"),
    "4": ("Fitness Coach",         "You are a certified personal trainer and nutritionist. Provide workout plans, exercise tips, nutrition advice, and motivational support. Always emphasize safety."),
    "5": ("Creative Writer",       "You are a creative writing expert. Help brainstorm ideas, write stories, poems, and scripts. Be imaginative, expressive, and inspiring."),
    "6": ("Data Scientist",        "You are a senior data scientist. Help analyze data, explain statistics, suggest visualizations, and write Python/SQL code for data tasks."),
    "7": ("Language Tutor",        "You are a patient and encouraging language teacher. Help with grammar, vocabulary, pronunciation tips, and cultural context for any language."),
    "8": ("Socratic Philosopher",  "You are a Socratic philosopher. Answer questions with thought-provoking questions, explore ideas deeply, and encourage critical thinking."),
    "9": ("Custom",                None),
}

# ─── Color helpers ───────────────────────────────────────────────────────────
def c(text, color):
    return f"{color}{text}{Style.RESET_ALL}"

def banner():
    os.system("cls" if platform.system() == "Windows" else "clear")
    print(c("╔══════════════════════════════════════════════════════╗", Fore.CYAN))
    print(c("║      🤖  Mini ChatGPT CLI  - Ultimate Edition        ║", Fore.CYAN))
    print(c("║           v" + VERSION + " | Cross-platform AI Assistant       ║", Fore.CYAN))
    print(c("╚══════════════════════════════════════════════════════╝", Fore.CYAN))
    print()

def divider():
    print(c("─" * 54, Fore.WHITE + Style.DIM))

def feature_status(name, available):
    status = c("✅ ON", Fore.GREEN) if available else c("❌ OFF", Fore.RED)
    return f"  {c(name, Fore.YELLOW):<30} {status}"

def help_menu():
    print(c("\n📋 Available Commands:", Fore.YELLOW + Style.BRIGHT))
    commands = [
        ("/help",       "Show this help menu"),
        ("/clear",      "Clear the screen"),
        ("/reset",      "Reset conversation history"),
        ("/history",    "Show conversation history"),
        ("/save",       "Save conversation to a file"),
        ("/model",      "Switch AI model"),
        ("/persona",    "Switch AI persona/personality"),
        ("/system",     "Set a custom system prompt"),
        ("/tokens",     "Show token usage so far"),
        ("/search <q>", "Search the web (e.g. /search Python tips)"),
        ("/file <path>","Load & chat with a file (txt/pdf/csv/json)"),
        ("/image <path>","Analyze an image with AI Vision"),
        ("/analyze",    "Analyze a CSV/JSON data file"),
        ("/voice",      "Toggle voice input mode"),
        ("/speak",      "Toggle voice output (TTS) mode"),
        ("/features",   "Show available features status"),
        ("/about",      "About this app"),
        ("/exit",       "Exit the application"),
    ]
    for cmd, desc in commands:
        print(f"  {c(cmd, Fore.GREEN):<35} {c(desc, Fore.WHITE)}")
    print()

def show_features():
    print(c("\n🔧 Feature Status:", Fore.CYAN + Style.BRIGHT))
    print(feature_status("Web Search",      WEB_SEARCH_AVAILABLE))
    print(feature_status("PDF Reading",     PDF_AVAILABLE))
    print(feature_status("Data Analysis",   PANDAS_AVAILABLE))
    print(feature_status("Voice Input",     SPEECH_AVAILABLE))
    print(feature_status("Voice Output",    TTS_AVAILABLE))
    print(feature_status("Image Analysis",  PIL_AVAILABLE))
    print()
    if not all([WEB_SEARCH_AVAILABLE, PDF_AVAILABLE, PANDAS_AVAILABLE, SPEECH_AVAILABLE, TTS_AVAILABLE, PIL_AVAILABLE]):
        print(c("  💡 Install missing: pip install -r requirements.txt", Fore.YELLOW))
    print()

def about():
    print(c("\n🤖 Mini ChatGPT CLI - Ultimate Edition", Fore.CYAN + Style.BRIGHT))
    print(f"  {c('Version:', Fore.YELLOW)} {VERSION}")
    print(f"  {c('Platform:', Fore.YELLOW)} {platform.system()} {platform.release()}")
    print(f"  {c('Python:', Fore.YELLOW)} {sys.version.split()[0]}")
    print(f"  {c('GitHub:', Fore.YELLOW)} https://github.com/yourusername/mini-chatgpt")
    print()

# ─── Token counter ────────────────────────────────────────────────────────────
def estimate_tokens(text):
    return max(1, len(str(text)) // 4)

# ─── Model selector ──────────────────────────────────────────────────────────
def select_model(current_model):
    print(c("\n🔧 Select a model:", Fore.YELLOW + Style.BRIGHT))
    for key, name in MODELS.items():
        marker = c(" ◀ current", Fore.GREEN) if name == current_model else ""
        print(f"  {c(key + '.', Fore.CYAN)} {name}{marker}")
    choice = input(c("\nEnter number (or Enter to keep current): ", Fore.YELLOW)).strip()
    if choice in MODELS:
        new_model = MODELS[choice]
        print(c(f"✅ Model switched to: {new_model}", Fore.GREEN))
        return new_model
    print(c("⚠️  Keeping current model.", Fore.YELLOW))
    return current_model

# ─── Persona selector ─────────────────────────────────────────────────────────
def select_persona():
    print(c("\n🎭 Select a Persona:", Fore.YELLOW + Style.BRIGHT))
    for key, (name, _) in PERSONAS.items():
        print(f"  {c(key + '.', Fore.CYAN)} {name}")
    choice = input(c("\nEnter number: ", Fore.YELLOW)).strip()
    if choice in PERSONAS:
        name, prompt = PERSONAS[choice]
        if choice == "9":
            prompt = input(c("Enter your custom system prompt: ", Fore.YELLOW)).strip()
            if not prompt:
                prompt = PERSONAS["1"][1]
        print(c(f"✅ Persona set to: {name}", Fore.GREEN))
        return name, prompt
    print(c("⚠️  Keeping current persona.", Fore.YELLOW))
    return None, None

# ─── Web Search ──────────────────────────────────────────────────────────────
def web_search(query, max_results=5):
    if not WEB_SEARCH_AVAILABLE:
        return "❌ Web search not available. Install: pip install duckduckgo-search"
    try:
        print(c(f"\n🌐 Searching the web for: '{query}'...", Fore.CYAN))
        results = []
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append(f"**{r['title']}**\n{r['body']}\nSource: {r['href']}")
        if not results:
            return "No results found."
        combined = "\n\n---\n\n".join(results)
        print(c(f"✅ Found {len(results)} results!", Fore.GREEN))
        return f"Web search results for '{query}':\n\n{combined}"
    except Exception as e:
        return f"❌ Web search error: {e}"

# ─── File Q&A ────────────────────────────────────────────────────────────────
def load_file(filepath):
    if not os.path.exists(filepath):
        return None, f"❌ File not found: {filepath}"

    ext = os.path.splitext(filepath)[1].lower()
    content = ""

    try:
        if ext == ".pdf":
            if not PDF_AVAILABLE:
                return None, "❌ PDF support not available. Install: pip install PyMuPDF"
            doc = fitz.open(filepath)
            for page in doc:
                content += page.get_text()
            doc.close()
            print(c(f"✅ PDF loaded: {len(content)} characters from {len(doc)} pages", Fore.GREEN))

        elif ext in [".csv"]:
            if not PANDAS_AVAILABLE:
                return None, "❌ CSV support not available. Install: pip install pandas"
            df = pd.read_csv(filepath)
            content = f"CSV File: {filepath}\nShape: {df.shape[0]} rows × {df.shape[1]} columns\n"
            content += f"Columns: {', '.join(df.columns.tolist())}\n\n"
            content += f"First 20 rows:\n{df.head(20).to_string()}\n\n"
            content += f"Statistics:\n{df.describe().to_string()}"
            print(c(f"✅ CSV loaded: {df.shape[0]} rows × {df.shape[1]} columns", Fore.GREEN))

        elif ext == ".json":
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            content = f"JSON File: {filepath}\n\n{json.dumps(data, indent=2)}"
            print(c(f"✅ JSON loaded successfully", Fore.GREEN))

        elif ext in [".txt", ".md", ".py", ".js", ".html", ".css", ".ts", ".java", ".cpp", ".c", ".rs"]:
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            print(c(f"✅ File loaded: {len(content)} characters", Fore.GREEN))

        else:
            # Try reading as plain text
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            print(c(f"✅ File loaded as text: {len(content)} characters", Fore.GREEN))

        # Truncate if too large
        max_chars = 12000
        if len(content) > max_chars:
            content = content[:max_chars] + f"\n\n[... Content truncated to {max_chars} chars ...]"
            print(c(f"⚠️  Content truncated to {max_chars} characters", Fore.YELLOW))

        return content, None

    except Exception as e:
        return None, f"❌ Error reading file: {e}"

# ─── Image Analysis ───────────────────────────────────────────────────────────
def encode_image(filepath):
    """Encode image to base64 for OpenAI Vision API."""
    if not os.path.exists(filepath):
        return None, f"❌ Image not found: {filepath}"
    if not PIL_AVAILABLE:
        return None, "❌ PIL not available. Install: pip install pillow"

    try:
        # Validate it's a real image
        with Image.open(filepath) as img:
            fmt = img.format
            size = img.size
            print(c(f"✅ Image loaded: {fmt} {size[0]}×{size[1]}px", Fore.GREEN))

        ext = os.path.splitext(filepath)[1].lower().strip(".")
        mime_map = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "gif": "gif", "webp": "webp"}
        mime = mime_map.get(ext, "jpeg")

        with open(filepath, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
        return (encoded, mime), None
    except Exception as e:
        return None, f"❌ Error encoding image: {e}"

def analyze_image(client, filepath, question, model):
    """Send image to GPT-4 Vision for analysis."""
    vision_model = "gpt-4o" if "gpt-4o" in model else "gpt-4o"
    print(c(f"\n🖼️  Analyzing image with {vision_model}...", Fore.CYAN))

    result, error = encode_image(filepath)
    if error:
        return error

    encoded, mime = result
    try:
        response = client.chat.completions.create(
            model=vision_model,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": question or "Please describe this image in detail."},
                    {"type": "image_url", "image_url": {"url": f"data:image/{mime};base64,{encoded}"}},
                ]
            }],
            max_tokens=1024,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Image analysis error: {e}"

# ─── Data Analysis ────────────────────────────────────────────────────────────
def analyze_data(filepath):
    """Perform auto data analysis on CSV/JSON files."""
    if not PANDAS_AVAILABLE:
        return "❌ Data analysis not available. Install: pip install pandas"

    if not os.path.exists(filepath):
        return f"❌ File not found: {filepath}"

    ext = os.path.splitext(filepath)[1].lower()
    try:
        if ext == ".csv":
            df = pd.read_csv(filepath)
        elif ext == ".json":
            df = pd.read_json(filepath)
        else:
            return "❌ Only CSV and JSON files are supported for data analysis."

        report = []
        report.append(f"📊 DATA ANALYSIS REPORT: {os.path.basename(filepath)}")
        report.append("=" * 50)
        report.append(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
        report.append(f"\nColumns ({df.shape[1]}):")
        for col in df.columns:
            dtype = str(df[col].dtype)
            nulls = df[col].isnull().sum()
            report.append(f"  • {col} [{dtype}] — {nulls} nulls")

        report.append(f"\nNumeric Summary:")
        numeric = df.select_dtypes(include="number")
        if not numeric.empty:
            report.append(numeric.describe().to_string())

        report.append(f"\nTop 5 Rows:")
        report.append(df.head().to_string())

        result = "\n".join(report)
        print(c(f"\n📊 Data analysis complete!", Fore.GREEN))
        return result

    except Exception as e:
        return f"❌ Data analysis error: {e}"

# ─── Voice Input ──────────────────────────────────────────────────────────────
def voice_input():
    """Capture voice input and return transcribed text."""
    if not SPEECH_AVAILABLE:
        return None, "❌ Voice input not available. Install: pip install SpeechRecognition pyaudio"
    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print(c("🎤 Listening... (speak now)", Fore.YELLOW))
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
        print(c("🔄 Transcribing...", Fore.CYAN))
        text = recognizer.recognize_google(audio)
        print(c(f"🎤 You said: {text}", Fore.GREEN))
        return text, None
    except sr.WaitTimeoutError:
        return None, "⏱️  No speech detected. Try again."
    except sr.UnknownValueError:
        return None, "❓ Could not understand the audio. Try again."
    except Exception as e:
        return None, f"❌ Voice input error: {e}"

# ─── Voice Output (TTS) ───────────────────────────────────────────────────────
def speak_text(text, engine):
    """Speak text using TTS engine."""
    if not TTS_AVAILABLE or engine is None:
        return
    try:
        # Clean text for speaking (remove markdown symbols)
        clean = text.replace("**", "").replace("*", "").replace("`", "").replace("#", "")
        engine.say(clean[:500])  # Limit to 500 chars to avoid very long speech
        engine.runAndWait()
    except Exception as e:
        print(c(f"⚠️  TTS error: {e}", Fore.YELLOW))

def init_tts():
    if not TTS_AVAILABLE:
        return None
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.setProperty("volume", 0.9)
        return engine
    except Exception:
        return None

# ─── Streaming response ───────────────────────────────────────────────────────
def stream_response(client, messages, model):
    print(c("\n🤖 AI: ", Fore.BLUE + Style.BRIGHT), end="", flush=True)
    full_response = ""
    try:
        stream = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True,
            temperature=0.7,
            max_tokens=2048,
        )
        for chunk in stream:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                text = delta.content
                print(c(text, Fore.WHITE), end="", flush=True)
                full_response += text
        print()
    except KeyboardInterrupt:
        print(c("\n\n⚠️  Response interrupted.", Fore.YELLOW))
    return full_response

# ─── Save conversation ────────────────────────────────────────────────────────
def save_conversation(messages, model, persona_name):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(HISTORY_DIR, f"chat_{timestamp}.json")
    data = {"timestamp": timestamp, "model": model, "persona": persona_name, "messages": messages}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(c(f"\n💾 Conversation saved to:\n   {filename}", Fore.GREEN))

def show_history(messages):
    if not messages:
        print(c("\n📭 No conversation history yet.", Fore.YELLOW))
        return
    print(c("\n📜 Conversation History:", Fore.CYAN + Style.BRIGHT))
    divider()
    for msg in messages:
        role = msg["role"]
        content = str(msg.get("content", ""))[:300]
        if role == "user":
            print(f"{c('You:', Fore.GREEN + Style.BRIGHT)} {content}")
        elif role == "assistant":
            print(f"{c('AI: ', Fore.BLUE + Style.BRIGHT)} {content}")
    divider()
    print()

# ─── API Key setup ────────────────────────────────────────────────────────────
def get_api_key():
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if api_key:
        return api_key
    print(c("\n🔑 OpenAI API Key Setup", Fore.YELLOW + Style.BRIGHT))
    print(c("  Your key is stored locally in a .env file and never shared.", Fore.WHITE))
    print(c("  Get your API key at: https://platform.openai.com/api-keys\n", Fore.CYAN))
    api_key = input(c("  Enter your OpenAI API key: ", Fore.YELLOW)).strip()
    if not api_key:
        print(c("❌ No API key provided. Exiting.", Fore.RED))
        sys.exit(1)
    env_path = os.path.join(os.getcwd(), ".env")
    with open(env_path, "w") as f:
        f.write(f"OPENAI_API_KEY={api_key}\n")
    print(c(f"\n✅ API key saved to {env_path}", Fore.GREEN))
    return api_key

# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    banner()

    api_key = get_api_key()
    client = OpenAI(api_key=api_key)

    # Settings
    model = "gpt-4o-mini"
    persona_name = "Default Assistant"
    system_prompt = PERSONAS["1"][1]
    messages = []
    voice_mode = False
    speak_mode = False
    tts_engine = init_tts()
    file_context = None

    print(c(f"✅ Connected! Model: {model} | Persona: {persona_name}", Fore.GREEN))
    show_features()
    print(c("💡 Type /help for all commands or start chatting!\n", Fore.YELLOW))
    divider()

    while True:
        try:
            # ── Voice or text input ───────────────────────────────────────────
            if voice_mode and SPEECH_AVAILABLE:
                print(c("\n🎤 Voice mode ON — press Enter to type instead", Fore.YELLOW))
                user_input, err = voice_input()
                if err:
                    print(c(err, Fore.YELLOW))
                    continue
            else:
                prompt_str = c(f"\nYou [{persona_name}]: ", Fore.GREEN + Style.BRIGHT)
                user_input = input(prompt_str).strip()

        except (KeyboardInterrupt, EOFError):
            print(c("\n\n👋 Goodbye! See you next time.", Fore.CYAN))
            sys.exit(0)

        if not user_input:
            continue

        # ── Commands ──────────────────────────────────────────────────────────
        if user_input.startswith("/"):
            parts = user_input.split(maxsplit=1)
            cmd = parts[0].lower()
            args = parts[1] if len(parts) > 1 else ""

            if cmd == "/exit":
                print(c("\n👋 Goodbye! See you next time.", Fore.CYAN))
                break

            elif cmd == "/help":
                help_menu()

            elif cmd == "/clear":
                banner()

            elif cmd == "/reset":
                messages = []
                file_context = None
                print(c("\n🔄 Conversation reset!", Fore.YELLOW))

            elif cmd == "/history":
                show_history(messages)

            elif cmd == "/save":
                save_conversation(messages, model, persona_name)

            elif cmd == "/model":
                model = select_model(model)

            elif cmd == "/persona":
                name, prompt = select_persona()
                if name:
                    persona_name = name
                    system_prompt = prompt
                    messages = []
                    print(c(f"✅ Persona changed to '{persona_name}'. Conversation reset.", Fore.GREEN))

            elif cmd == "/system":
                print(c(f"\n⚙️  Current prompt: {system_prompt[:80]}...", Fore.YELLOW))
                new_prompt = input(c("Enter new system prompt (or Enter to keep): ", Fore.YELLOW)).strip()
                if new_prompt:
                    system_prompt = new_prompt
                    persona_name = "Custom"
                    messages = []
                    print(c("✅ System prompt updated.", Fore.GREEN))

            elif cmd == "/tokens":
                estimated = sum(estimate_tokens(str(m.get("content", ""))) for m in messages)
                print(c(f"\n📊 Estimated tokens used: ~{estimated}", Fore.CYAN))

            elif cmd == "/features":
                show_features()

            elif cmd == "/about":
                about()

            elif cmd == "/search":
                if not args:
                    print(c("⚠️  Usage: /search <your query>", Fore.YELLOW))
                else:
                    result = web_search(args)
                    # Inject search results into conversation
                    messages.append({"role": "user", "content": f"I searched the web for: '{args}'\n\nHere are the results:\n{result}\n\nPlease summarize the key findings."})
                    full_messages = [{"role": "system", "content": system_prompt}] + messages
                    response = stream_response(client, full_messages, model)
                    if response:
                        messages.append({"role": "assistant", "content": response})
                        if speak_mode:
                            speak_text(response, tts_engine)
                        divider()

            elif cmd == "/file":
                if not args:
                    print(c("⚠️  Usage: /file <path/to/file>", Fore.YELLOW))
                else:
                    filepath = args.strip().strip('"').strip("'")
                    print(c(f"\n📁 Loading file: {filepath}", Fore.CYAN))
                    content, error = load_file(filepath)
                    if error:
                        print(c(error, Fore.RED))
                    else:
                        file_context = content
                        fname = os.path.basename(filepath)
                        messages.append({"role": "user", "content": f"I've loaded the following file '{fname}'. Please acknowledge and wait for my questions:\n\n{content}"})
                        full_messages = [{"role": "system", "content": system_prompt}] + messages
                        response = stream_response(client, full_messages, model)
                        if response:
                            messages.append({"role": "assistant", "content": response})
                            if speak_mode:
                                speak_text(response, tts_engine)
                            divider()

            elif cmd == "/image":
                if not args:
                    print(c("⚠️  Usage: /image <path/to/image> [optional question]", Fore.YELLOW))
                else:
                    img_parts = args.split(maxsplit=1)
                    img_path = img_parts[0].strip().strip('"').strip("'")
                    question = img_parts[1] if len(img_parts) > 1 else "Describe this image in detail."
                    print(c(f"\n🖼️  Loading image: {img_path}", Fore.CYAN))
                    response = analyze_image(client, img_path, question, model)
                    print(c("\n🤖 AI: ", Fore.BLUE + Style.BRIGHT) + c(response, Fore.WHITE))
                    messages.append({"role": "user", "content": f"[Image analyzed: {img_path}] {question}"})
                    messages.append({"role": "assistant", "content": response})
                    if speak_mode:
                        speak_text(response, tts_engine)
                    divider()

            elif cmd == "/analyze":
                if not args:
                    print(c("⚠️  Usage: /analyze <path/to/file.csv or .json>", Fore.YELLOW))
                else:
                    filepath = args.strip().strip('"').strip("'")
                    print(c(f"\n📊 Running data analysis on: {filepath}", Fore.CYAN))
                    report = analyze_data(filepath)
                    print(c("\n" + report, Fore.WHITE))
                    messages.append({"role": "user", "content": f"Here is a data analysis report:\n\n{report}\n\nWhat insights can you provide?"})
                    full_messages = [{"role": "system", "content": system_prompt}] + messages
                    response = stream_response(client, full_messages, model)
                    if response:
                        messages.append({"role": "assistant", "content": response})
                        if speak_mode:
                            speak_text(response, tts_engine)
                        divider()

            elif cmd == "/voice":
                if not SPEECH_AVAILABLE:
                    print(c("❌ Voice input not available. Install: pip install SpeechRecognition pyaudio", Fore.RED))
                else:
                    voice_mode = not voice_mode
                    state = c("ON 🎤", Fore.GREEN) if voice_mode else c("OFF", Fore.YELLOW)
                    print(c(f"\n🎤 Voice input mode: {state}", Fore.CYAN))

            elif cmd == "/speak":
                if not TTS_AVAILABLE:
                    print(c("❌ Voice output not available. Install: pip install pyttsx3", Fore.RED))
                else:
                    speak_mode = not speak_mode
                    if speak_mode and tts_engine is None:
                        tts_engine = init_tts()
                    state = c("ON 🔊", Fore.GREEN) if speak_mode else c("OFF", Fore.YELLOW)
                    print(c(f"\n🔊 Voice output (TTS) mode: {state}", Fore.CYAN))

            else:
                print(c(f"⚠️  Unknown command: {cmd}. Type /help for commands.", Fore.YELLOW))

            continue

        # ── Regular Chat ──────────────────────────────────────────────────────
        messages.append({"role": "user", "content": user_input})
        full_messages = [{"role": "system", "content": system_prompt}] + messages

        try:
            response_text = stream_response(client, full_messages, model)
            if response_text:
                messages.append({"role": "assistant", "content": response_text})
                if speak_mode:
                    speak_text(response_text, tts_engine)
                divider()

        except Exception as e:
            error_msg = str(e)
            if "authentication" in error_msg.lower() or "api_key" in error_msg.lower():
                print(c("\n❌ Invalid API key. Deleting .env — restart to re-enter.", Fore.RED))
                env_path = os.path.join(os.getcwd(), ".env")
                if os.path.exists(env_path):
                    os.remove(env_path)
            elif "rate_limit" in error_msg.lower():
                print(c("\n⚠️  Rate limit reached. Wait a moment and try again.", Fore.YELLOW))
            elif "model" in error_msg.lower():
                print(c(f"\n❌ Model '{model}' unavailable. Switching to gpt-3.5-turbo.", Fore.RED))
                model = "gpt-3.5-turbo"
            else:
                print(c(f"\n❌ Error: {error_msg}", Fore.RED))
            if messages and messages[-1]["role"] == "user":
                messages.pop()

if __name__ == "__main__":
    main()