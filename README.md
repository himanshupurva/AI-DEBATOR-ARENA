# ⚔️ Multi-Agent Debate Arena

A sophisticated AI-powered debate platform where two AI agents (PRO and CON) engage in intellectual combat on any topic, with an impartial Judge agent providing the final verdict.

## 🚀 Features

- **Dual Agent Debate**: Watch PRO (Advocate) and CON (Critic) agents argue your topic
- **Impartial Judge**: AI Judge analyzes arguments and provides scores with reasoning
- **Real-time Updates**: See arguments appear in real-time as the debate progresses
- **Beautiful UI**: Clean, modern white theme interface
- **Dynamic Examples**: Unique debate topics that refresh on each reload
- **Click-to-Copy**: Click any example to automatically fill the input field

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** - Frontend UI
- **LangChain** - LLM orchestration
- **LangGraph** - State management and agent workflow
- **Groq** - Fast LLM inference (Llama 3.1 8B Instant)

## 📋 Prerequisites

- Python 3.10 or higher
- Groq API key ([Get one here](https://console.groq.com/))

## 🔧 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-debate-arena.git
   cd ai-debate-arena
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 🎯 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - Or manually navigate to the URL shown in the terminal

3. **Start a debate**
   - Enter a debate topic in the center input field
   - Or click one of the example topics
   - Click "🚀 Start Debate"
   - Watch the PRO and CON agents argue
   - See the Judge's final verdict

## 📁 Project Structure

```
ai-debate-arena/
├── app.py              # Streamlit UI and main application
├── agents.py           # PRO, CON, and Judge agent definitions
├── graph.py            # LangGraph state management and routing
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🎨 How It Works

1. **User Input**: User enters a debate topic
2. **PRO Agent**: Argues FOR the topic (under 50 words per turn)
3. **CON Agent**: Argues AGAINST the topic (under 50 words per turn)
4. **Alternating Turns**: Agents take turns for 6 rounds total
5. **Judge Evaluation**: Judge analyzes all arguments and outputs JSON verdict
6. **Results Display**: Winner, scores, and reasoning are displayed

## 🔑 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key | Yes |

## 📝 Example Topics

- Artificial intelligence will replace most human jobs within 20 years
- Remote work is more productive than office work
- Social media does more harm than good to society
- Cryptocurrency will replace traditional banking systems
- Climate change is the most urgent threat facing humanity

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [LangChain](https://www.langchain.com/)
- Powered by [Groq](https://groq.com/)
- UI framework: [Streamlit](https://streamlit.io/)

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

Made with ❤️ using LangGraph, LangChain, Streamlit & Groq
