# **Week 7 Summative - Presidential Elections**
The data was scraped through the advanced search on wikipedia for presidential elections, returning over 4,000 results, which can be accessed [here](https://en.wikipedia.org/w/index.php?title=Special:Search&limit=20&offset=0&ns0=1&search=intitle%3A%22presidential+election%22&advancedSearch-current=%7B%22fields%22%3A%7B%22intitle%22%3A%22presidential+election%22%7D%7D).


# *Contents*

This README contains the following chapters:
- [Setup](#setup)
- [Objective](#objective)
- [Organisation](#organisation)
- [Methodology](#methodology)
- [Running the Spider](#running-the-spider)
- [Use of Artificial Intelligence](#use-of-artificial-intelligence)


# *Setup*
**Installing packages**

Navigate to the project directory and run this command on the terminal to install the packages used throughout the project:
```bash
pip install -r requirements.txt
```

# *Objective*
The aim of my project was to scrape data from United States presidential elections to infer interesting conclusions from the results, for example the extent of a two party system, the benefit of incumbency and the level of democracy in the elections. I aimed to format the results numerically to allow for visual analysis.

This was achieved using scrapy spiders, which took links from the wikipedia advanced search for titles containing 'presidential elections', filtered for US general elections and took data from each. 

# *Organisation*
The spider is run within the scrapy_week7 folder, while the complementary files and analysis are contained above it, within the root folder. The raw data can be obtained in the data directory, in a json file named 'presidents'. The analysis of this data is under 'NB01 - Data analysis.ipynb', and the graphs created there are stored in the graphs directory. 

To immediately see the results and analysis, the NB01 notebook is your next destination. For the methodology and running of the spider yourself, see the below sections. 

A simplified visual layout of the project direcory is shown below. 

```
.
├── NB01 - Data analysis.ipynb
├── README.md
├── data
├── graphs
├── requirements.txt
└── scrapy_week7         <--- scrapy crawl
    ├── scrapy.cfg
    └── scrapy_week7
        ├── __init__.py
        ├── __pycache__
        ├── items.py
        ├── middlewares.py
        ├── pipelines.py
        ├── settings.py
        └── spiders         <--- scrapy runspider
            ├── __init__.py
            ├── __pycache__
            └── wikiscraper.py
```

# *Methodology*
The web scraping process first involved feeding the search results page to the spider and filtering for only links containing useful data. 

The spider then crawled each of these links and extracted specific data from each, the content of which can be found under 'wikiscraper.py'. The data was then passed through multiple channels for processing called 'pipelines, which can be found under 'pipelines.py', before finally being returned in a json format, ready for data analysis. 

The spider is able to take a recursive approach, following links it found within each page, though this wasn't used in this project. 


# *Running the spider*

If wishing to run the code yourself, the spider should be run as instructed below before running 'NB01 - Data analysis.ipynb', which analyses the results of the web scraping. 

Running the spider can be done in two simple methods, both involving the terminal, so ensure you can access a Linux terminal if you want to run the code yourself. 

Where each of these commands can be run from is shown in the visualisation of the project directory, under the [Organisation](#organisation) chapter. 

### **Method 1**

Navigate to the spiders directory under scrapy_week_7 and run the following command:
```bash
scrapy runspider wikiscraper.py
```
Alternatively, the command can be run from the current directory, as long as the path is specified before the file name, for instance:
```bash
scrapy runspider scrapy_week7/scrapy_week7/spiders/wikiscraper.py
```

### **Method 2**
The spider can also be run using a different terminal command, scrapy crawl. This can only be used inside the first directory called 'scrapy_week7'. Once there, run the scrapy crawl command:
```bash
cd scrapy_week7
```

```bash
scrapy crawl Presidential_scraper
```

# *Use of Artificial Intelligence*

- I made use of artificial intelligence in the project, specifically Chat GPT and Github Copilot
- I used them primarily for debugging, explaining what specific error messages meant and how they could be solved
- However, this was about the extent of their use, I rarely used them to solve problems or write code but to aid me in doing so, through clarification
- When I did try to use them for specific purposes, they often used differing methods (such as the use of BeautifulSoup) or didn't function as intended, so I rarely chose to employ them for more than explanation of code outputs