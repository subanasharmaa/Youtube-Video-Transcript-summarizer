# YouTube Video Transcript Summarizer

This tool extracts transcripts from YouTube videos and generates concise summaries using Google's Generative AI and Streamlit for UI.

## Features
- Automatic transcript extraction from YouTube URLs.
- AI summarization using Google Gemini.
- Fast and lightweight Python implementation.
- Provides the thumbnail image of the URL.

## Installation

1.  **Clone the repository**:

    ```bash
    git clone https://github.com
    cd YOUR_REPO_NAME
    ```
2.  **Set up a virtual environment**:

    ```bash
    python -m venv venv
    # Activate on Windows:
    venv\Scripts\activate
    # Activate on macOS/Linux:
    source venv/bin/activate
    ```
3.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

## Setup

1.  Obtain a Google Gemini API Key from [Google AI Studio](https://aistudio.google.com/).
2.  Create a `.env` file in the root directory.
3.  Add the key to the `.env` file:

    ```text
    GOOGLE_API_KEY=your_actual_api_key_here
    ```

## Usage

Run the main script and provide a YouTube URL when prompted:

```bash
streamlit run "filename.py"
```
## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
