# 📊 Data Analytics Assignment: "From Messy Data to Clear Insights"

Hi! This project shows how I take raw, messy business data and turn it into a professional dashboard that helps a business make better decisions.

## 🌟 The Big Picture (In Simple Terms)
Imagine a store that keeps its records on scattered pieces of paper. Some papers are duplicates, some have typos, and some are missing information. My job was to:
1. **Clean it up**: Fix the typos and remove the duplicates.
2. **Connect the dots**: Link customers to their orders so we know who is buying what.
3. **Show the results**: Build a website that displays pretty charts so the owner can see how the business is doing at a glance.

---

## 🛠️ How I Built This (Step-by-Step)

### Step 1: The "Digital Laundry" (Cleaning)
**File**: `clean_data.py`
Raw data is almost always "dirty." I wrote a script to:
- **Fix Dates**: Sometimes people write "01-01-2023" and others write "1/1/23." I made them all look the same.
- **Remove Junk**: I found people who were listed twice and kept only their latest info.
- **Fill the Gaps**: If a customer didn't say what city they are from, I labeled them as "Unknown" instead of leaving a blank space.

### Step 2: The "Grand Puzzle" (Analysis)
**File**: `analyze.py`
Now that the data is clean, I combined it to answer big questions:
- **Who are my best customers?** I found the top 10 people who spent the most money.
- **Who is leaving? (Churn)**: I flagged anyone who hasn't bought anything in the last 3 months so the store can try to win them back.
- **Which products are hits?**: I grouped sales by category (like Electronics vs. Accessories).

### Step 3: The "Control Room" (Dashboard)
**Folders**: `backend/` and `frontend/`
I built a professional dashboard that:
- **Backend**: Acts like a waiter. When the dashboard asks for "Top Customers," the backend goes to the data file and brings back the answer.
- **Frontend**: The beautiful interface with charts and tables. It's responsive, meaning it looks great on both a big computer screen and a small phone.

---

## 💡 Talking Points for the Interview
If you are asked "Why did you do it this way?", here are some easy answers:
- **"Why Python/Pandas?"**: It's the industry standard for handling data quickly and accurately.
- **"What was the hardest part?"**: "Probably handling all the different ways dates were written. I had to build a 'smart parser' that could recognize multiple formats."
- **"What is 'Churn'?"**: "It’s a way to see who is losing interest. If someone hasn't bought anything in 90 days, we mark them as 'Churned' so we can target them with a discount."

---

## 🚀 Quick Start (For the Interviewer)
1. **Install everything**: `pip install pandas fastapi uvicorn pytest`
2. **Prepare the data**: Run `python generate_data.py`, then `python clean_data.py`, then `python analyze.py`.
3. **Start the API**: Go to `backend/` and run `python main.py`.
4. **See the Dashboard**: Go to `frontend/`, run `npm install`, then `npm run dev`.

---
**This project demonstrates that I can handle the full journey of data—from a messy CSV file to a polished, interactive web app.**
