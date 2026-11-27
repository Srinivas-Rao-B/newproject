import re
import google.generativeai as genai
from googleapiclient.discovery import build
GEMINI_API_KEY = "AIzaSyCSv1CeKHhAXaG7VoSDny7PNQfpjP4yU2E"
YOUTUBE_API_KEY = "AIzaSyCfX7hRmEx1hSXRp5l7OcdkPBvslcc-wSo"
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
def get_clean_text(text):
    text = re.sub(r"\*\*|[*_`]", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\n\s*\n", "\n", text)
    text = re.sub(r"•", "-", text)
    return text.strip()

def get_relevant_youtube_links(topic, max_results=3):

    try:
        refined_query = f"{topic} tutorial data structure explanation"
        response = youtube.search().list(
            q=refined_query,
            part="snippet",
            type="video",
            maxResults=max_results * 2,
            order="relevance",
            relevanceLanguage="en",
            safeSearch="strict"
        ).execute()

        topic_keywords = topic.lower().split()
        filtered_results = []

        for item in response.get("items", []):
            title = item["snippet"]["title"]
            description = item["snippet"]["description"].lower()
            video_id = item["id"]["videoId"]
            if any(k in title.lower() or k in description for k in topic_keywords):
                link = f"https://www.youtube.com/watch?v={video_id}"
                filtered_results.append((title, link))
                if len(filtered_results) == max_results:
                    break
        if not filtered_results:
            for item in response.get("items", [])[:max_results]:
                title = item["snippet"]["title"]
                video_id = item["id"]["videoId"]
                link = f"https://www.youtube.com/watch?v={video_id}"
                filtered_results.append((title, link))

        return filtered_results

    except Exception as e:
        print("Error fetching YouTube links:", e)
        return []
PROMPT_SUFFIX = (
    " = Provide a short, formal, and structured academic guide. "
    "List only top educational websites and textbooks for the topic below. "
    "Do NOT include YouTube links. "
    "Use numbered format (1., 2., 3.) with clear headings like 'Websites:' and 'Textbooks:'. "
    "Start with '(hey student, welcome to vidyamitra resource planner)' "
    "and end with '(i hope you find this resource helpful. feel free to ask questions)'. "
    "Keep it concise, clean, and professional."
)
print("Chat with Gemini! Type 'exit' to quit.")
print("--------------------------------------------------\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Exiting chat. Goodbye!")
        break
    response = chat.send_message(user_input + PROMPT_SUFFIX)
    gemini_text = get_clean_text(response.text.strip())
    yt_links = get_relevant_youtube_links(user_input.strip())
    print("\n(hey student, welcome to vidyamitra resource planner)\n")
    print("STUDY TOPIC:", user_input.upper(), "\n")

    print("1. TOP WEBSITES & TEXTBOOKS:\n")
    print(gemini_text, "\n")

    print("2. VERIFIED YOUTUBE RESOURCES:\n")
    if yt_links:
        for idx, (title, link) in enumerate(yt_links, 1):
            print(f"   {idx}. {title}\n      {link}")
    else:
        print("   No directly relevant YouTube videos found for this topic.")

    print("\n(i hope you find this resource helpful. feel free to ask questions)")
    print("\n--------------------------------------------------\n")
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

def get_relevant_youtube_links(topic, max_results=3):
    try:
        query = f"{topic} data structures and algorithms tutorial"
        response = youtube.search().list(
            q=query,
            part="snippet",
            type="video",
            maxResults=max_results,
            order="viewCount",
            relevanceLanguage="en",
            safeSearch="strict"
        ).execute()

        results = []
        for item in response.get("items", []):
            title = item["snippet"]["title"]
            video_id = item["id"]["videoId"]
            link = f"https://www.youtube.com/watch?v={video_id}"
            results.append((title, link))
        return results
    except Exception as e:
        print("Error fetching YouTube links:", e)
        return []
PROMPT_SUFFIX = (
    " = Hey, I need only the top *websites* and *textbooks* "
    "for the following study topic. Do not include any YouTube links. "
    "Provide the response in a formal academic tone, with numbered points. "
    "Start with '(hey student, welcome to vidyamitra resource planner)' "
    "and end with '(i hope you find this resource helpful. feel free to ask questions)'."
)
print("Chat with Gemini! Type 'exit' to quit.")
print("-------------------------------------------------\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Exiting chat. Goodbye!")
        break

    # Step 1: Get structured websites + textbooks from Gemini
    response = chat.send_message(user_input + PROMPT_SUFFIX)
    gemini_text = response.text.strip()

    # Step 2: Fetch verified YouTube results for the topic
    yt_links = get_relevant_youtube_links(user_input.strip())

    # Step 3: Combine output neatly
    print("\nGemini (Vidyamitra Resource Planner):\n")
    print(gemini_text)

    print("\n3. Top Verified YouTube Resources:\n")
    for idx, (title, link) in enumerate(yt_links, 1):
        print(f"   {idx}. {title}\n      {link}")

    print("\n-------------------------------------------------\n")
