# Scrapy settings for scrollscraper project
BOT_NAME = "scrollscraper"

SPIDER_MODULES = ["scrollscraper.spiders"]
NEWSPIDER_MODULE = "scrollscraper.spiders"

ADDONS = {}

# Crawl responsibly
ROBOTSTXT_OBEY = True

# Concurrency settings
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Export encoding
FEED_EXPORT_ENCODING = "utf-8"

# -------------------------
# PLAYWRIGHT SETTINGS START
# -------------------------
# Use Playwright for JS-rendered websites
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}

# Async reactor for Playwright
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"

# Browser type
PLAYWRIGHT_BROWSER_TYPE = "chromium"

# Launch options
PLAYWRIGHT_LAUNCH_OPTIONS = {
    "headless": True,  # run browser in headless mode
}

# Navigation timeout (milliseconds)
PLAYWRIGHT_DEFAULT_NAVIGATION_TIMEOUT = 30000
# -------------------------
# PLAYWRIGHT SETTINGS END
# -------------------------

# Optional: set a custom user-agent
USER_AGENT = "scrollscraper (Learning Project)"

ITEM_PIPELINES = {
    "scrollscraper.pipelines.QuotesPipeline": 300,
}
