import os, re, feedparser, requests 
TOKEN = os.environ["TELEGRAM_TOKEN"] 
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"] 
SKILLS = ["react", "laravel", "php", "node", "mongodb", "javascript", "full 
stack", "fullstack"] 
BLOCK = ["united states only", "us only", "usa only", "senior", "lead"] 
JOB_FEEDS = [ 
"https://himalayas.app/jobs/rss", 
] 
NEWS_FEEDS = [ 
"https://laravel-news.com/feed", 
"https://react.dev/rss.xml", 
] 
def send(text): 
requests.post( 
f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
data={"chat_id": CHAT_ID, "text": text[:4000], 
"disable_web_page_preview": True}, 
timeout=30, 
) 
1 / 4
def score(entry): 
text = (entry.get("title", "") + " " + entry.get("summary", "")).lower() 
if any(b in text for b in BLOCK): 
return 0 
return sum(1 for s in SKILLS if s in text) 
def jobs(): 
found = [] 
for url in JOB_FEEDS: 
for e in feedparser.parse(url).entries: 
s = score(e) 
if s >= 2: 
found.append((s, e.title, e.link)) 
found.sort(reverse=True) 
return found[:10] 
def news(): 
items = [] 
for url in NEWS_FEEDS: 
for e in feedparser.parse(url).entries[:3]: 
items.append((e.title, e.link)) 
return items 
if __name__ == "__main__": 
j = jobs() 
msg = "Jobs for you today:\n\n" 
msg += "\n\n".join(f"{t}\n{l}" for _, t, l in j) if j else "No good 
matches today." 
send(msg) 
n = news() 
if n: 
send("Tech news:\n\n" + "\n\n".join(f"{t}\n{l}" for t, l in n))
