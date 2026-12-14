# UK Car Purchasing Tool
A full stack application that shows what it really costs to buy and run a car in the UK, so you can buy one within your budget.

## Functionality
You enter the car (make, model, price, date of first registration, fuel, CO2, engine size), who you are buying it from, and your budget. The tool then works out every government charge and running cost, each with a link to its official source.

## Purchase
---
The cost of buying the car on the day:
1. The price agreed with the seller
2. The seller's own fees, which depend on the type of seller:
   - Dealer (showroom): admin fee
   - Online dealer: admin fee and delivery fee
   - Private seller: a vehicle history check (recommended)
   - Auction: the buyer's premium (a percentage of the hammer price) and a history check
3. DVLA fees: £55 first registration fee for a brand new car, or a free change of keeper for a used one
4. The first 12 months of vehicle tax. Tax never passes from the seller to you, so you pay it before driving away.

The tool shows the total, how much is left in your budget, and the highest price you could pay for a similar car within budget. It also lists your legal rights and the VAT position for the seller you chose (Consumer Rights Act 30 day right to reject, 14 day cancellation online, "buyer beware" for private sellers, and auctions).

## Running costs
---
A year by year table, for 1 to 10 years of ownership:
1. Vehicle tax, based on the date of first registration:
   - before 1 March 2001: by engine size
   - 1 March 2001 to 31 March 2017: by CO2 band A to M
   - from 1 April 2017: first year rate by CO2 (new cars), then the standard rate, plus the expensive car supplement in years 2 to 6 for cars with a list price over £40,000 (£50,000 for electric cars registered from 1 April 2026)
   - historic vehicles (over 40 years old) pay nothing
2. Insurance (your quote, legally required)
3. MOT, every year from the car's 3rd birthday
4. Fuel (miles, mpg and pump price) or electricity for electric cars (miles per kWh and price per kWh)
5. Servicing, tyres, breakdown cover, parking and other costs (your estimates)
6. London ULEZ and Congestion Charge, for the days you drive in them

Each year is compared with your yearly running budget.

## SORN
---
What you save by declaring the car off the road (Statutory Off Road Notification): the SORN fee (free), the vehicle tax refund for full months left, the tax and insurance you do not pay while off the road, the fines, and the rules.

## Documents and checks
---
What you need before you drive the car away (driving licence, insurance, tax, MOT), the documents to get from the seller (V5C logbook and new keeper slip, receipt), and the free government checks to do before you pay (DVLA vehicle enquiry, MOT history).

Across all tabs:
1. Every rate and rule carries a link to the official government, DVLA, TfL, Ofgem or legislation page.
2. Bad or missing input returns a readable error, not a crash.
3. Prices you know better than the tool (insurance, pump price, fees) are inputs, not constants.

## Requirements
1. Python 3.12 or newer (tested with Python 3.13)
2. Django 6.1.3
3. SQLite
4. Next.js
5. React (JavaScript) (installed by npm install in frontend/)
6. pip and venv
7. A web browser
8. Node.js 20.9 or newer (tested with v22)

## How to Install and Run
You need two terminals, one for the backend and the other for the frontend. Please keep both running.

### 1. Getting the code
```
git clone https://github.com/AIanumel2025/car-purchasing-tool.git
cd car-purchasing-tool
```
### 2. Run the Back end (terminal 1)
From the repo root:
On Mac:
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

On Windows:
```
py -3 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
API runs on http://127.0.0.1:8000. Django must stay on port 8000, because the front end forwards its requests there. Opening http://127.0.0.1:8000/ only shows a short message listing the API endpoints; the app itself is on http://localhost:3000.

### 3. Front end (terminal 2)
```
cd car-purchasing-tool/frontend

npm install
npm run dev
```
Open http://localhost:3000 and run the application.

## Code layout
1. `vehicle_tax/` the vehicle tax rates (`data.py`) and the rules that pick the right rate from the registration date (`tax.py`)
2. `purchase/` the costs on the day you buy, the seller types and your rights
3. `running/` the yearly running costs
4. `sorn/` the SORN savings, fines and rules
5. `shared/helpers.py` reading inputs, rounding and error messages used by every tab
6. `frontend/app/` one file per tab, plus `CarForm.js` which the Purchase and Running costs tabs share

## Test
Utilise `python3 manage.py test` to run tests for the following:
1. Vehicle tax rules
2. Purchase costs and views
3. Running costs and views
4. SORN savings and views

On Windows, utilise `python manage.py test`. Run from the repo root with the virtual environment active.

## Assumptions
1. Vehicle tax uses the 2026/27 rates (from 1 April 2026) for every year of ownership.
2. A new car's price excludes the on the road costs (first registration fee and first year tax), which the tool adds.
3. Diesel cars are treated like petrol cars for the first year rate (diesels that do not meet RDE2 pay one band higher).
4. The vehicle tax refund on SORN is worked out as one twelfth of the yearly tax for each full month left.
5. ULEZ compliance is estimated from the registration date. Check the exact car with TfL.
6. Depreciation and finance interest are not included.
7. The SORN and running cost rules are for Great Britain. Northern Ireland differs (for example the first MOT is at 4 years).

## Use of AI
Claude was used to research the UK vehicle tax tables, DVLA, MOT and SORN rules, TfL charges, the Ofgem price cap and consumer rights when buying a car, and to write code following the structure of the UK Relocation Planner.
