# 📜 Quote of the Day API  

A beginner-friendly **Flask-based REST API** that serves inspirational quotes.  
Includes a JSON API **and** a minimal HTML frontend. 🚀  

![Flask](https://img.shields.io/badge/Flask-API-blue?logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9+-yellow?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features  
- 🔹 **Random Quote API** → `/random` returns a random quote in JSON  
- 🔹 **Author Lookup** → `/author/<name>` returns quotes by author  
- 🔹 **Homepage** → `/` shows available endpoints  
- 🔹 **Frontend** → `/pretty-random` displays a styled random quote  

---

## 📌 Endpoints  

| Endpoint             | Method | Description                         | Example |
|-----------------------|--------|-------------------------------------|---------|
| `/`                  | GET    | Homepage with available endpoints   | –       |
| `/random`            | GET    | Get a random quote (JSON)           | [link](http://127.0.0.1:5000/random) |
| `/author/<name>`     | GET    | Get quotes by author (JSON)         | `/author/Einstein` |
| `/pretty-random`     | GET    | Get a styled random quote (HTML)    | [link](http://127.0.0.1:5000/pretty-random) |

👉 Example JSON response from `/random`:
```json
{
  "author": "Oscar Wilde",
  "quote": "Be yourself; everyone else is already taken."
}
