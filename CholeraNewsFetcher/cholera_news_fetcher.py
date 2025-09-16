# Import necessary libraries
import requests  # For making API calls to fetch data
import pandas as pd  # For cleaning and storing data in a structured format
import os  # For handling file paths (built-in, no install needed)

# Step 1: Define constants and get API key
# Replace 'YOUR_API_KEY_HERE' with your actual NewsAPI key (e.g., '1234abcd5678efgh')
API_KEY = '278fe2e7370146f994648f106a19e1d5'
KEYWORD = 'cholera'  # The keyword provided
BASE_URL = 'https://newsapi.org/v2/everything'  # NewsAPI endpoint for searching articles
OUTPUT_FILE = 'cholera_news_data.csv'  # Where we'll store the cleaned data

# Parameters for the API request
params = {
    'q': KEYWORD,  # Search query (keyword: cholera)
    'apiKey': API_KEY,  # Your API key
    'language': 'en',  # English articles (change if needed)
    'sortBy': 'publishedAt',  # Sort by newest first
    'pageSize': 12  # Number of articles to fetch (max 100 for free tier; start small)
}

# Step 2: Fetch data from NewsAPI
print("Fetching news articles about Cholera...")
response = requests.get(BASE_URL, params=params)  # Send GET request to API

# Check if the request was successful
if response.status_code == 200:  # 200 means success
    data = response.json()  # Parse the JSON response
    articles = data.get('articles', [])  # Extract the list of articles (empty list if none)
    print(f"Fetched {len(articles)} articles successfully.")
else:
    print(f"Error fetching data: {response.status_code} - {response.text}")
    exit()  # Stop the script if there's an error

# Step 3: Clean the data
if articles:  # Only proceed if there are articles
    print("Cleaning the data...")
    
    # Create a list to hold cleaned article data
    cleaned_data = []
    
    for article in articles:
        # Extract key fields (handle missing ones with defaults)
        title = article.get('title', 'No Title')  # Article title
        description = article.get('description', 'No Description')  # Short summary
        source = article.get('source', {}).get('name', 'Unknown Source')  # News outlet name
        published_at = article.get('publishedAt', 'Unknown Date')  # Publication date
        url = article.get('url', 'No URL')  # Link to full article
        
        # Append as a dictionary (easy for pandas)
        cleaned_data.append({
            'Title': title,
            'Description': description,
            'Source': source,
            'Published At': published_at,
            'URL': url
        })
    
    # Convert to pandas DataFrame for easier cleaning
    df = pd.DataFrame(cleaned_data)
    
    # Additional cleaning:
    # Remove duplicates based on Title and URL
    df = df.drop_duplicates(subset=['Title', 'URL'])
    
    # Handle missing values (fill with 'N/A')
    df = df.fillna('N/A')
    
    # Sort by publication date (newest first)
    df = df.sort_values(by='Published At', ascending=False)
    
    print(f"Cleaned data: {len(df)} unique articles.")
else:
    print("No articles found. Try a different keyword or check API key.")
    exit()

# Step 4: Store the data
print(f"Storing data to {OUTPUT_FILE}...")
# Save to CSV file (overwrites if exists)
df.to_csv(OUTPUT_FILE, index=False)  # index=False avoids adding row numbers

# Confirm storage
if os.path.exists(OUTPUT_FILE):
    print(f"Data stored successfully in {OUTPUT_FILE}. Open it in Excel or VS Code to view.")
else:
    print("Error storing data.")
    from bs4 import BeautifulSoup