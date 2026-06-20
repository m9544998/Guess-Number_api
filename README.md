# Guess-Number_api
#  Guess Number Game API

A RESTful API built using Flask and SQLite.

Players guess a number and the API tells whether the guess is correct.

---

## Features

- Play Game
- Save Guess History
- View History
- Validation

---

## Technologies

- Python
- Flask
- SQLite

---

## Installation

```bash
pip install flask
python app.py
```

Server:

```text
http://127.0.0.1:5000
```

---

## Endpoints

| Method | Endpoint |
|---------|----------|
| POST | /guess |
| GET | /history |

---
## Example

```json
{
 "player_name":"Maheen",
 "number":5
}
```

Response:

```json
{
 "player":"Maheen",
 "result":"Too High"
}
```

## Author

Maheen Asad
