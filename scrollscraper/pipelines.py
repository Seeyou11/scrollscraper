# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class ScrollscraperPipeline:
    def process_item(self, item, spider):
        return item
    
import sqlite3

class QuotesPipeline:

    def open_spider(self, spider):
        self.conn = sqlite3.connect("quotes.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS quotes (
                text TEXT,
                author TEXT,
                tags TEXT
            )
        """)

    def process_item(self, item, spider):
        tags = ", ".join(item.get("tags", []))

        self.cursor.execute("""
            INSERT INTO quotes (text, author, tags) VALUES (?, ?, ?)
        """, (item["text"], item["author"], tags))

        self.conn.commit()
        return item

    def close_spider(self, spider):
        self.conn.close()
