import google.generativeai as genai
from googleapiclient.discovery import build
import re

# ==============================
# 🔹 CONFIGURATION
# ==============================
GEMINI_API_KEY = "AIzaSyCSv1CeKHhAXaG7VoSDny7PNQfpjP4yU2E"
YOUTUBE_API_KEY = "AIzaSyCfX7hRmEx1hSXRp5l7OcdkPBvslcc-wSo"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

# ==============================
# 🔹 HELPER FUNCTIONS
# ==============================
def get_verified_youtube_videos(query, max_results=3):
    """Fetch top 3 relevant YouTube videos by view count."""
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

    search_response = youtube.search().list(
        q=query,
        part="snippet",
        maxResults=max_results,
        type="video",
        relevanceLanguage="en",
        regionCode="IN",
        safeSearch="moderate"
    ).execute()

    videos = []
    for item in search_response.get("items", []):
        video_id = item["id"]["videoId"]
        title = item["snippet"]["title"]
        url = f"https://www.youtube.com/watch?v={video_id}"
        videos.append({"title": title, "url": url})
    return videos


def format_resources(query):
    """Generate structured educational resources for a given topic."""
    # Step 1: Ask Gemini for websites and textbooks only
    prompt = f"""
    For the topic "{query}", list:
    1. Top 3 educational websites to learn it (with real working URLs)
    2. Top 3 textbooks or PDFs to refer (with valid publisher or reference links)
    Format it cleanly and formally as numbered list.
    Do NOT include YouTube or video links.
    """

    gemini_response = model.generate_content(prompt)
    text = gemini_response.text.strip()

    # Step 2: Clean up Gemini output (remove any markdown artifacts)
    text = re.sub(r"\*\*|__|[*#]", "", text)

    # Step 3: Get verified YouTube links
    youtube_results = get_verified_youtube_videos(query + " tutorial")

    # Step 4: Build structured final formatted message
    final_output = []
    final_output.append("(Hey student, welcome to Vidyamitra Resource Planner)\n")

    final_output.append(f"Here are your verified learning resources for **{query.title()}**:\n")

    final_output.append("1. **Top Websites to Refer:**")
    final_output.append(text.split("2.")[0].strip())

    final_output.append("\n2. **Top Textbooks to Refer:**")
    if "2." in text:
        final_output.append(text.split("2.")[1].strip())
    else:
        final_output.append("No textbooks found.\n")

    final_output.append("\n3. **Top Verified YouTube Resources:**")
    for idx, video in enumerate(youtube_results, 1):
        final_output.append(f"   {idx}. {video['title']}\n      {video['url']}")

    final_output.append("\n(I hope you find this resource helpful. Feel free to ask questions.)")

    return "\n".join(final_output)


# ==============================
# 🔹 MAIN CHAT LOOP
# ==============================
if __name__ == "__main__":
    print("Chat with Gemini! Type 'exit' to quit.")
    print("-------------------------------------------------\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Exiting chat. Goodbye!")
            break

        print("\nGemini (Vidyamitra Resource Planner):\n")
        result = format_resources(user_input)
        print(result)
        print("\n-------------------------------------------------\n")
