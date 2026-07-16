'''
Specifies the rules for which links to follow and which data to scrape from each page, then sends the results to pipelines.py as an item object
'''


import scrapy

from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule
from scrapy_week7.items import ScrapyWeek7Item

class WikiscraperSpider(CrawlSpider):
    name = 'Presidential_scraper'
    allowed_domains = ['en.wikipedia.org']
    start_urls = ['https://en.wikipedia.org/w/index.php?title=Special:Search&limit=5000&offset=0&ns0=1&search=intitle%3A%22presidential+election%22&advancedSearch-current=%7B%22fields%22%3A%7B%22intitle%22%3A%22presidential+election%22%7D%7D']

    link_extractor = LinkExtractor( restrict_css='div.mw-search-result-heading > a',
                                    allow=['United_States_presidential_election'],
                                    deny=['in', '2024', '2028', 'United_States_presidential_election_'])
    # gathers links from page, allowing only URLs which match the css selector, and contain allow phrase in URL
    # denies URLs strings in deny list, including yet to happen elections
    
    
    wikirules = Rule(link_extractor, 
                     callback='parse_item', 
                     follow=False)
    # uses link extractor to gather links, then calls parse_item to scrape data, does not follow links from each page any further

    rules = (wikirules,)


    def parse_item(self, response):
        yield {
            # yield returns an item object, in a dict like form where the keys are defined below

    'year': response.css('#firstHeading > span ::text').get().replace(' United States presidential election', ''),

    'winner': response.xpath('//tr[th[contains(text(), "Nominee")]]/td/b/a/text()').get(),
    'winning_party': response.xpath('//tr[th[contains(text(), "Party")]]/td/a/text()').get(),

    'second': response.xpath('//tr[th[contains(text(), "Nominee")]]/td/a/text()').get(),
    'third': response.xpath('//tr[th[contains(text(), "Nominee")]]/td[3]/a/text()').get(),

    'turnout': response.xpath('//tr[th[contains(text(), "Turnout")]]/td/text()').get().replace('%', ''),

    'popular_vote_to_winner': response.xpath('//tr[th[contains(text(), "Percentage")]]/td[1]').css(' ::text').get().replace('%', ''),

    'ECV_of_winner': response.xpath('//tr[th[contains(text(), "Electoral")]]/td').css('::text').get(),
    'total_ECV': response.css('th.infobox-header').css('::text').get(),

    'second_popular_vote': response.xpath('//tr[th[contains(text(), "Percentage")]]/td[2]').css('::text').get().replace('%', ''),

    'previous_party': response.xpath('//td[b[contains(text(), "President before election")]]/p/a[2]/text()').get(),
    'incumbent': response.xpath('//td[b[contains(text(), "President before election")]]').css('p a::text').get(),
    
    'closest_state': response.xpath('//*[span="Close states"]/following-sibling::ol[1]').css('li b ::text').get(),
    'closest_state_margin': response.xpath('//*[span="Close states"]/following-sibling::ol[1]').css('li b ::text').get(),
    'num_close_states': response.xpath('//*[span="Close states"]/following-sibling::ol').css('li b ::text').getall()
}
