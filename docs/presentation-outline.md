# Presentation Outline

Target length: about four minutes.

## 1. The problem (30 seconds)

- Finding out which modifications fit a car and are worth the money takes hours across forums and stores.
- ModMatch answers with three inputs: vehicle, goal, and budget.

## 2. Command-line demo (75 seconds)

1. Run `python main.py`.
2. Enter vehicle `9` to show validation, then `3` for the Golf GTI.
3. Enter goal `1` and budget `2500`.
4. Point out the priority order, the total of $2,340.00, the remaining $160.00, and the estimated 275-310 hp.
5. Plan another build with a budget of `5` to show the message when nothing fits.

## 3. Website demo (45 seconds)

1. Run `python website.py` and open <http://127.0.0.1:8000>.
2. Enter the same choices and show that the plan matches.
3. Copy the address into a new tab to show that plans can be shared as links.

## 4. How it works (60 seconds)

- Show `docs/system-diagram.svg`: one engine, two interfaces, data in JSON.
- Open `find_best_combination` in `src/recommender.py`. Buying the best value part first can leave too little for a bigger upgrade, so the engine compares combinations and skips the ones that cannot win.
- Tests compare the engine with a search of every possible combination.

## 5. What is next (30 seconds)

- Save and load build plans.
- Support more vehicles.
- Let users mark parts they already own.

## Likely questions

- **Where do the prices come from?** They are hand-entered estimates. Live retailer pricing was deliberately cut from scope.
- **Why JSON and not a database?** The data is small, read-only, and easy to edit by hand.
- **Are horsepower gains simply added?** Yes, as low and high totals. Real parts interact, which is why the result is a range.
