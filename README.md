# ModMatch: Car Modification Planner

A Python app that recommends car modifications that fit your vehicle, budget, and performance goal.

## The Problem

Car enthusiasts often spend hours searching forums and websites to work out which modifications fit their vehicle and are worth the cost. ModMatch aims to replace that search with three questions. Tell it your vehicle, your goal, and your budget, and it gives you a list of compatible parts, what they cost, how much power they add, and how much money is left.

## How It Works

![System diagram](docs/system-diagram.svg)

1. You choose a vehicle and a goal (acceleration, handling, braking, or balanced) and enter a budget. You can do this in the terminal or on the website.
2. The input is validated. Bad answers get a clear message instead of a crash.
3. The recommendation engine keeps only the parts that fit your vehicle, then searches for the combination with the highest total rating for your goal that stays within budget. It never picks two parts that replace each other (such as springs and coilovers), and it only picks a part if everything that part requires is also in the plan.
4. The build plan shows the parts in priority order with costs, estimated horsepower, total cost, and remaining budget.

The command line and the website share the same engine, so they always give the same plan.

| Path | Purpose |
| --- | --- |
| `main.py`, `src/cli.py` | Command-line interface |
| `website.py`, `src/web.py`, `src/templates/`, `src/static/` | Website |
| `src/user_input.py` | Prompts and input validation |
| `src/data_loader.py` | Loads and checks the JSON data |
| `src/recommender.py`, `src/goals.py` | Recommendation engine and goal scoring |
| `src/models.py` | Vehicle, modification, and build plan data structures |
| `src/plan_display.py` | Formats a plan for the terminal |
| `data/` | Vehicle and modification data |
| `tests/` | Automated tests |
| `docs/` | Design doc, system diagram, presentation outline, and demo video |

## Tech Stack

- **Language:** Python 3.9 or newer
- **Standard library:** `json`, `os`, `unittest`
- **Third-party libraries:** [tabulate](https://pypi.org/project/tabulate/) (terminal tables), [Flask](https://flask.palletsprojects.com/) (website)
- **External tools:** Visual Studio Code, Git, GitHub
- **Data storage:** local JSON files

## Setup

You need [Python 3.9+](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads). The internet is only needed to clone and install.

1. Clone the repository and enter it:

   ```bash
   git clone https://github.com/Chi11yIce/Car-Modifications-Planner.git
   cd Car-Modifications-Planner
   ```

2. Create and activate a virtual environment.

   macOS or Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows (PowerShell):

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

### Run the command-line app

```bash
python main.py
```

Example input: vehicle `3`, goal `1`, budget `2500`, then `n` to quit.

```text
Select your vehicle:
  1. Honda Civic Si (2017-2020)
  2. Subaru WRX (2015-2021)
  3. Volkswagen Golf GTI (2015-2017)
  4. Ford Mustang GT (2015-2017)
  5. Mazda MX-5 Miata (2019-2023)
  6. Toyota GR86 (2022-2024)
Enter a number (1-6): 3

Select your performance goal:
  1. Acceleration
  2. Handling
  3. Braking
  4. Balanced
Enter a number (1-4): 1

Enter your budget in dollars: 2500

Acceleration build: Volkswagen Golf GTI (2015-2017)
2.0L turbo I4, FWD, 210 hp stock

  #  Modification                Est. cost    Est. hp  Why
---  ------------------------  -----------  ---------  ---------------------
  1  ECU tune                         $600     +50-70  The largest power
                                                       gain per dollar on
                                                       this engine.
  2  High-flow downpipe               $700     +10-20  Frees up the turbo
                                                       outlet. Check local
                                                       emissions rules
                                                       first.
  3  Performance summer tires         $720          -  Set of 4. Grip
                                                       improves launching,
                                                       cornering, and
                                                       stopping all at once.
  4  Cold air intake                  $320      +5-10  Feeds the turbo
                                                       cooler, less
                                                       restricted air.

Budget            $2,500.00
Total cost        $2,340.00
Remaining           $160.00
Estimated power  275-310 hp
```

Invalid input is explained and asked for again:

```text
Enter a number (1-6): 9
  Please enter a whole number from 1 to 6.
Enter your budget in dollars: lots
  Please enter the budget as a number, such as 2500.
```

### Run the website

```bash
python website.py
```

Open <http://127.0.0.1:8000> in a browser. Press Ctrl+C in the terminal to stop it.

![ModMatch website showing an acceleration build for a Golf GTI](docs/website.jpg)

### Run the tests

```bash
python -m unittest
```

The last line should be `OK`.

## Data

Costs, ratings, and horsepower gains are hand-entered estimates for parts only. They are for planning, not quotes. Confirm fitment and local emissions rules before buying. Each modification in `data/modifications.json` lists its `category` (parts in the same category replace each other), the `compatible_vehicles` it fits, and any parts it `requires`.

## Roadmap

MVP ("Do" quadrant):

- [x] Set up the GitHub repository and Python project structure
- [x] Create the vehicle and modification data files
- [x] Let users choose a vehicle and goal and enter a budget
- [x] Load and process modification data
- [x] Build the recommendation engine
- [x] Calculate total costs and remaining budget
- [x] Create a clean command-line interface
- [x] Add error handling and input validation
- [x] Test the complete program and fix bugs
- [x] Finalize documentation and presentation outline
- [x] Record the video walkthrough

"Schedule" quadrant:

- [x] Estimate horsepower gains (branch `feature/horsepower-estimates`)
- [x] Website (branch `feature/web-interface`, added to the original plan)
- [ ] Save and load build plans
- [ ] Support additional vehicle platforms

Coming next:

- [ ] Let users mark parts they already own

## Demo

[Watch the video walkthrough](https://github.com/Chi11yIce/Car-Modifications-Planner/blob/main/docs/demo.mp4) (3 min 49 s). If it does not play in the browser, [open or download the video file](https://github.com/Chi11yIce/Car-Modifications-Planner/raw/main/docs/demo.mp4).
