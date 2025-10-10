import undetected_chromedriver as uc
from undetected_chromedriver import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from os import system
import json, requests

class Scrapp_TrustPilot():
    def __init__(self):
        self.driver = uc.Chrome(headless=True)
        
        self.domain = "https://fr.trustpilot.com/"
        self.categories_link = f"{self.domain}/categories"
        self.restaurent_link_list = f"{self.domain}/categories/restaurants_bars"
        self.review_link = f"{self.domain}/review"

        self.page = 1
        self.max_review = 10000

        with open('data/trust_review_scrap.json', 'r') as f:
            self.review: dict = json.load(f)
            f.close()

    def _get_categories(self):
        self.driver.get(self.categories_link)
        sleep(1)

    def _get_restau_list(self, page : int = 1):
        self.driver.get(f"{self.restaurent_link_list}?page={page}")
        sleep(1)

    def _get_review_link(self):
        self.restaurent_list = []
        elems = self.driver.find_elements(By.XPATH, "//a[@href]")
        for elem in elems:
            get_href = elem.get_attribute('href')
            if get_href.find("/review/") != -1: self.restaurent_list.append(get_href)

    def _get_review(self, review_link: str):
        page=1
        
        while page < 11:
            for i in range(1, 6):
                response = requests.get(f"{review_link}?page={page}&stars={i}").status_code
                if i == 3 or response == 404:
                    continue

                if len(self.review['pos']) <= self.max_review:          
                    if page == 1: self.driver.get(f"{review_link}?stars={i}")
                    else: self.driver.get(f"{review_link}?page={page}&stars={i}")
                elif len(self.review['pos']) >= self.max_review and i >= 4:
                    continue

                if len(self.review['neg']) <= self.max_review:
                    if page == 1: self.driver.get(f"{review_link}?stars={i}")
                    else: self.driver.get(f"{review_link}?page={page}&stars={i}")
                elif len(self.review['neg']) >= self.max_review and i <= 2:
                    continue

                try:
                    WebDriverWait(self.driver, 5).until(
                        EC.visibility_of_element_located((By.XPATH, "//article[@class='CDS_Card_card__485220 styles_reviewCard__Qwhpy']"))
                    )

                except:
                    continue

                section = self.driver.find_element(By.XPATH, "//section[@class='styles_reviewListContainer__2bg_p']")
                all_article = section.find_elements(By.XPATH, "//p[@data-service-review-text-typography]")
                for article in all_article:
                    try:
                        rating = int(article.find_element(By.XPATH, "//div[@data-service-review-rating]").get_attribute('data-service-review-rating'))
                        if rating >= 4 and len(self.review["pos"]) < self.max_review:
                            self.review["pos"].append(article.text)
                        elif rating <= 2 and not len(self.review["neg"]) > self.max_review:
                            self.review["neg"].append(article.text)

                    except:
                        pass
                self.write()
            page+=1
        self.write()

    def write(self): 
        system("clear")
        print(f"{len(self.review['pos'])} pos / {len(self.review['neg'])} neg - {self.max_review}")

    def auto(self):
        index = 0
        self._get_restau_list(self.page)
        self._get_review_link()
        
        while True:
            if len(self.review["pos"]) >= self.max_review and len(self.review['neg']) >= self.max_review:
                break

            self._get_review(self.restaurent_list[index])

            index+=1
            if index > len(self.restaurent_list)-1:
                if input("Continue ?: ") == "1":
                    self.page += 1
                    self._get_restau_list(self.page)
                    self._get_review_link()
                    index=0
                else:
                    break

review = Scrapp_TrustPilot()
try:
    review.auto()
except Exception as e:
    print(e)

print('you')

review.review['page'] = review.page

with open("data/trust_review_scrap.json", "w") as f:
    json.dump(review.review, f, indent=4)
    f.close()

