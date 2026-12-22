# Research files

How the target sites were found, in order.

1. **Who buys scaffolding?** A [1998 SEC filing](https://www.sec.gov/Archives/edgar/data/0001062742/000095013698001324/0000950136-98-001324.txt)
   by Brand Scaffold Services, a predecessor of BrandSafway, splits the 1996 North American market: refineries 31%,
   chemicals 30%, utilities 17%, pulp and paper 11%, others 11%. Georgia has almost no refining, which leaves three.
2. **Does the work repeat?** Tier A (repeats): pulp and paper, power, chemicals. Tier B (construction only): electric
   vehicles, batteries, data centers. Tier C (dropped): solar, car assembly, aerospace.
3. **Is the site big enough?** Power plants: 1,000 MW. Mills: 500 employees. Chemical plants: 25,000 tonnes of CO2e a
   year, the EPA's general reporting level. Tier B: $1B or more and still being built.
   Exception: Port Wentworth has no public headcount, so it was tested on emissions against the other six mills.
4. **Where does the robot win?** Tier A is scored on size, height, congestion and wind.

| File | What it holds |
|---|---|
| [sites-overview.csv](sites-overview.csv) | The 28 sites that passed, with size figure, score, weak spot and sources |
| [sites-left-out.csv](sites-left-out.csv) | What was checked and left out, with the reason and source |
| [power-plants-by-size.csv](power-plants-by-size.csv) | Georgia's ten largest power plants by capacity (EIA, 2024) |
| [plants-by-emissions.csv](plants-by-emissions.csv) | Georgia chemical plants and paper mills by emissions reported to the EPA (2023) |

| Tier | Industry | Sites |
|---|---|---|
| A | Pulp and paper | 7 |
| A | Chemicals | 5 |
| A | Gas power | 4 |
| A | Nuclear power | 2 |
| A | Coal power | 2 |
| B | Data centers | 6 |
| B | Electric vehicles | 2 |
| | **Total** | **28** |

Judgment calls, not sourced figures: Tiers B and C, the size minimums (except the EPA level), the score weights and bands,
and the height, congestion and wind scores.
The filing's shares are from 1996. Its 2004 successor filing names the same main industries, without a full split.
The app uses the same 28 sites, from `data/sites.csv`.
