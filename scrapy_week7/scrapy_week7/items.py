'''
Define the titles of each scraped item, also the order in which they're formatted in the json file
'''

import scrapy

class ScrapyWeek7Item(scrapy.Item):
    year = scrapy.Field()
    winner = scrapy.Field()
    winning_party = scrapy.Field()
    second = scrapy.Field()
    third = scrapy.Field()
    turnout = scrapy.Field()
    popular_vote_to_winner = scrapy.Field()
    ECV_of_winner = scrapy.Field()
    total_ECV = scrapy.Field()
    ECV_proportion = scrapy.Field()
    second_popular_vote = scrapy.Field()
    top_two_vote_share = scrapy.Field()
    closest_state = scrapy.Field()
    closest_state_margin = scrapy.Field()
    num_close_states = scrapy.Field()
    incumbent = scrapy.Field()
    incumbent_stood = scrapy.Field()
    incumbent_won = scrapy.Field()
    previous_party = scrapy.Field()
    incumbent_party_won = scrapy.Field()
    pass

