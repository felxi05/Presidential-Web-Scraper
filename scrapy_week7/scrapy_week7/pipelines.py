'''
Takes scraped items from one link and passes them through pipelines before continuing to next item
The order of pipelines is not determined here, but in settings.py by numerical order

In this case, the order is: StringCleanerPipeline, NumericPipeline, CalculationPipeline
'''


import os
import re

import pandas as pd
import numpy as np

from itemadapter import ItemAdapter
from itertools import filterfalse



class NumericPipeline(object):
    def process_item(self, item, spider):
        '''Processes scraped numeric items, formatting them as floats or ints, and removing non-numeric characters'''
        adapt = ItemAdapter(item) 
        # item is a dict-like object, adapt is the end product of this pipeline, and input to next pipeline
        # if item values are not altered, the next pipeline takes their original values
        
        def numbers_only(input, type='float'):
            '''Removes non-numeric characters from strings, and converts to float or int'''
            if type == 'float':
                return round(float(re.sub(f'[^0-9.]', '', input)), 1)
            elif type == 'int':
                return int(re.sub(f'[^0-9.]', '', input))


        adapt['ECV_of_winner'] = numbers_only(item['ECV_of_winner'], type='int')

        adapt['total_ECV'] = numbers_only(item['total_ECV'], type='int')

        adapt['popular_vote_to_winner'] = numbers_only(item['popular_vote_to_winner'], type='float')

        if adapt['second_popular_vote'] != '\n':
                    adapt['second_popular_vote'] = numbers_only(item['second_popular_vote'], type='float')
        else:
            adapt['second_popular_vote'] = 0.0

        adapt['year'] = numbers_only(item['year'][0:4], type='int')

        adapt['turnout'] = numbers_only(item['turnout'], type='float')

        return item




class StringCleanerPipeline(object):
    def process_item(self, item, spider):
        adapt = ItemAdapter(item)

        def string_only(input):
            '''Removes non-alphabetic characters from strings'''
            return re.sub(f'[^a-z, ^A-Z]', '', input)
        
        # cleaning the closest state margin for each election, if it has one
        if item['closest_state_margin'] != None:
            if re.sub(f'[^0-9.]', '', item['closest_state_margin']) != '':
                adapt['closest_state_margin'] = round(float(re.sub(f'[^0-9.]', '', item['closest_state_margin'])), 2)
            else:
                adapt['closest_state_margin'] = None

        # cleaning the closest state for each election, if it has one
        if item['closest_state'] != None:
            adapt['closest_state'] = string_only(item['closest_state']).split(',')[0].replace('votes', '').strip()
        else:
            adapt['closest_state'] = None

        return item





class CalculationPipeline(object):
    def process_item(self, item, spider):
        '''Calculates new values from existing values, and adds them to the item'''
        adapt = ItemAdapter(item)

        # calculating incumbency
        if item['incumbent'] == item['winner']:
            adapt['incumbent_stood'] = True
            adapt['incumbent_won'] = True

        elif item['incumbent'] == item['second'] or item['incumbent'] == item['third']:
            adapt['incumbent_stood'] = True
            adapt['incumbent_won'] = False

        else:
            adapt['incumbent_stood'] = False
            adapt['incumbent_won'] = None


        # calculating party incumbency
        if item['previous_party'] == item['winning_party']:
            adapt['incumbent_party_won'] = True
        else:
            adapt['incumbent_party_won'] = False
        
        
        # calculating the vote share of the top two candidates
        adapt['top_two_vote_share'] = round((item['popular_vote_to_winner'] + item['second_popular_vote']), 1)


        # calculating the proportion of ECV won by the winner
        adapt['ECV_proportion'] = round(float((item['ECV_of_winner'] / item['total_ECV']) * 100), 1)


        # calculating the number of close states, filtering only for close states, not counties etc.
        all_close_states = [state for state in item['num_close_states'] if 'votes)' in state]
        adapt['num_close_states'] = int(len(all_close_states))
        
        return item
