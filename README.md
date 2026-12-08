StudySpace — AI PDF Study Assistant
StudySpace is a beginner-friendly Streamlit application inspired by document-grounded study tools. Upload multiple PDFs and use Google's Gemini Flash model to chat with your material, summarize it, create study guides and notes, prepare questions, and generate MCQ quizzes.
Features
- Upload and process up to 10 text-based PDF files (25 MB each; 500 pages each).
- Ask questions about your documents through an AI chat interface.
- Generate easy or detailed summaries.
- Create important questions with answers.
- Build an organized study guide.
- Generate short or detailed notes.
- Create MCQ quizzes with answer keys and explanations.
- Display source references in the format [filename.pdf, p. 4].
- Responsive Streamlit layout with a sidebar document library.
How it works
1. pypdf extracts text page by page from uploaded PDFs.
2. The app keeps each text section connected to its original filename and page number.
3. For chat, a lightweight keyword-matching step selects relevant sections.
4. The selected document text is sent to Gemini with instructions to answer only from the supplied sources and cite the PDF page numbers.
This is a simple educational retrieval approach, not a full vector database. Scanned/image-only PDFs are not OCR-processed. Convert them to searchable PDFs before uploading. Very large collections may be shortened to fit the model context.
Project files
studyspace/
├── app.py
├── README.md
└── requirements.txt
1. Get a Gemini API key
1. Open Google AI Studio.
2. Sign in with your Google account.
3. Create an API key from the API key section.
4. Copy the key and keep it private. Do not paste it into app.py, screenshots, or GitHub.
Gemini model names and availability can change. This project defaults to gemini-3.8-flash. If that model is not enabled for your API key or region, set GEMINI_MODEL in your secrets to a Flash model currently listed for your account in the Gemini API documentation.
2. Run locally (Windows)
Step A — Install Python
Install a current supported Python version (Python 3.11 or 3.12 is recommended) from python.org. During installation on Windows, select Add Python to PATH.
Step B — Create the project folder
1. Create a folder named studyspace on your computer.
2. Put app.py, README.md, and requirements.txt inside it.
3. Open the folder in VS Code, or open Command Prompt in that folder.
Step C — Create a virtual environment (recommended)
In Command Prompt:
python -m venv .venv
.venv\Scripts\activate
If Windows uses the Python launcher instead, try py -m venv .venv.
Step D — Install packages
python -m pip install --upgrade pip
pip install -r requirements.txt
Step E — Add your API key using Streamlit Secrets
Inside the project folder, create a folder named .streamlit. Inside it, create a file named secrets.toml.

Your folder should look like this:
studyspace/
├── .streamlit/
│   └── secrets.toml
├── app.py
├── README.md
└── requirements.txt
Put this in .streamlit/secrets.toml (replace the example with your real key):
GEMINI_API_KEY = "paste-your-real-gemini-api-key-here"
GEMINI_MODEL = "gemini-3.8-flash"
Do not add secrets.toml to GitHub. Never share your API key publicly.
Step F — Start the app
In the project folder, with your virtual environment activated:
streamlit run app.py
Streamlit will print a local URL, usually http://localhost:8501. Open it in your browser.
1. Upload one or more PDFs in the left sidebar.
2. Click Process PDFs.
3. Open a tab such as AI Chat, Summary, Questions, Study Guide, Notes, or Quiz.
To stop the app, return to Command Prompt and press Ctrl+C.
3. Upload the project to GitHub using the website (no Git commands)
1. Sign in at GitHub.
2. Click the + button in the top-right corner, then choose New repository.
3. Enter a repository name such as studyspace-ai.
4. Choose Public or Private. A public repository is easier to connect to Streamlit Community Cloud.
5. Click Create repository.
6. On the repository page, choose Add file → Create new file.
7. Name the file app.py, paste the complete contents of your local app.py, then click Commit changes.
8. Repeat Add file → Create new file for README.md and requirements.txt, pasting each file's contents and committing the changes.
9. Confirm that all three files appear in the repository's main (root) folder.
Important security check: Do not upload .streamlit/secrets.toml, your API key, .env files, or any private documents. If you accidentally publish an API key, revoke it in Google AI Studio and create a new one immediately.
4. Deploy on Streamlit Community Cloud
1. Open Streamlit Community Cloud and sign in.
2. Click Create app (or New app).
3. Choose Deploy a public app from GitHub / Deploy an app.
4. Connect GitHub if prompted and authorize Streamlit to access the repository.
5. Select your studyspace-ai repository, the main branch, and the main file path app.py.
6. Open Advanced settings before deploying if you want to configure secrets immediately.
7. In the Secrets box, paste:
   GEMINI_API_KEY = "your-real-gemini-api-key"
   GEMINI_MODEL = "gemini-3.8-flash"
8. Select a supported Python version (Python 3.11 or 3.12 is recommended if offered).
9. Click Save / Deploy.
10. Wait for the build to finish. Streamlit will provide a URL ending in streamlit.app.
If the app is already deployed and you need to add or change the key:
- Open your app's menu in the Streamlit Community Cloud workspace and select Settings.
- Open the Secrets tab.
- Paste or update the TOML values above and save. The app will restart with the new settings.
5. Configure or change the Gemini model
The default model is configured in app.py as gemini-3.8-flash. You can override it without editing code by setting GEMINI_MODEL in .streamlit/secrets.toml locally and in the Streamlit Cloud Secrets panel.

Use a model ID that is currently available to your Google AI Studio API key. Model availability may differ by account, region, and API version.
Troubleshooting
Problem	What to try
GEMINI_API_KEY not found	Check spelling and TOML syntax in .streamlit/secrets.toml; restart Streamlit.
Model not found / 404	Check the model ID available to your API key and update GEMINI_MODEL in Secrets.
Quota / rate limit error	Review your Gemini API usage and limits in Google AI Studio; wait and retry if appropriate.
PDF cannot be read	Confirm it is a valid, non-corrupt PDF and is within the file/page limits.
No selectable text found	The PDF may be scanned. Run OCR with a trusted PDF/OCR tool, then upload the searchable PDF.
Answer does not mention a section	Ask a more specific question using the topic's exact terms, or check the cited PDF page yourself.
Cloud deployment fails	Check the Streamlit app logs and confirm requirements.txt is in the repository root.


Privacy and limitations
- The PDF text selected for a task is sent to Google's Gemini API to generate a response. Do not upload confidential or sensitive documents unless you are authorized to do so.
- Uploaded PDFs are held in the running Streamlit session; this starter app does not provide permanent document storage.
- Source references are page-level references generated from extracted text. They help you verify responses but are not a guarantee that every generated claim is correct.
- Keyword retrieval is intentionally simple. It is suitable as a learning project, but a larger production app may need embeddings, a vector index, stronger document parsing, authentication, usage limits, and more extensive testing.
License
Use and modify this starter project for learning and personal projects. Review Google's Gemini API terms and Streamlit's terms before deploying publicly.# notebookLM-study-assistant
