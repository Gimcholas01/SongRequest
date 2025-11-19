from selenium import webdriver
from selenium.webdriver.firefox.firefox_profile import FirefoxProfile
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from time import sleep

options = Options()
firefox_profile = FirefoxProfile("/home/gamejam-ubuntu/.mozilla/firefox/mu3ay9jt.default-release-1")
options.profile = firefox_profile

driver = webdriver.Firefox(options=options)

sleep(2)

def visitUrl(url, allowedUrl=""):

    # this url check might not be working, to be tested
    if url not in allowedUrl and allowedUrl != "":
        return

    driver.get(url)

    sleep(1)

    playButton = driver.find_element(By.CLASS_NAME, "ytp-large-play-button")
    playButton.click()

    while True:
        try:
            driver.find_element(By.CSS_SELECTOR, '[data-title-no-tooltip="Replay"]')
            break   # Found it → exit loop
        except:
            sleep(1)


visitUrl("https://www.youtube.com/watch?v=vvvvcpwFw5o")

driver.quit()
