import scrapy  # Main Scrapy library for spiders and requests
from scrapy_playwright.page import PageMethod  # Used to define browser actions in Playwright

class ScrollSpider(scrapy.Spider):
    name = "scroll"  # Unique name of the spider (used with `scrapy crawl scroll`)

    # First function to start requests
    def start_requests(self):
        # Send initial request to the infinite scroll page
        yield scrapy.Request(
            url="https://quotes.toscrape.com/scroll",  # URL of the JS-powered page
            meta={
                "playwright": True,  # Enable Playwright browser for this request
                "playwright_include_page": True,  # Allow access to the browser page object
                "playwright_page_methods": [
                    PageMethod("wait_for_selector", ".quote"),  # Wait until at least one quote loads
                ],
            },
            callback=self.parse_scroll,  # After page loads, call this function to parse it
        )

    # This function parses the fully rendered page
    async def parse_scroll(self, response):
        page = response.meta["playwright_page"]  # Get the Playwright browser page object

        # Scroll multiple times to load all content (simulate human scrolling)
        for _ in range(10):  # Repeat scrolling 10 times
            await page.evaluate("window.scrollBy(0, document.body.scrollHeight)")  # Scroll to the bottom
            await page.wait_for_timeout(1000)  # Wait 1 second for new content to load

        # After scrolling, get the final HTML content of the page
        final_html = await page.content()  # Fully rendered HTML with JS content
        response = response.replace(body=final_html)  # Replace Scrapy response body with the rendered HTML

        # Extract quotes using CSS selectors
        for q in response.css(".quote"):  # Loop through each quote block
            yield {
                "text": q.css(".text::text").get(),  # Extract quote text
                "author": q.css(".author::text").get(),  # Extract author name
                "tags": q.css(".tag::text").getall()  # Extract list of tags
            }

        # Close the Playwright page to free resources
        await page.close()
