# Data Engineering Tutor 🎓

An AI-powered chatbot designed to help students learn Data Engineering concepts through interactive conversations.

## Features

- AI-powered responses using Groq API.
- Specialized System Prompt for Data Engineering.
- Conversation Memory using LangChain.
- Streaming responses for a better user experience.
- Interactive chat interface built with Streamlit.
- Supports SQL, Python, ETL, Data Warehousing, and Big Data topics.

## Technologies

- Python
- LangChain
- LangChain-Groq
- Groq API
- Streamlit
- python-dotenv

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/moaaz256/data-engineering-tutor.git
   cd data-engineering-tutor
   ```

2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Deployment

Deployed using Streamlit Community Cloud.
https://data-engineering-tutor.streamlit.app/

## Author

Moaaz Hamada
