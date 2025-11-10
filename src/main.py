from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import time
import json

#settings
url = "https://www.zoopla.co.uk/"
if __name__=="__main__":

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(url)

        cookie_button = page.locator("#accept")
        cookie_button.click()
        search_input = page.locator("._1xvvvlo0.fjlmpi8")
        search_input.fill("Holborn, London")

        # Press Enter
        page.keyboard.press("Enter")
        time.sleep(2)
        #try:
            #pop_up_x_button = page.locator(".v5ylzz1.v5ylzz4.v5ylzz9")
           # pop_up_x_button.click()
       # except:
          #  pass




        listing_urls = []
        listing_cards = page.locator("._19tyedx0").all()

        for i, card in enumerate(listing_cards, 1):
            link_element = card.locator("a").first
            href = link_element.get_attribute("href")

            if href.startswith("/"):
                full_url = f"{url}{href}"
            else:
                full_url = href



            listing_urls.append(full_url)
            print(full_url)

            #extracting data

            listing_data = {
                "url": listing_urls,
                "title": None,
                "address": None,
                "price": None
                "description": None,
                "bedrooms": None,
                "bathrooms": None,
                "receptions": None,
                "epc_rating": None,
                "image_url": None,
                "tags": []
            }
        
        #extract title
        try:
            title_element = page.locator("h1.fjlmpi8._1kxlhi28").first
            listing_data["title"] = title_element.inner_text().strip()
        except:
            listing_data["title"] = ""

        #extract address
        try:
            address_element = page.locator("address._1olqsf98")
            listing_data["address"] = address_element.inner_text().strip()
        except:
            listing_data["address"] = ""

        #extract price 
        #try:
         #   price_element = page.locator("p.fjlm")
    listing_data.append(listing_items)


    time.sleep(60)

json.dumps(listing_data)
