# pip install selenium webdriver-manager
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from os import getcwd

# Chrome options
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--use-fake-ui-for-media-stream")

# Start driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Open local HTML file
website = f"{getcwd()}\\index.html"
driver.get(f"file:///{website}")

rec_file = f"{getcwd()}\\input.txt"

def listen_once():
    try:
        # Click start button
        start_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.ID, 'startButton'))
        )
        start_button.click()
        print("Listening...")

        # Wait until text appears in #output
        output_element = WebDriverWait(driver, 30).until(
            lambda d: d.find_element(By.ID, 'output').text.strip() != ""
        )

        # Get text
        output_text = driver.find_element(By.ID, 'output').text.strip()

        if output_text:
            with open(rec_file, "w", encoding="utf-8") as file:
                file.write(output_text.lower())
            print("User:", output_text)

    except Exception as e:
        print("Error:", e)

listen_once()
