**GPU Price Tracker**

**Authors:**
- Johnny Huynh (Role #1: Data Scraping, Data Organization, Home Page)
- An Pham (Role #2: Data Analysis, Data Visualization, Chart Page)

**Project Description:**

Our project will track and analyze pricing trends for various GPUs from online business websites. The data would be gathered from historical US retailing prices for GPUs. 
In our interface, users would be able to select their preferred GPU and view the change in price over the months. 
Users would also be able to apply filters to the data such as showing prices from only the past 6 months or exclude line graphs from appearing in the data. 
Using our interface, users will be able to determine the best places and the best times to purchase their GPUS.

- **Home Page:**\
  Shows a grid of GPUs to select from with a filter dropdown and a search bar.
- **Analysis and Chart:**\
  Clicking on a GPU brings you to the chart page where you can view the price history plot and the summary statistics.
Users will be able to switch GPUs, filter the time range, toggle lines, and view the statistics.
- **Data Sourced:**\
  Our data was gathered from historic GPU prices scraped from [gpupricehistory.com](https://gpupricehistory.com)
and uses `build-dataset.py` in order to turn it into a csv file.

**Project Plan:**
- **Interface Plan:**\
  Our interface would include a large selection of recordable GPUs. 
Clicking on a GPU will open a popup window displaying a line plot graph of recorded prices over time for that specific GPU. 
There will be multiple line plots indicating the lowest and average prices. 
There would be buttons for users to select their preferred GPU, filter data, change the appearance of the data, and more.
- **Data Collection and Storage Plan:**\
  Importing Python's requests and pandas libraries would help fetch the GPU names and prices from online websites. 
Most likely, the raw data would be stored and organized in an Excel file.
- **Data Analysis and Visualization Plan:**\
  Analyzes the prices on different days and checks the trend of when the price is at the lowest to see the best place and time to buy. 
We will use a line graph to track the pricing of the average and highest and plot the time and date.
We will also keep track of the lowest price and highest price for tracking purposes.

**Running The Project:**
- **Installation:**\
  In order to get things ready, you must first install the python packages `flask`, `pandas`, `requests`, `matplotlib`, and `numpy`. 
  - `pip install flask pandas requests matplotlib numpy`
- **Running the App**\
  First, you have to run `build-dataset.py` in order to get the csv file for the app to run. 
Then, you can just run gpu.py and go to the link that is provided in the terminal (if using Pycharm). Otherwise open http://127.0.0.1:5000.
If the app does not run, try using a different port as Mac runs AirPlay Receiver on port 5000, which is the default. 
You can try using the commented out port instead, and change the link to http://127.0.0.1:5001 (or http://127.0.0.1:PORT).

**Future Updates:**\
If we were to continue working on this project, we would add a way to scrape data off more websites, like BestBuy or Newegg.
We would then compare the prices from each store to see which is the best place to buy and when each store has the lowest price.
We also would add an option to compare different GPU prices in order to decide which GPU is the best bang for your buck.