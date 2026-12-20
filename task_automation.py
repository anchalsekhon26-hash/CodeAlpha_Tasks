import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv
import os

def get_sections(soup, base_url):
    sections = []
    current = None
    for tag in soup.find_all(["h1", "h2", "h3", "p", "img"]):
        if tag.name in ["h1", "h2", "h3"]:
            text = tag.get_text(" ", strip=True)
            if len(text) < 2:
                continue
            current = {"heading": text, "text": [], "images": []}
            sections.append(current)
        elif tag.name == "p" and current is not None:
            text = tag.get_text(" ", strip=True)
            if len(text) > 1:
                current["text"].append(text)
        elif tag.name == "img" and current is not None:
            src = tag.get("src") or tag.get("data-src")
            if src:
                img_url = urljoin(base_url, src)
                if not img_url.startswith("data:"):
                    current["images"].append(img_url)
    return sections

def download_images(images, folder="images"):
    os.makedirs(folder, exist_ok=True)
    headers = {"User-Agent": "Mozilla/5.0"}
    count = 0
    for i, img_url in enumerate(images, start=1):
        try:
            r = requests.get(img_url, headers=headers, timeout=10)
            if r.status_code == 200:
                ext = img_url.split("?")[0].split(".")[-1].lower()
                if ext not in ["jpg", "jpeg", "png", "gif", "webp", "svg"]:
                    ext = "png"
                path = os.path.join(folder, f"diagram_{i}.{ext}")
                f = open(path, "wb")
                f.write(r.content)
                f.close()
                count += 1
        except Exception:
            pass
    print(f"Downloaded {count} image(s) into '{folder}' folder")

def show_section(sec):
    print("\n" + sec["heading"])
    for p in sec["text"]:
        print(p)
    if sec["images"]:
        print("\nDiagrams/Images found:", len(sec["images"]))
        for img in sec["images"]:
            print("-", img)
        dl = input("Download these images? (yes/no): ").strip().lower()
        if dl == "yes":
            download_images(sec["images"])

def scrape():
    url = input("Enter website URL: ").strip()
    if not url:
        print("URL cannot be empty")
        return

    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url

    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
    except Exception as e:
        print("Error fetching website:", e)
        return

    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else "No Title Found"
    sections = get_sections(soup, url)

    print("\nTitle:", title)
    print("Total topics:", len(sections))
    if not sections:
        print("No topics found")
        return

    print("\n1. Fetch topic by number (e.g. 5)")
    print("2. Search topic by name")
    print("3. Show all topics")
    mode = input("Enter choice (1/2/3): ").strip()

    selected = []
    if mode == "1":
        for i, sec in enumerate(sections, start=1):
            print(f"{i}. {sec['heading']}")
        num = input("\nEnter topic number: ").strip()
        if num.isdigit() and 1 <= int(num) <= len(sections):
            selected = [sections[int(num) - 1]]
        else:
            print("Invalid topic number")
            return
    elif mode == "2":
        query = input("Enter sub-topic name: ").strip().lower()
        selected = [sec for sec in sections if query in sec["heading"].lower()]
        if not selected:
            print("Topic not found")
            return
    else:
        selected = sections

    for sec in selected:
        show_section(sec)

    save = input("\nSave selected topic(s) to file? (yes/no): ").strip().lower()
    if save == "yes":
        print("1. TXT")
        print("2. CSV")
        print("3. Both")
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1" or choice == "3":
            f = open("Task_Automation.txt", "w", encoding="utf-8")
            f.write("URL: " + url + "\nTitle: " + title + "\n\n")
            for sec in selected:
                f.write(sec["heading"] + "\n")
                for p in sec["text"]:
                    f.write(p + "\n")
                for img in sec["images"]:
                    f.write("Image: " + img + "\n")
                f.write("\n")
            f.close()
            print("Saved Task_Automation.txt")

        if choice == "2" or choice == "3":
            f = open("Task_Automation.csv", "w", newline="", encoding="utf-8")
            writer = csv.writer(f)
            writer.writerow(["Heading", "Paragraphs", "Images"])
            for sec in selected:
                writer.writerow([sec["heading"], " | ".join(sec["text"]), " | ".join(sec["images"])])
            f.close()
            print("Saved Task_Automation.csv")

        if choice not in ["1", "2", "3"]:
            print("Invalid choice")
    else:
        print("Not saved")

scrape()