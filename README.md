# Raj Chavan

I’m a data analyst based in Pune. I use **SQL, Python and Power BI** to investigate patterns in data, then build small tools so people can try different scenarios themselves.

[LinkedIn](https://www.linkedin.com/in/raj-chavan-090189317/) · [Machine learning notebooks](https://github.com/rajchavan00/Machine_Learning#progress) · [Team project](https://github.com/rajchavan00/Final_Year_Project)

## Everyday decisions you can try in your browser

[![Payday Gap. Rent on the 3rd leaves a ₹2,000 shortfall before payday. Open the interactive cash calendar.](assets/payday-gap.svg)](https://rajchavan00.github.io/payday-gap/)

**Payday Gap** · [Live calendar](https://rajchavan00.github.io/payday-gap/) · [Code and tests](https://github.com/rajchavan00/payday-gap)

The sample month ends with ₹10,300, yet there’s a ₹2,000 gap before payday. Move rent to 6 January and watch the lowest balance change. I used a running total to show what a monthly summary misses.

**Pantry First** · [Live planner](https://rajchavan00.github.io/pantry-first/) · [Search algorithm](https://github.com/rajchavan00/pantry-first/blob/main/model.js)

With six portions in the kitchen, making palak paneer first gives you two dinners. A different order and choice of recipes gives you three. The planner tries combinations, tracks what’s left and respects the day you want to use each ingredient.

**Commute Buffer** · [Compare routes](https://rajchavan00.github.io/commute-buffer/) · [Method and tests](https://github.com/rajchavan00/commute-buffer)

I gave two routes the same 35-minute deadline. Market was quicker on average, but Ring made it on time on 19 of 20 mornings. Market managed 16. Switch from the 95th percentile to the median to see the route choice flip.

**Pack Math** · [Try a shopping list](https://rajchavan00.github.io/pack-math/) · [Dynamic programming solver](https://github.com/rajchavan00/pack-math)

The kilo pack has the lowest unit price. For 650 g, buying two smaller packs cuts the checkout total from ₹149 to ₹104. I checked the solver against every possible basket in 120 small test cases.

These demos run in your browser with editable synthetic data.

## What changes when you change the metric?

| [Mobile sales · SQL and Power BI](https://github.com/rajchavan00/Moblie_Sales) | [Grocery sales · Power BI and DAX](https://github.com/rajchavan00/Blinkit-Dashboard-Power-bi-) |
| --- | --- |
| [![Monthly mobile sales and brands](https://raw.githubusercontent.com/rajchavan00/Moblie_Sales/main/Mobile%20Sales/MS_Dashboard.png)](https://github.com/rajchavan00/Moblie_Sales) | [![Grocery sales by outlet format and location](https://raw.githubusercontent.com/rajchavan00/Blinkit-Dashboard-Power-bi-/main/Blinkit-Dashboard.png)](https://github.com/rajchavan00/Blinkit-Dashboard-Power-bi-) |
| February ranked last by total units. Dividing by observed days moved it to **ninth** across 3,835 transactions. [Read the SQL](https://github.com/rajchavan00/Moblie_Sales/blob/main/sales.sql) | Supermarket Type 1 led by total sales. Type 2 had the highest average sale per item record. [Compare the four formats](https://github.com/rajchavan00/Blinkit-Dashboard-Power-bi-#compare-outlet-formats) |

## Where models make mistakes

- **[ECG heartbeat classification](https://github.com/rajchavan00/ECG-Heartbeat-Classification)** · Predicting the largest class gets 82.76% accuracy on the MIT-BIH test set while missing every other class. [Compare two models on a synthetic beat](https://rajchavan00.github.io/ECG-Heartbeat-Classification/#playground).
- **[Credit risk](https://github.com/rajchavan00/Credit-Risk-Prediction#results)** · Random Forest and XGBoost each got 70 of 105 cases right. I looked at which cases each model missed and how dropping incomplete rows changed the sample.

I also built a [Python and SQLite CSV checker](https://github.com/rajchavan00/retail-data-quality) to catch duplicate transactions before they reach a dashboard.
