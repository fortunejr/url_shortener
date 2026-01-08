import random
import string
from database import get_connection

def generate_short_code(length=6):
    """
    Generates a random short code of fixed length.
    """
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def shorten_url(original_url):
    """
    Saves the original URL and generated short code into the database.
    """
    conn = get_connection()
    cursor = conn.cursor()

    short_code = generate_short_code()

    cursor.execute(
        "INSERT INTO short_urls (original_url, short_code) VALUES (?, ?)",
        (original_url, short_code)
    )

    conn.commit()
    conn.close()

    return short_code
