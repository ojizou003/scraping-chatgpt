import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep


def get_chatgpt_answer(query: str) -> str:
    url = "https://chatgpt.com/ja-JP/"

    options = Options()
    options.binary_location = "/usr/bin/chromium-browser"  # Chromium のパス
    service = Service("/usr/bin/chromedriver")  # chromedriverのパス

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)
    sleep(1)
    input_field = driver.find_element(By.CLASS_NAME, "placeholder")
    input_field.click()
    input_field.send_keys(query)
    driver.find_element(By.ID, "composer-submit-button").click()

    # Wait for all elements to appear
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".flex")))
    sleep(10)
    answer_list = driver.find_element(By.CSS_SELECTOR, ".flex").text.split("\n")[6:-8]
    answer = "\n".join(answer_list)
    driver.quit()
    return answer


def main():
    if len(sys.argv) < 2:
        print("使い方: python main.py \"質問内容\"")
        print("例: python main.py \"特定扶養親族とは？\"")
        sys.exit(1)
    
    query = " ".join(sys.argv[1:])
    answer = get_chatgpt_answer(query)
    print(answer)


if __name__ == "__main__":
    main()
