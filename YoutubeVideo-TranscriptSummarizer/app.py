import streamlit as st
from dotenv import load_dotenv
load_dotenv()
import os
import google.generativeai as genai

from youtube_transcript_api import YouTubeTranscriptApi

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

prompt = """You are a Youtube Video summarizer.You will be taking the transcript text and summarizing the entire video and provide the important summary in points within 300 words.Please provide the summary of the text given here : """

#Getting the transcript video from youtube
def extract_transcript_details(youtube_video_url):
    try:
        # Handles standard links, shared links, and shorts
        if "v=" in youtube_video_url:
            video_id = youtube_video_url.split("v=")[1].split("&")[0].split("?")[0]
        elif "youtu.be/" in youtube_video_url:
            video_id = youtube_video_url.split("youtu.be/")[1].split("?")[0]
        else:
            video_id = youtube_video_url.split("/")[-1].split("?")[0]

        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        transcript_obj  = transcript_list.find_transcript(['en',"hi"])
        transcript_data = transcript_obj.fetch()

        transcript = " ".join([i.text for i in transcript_data])

        return transcript
    
    except Exception as e:
        raise e
 
 #Getting the summary based on prompt for google gemini pro
def generate_gemini_content(transcript_text,prompt):

    model = genai.GenerativeModel("gemini-1.5-flash")
    response= model.generate_content(prompt+transcript_text)
    return response.text

st.title("Youtube Transcript Summarizer")
youtube_link = st.text_input("Enter the Video URL:")

if youtube_link:
    # Use the same logic here to get a clean ID for the thumbnail
    if "v=" in youtube_link:
        video_id = youtube_link.split("v=")[1].split("&")[0].split("?")[0]
    elif "youtu.be/" in youtube_link:
        video_id = youtube_link.split("youtu.be/")[1].split("?")[0]
    else:
        video_id = youtube_link.split("/")[-1].split("?")[0]
        
    st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", use_container_width=True)

if st.button("Get detailed Note:"):
   transcript_text= extract_transcript_details(youtube_link)

   if transcript_text:
      summary =generate_gemini_content(transcript_text,prompt)         
      st.markdown("## Detailed note:")
      st.write(summary)
                  