
from playwright.sync_api import sync_playwright
from config import HEADLESS

class PropertyScraper:

    def __init__(self, headless: bool = HEADLESS):
        self.headless = headless
        self.browser = None

    def scrape_area(self, location: str):
        
        with sync_playwright() as pw:
            self.browser.new_page(
                viewport = {
                    "width" :1920
                    "height":1080
                }
            )

            page.add_init_script("""
                Object.defineProperty(navigator, 'webdriver',{
                                 get: () => undefined
                            });
                """)
            

        return page

        def _collect_listing_urls(self,page):
            while True:
                page_urls = []

                listings = page.locator(SELECTORS['listing_card']).all()
                