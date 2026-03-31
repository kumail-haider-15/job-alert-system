from selenium import webdriver
from selenium.common import NoSuchElementException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
from random import randint
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs


def get_url_jk(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    jk = params.get("jk", [""])[0]
    return jk


#   Scraper Class
class Scraper:

    def __init__(self, job, location):
        #   Give job and location when creating object
        self.JOB = job
        self.LOCATION = location

        #   Setting up Chrome options
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.chrome_options.add_argument("--start-maximized")
        self.chrome_options.add_argument('--disable-blink-features=AutomationControlled')

        #   These help clean up the UI
        #   Make chrome automation feature off, gives navigator.webdriver = false
        self.chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        self.chrome_options.add_experimental_option('useAutomationExtension', False)

    def scrape_indeed(self):
        """Scrape job data from Indeed"""

        #   Indeed Job Data List
        data = []

        #   Indeed URL
        url = "https://pk.indeed.com"
        driver = webdriver.Chrome(options=self.chrome_options)

        driver.get(url)
        sleep(randint(4, 7))

        while True:
            try:
                input_field_job_title = driver.find_element(By.XPATH,
                                                            "/html/body/div[2]/div[1]/div/div/span/div[4]/div[1]/div/div/div/div/div/form/div/div[1]/div/div[1]/div/div/span/input")
                break
            except NoSuchElementException:
                check_box = driver.find_element(By.XPATH, '//*[@id="AOzYg6"]/div/label/input')
                check_box.click()
                sleep(60)

        input_field_job_title.send_keys(self.JOB)
        sleep(randint(2, 5))

        input_field_state = driver.find_element(By.XPATH,
                                                "/html/body/div[2]/div[1]/div/div/span/div[4]/div[1]/div/div/div/div/div/form/div/div[1]/div/div[3]/div/div/span/input")
        input_field_state.send_keys(self.LOCATION)
        sleep(randint(1, 3))

        find_jobs_button = driver.find_element(By.CLASS_NAME, "yosegi-InlineWhatWhere-primaryButton")
        find_jobs_button.click()
        sleep(30)

        #   To check if we are on the desired page by finding the date posted button whether it exists or not
        while True:
            try:
                driver.find_element(By.ID, "fromAge_filter_button")
                break
            except NoSuchElementException:
                sleep(60)

        # ******    For Debugging Purposes  ******
        # with open("debug_Indeed.html", "r", encoding="utf-8") as f:
        #     html = f.read()

        date_sorted_anchor_tag = driver.find_element(By.CLASS_NAME, "css-1cdvafk")
        date_sorted_anchor_tag.click()

        sleep(randint(6, 10))
        html = driver.page_source

        soup = BeautifulSoup(html, "html.parser")

        #   Write html in a file
        with open("debug_Indeed.html", "w", encoding="utf-8") as f:
            html = soup.prettify()
            f.write(html)

        #   Handle exception if there's no job postings
        try:
            #   Scrape all blocks of jobs
            cards = soup.select("div.job_seen_beacon")

            #   Looping cards and get only data which have href == "/rc/clk" to get rid of garbage data (duplication)
            for card in cards:
                link_tag = card.select_one('a.jcs-JobTitle[href*="/rc/clk"]')
                if not link_tag:
                    continue

                title = link_tag.get_text(strip=True)

                company_tag = card.select_one("span.css-19eicqx")
                location_tag = card.select_one("div.css-1f06pz4")

                company = company_tag.get_text(strip=True) if company_tag else None
                location = location_tag.get_text(strip=True) if location_tag else None

                #   Add Indeed url in relative link to make it functional
                link = url + link_tag["href"]

                data.append({"title": title,
                             "company": company,
                             "location": location,
                             "link": link,
                             'jk': get_url_jk(link),
                             "source": "Indeed"})

            return data


        except Exception as e:
            return f"An error occurred: {e}"

    def scrape_glassdoor(self):
        #   Login Details
        email = "kumail.work.15@gmail.com"
        password = "eRd1+0ZlQ%#DT%"
        #   Glassdoor URL
        url = "https://www.glassdoor.com/"
        driver = webdriver.Chrome(options=self.chrome_options)

        driver.get(url)
        sleep(randint(30, 40))

        continue_w_g_button = driver.find_element(By.XPATH,
                                                  "/html/body/div[1]/section[1]/div[2]/div[2]/section/div[2]/section/div[1]/div[3]/div[1]/div/button")
        continue_w_g_button.click()
        sleep(randint(24, 30))

        #   Get all windows
        window = driver.window_handles

        #   Switch to new window
        driver.switch_to.window(window[1])

        email_input = driver.find_element(By.XPATH,
                                          "/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[2]/div/div/div[1]/span/section/div/div/div[1]/div[1]/div[1]/div/div[1]/input")
        email_input.send_keys(email + Keys.ENTER)

        sleep(randint(8, 12))

        password_input = driver.find_element(By.XPATH,
                                             "/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[2]/div/div/div[1]/span/section[2]/div/div/div[1]/div[1]/div/div/div/div/div[1]/div/div[1]/input")
        password_input.send_keys(password + Keys.ENTER)
        sleep(randint(30, 40))

        driver.switch_to.window(window[0])

        jobs_a_tag = driver.find_element(By.XPATH, "/html/body/div[1]/div[3]/div/div[1]/div/ul/li[2]/a")
        jobs_a_tag.click()
        sleep(randint(10, 15))

        job_input_field = driver.find_element(By.XPATH, "/html/body/div[5]/div[1]/div/div[2]/div[1]/div[2]/input")
        job_input_field.send_keys(self.JOB)
        sleep(randint(5, 10))

        location_input_field = driver.find_element(By.XPATH, "/html/body/div[5]/div[1]/div/div[2]/div[2]/div[2]/input")
        location_input_field.send_keys(self.LOCATION + Keys.ENTER)
        sleep(randint(14, 20))

        try:
            cross_button = driver.find_element(By.CLASS_NAME, "icon-button_IconButton__8Hv90")
            cross_button.click()
            sleep(randint(5, 10))

        except NoSuchElementException:
            date_posted_button = driver.find_element(By.XPATH, "/html/body/div[5]/div[3]/div[1]/div[2]/div/button[1]")
            date_posted_button.click()

        finally:
            sleep(randint(5, 10))

            last_day_button = driver.find_element(By.XPATH,
                                                  "/html/body/div[5]/div[3]/div[1]/div[2]/div[2]/div/div[2]/ul/li[2]/button")
            last_day_button.click()

            html = driver.page_source

            # ******    For Debugging Purposes  ******
            # with open("debug_glassdoor.html", "r", encoding="utf-8") as f:
            #     html = f.read()

            soup = BeautifulSoup(html, "html.parser")

            #   Write html in a file
            with open("debug_glassdoor.html", "w", encoding="utf-8") as f:
                html = soup.prettify()
                f.write(html)