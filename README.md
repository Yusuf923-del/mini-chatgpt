<h1>🤖 Mini ChatGPT CLI — Ultimate Edition</h1><p>A powerful, cross-platform terminal chatbot powered by OpenAI's GPT models. Works seamlessly on <strong>Linux</strong>, <strong>macOS</strong>, and <strong>Windows</strong> with a rich set of features.</p><p><img src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python" alt="Python" class="e-rte-image e-imginline"> <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey" alt="Platform" class="e-rte-image e-imginline"> <img src="https://img.shields.io/badge/License-MIT-green" alt="License" class="e-rte-image e-imginline"> <img src="https://img.shields.io/badge/Powered%20by-OpenAI-412991?logo=openai" alt="OpenAI" class="e-rte-image e-imginline"> <img src="https://img.shields.io/badge/Version-2.0.0-orange" alt="Version" class="e-rte-image e-imginline"></p><hr><h2>✨ Features</h2><table class="e-rte-table"> <thead> <tr> <th>Feature</th> <th>Description</th> </tr> </thead> <tbody><tr> <td>💬 <strong>Streaming Chat</strong></td> <td>Real-time token-by-token response streaming</td> </tr> <tr> <td>🎭 <strong>Custom Personas</strong></td> <td>8 built-in AI personalities + custom prompts</td> </tr> <tr> <td>🌐 <strong>Web Search</strong></td> <td>Live DuckDuckGo search injected into context</td> </tr> <tr> <td>📁 <strong>File Q&amp;A</strong></td> <td>Chat with TXT, PDF, CSV, JSON, Markdown, code files</td> </tr> <tr> <td>🖼️ <strong>Image Analysis</strong></td> <td>GPT-4 Vision — describe, analyze, or ask about images</td> </tr> <tr> <td>📊 <strong>Data Analysis</strong></td> <td>Auto-analyze CSV/JSON with pandas statistics</td> </tr> <tr> <td>🎤 <strong>Voice Input</strong></td> <td>Speak your messages (speech-to-text)</td> </tr> <tr> <td>🔊 <strong>Voice Output</strong></td> <td>Hear AI responses (text-to-speech)</td> </tr> <tr> <td>🧠 <strong>Multi-model</strong></td> <td>Switch between GPT-3.5, GPT-4, GPT-4o, GPT-4o-mini</td> </tr> <tr> <td>💾 <strong>Save Conversations</strong></td> <td>Export chats as JSON files</td> </tr> <tr> <td>🎨 <strong>Colorful UI</strong></td> <td>Rich terminal interface with colorama</td> </tr> </tbody></table><hr><h2>📋 Requirements</h2><ul> <li>Python <strong>3.8+</strong></li> <li>An <a href="https://platform.openai.com/api-keys">OpenAI API key</a></li> </ul><hr><h2>🚀 Quick Start</h2><h3>1. Clone the Repository</h3><pre><code class="language-bash">git clone https://github.com/yourusername/mini-chatgpt.git
cd mini-chatgpt
</code></pre><h3>2. Install</h3><h4>🐧 Linux / 🍎 macOS</h4><pre><code class="language-bash">chmod +x install.sh
./install.sh
</code></pre><h4>🪟 Windows</h4><pre><code class="language-cmd">install.bat
</code></pre><h3>3. Run</h3><h4>🐧 Linux / 🍎 macOS</h4><pre><code class="language-bash">./run.sh
# or
python3 chat.py
</code></pre><h4>🪟 Windows</h4><pre><code class="language-cmd">run.bat
# or
python chat.py
</code></pre><hr><h2>🔑 API Key Setup</h2><p>On first launch you'll be prompted for your OpenAI API key — it's saved locally to <code>.env</code> and never shared.</p><p>Or set it up manually:</p><pre><code class="language-bash">cp .env.example .env
# Edit .env:
# OPENAI_API_KEY=sk-...your-key-here...
</code></pre><blockquote> <p>⚠️ <strong>Never commit your <code>.env</code> file</strong> — it's already in <code>.gitignore</code>.</p> </blockquote><hr><h2>💬 Usage &amp; Commands</h2><pre><code>╔══════════════════════════════════════════════════════╗
║      🤖  Mini ChatGPT CLI  - Ultimate Edition        ║
║           v2.0.0 | Cross-platform AI Assistant       ║
╚══════════════════════════════════════════════════════╝

You [Default Assistant]: Hello!
🤖 AI: Hi! How can I help you today?
</code></pre><h3>📋 All Commands</h3><table class="e-rte-table"> <thead> <tr> <th>Command</th> <th>Description</th> </tr> </thead> <tbody><tr> <td><code>/help</code></td> <td>Show help menu</td> </tr> <tr> <td><code>/clear</code></td> <td>Clear the screen</td> </tr> <tr> <td><code>/reset</code></td> <td>Reset conversation history</td> </tr> <tr> <td><code>/history</code></td> <td>Show conversation history</td> </tr> <tr> <td><code>/save</code></td> <td>Save conversation to JSON</td> </tr> <tr> <td><code>/model</code></td> <td>Switch GPT model</td> </tr> <tr> <td><code>/persona</code></td> <td>Switch AI persona</td> </tr> <tr> <td><code>/system</code></td> <td>Set custom system prompt</td> </tr> <tr> <td><code>/tokens</code></td> <td>Show estimated token usage</td> </tr> <tr> <td><code>/search &lt;query&gt;</code></td> <td>Search the web</td> </tr> <tr> <td><code>/file &lt;path&gt;</code></td> <td>Load a file for Q&amp;A</td> </tr> <tr> <td><code>/image &lt;path&gt; [question]</code></td> <td>Analyze an image</td> </tr> <tr> <td><code>/analyze &lt;path&gt;</code></td> <td>Auto-analyze CSV/JSON data</td> </tr> <tr> <td><code>/voice</code></td> <td>Toggle voice input</td> </tr> <tr> <td><code>/speak</code></td> <td>Toggle voice output (TTS)</td> </tr> <tr> <td><code>/features</code></td> <td>Show feature availability</td> </tr> <tr> <td><code>/about</code></td> <td>App info</td> </tr> <tr> <td><code>/exit</code></td> <td>Exit</td> </tr> </tbody></table><hr><h2>🎭 Built-in Personas</h2><table class="e-rte-table"> <thead> <tr> <th>#</th> <th>Persona</th> <th>Best For</th> </tr> </thead> <tbody><tr> <td>1</td> <td>🤖 Default Assistant</td> <td>General use</td> </tr> <tr> <td>2</td> <td>💻 Coding Tutor</td> <td>Programming help</td> </tr> <tr> <td>3</td> <td>👨‍🍳 Chef</td> <td>Recipes &amp; cooking</td> </tr> <tr> <td>4</td> <td>💪 Fitness Coach</td> <td>Workouts &amp; nutrition</td> </tr> <tr> <td>5</td> <td>✍️ Creative Writer</td> <td>Stories &amp; content</td> </tr> <tr> <td>6</td> <td>📊 Data Scientist</td> <td>Data &amp; analytics</td> </tr> <tr> <td>7</td> <td>🌍 Language Tutor</td> <td>Learning languages</td> </tr> <tr> <td>8</td> <td>🏛️ Socratic Philosopher</td> <td>Deep thinking</td> </tr> <tr> <td>9</td> <td>⚙️ Custom</td> <td>Your own prompt</td> </tr> </tbody></table><p>Switch with <code>/persona</code> at any time!</p><hr><h2>🌐 Web Search</h2><p>Search the web and get AI-summarized results:</p><pre><code>You: /search latest Python 3.13 features
🌐 Searching the web for: 'latest Python 3.13 features'...
✅ Found 5 results!
🤖 AI: Here are the key new features in Python 3.13...
</code></pre><hr><h2>📁 File Q&amp;A</h2><p>Load any file and ask questions about it:</p><pre><code>You: /file report.pdf
✅ PDF loaded: 15,432 characters from 12 pages
🤖 AI: I've loaded 'report.pdf'. What would you like to know?

You: Summarize the key findings
🤖 AI: The report highlights three main findings...
</code></pre><p><strong>Supported formats:</strong> <code>.txt</code>, <code>.pdf</code>, <code>.csv</code>, <code>.json</code>, <code>.md</code>, <code>.py</code>, <code>.js</code>, <code>.html</code>, <code>.css</code>, <code>.ts</code>, <code>.java</code>, <code>.cpp</code>, <code>.c</code>, <code>.rs</code></p><hr><h2>🖼️ Image Analysis</h2><p>Analyze any image with GPT-4 Vision:</p><pre><code>You: /image photo.jpg What objects are in this image?
🖼️  Analyzing image with gpt-4o...
✅ Image loaded: JPEG 1920×1080px
🤖 AI: The image shows a modern office with...
</code></pre><hr><h2>📊 Data Analysis</h2><p>Auto-generate statistics and get AI insights:</p><pre><code>You: /analyze sales_data.csv
📊 DATA ANALYSIS REPORT: sales_data.csv
Shape: 1,200 rows × 8 columns
...
🤖 AI: Based on the data, I can see several trends...
</code></pre><hr><h2>🎤 Voice Input &amp; Output</h2><pre><code>You: /voice          # Toggle voice input ON/OFF
You: /speak          # Toggle text-to-speech ON/OFF
</code></pre><p><strong>System requirements for voice:</strong></p><table class="e-rte-table"> <thead> <tr> <th>Platform</th> <th>Command</th> </tr> </thead> <tbody><tr> <td>Ubuntu/Debian</td> <td><code>sudo apt-get install portaudio19-dev espeak</code></td> </tr> <tr> <td>macOS</td> <td><code>brew install portaudio</code></td> </tr> <tr> <td>Windows</td> <td>Automatic (no extra steps)</td> </tr> </tbody></table><hr><h2>🔧 Available Models</h2><table class="e-rte-table"> <thead> <tr> <th>Model</th> <th>Speed</th> <th>Quality</th> <th>Cost</th> </tr> </thead> <tbody><tr> <td><code>gpt-4o-mini</code></td> <td>⚡ Fastest</td> <td>⭐⭐⭐</td> <td>💰 Cheapest</td> </tr> <tr> <td><code>gpt-3.5-turbo</code></td> <td>⚡ Fast</td> <td>⭐⭐⭐</td> <td>💰 Low</td> </tr> <tr> <td><code>gpt-4</code></td> <td>🐢 Slower</td> <td>⭐⭐⭐⭐⭐</td> <td>💰💰💰 High</td> </tr> <tr> <td><code>gpt-4o</code></td> <td>🚀 Fast</td> <td>⭐⭐⭐⭐⭐</td> <td>💰💰 Medium</td> </tr> </tbody></table><hr><h2>📁 Project Structure</h2><pre><code>mini-chatgpt/
├── chat.py            # 🧠 Main application (Ultimate Edition)
├── requirements.txt   # 📦 All dependencies
├── install.sh         # 🐧 Installer for Linux/macOS
├── install.bat        # 🪟 Installer for Windows
├── run.sh             # 🐧 Launcher for Linux/macOS
├── run.bat            # 🪟 Launcher for Windows
├── .env.example       # 🔑 API key template
├── .gitignore         # 🚫 Git ignore rules
└── README.md          # 📖 This file
</code></pre><hr><h2>🛠️ Manual Installation</h2><pre><code class="language-bash"># Clone
git clone https://github.com/yourusername/mini-chatgpt.git
cd mini-chatgpt

# Virtual environment
python3 -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate.bat     # Windows

# System audio deps (Linux)
sudo apt-get install portaudio19-dev espeak -y

# Install packages
pip install -r requirements.txt

# API key
cp .env.example .env
nano .env   # Add: OPENAI_API_KEY=sk-...

# Run!
python3 chat.py
</code></pre><hr><h2>🐛 Troubleshooting</h2><table class="e-rte-table"> <thead> <tr> <th>Error</th> <th>Fix</th> </tr> </thead> <tbody><tr> <td><code>ModuleNotFoundError</code></td> <td><code>pip install -r requirements.txt</code></td> </tr> <tr> <td><code>AuthenticationError</code></td> <td>Check your API key in <code>.env</code></td> </tr> <tr> <td><code>RateLimitError</code></td> <td>Wait a moment and retry</td> </tr> <tr> <td><code>Model not available</code></td> <td>Use <code>/model</code> → switch to <code>gpt-3.5-turbo</code></td> </tr> <tr> <td>Voice not working</td> <td>Install <code>portaudio19-dev</code> + <code>espeak</code> (Linux) or <code>portaudio</code> (macOS)</td> </tr> <tr> <td>PDF not loading</td> <td><code>pip install PyMuPDF</code></td> </tr> <tr> <td>Colors not showing (Windows)</td> <td>Use Windows Terminal or PowerShell</td> </tr> </tbody></table><hr><h2>🚀 Upload to GitHub</h2><pre><code class="language-bash">cd mini-chatgpt
git init
git add .
git commit -m "🤖 Mini ChatGPT CLI - Ultimate Edition v2.0.0"
git remote add origin https://github.com/yourusername/mini-chatgpt.git
git push -u origin main
</code></pre><hr><h2>🤝 Contributing</h2><ol> <li>Fork the repository</li> <li>Create a branch: <code>git checkout -b feature/amazing-feature</code></li> <li>Commit: <code>git commit -m 'Add amazing feature'</code></li> <li>Push: <code>git push origin feature/amazing-feature</code></li> <li>Open a Pull Request</li> </ol><hr><h2>📜 License</h2><p>MIT License — free to use, modify, and distribute.</p><hr><h2>🙏 Acknowledgements</h2><ul> <li><a href="https://openai.com">OpenAI</a> — GPT API &amp; Vision</li> <li><a href="https://github.com/deedy5/duckduckgo_search">DuckDuckGo Search</a> — Web search</li> <li><a href="https://pymupdf.readthedocs.io">PyMuPDF</a> — PDF processing</li> <li><a href="https://github.com/tartley/colorama">colorama</a> — Terminal colors</li> <li><a href="https://github.com/Uberi/speech_recognition">SpeechRecognition</a> — Voice input</li> <li><a href="https://pyttsx3.readthedocs.io">pyttsx3</a> — Text-to-speech</li> <li><a href="https://pandas.pydata.org">pandas</a> — Data analysis</li> </ul><hr><blockquote> <p>Made with ❤️ — Happy Chatting! 🤖</p> </blockquote>