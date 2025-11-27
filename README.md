# Habr Web-Scraping Project

A small educational project built for practicing Python web-scraping techniques.  
The script collects fresh articles from **Habr**, extracts preview data, optionally loads full article text, filters them by specific keywords, and saves the results into a JSON file.

---

## 📦 Project Structure

```
HW_WEB_SCRAPING/
│
├── APISettings/
│   └── APISettings.py
│
├── FileWork/
│   ├── habr_paje.json
│   └── put_info_into_file.py
│
├── Soup/
│   └── Soup.py
│
├── README.md
├── requirements.txt
└── run_cod.py

```

---

## 🧠 Description

This mini-project demonstrates:

- basic HTTP requests with **requests**
- browser header spoofing via **fake-headers**
- HTML parsing with **BeautifulSoup**
- extracting preview article blocks from the main Habr page
- loading full article content
- filtering articles by keywords
- saving structured data into a JSON file
- simple logging, basic error handling, and modular project structure

Everything is written in a clean, simple form to match an educational environment.

---

## 🚀 Installation

To install all required dependencies, run:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

Start the main script:

``python run_cod.py``

The script will:

1. Load the main Habr page  
2. Extract article blocks  
3. Load full text when needed  
4. Filter by keywords  
5. Save all matched articles into **habr_paje.json**  
6. Print the results in the console  

---

## 📁 Output Format

The final JSON file contains a list of objects:

```json
{
    "header": "Article title",
    "data": "Publication time",
    "link": "https://habr.com/.../",
    "article_text": "Full article content..."
}
```

---

## 📌 Note

This project is designed for learning only.  
It avoids unnecessary complexity and focuses on readable structure and clear logic.

---

## ✍️ Author Notes

This project is just a small step forward.
If something stops working, it's most likely because Habr changed its layout again (please don’t blame the developer). 🙂