import os
import shutil
import re
import requests
from bs4 import BeautifulSoup

print("=== Python Automation Project ===")
print("1. Move all JPG files")
print("2. Extract all email addresses")
print("3. Scrape webpage title")
print("4. Run ALL tasks")
choice = input("Choose your task (1/2/3/4): ")


def move_jpg_files():
    source = r"C:\Users\HP\OneDrive\Videos\Captures"
    destination = r"C:\Users\HP\OneDrive\Pictures\Screenshots\Saved Pictures"


    os.makedirs(destination, exist_ok=True)

    count = 0
    for file in os.listdir(source):
        if file.lower().endswith(".jpg"):
            shutil.move(os.path.join(source, file),
                        os.path.join(destination, file))
            print(f"Moved: {file}")
            count += 1

    print(f"\n JPG Move Task Completed! Total moved: {count}\n")


def extract_emails():
    input_file = "test@example.com"

    output_file = "boss@company.org"

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    with open(output_file, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

    print(f"\n✔ Email Extraction Completed! Total emails found: {len(emails)}\n")


def scrape_title():
    url = "https://www.canva.com/templates"
    output_file = "title.txt"

    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.title.string.strip()

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(title)

    print(f"\n✔ Webpage Title Saved: {title}\n")


if choice == "1":
    move_jpg_files()

elif choice == "2":
    extract_emails()

elif choice == "3":
    scrape_title()

elif choice == "4":
    move_jpg_files()
    extract_emails()
    scrape_title()

else:
    print("Invalid choice!")
