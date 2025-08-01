import scrapy

class MercadolivreSpider(scrapy.Spider):
    name = "mercadolivre"
    allowed_domains = ["lista.mercadolivre.com.br"]
    start_urls = ["https://lista.mercadolivre.com.br/tenis-de-corrida-masculino?sb=all_mercadolibre#D[A:tenis%20de%20corrida%20masculino]"]

    page_count = 1
    max_pages = 10

    def parse(self, response):
        # — extração dos produtos —
        for product in response.css('div.poly-card__content'):
            prices = product.css('span.andes-money-amount__fraction::text').getall()
            cents = product.css('span.andes-money-amount__cents::text').getall()
            yield {
                'title': product.css('span.poly-component__brand::text').get(),
                'old_price_reais': prices[0] if prices else None,
                'old_price_cents': cents[0] if cents else None,
                'new_price_reais': prices[1] if len(prices) > 1 else None,
                'new_price_cents': cents[1] if len(cents) > 1 else None,
                'brand': product.css('a.poly-component__title::text').get(),
                'reviews_rating_number': product.css('span.poly-reviews__total::text').get(),
                'reviews_amount': product.css('span.poly-reviews__rating::text').get()
            }

        
