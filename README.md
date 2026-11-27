# **S\&P 500 Stock Market Analysis (2014–2017)**

## **1\. Project Overview**

This project analyses historical stock market data for 505 stock symbols over the period January 2014 to December 2017\.

The objective is to investigate historical stock price movements, daily returns, trading volumes and volatility to identify market trends and compare the performance of selected stocks.

The project uses Python for data preparation and analysis and Plotly for interactive data visualisations and dashboard development.

## **2\. Project Objectives**

The main objectives are to:

* Examine historical stock price movements between 2014 and 2017\.  
* Identify the highest- and lowest-performing stocks based on observed price changes.  
* Analyse daily percentage returns and price fluctuations.  
* Compare the performance of selected stocks.  
* Investigate trading volume patterns and changes in market activity.  
* Calculate and analyse moving averages and historical volatility.  
* Develop an interactive dashboard to communicate the findings.  
* Provide evidence-based insights and recommendations.

## **3\. Dataset Description**

**Dataset:** S\&P 500 Stock Prices 2014–2017

**Period:** 2 January 2014 – 29 December 2017

**Dataset size:** 497,472 records

**Number of stock symbols:** 505

**Number of distinct trading dates:** 1,007

The dataset contains historical daily stock market information.

Key variables include:

| Variable | Description |
| ----- | ----- |
| symbol | Stock ticker symbol |
| date | Trading date |
| open | Opening stock price |
| high | Highest stock price during the trading day |
| low | Lowest stock price during the trading day |
| close | Closing stock price |
| volume | Number of shares traded |

## **4\. Tools and Technologies**

The following tools and libraries are used:

* **Python:** Data preparation and analysis.  
* **Jupyter Notebook:** Analytical workflow and documentation.  
* **Pandas:** Data manipulation and analysis.  
* **NumPy:** Numerical calculations.  
* **Matplotlib and Seaborn:** Statistical visualisations.  
* **Plotly:** Interactive charts and dashboard development.  
* **SciPy:** Statistical analysis where required.  
* **GitHub:** Project version control and documentation.

## **5\. Data Preparation and Feature Engineering**

The data preparation process includes:

1. Loading and inspecting the original dataset.  
2. Checking missing values and duplicate records.  
3. Converting dates into the appropriate datetime format.  
4. Sorting observations chronologically by stock symbol and date.  
5. Checking inconsistent and invalid OHLC records.  
6. Recalculating previous closing prices and daily returns.  
7. Creating additional analytical variables.

The engineered variables include:

* Year, month, month name and quarter.  
* Previous closing price.  
* Daily price change.  
* Daily percentage return.  
* Daily trading range.  
* 20-day moving average (MA20).  
* 50-day moving average (MA50).  
* 20-day rolling volatility.  
* Cumulative percentage return.

## **6\. Analytical Methodology**

The analysis is organised into the following areas:

### **Market Overview**

Examines the number of stock symbols, trading records, available dates and overall market data distribution.

### **Stock Price Performance**

Compares historical closing prices, price movements, highest and lowest closing prices, and moving averages.

### **Returns and Volatility**

Examines daily percentage returns, average returns, return distributions and historical price volatility.

### **Trading Volume Analysis**

Investigates trading activity, average trading volume, volume trends and the relationship between trading volume and price movements.

Five selected stocks are used for detailed comparative analysis:

* Apple (AAPL)  
* Amazon (AMZN)  
* Alphabet (GOOGL)  
* Microsoft (MSFT)  
* NVIDIA (NVDA)

## **7\. Key Analytical Findings**

The analysis of the five selected stocks identified the following findings:

1. NVIDIA recorded the highest average daily return at approximately 0.2760%, followed by Amazon at 0.1244%.  
2. NVIDIA had the highest average 20-day rolling volatility at approximately 2.1503%.  
3. Apple recorded the highest average daily trading volume at approximately 45.17 million shares.  
4. All five selected stocks had higher average closing prices in 2017 than in 2014\.  
5. Trading volume patterns differed across the selected stocks. NVIDIA's trading activity increased, while Apple's and Alphabet's declined over the period.

These findings describe historical observations and should not be interpreted as predictions of future performance.

## **8\. Interactive Dashboard**

The project dashboard is organised into four analytical pages:

| Dashboard page | Main focus |
| ----- | ----- |
| Page 1: Market Overview | Market KPIs, stock coverage and overall market statistics |
| Page 2: Stock Price Performance | Price trends, OHLC comparisons and moving averages |
| Page 3: Returns and Volatility | Daily returns, return distributions and historical volatility |
| Page 4: Trading Volume Analysis | Trading volume trends and price-volume relationships |

The dashboard is designed to support stock selection and date-based exploration.

## **9\. Data Quality and Validation**

Data-quality checks were conducted to identify missing values, extreme returns, invalid OHLC observations and duplicate stock-date combinations.

The assessment identified:

* 87 observations with absolute daily returns greater than 20%.  
* 12 records with invalid OHLC relationships.  
* 11 records with missing OHLC values.  
* 505 missing daily price changes, corresponding to the first observation for each stock.  
* Initial missing moving-average values resulting from the rolling calculation windows.

The analytical calculations were independently checked for the five selected stocks. The validation tests reported zero errors for daily returns, MA20, MA50 and 20-day rolling volatility, as well as zero duplicate stock-date records and no chronological ordering errors.

The validation results apply to the tested selected-stock dataset and should not be interpreted as confirmation that every record in the full dataset is free of errors.

## **10\. Recommendations**

Based on the analysis, the following recommendations are proposed:

1. **Monitor volatility:** Include rolling volatility measures when assessing stock price risk and historical market behaviour.  
2. **Consider trading activity:** Evaluate trading volume alongside price movements and returns when comparing stocks.  
3. **Support diversification:** Use historical comparisons across different stocks to inform portfolio analysis, while considering individual risk tolerance and investment objectives.

## **11\. Project Limitations**

The analysis has several limitations:

* The dataset covers only the period 2014–2017.  
* Adjusted closing prices are not available, so the analysis does not account for dividends and may not fully account for stock splits.  
* The dataset contains historical observations and cannot predict future stock performance.  
* The 505 stock symbols should not be assumed to represent an unchanged S\&P 500 membership throughout the entire period.  
* Some records contain missing values, extreme returns and inconsistent OHLC observations.  
* The analysis does not incorporate company financial statements, macroeconomic conditions, transaction costs or individual investor objectives.

## **12\. How to Run the Project**

### **Step 1: Navigate to the project directory**

cd S\&P500\_Market\_Intelligence

### **Step 2: Create and activate the Python environment**

conda create \-n sp500\_analysis python=3.11 \-y  
conda activate sp500\_analysis

### **Step 3: Install the required libraries**

pip install pandas numpy matplotlib seaborn plotly scipy scikit-learn statsmodels kaleido jupyter ipykernel

### **Step 5: Launch Jupyter Notebook**

jupyter notebook

Open the notebook in the `notebooks` directory and execute the analysis cells in order.

### **Step 6: Open the interactive dashboard**

Open `dashboard/sp500_dashboard.html` in a modern web browser after the dashboard has been generated.

## **14\. Conclusion**

This project demonstrates the use of Python-based data analytics to investigate historical stock market behaviour. Through data preparation, statistical analysis, comparative visualisations and interactive dashboard development, the project provides insights into stock price performance, daily returns, volatility and trading activity.

The findings provide a historical perspective on the selected stocks and demonstrate how data analytics can support financial market exploration and evidence-based decision-making.

---

**Project:** S\&P 500 Stock Market Analysis (2014–2017)  
 **Category:** Data Analytics / Financial Market Analysis  
 **Primary Language:** Python  
 **Dashboard Technology:** Plotly  
 **Environment:** Jupyter Notebook

