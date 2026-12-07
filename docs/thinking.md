PV Generation to Demand logic for function selection

          PV generation vs demand
                    |
             ┌──────┴──────┐
             |             |
        PV surplus     PV deficit
             |             |
          Charge        Discharge
          battery        battery
             |             |
       Remaining PV    Remaining
         surplus        deficit
             |             |
       Grid export     Grid import

Worked for 7s

Excellent. We will build the optimiser around a 20-year net present value (NPV) economic assessment, and compare both scenarios using the same household demand and Nordhausen solar resource.

This is a substantial step forward: our project will move from simulating the technical performance of a PV-battery system to evaluating its long-term economic performance.

I suggest we structure it as a proper engineering-economic study, with transparent assumptions that can be changed and tested.

### 1\. Our two scenarios

Scenario A — Current German market conditions

Baseline scenario

* Current grid electricity purchase price.

* Applicable German feed-in remuneration.

* Current PV and battery investment costs.

* Current operating and maintenance assumptions.

* 20-year evaluation period.

    Scenario B — Future market conditions

    Sensitivity scenario

* Alternative electricity price development.

* Potential changes in feed-in remuneration.

* Expected reductions or increases in PV and battery costs.

* Different replacement and operating cost assumptions.

* Same 20-year evaluation period.

Scenario B will be a sensitivity analysis, not a claim that we can predict future German electricity prices precisely.

### 2\. Initial economic assumptions for Scenario A

We have some useful reference values from official German sources.

| Parameter                    | Initial value | Source                                      |
| ---------------------------- | ------------- | ------------------------------------------- |
| Household electricity price  | €0.3618/kWh   | Destatis, 2,500–5,000 kWh consumption group |
| Surplus feed-in remuneration | €0.0770/kWh   | Bundesnetzagentur, up to 10 kWp             |
| Evaluation period            | 20 years      | Our project assumption                      |
| PV degradation               | To define     | Engineering assumption                      |
| Battery replacement          | To define     | Engineering assumption                      |
| Discount rate                | To define     | Financial assumption                        |

The household electricity price comes from the first half of 2026. It is a statistical average, not necessarily the exact tariff a particular household pays. destatis.de +1

The feed-in rate applies to qualifying rooftop systems commissioned between August and December 2026. The applicable rate is linked to the commissioning date. The regulatory framework for 2027 onwards is still under discussion. EEG-Förderung und -Fördersätze +1

For investment costs, we should eventually use actual system quotations or well-documented market benchmarks rather than inventing a single price. Fraunhofer ISE's study is a useful technical reference for PV and battery cost assumptions. ise.fraunhofer.de

### 3\. How we will calculate NPV

For each PV and battery configuration:

NPV_{\\mathrm{cost}} =
C_0+
\\sum_{t=1}^{20}
\\frac{
C_{\\mathrm{grid},t}
+C_{\\mathrm{O\\&M},t}
+C_{\\mathrm{replacement},t}
-R_{\\mathrm{export},t}
}{(1+r)^t}

Where:

* : initial investment.

* : annual grid electricity expenditure.

* : maintenance costs.

* : replacement expenditure.

* : feed-in revenue.

* : discount rate.

We will compare this with a household that buys all its electricity from the grid.

This will let us calculate the actual economic benefit of installing PV and storage, not just the percentage of electricity supplied by solar.

We should also include:

* PV degradation over time.

* Battery degradation and usable capacity.

* Battery and inverter replacement where justified.

* Electricity price escalation.

* Feed-in remuneration over its applicable period.

* Residual equipment value at the end of year 20, if appropriate.

### 4\. The next practical milestone

Before implementing the optimiser, let's create a dedicated economic assumptions module.

I suggest this structure:

```text
src/
    pv_model.py
    demand_model.py
    energy_balance.py
    battery_model.py
    system_simulation.py
    economic_model.py
    sizing_optimizer.py
```

`economic_model.py` will calculate the 20-year costs and revenues. `sizing_optimizer.py` will search for the best PV and battery capacities.

We will keep the technical simulation independent from the economic model. This separation will make the software easier to test, explain and extend.

### One decision for our baseline

For Scenario A, I propose using €0.3618/kWh as the initial grid electricity purchase price, because it corresponds to the German household consumption category closest to our 2,920 kWh/year reference household.

Do you agree that we should use this as our baseline, while allowing the electricity price to change over the 20 years according to an explicit assumption?
---

Perfect. We will use €0.3618/kWh as the baseline grid electricity price for Scenario A, with the possibility of annual price increases over the 20-year period.

Let's record our initial economic specification:

| Parameter                 | Baseline                                    |
| ------------------------- | ------------------------------------------- |
| Household                 | 3 people                                    |
| Annual electricity demand | 2,920 kWh                                   |
| Grid electricity price    | €0.3618/kWh                                 |
| Evaluation period         | 20 years                                    |
| Economic method           | Net present value                           |
| Scenarios                 | A: current conditions; B: future conditions |

### Next: establish our financial assumptions

Two parameters are particularly important:

* Annual electricity price escalation: How much more expensive will grid electricity become each year?

* Discount rate: How much do we value money today compared with money received or spent in the future?

For our initial model, I propose:

* Electricity price escalation: 2% per year.

* Nominal discount rate: 4% per year.

These are modelling assumptions, not guaranteed forecasts. We will test alternative values in sensitivity analyses.

One important technical point: because we are escalating electricity prices, we must use a nominal discount rate consistently in our NPV calculation.

Do you agree with these two initial assumptions?

---

We now have our first agreed financial assumptions for the 20-year economic model.

Economic baseline established

### 1\. Agreed assumptions

| Parameter                           | Value          |
| ----------------------------------- | -------------- |
| Evaluation period                   | 20 years       |
| Initial grid electricity price      | €0.3618/kWh    |
| Annual electricity price escalation | 2%             |
| Nominal discount rate               | 4%             |
| Household demand                    | 2,920 kWh/year |
| Household size                      | 3 people       |
| Economic method                     | NPV            |

These assumptions will be configurable in our code, not hard-coded into the optimiser.

### 2\. One important financial implication

Our assumptions mean that electricity prices increase faster than we discount future cash flows.

The nominal electricity price in year 20 would be approximately:

0.3618 \\times 1.02^{20}
= €0.5378/\\text{kWh}

This makes future self-consumption increasingly valuable in our baseline model.

### 3\. Next milestone: define Scenario B

Before coding `economic_model.py`, we should establish how Scenario B differs from Scenario A.

I propose testing three future-market developments:

* Moderate: Grid electricity prices increase by 1% annually.

* High-price: Grid electricity prices increase by 4% annually.

* Technology improvement: PV and battery investment costs decrease relative to Scenario A.

We should also distinguish between changes in electricity prices and changes in technology costs, so we can identify what actually drives the optimal system size.

We will have to build a structured economic assumptions table for both scenarios, then implement it in Python. We will continue one step at a time, preserving our existing simulation architecture.

---

Worked for 13s

Let's build this properly. Our next milestone is to create a centralised economic assumptions framework for Scenario A and Scenario B before writing any optimisation code.

The key principle is that both scenarios must use the same technical simulation and household demand. Only the economic assumptions should change. That way, we can attribute differences in the results to market and technology conditions rather than changes in the underlying model.

### 1\. Structure of our scenarios

I propose the following initial framework:

| Economic parameter                  | Scenario A: baseline     | Scenario B: future       |
| ----------------------------------- | ------------------------ | ------------------------ |
| Initial grid electricity price      | €0.3618/kWh              | Same starting point      |
| Annual electricity price escalation | 2%                       | 1% or 4%                 |
| Nominal discount rate               | 4%                       | 4%                       |
| Evaluation period                   | 20 years                 | 20 years                 |
| PV investment cost                  | Current market benchmark | Reduced cost             |
| Battery investment cost             | Current market benchmark | Reduced cost             |
| PV degradation                      | To define                | Same initially           |
| Battery degradation                 | To define                | Same initially           |
| Maintenance                         | To define                | To define                |
| Feed-in remuneration                | Applicable German tariff | Future tariff assumption |

For Scenario B, we will initially test alternative electricity price developments and technology-cost reductions separately. This avoids mixing several effects into one unexplained result.

### 2\. Initial investment-cost benchmarks

For the initial model, we need separate costs for PV and battery storage.

Fraunhofer ISE's 2024 study gives the following broad investment ranges:

| Component        | Reference investment range |
| ---------------- | -------------------------- |
| Small rooftop PV | €1,000–2,000/kWp           |
| Battery storage  | €500–1,200/kWh             |

These are reference ranges, not precise November 2026 quotations. We should refine them using current German residential installation prices before finalising Scenario A. ise.fraunhofer.de +1

For Scenario B, I propose testing technology-cost reductions of 10% and 20% relative to Scenario A. These are sensitivity assumptions, not forecasts.

### 3\. An important clarification about feed-in remuneration

I checked the official Bundesnetzagentur information.

For a qualifying rooftop installation of up to 10 kWp commissioned between August and December 2026, the surplus feed-in remuneration is 7.70 ct/kWh. The EEG framework currently published applies until 31 December 2026, with a successor arrangement under parliamentary consideration. EEG-Förderung und -Fördersätze

Therefore, we should not automatically assume today's rate will apply to installations commissioned in future years. Our model will make the commissioning date and remuneration rate explicit.

### 4\. Proposed scenario structure

| Parameter                    | Scenario A        | Scenario B              |
| ---------------------------- | ----------------- | ----------------------- |
| Starting grid price          | €0.3618/kWh       | €0.3618/kWh             |
| Electricity price escalation | 2%                | 1% and 4% cases         |
| Discount rate                | 4%                | 4%                      |
| PV and battery costs         | Current benchmark | 10% and 20% lower cases |
| Lifetime                     | 20 years          | 20 years                |

We will initially keep degradation and maintenance assumptions identical between scenarios. That makes the comparison easier to interpret.

### 5\. Today's practical task

Let's create one documentation file before touching the Python implementation:

New file

`docs/economic_assumptions.md`

It will contain:

* Household and demand assumptions.

* Electricity purchase price and escalation.

* Feed-in remuneration and regulatory assumptions.

* PV and battery investment costs.

* Discount rate and evaluation period.

* Degradation, maintenance and replacement assumptions.

* Scenario A and Scenario B definitions.

* Sources and justification for every assumption.

One important rule: every economic input will have a value, unit, source or justification, and a clear indication of whether it is an observed market value or a modelling assumption.

Once we have this document, we can translate it into Python configuration objects for `economic_model.py` without mixing financial assumptions into our existing technical simulation.

---

Worked for 21s

Excellent. We’ll use Option A: transfer the stored energy to the replacement battery in year 15.

We’ll treat this as an idealised replacement: the energy stored in the old battery is transferred to the new one without additional transfer losses. However, the transferred energy cannot exceed the replacement battery’s maximum capacity. Any excess will be recorded as an energy loss. We will not artificially recharge the new battery to 50% or 100%.

This gives us a consistent energy balance and avoids giving the replacement battery free energy.

### 1\. Agreed 20-year battery logic

* Years 1–14: battery capacity degrades by 2% annually.

* Start of year 15: replace the battery and restore its original nominal capacity.

* Transfer the stored energy, subject to the replacement battery's capacity limit.

* Years 15–20: the replacement battery begins a new degradation cycle.

PV degradation continues throughout all 20 years; replacing the battery does not reset the PV system.

### 2\. One important detail: how capacity fade affects stored energy

I checked your actual `battery_model.py`. It validates that stored energy cannot exceed nominal battery capacity, and calculates minimum stored energy using `battery_capacity_kwh * min_soc`. GitHub +1

We therefore need to handle capacity degradation at each annual boundary, not just change the capacity argument.

I recommend the following convention:

During normal battery ageing: preserve the battery's state of charge (SOC) as its capacity fades. This means stored energy decreases proportionally with effective nominal capacity.

For example, starting with:

* Nominal capacity: 5 kWh

* Stored energy: 2.5 kWh

* SOC: 50%

After one year of 2% degradation:

C_{\\mathrm{nominal},2}=5(0.98)=4.9\\text{ kWh}E_{\\mathrm{stored},2}=2.5(0.98)=2.45\\text{ kWh}

The SOC remains 50%.

During battery replacement: preserve the actual stored energy in kWh, rather than the old battery's SOC. The replacement has its original nominal capacity, so its SOC may change.

This distinction is important: ageing reduces the existing battery's capacity, whereas replacement installs a new battery.

### 3\. Proposed 20-year capacity schedule

For a 5 kWh battery, with replacement at the beginning of year 15:

| Year | Battery age     | Effective nominal capacity |
| ---- | --------------- | -------------------------- |
| 1    | 0               | 5.000 kWh                  |
| 5    | 4               | 4.612 kWh                  |
| 10   | 9               | 4.169 kWh                  |
| 14   | 13              | 3.842 kWh                  |
| 15   | 0 (replacement) | 5.000 kWh                  |
| 16   | 1               | 4.900 kWh                  |
| 20   | 5               | 4.520 kWh                  |

The replacement expenditure remains a separate economic cash flow, as documented in Section 11. GitHub

### 4\. Implementation plan

We will build a separate lifetime simulation module rather than modify `battery_model.py`.

It will:

* Prepare the two available PVGIS weather years.

* Construct a 20-year sequence by repeating those two weather years.

* Apply PV degradation separately for each simulated year.

* Calculate effective battery capacity for each year.

* Adjust stored energy at annual boundaries.

* Replace the battery at the beginning of year 15, transferring stored energy.

* Call your existing `simulate_battery()` for each annual segment.

* Collect annual energy and performance results.

Your existing battery function will remain unchanged.

One limitation: repeating the same two weather years ten times is a modelling approximation, not a 20-year weather forecast.

### 5\. One decision before coding

Do you agree that normal annual battery capacity degradation should preserve SOC, while battery replacement should preserve stored energy in kWh?

I recommend this distinction because it gives us a consistent and physically interpretable model.

---



### Step 1 — Test normal battery capacity degradation

Open `tests/test_lifetime_simulation.py` and add:

```python

def test_battery_capacity_decreases_with_annual_degradation():
    initial_capacity_kwh = 5.0
    annual_degradation = 0.02

    expected_capacity_kwh = 4.9

    new_capacity_kwh = initial_capacity_kwh * (1 - annual_degradation)

    assert new_capacity_kwh == expected_capacity_kwh
```

### What are we testing?

A 5 kWh battery undergoing 2% annual degradation should have:

5.0 \\times (1-0.02)=4.9\\text{ kWh}

Important engineering distinction: this first test verifies the mathematical degradation rule only. It does not yet test our future helper function. We will turn it into a proper unit test of the implementation shortly.

### Your task

* Add the test.

* Run:

```bash
pytest tests/test_lifetime_simulation.py -v
```

3\. Share the output.

Then we'll build the first actual function test, including the stored-energy adjustment.

---

Absolutely. That's an important improvement. The battery replacement should account for both the discharge efficiency of the old battery and the charge efficiency of the new battery.

My previous replacement branch was too simplistic. We should correct the design before proceeding with more code.

### 1\. Model the energy transfer

Let's assume:

* Old battery discharge efficiency: 95%.

* New battery charge efficiency: 95%.

* Minimum SOC: 20%.

* Replacement battery nominal capacity: 5 kWh.

The old battery cannot normally discharge below its minimum SOC. Therefore, only the energy above its minimum permitted stored energy is available for transfer.

The calculations are:

Step 1 — Energy available for discharge

E_{\\mathrm{available}} =
E_{\\mathrm{old}}-C_{\\mathrm{old}}\\times SOC_{\\min}

Step 2 — Energy delivered by the old battery

E_{\\mathrm{discharged}} =
E_{\\mathrm{available}}\\times\\eta_{\\mathrm{discharge}}

Step 3 — Energy stored in the replacement battery

E_{\\mathrm{transferred}} =
E_{\\mathrm{discharged}}\\times\\eta_{\\mathrm{charge}}

With 95% efficiency on both sides:

\\eta_{\\mathrm{transfer}}=0.95\\times0.95=0.9025

So only 90.25% of the old battery's energy above minimum SOC becomes stored energy in the replacement battery.

### 2\. One additional issue: minimum SOC of the new battery

Suppose the transferred energy is below the new battery's minimum permitted stored energy.

We should not simply assign an invalid initial state to the new battery.

My recommendation is:

* Transfer the available energy, accounting for both efficiencies.

* If the new battery is below its minimum SOC, charge it to minimum SOC using grid electricity.

* Record that electricity as an additional grid import in the replacement year.

This makes the energy balance transparent and avoids creating energy artificially.

### 3\. Let's confirm this replacement rule

Do you agree with this approach?

Recommended

Transfer energy above the old battery's minimum SOC, apply both efficiencies, and use grid electricity to bring the replacement battery up to its minimum SOC if necessary.

Agree — use this approach

Once confirmed, we'll revise the function's interface and tests. We should also test the transfer losses and grid top-up independently, rather than combining everything into one test.

---

Yes. I agree with your reasoning, and I would actually recommend monthly simulation segments for this project.

Your suggestion improves the model in two ways:

* We retain timestamp-level operational data instead of reducing the simulation to annual totals.

* We can observe battery behaviour, grid imports, PV generation, SOC and degradation at monthly resolution.

There is also an important engineering advantage: monthly segmentation gives us a natural way to track battery ageing and replacement events without changing the existing hourly battery dispatch model.

However, we should distinguish two things:

* Simulation resolution: how frequently we calculate energy flows.

* Degradation resolution: how frequently we update the battery's effective capacity.

We can simulate hourly energy flows within monthly segments while updating degradation at the beginning of each month.

### 1\. Proposed monthly simulation architecture

20-year simulation

### 240 months

20 years × 12 months

At the beginning of each month

* Calculate the new effective PV output.

* Apply battery capacity degradation.

* Adjust stored energy to preserve SOC.

* Check whether a replacement is due.

During the month

Run your existing `simulate_battery()` using all hourly intervals for that month.

Carry the final stored energy into the next month.

Record monthly and hourly results

Energy flows, SOC, effective capacity, degradation losses and grid imports

This preserves the existing battery dispatch logic while giving us a much richer lifetime dataset.

### 2\. How we calculate monthly degradation

We should not simply divide the annual degradation rate by 12. Instead, we should convert the annual compound degradation rate into an equivalent monthly rate.

For battery degradation:

d_{m}=1-(1-d_a)^{1/12}

For the agreed annual degradation of 2%:

d_m=1-(1-0.02)^{1/12}\\boxed{d_m\\approx0.1682\\%}

The same approach applies to PV degradation, using its 0.25% annual assumption.

This ensures that twelve monthly degradation steps produce exactly the agreed annual degradation rate.

### 3\. What data will we be able to analyse?

I propose producing two outputs.

Hourly results

| Variable                   | Example          |
| -------------------------- | ---------------- |
| Timestamp                  | 2026-01-01 01:10 |
| PV generation              | kWh              |
| Household demand           | kWh              |
| Battery stored energy      | kWh              |
| Battery SOC                | %                |
| Effective battery capacity | kWh              |
| Grid import                | kWh              |
| Grid export                | kWh              |

Monthly summary

| Variable                 | Purpose                        |
| ------------------------ | ------------------------------ |
| PV generation            | Track PV degradation           |
| Household demand         | Track consumption              |
| Battery charge/discharge | Understand battery utilisation |
| Average/minimum SOC      | Understand battery operation   |
| Effective capacity       | Track battery ageing           |
| Capacity-fade losses     | Quantify degradation           |
| Grid imports/exports     | Evaluate energy independence   |
| Replacement costs        | Feed into economic analysis    |

We can later plot battery capacity, SOC and grid imports over the 20-year period.

### 4\. Three technical details we must handle

There are three things I don't want us to overlook:

* Replacement timing: Year 15 begins at month 169. We replace the battery before simulating that month's operation.

* Weather data: Repeating the two-year PVGIS dataset ten times requires a clear treatment of leap years, because our source dataset does not provide a complete 20-year weather record.

* Timestamp continuity: We should generate a continuous synthetic 20-year timestamp sequence rather than duplicate the original 2022–2023 timestamps.

The monthly approach is still computationally manageable: approximately 175,000 hourly intervals across 240 monthly segments.

### 5\. One design decision before coding

I recommend that we use monthly degradation updates, but retain hourly battery operation.

Do you agree with this distinction?

Choose the simulation resolution

Monthly degradation + hourly operation (recommended)Battery capacity changes at each month boundary. Battery charging, discharging and SOC are calculated hourly.

Hourly degradation + hourly operationBattery capacity changes at every hourly interval. This requires a more substantial change to the battery simulation architecture.

Confirm resolution

My recommendation is the first option. It gives us detailed operational results without unnecessarily complicating the battery dispatch function.

---

Excellent. We'll proceed with monthly degradation updates and hourly battery operation. This means we will retain the hourly resolution of your PVGIS data and existing battery model, while updating PV output and battery capacity at the beginning of every month.

This is the architecture I recommend for the 20-year model.

### 1\. Define the 240-month simulation

### 20

Simulation years

### 240

Monthly segments

### ~175,000

Hourly observations

### 1 hour

Dispatch interval

Simulation sequence

* Initialize PV capacity, battery capacity and stored energy.

* Apply monthly degradation factors.

* Check for battery replacement.

* Extract the month's hourly PV and demand observations.

* Run the existing battery simulation.

* Save hourly results and monthly performance indicators.

* Carry the ending stored energy into the next month.

### 2\. Calculate the monthly degradation rates

We already agreed on these annual assumptions:

| Parameter        | Annual degradation |
| ---------------- | ------------------ |
| PV generation    | 0.25%              |
| Battery capacity | 2.00%              |

For monthly compounding, we use:

d_m=1-(1-d_a)^{1/12}

Calculated monthly degradation

PV generation

### 0.02096%

Battery capacity

### 0.16821%

We will calculate these values from the annual assumptions in the code rather than hard-code rounded monthly percentages.

### 3\. Define what happens at every monthly boundary

At the beginning of each month:

PV system

E_{\\mathrm{PV},m}
=
E_{\\mathrm{PV,original},m}
(1-d_{\\mathrm{PV},m})^{m-1}

Here, the exponent represents the number of elapsed monthly degradation steps.

Battery

C_m=C_{m-1}(1-d_{\\mathrm{battery},m})E_{\\mathrm{stored},m}
=
E_{\\mathrm{stored},m-1}
(1-d_{\\mathrm{battery},m})

This preserves SOC.

We will record the reduction in stored energy as a capacity-fade energy adjustment, separately from ordinary charge and discharge losses. It represents energy becoming unavailable as the battery ages, not necessarily physical heat dissipation.

### 4\. Handle the year-15 replacement

Replacement at month 169

We will follow this sequence:

* Complete month 168 using the aged original battery.

* At the beginning of month 169, calculate the replacement transfer.

* Apply old-battery discharge efficiency of 95%.

* Apply new-battery charge efficiency of 95%.

* Calculate any grid top-up required.

* Restore the replacement battery's original nominal capacity.

* Begin month 169 with the transferred and topped-up stored energy.

* Continue monthly degradation from the replacement battery's new age.

The PV system continues ageing throughout the replacement.

### 5\. Design the output data

I recommend three outputs rather than one large file.

A. Hourly simulation results

| Column                   | Unit     |
| ------------------------ | -------- |
| simulation_timestamp     | datetime |
| weather_source_timestamp | datetime |
| simulation_month         | integer  |
| pv_energy_kwh            | kWh      |
| demand_energy_kwh        | kWh      |
| battery_capacity_kwh     | kWh      |
| new_stored_energy_kwh    | kWh      |
| new_soc                  | %        |
| grid_import_kwh          | kWh      |
| grid_export_kwh          | kWh      |

B. Monthly summary

* PV generation and demand.

* Battery charging and discharging.

* Average and minimum SOC.

* Effective battery capacity.

* Capacity-fade energy adjustment.

* Grid imports and exports.

* Battery replacement and grid top-up energy.

C. Replacement events

A separate record of replacement date, old capacity, transferred energy, conversion losses, stranded energy and grid top-up.

This separation will make later economic analysis much easier.

### 6\. One data issue to resolve before implementation

Your current PVGIS dataset contains 17,519 observations, not the 17,520 observations expected for two complete non-leap years. We must investigate the missing first hourly observation before repeating the dataset.

We should also distinguish the original weather timestamps from the synthetic 20-year simulation timestamps. We must not simply duplicate timestamps.

For the first model, we'll repeat the two-year weather sequence ten times, while documenting that this is a weather-data approximation.

### 7\. Implementation roadmap

I suggest completing these milestones in order:

| Milestone | Task                                                |
| --------- | --------------------------------------------------- |
| 1         | Design and test monthly degradation calculations    |
| 2         | Build monthly data segmentation                     |
| 3         | Implement the 240-month simulation controller       |
| 4         | Integrate battery replacement at month 169          |
| 5         | Produce hourly, monthly and replacement outputs     |
| 6         | Test energy conservation over the entire simulation |
| 7         | Run the real Nordhausen dataset                     |

Our next task is Milestone 1: write tests for the monthly degradation calculation, including a test proving that twelve monthly steps equal exactly one year of the agreed annual degradation.

We will not touch the existing battery dispatch function. We will extend `src/lifetime_simulation.py` incrementally and keep the test suite green.

This gives us a sound foundation for the 20-year PV-battery lifetime model.

---

We can now move to PV degradation.

One important point before coding: we do not need a second monthly-rate calculation function. The existing `calculate_monthly_degradation()` is generic, so we can reuse it for both technologies:

* Battery: `0.02` (2% annual degradation).

* PV: `0.0025` (0.25% annual degradation).

For PV, the next step is to implement the actual degradation of PV energy generation over time. At each monthly step, we will apply the appropriate degradation factor to the original PV generation data.

For example, after 12 months, the PV generation should be 99.75% of its initial level.

Please paste your current `src/lifetime_simulation.py` file. I want to build on its actual contents and preserve your existing function names and structure rather than guess at your implementation.

---

Excellent. This is one of the most important architectural milestones in our project. We are moving from a two-year operational simulation to a 20-year PV-battery lifetime simulation.

Let's design the structure carefully before writing any code.

### Milestone: Design the 20-year simulation loop

### 1\. Overall simulation structure

Our simulation will cover:

### 20

Simulation years

### 240

Monthly periods

### ~175,000

Hourly intervals

### 1

Battery replacement

Simulation resolution

* PV degradation: monthly.

* Battery degradation: monthly.

* Battery charging and discharging: hourly.

* Financial evaluation: annual.

The key principle is that we update the equipment's technical condition monthly, but preserve the existing hourly battery operating model.

### 2\. The monthly simulation sequence

Every month follows the same sequence, with one exception: month 169 includes battery replacement.

### Monthly simulation workflow

* Determine the current month

    Identify the simulation month and its corresponding hourly intervals.

* Apply PV degradation

    Calculate the degradation factor from the original PV energy values.

    E_{\\mathrm{PV},m}=E_{\\mathrm{PV},0}(1-d_{\\mathrm{PV,m}})^m

* Apply battery degradation

    Reduce nominal battery capacity and stored energy proportionally, preserving SOC.

* Check for battery replacement

    At the beginning of year 15, transfer energy to the replacement battery and calculate conversion losses and grid top-up.

* Prepare hourly inputs

    Combine the degraded PV generation with the corresponding household demand intervals.

* Run hourly battery operation

    Call the existing `simulate_battery()` function for that month's intervals.

* Record monthly results

    Store energy flows, effective capacity, SOC statistics, grid imports, exports and any replacement information.

* Carry forward stored energy

    Use the final stored energy from this month as the initial stored energy for the next month.

This approach means we do not need to rewrite your existing battery operating model.

### 3\. How battery replacement fits into the timeline

We agreed that battery replacement takes place at the beginning of year 15.

### 20-year equipment timeline

* Years 1–14

    Original battery

    Battery capacity gradually declines through monthly degradation.

* Beginning of year 15

    Replacement event

    * Transfer usable energy from the old battery.

    * Account for discharge and charge losses.

    * Calculate stranded energy.

    * Use grid electricity for any required minimum-SOC top-up.

    * Restore the new battery's original nominal capacity.

* Years 15–20

    Replacement battery

    The replacement battery starts a new degradation cycle. PV degradation continues without interruption.

Replacement occurs before the hourly operation of month 169 begins.

An important detail: the replacement battery does not inherit the old battery's accumulated degradation. It starts at its original nominal capacity.

### 4\. How we will handle the PVGIS dataset

This deserves special attention.

Your actual PVGIS dataset contains approximately two years of hourly observations. For a 20-year simulation, we have discussed repeating this two-year weather sequence ten times.

This is a modelling approximation, not a prediction of actual weather over the next 20 years.

We should therefore maintain two timestamps:

| Timestamp                | Purpose                                                                  |
| ------------------------ | ------------------------------------------------------------------------ |
| Simulation timestamp     | Identifies the actual synthetic year and month in the 20-year simulation |
| Weather-source timestamp | Identifies the original PVGIS observation being reused                   |

We must also validate the original timestamps and interval coverage before constructing the 240 monthly segments. We should not silently lose or duplicate intervals at month boundaries.

### 5\. Results we need to store

I recommend three separate outputs.

| Output              | Contents                                                               |
| ------------------- | ---------------------------------------------------------------------- |
| Hourly results      | PV generation, demand, battery operation, SOC, grid import/export      |
| Monthly results     | Effective capacity, average/minimum SOC, energy flows, degradation     |
| Replacement results | Old capacity, transferred energy, losses, stranded energy, grid top-up |

We will also calculate annual summaries from the monthly results for the economic model.

### 6\. Important engineering checks

Before accepting the 20-year simulation, we need to test:

* PV generation decreases consistently with degradation.

* Battery capacity decreases consistently between replacements.

* SOC is preserved after normal battery degradation.

* Replacement restores nominal battery capacity.

* Stored energy carries correctly between months.

* Grid top-up is correctly included in the energy balance.

* No hourly intervals are missing or duplicated.

* Total energy conservation closes across the complete simulation.

### 7\. One modelling decision before implementation

There is one detail I want us to settle explicitly: how should we handle the two-year PVGIS dataset?

My recommendation is to repeat the same two-year sequence ten times, creating a continuous 20-year synthetic weather series. This keeps the weather pattern consistent and allows us to isolate the effects of equipment degradation.

Which approach should we use?

Repeat the two-year PVGIS dataset ten timesRecommended. Consistent weather sequence, with degradation effects isolated.

Use a different weather sequence for each simulated yearWould require additional weather data or a weather-generation approach.

Confirm approach

Once we settle this, we can design the actual Python function interfaces using your existing source code. We will implement the simulation incrementally and test each part before proceeding.

---

Let's define the monthly processing algorithm for `src/lifetime_operator.py`. This is the most important part of the design because timing errors could distort the entire 20-year simulation.

### 1\. Monthly processing algorithm

We'll iterate through all 240 simulation months.

```python

for month in range(1, 241):

    # 1. Select the month's hourly intervals

    # 2. Apply PV degradation
    #    Month 1: 0 months elapsed
    #    Month 2: 1 month elapsed
    #    ...

    # 3. Apply battery degradation
    #    Except month 1, apply one monthly transition
    #    before dispatch.

    # 4. If this is month 169:
    #    Transfer energy to the replacement battery.

    # 5. Simulate hourly battery operation

    # 6. Record monthly results

    # 7. Carry final stored energy into the next month
```

### 2\. Special attention: battery replacement

Month 169 needs special handling.

* Apply the 168th monthly degradation transition to the original battery.

* Calculate the energy available for transfer, accounting for the old battery's discharge efficiency.

* Charge the replacement battery, accounting for its charge efficiency.

* Apply grid top-up if necessary to reach the new battery's minimum SOC.

* Start month 169 dispatch with the replacement battery at its transferred stored-energy level.

The replacement battery begins with zero months of degradation. Its first degradation transition occurs before month 170.

### 3\. PV and battery ageing must be independent

| Month | PV degradation elapsed | Battery age     |
| ----- | ---------------------- | --------------- |
| 1     | 0 months               | Original: 0     |
| 2     | 1 month                | Original: 1     |
| 12    | 11 months              | Original: 11    |
| 168   | 167 months             | Original: 167   |
| 169   | 168 months             | Replacement: 0  |
| 170   | 169 months             | Replacement: 1  |
| 240   | 239 months             | Replacement: 71 |

Notice that PV continues ageing during battery replacement.

### 4\. Monthly records

I propose recording these fields in `df_monthly`:

| Field                     | Description                  |
| ------------------------- | ---------------------------- |
| month                     | Simulation month             |
| pv_degradation_months     | PV age                       |
| battery_age_months        | Age of current battery       |
| battery_capacity_kwh      | Effective capacity           |
| initial_stored_energy_kwh | Storage at start of dispatch |
| final_stored_energy_kwh   | Storage at end of dispatch   |
| pv_energy_kwh             | Monthly PV generation        |
| demand_energy_kwh         | Monthly demand               |
| grid_import_kwh           | Grid electricity imported    |
| grid_export_kwh           | Grid electricity exported    |
| battery_replaced          | Whether replacement occurred |

We'll also preserve the hourly dispatch results in `df_hourly`.

### 5\. One important implementation decision

I recommend calculating the complete PV degradation and energy balance before splitting the data into months. This ensures that we preserve the original hourly timestamps and interval durations.

Our next milestone: implement the data preparation and monthly segmentation stage first. We will test that it produces exactly 240 months and 175,320 hourly observations before implementing battery degradation or replacement.

That gives us a reliable foundation for the lifetime operator.

---

These results are consistent with the model. More importantly, we can now account for the energy effects of battery degradation and replacement separately.

### 1\. Battery degradation accounting

Your total capacity fade is:

1.795115\\text{ kWh}

This consists of two battery lifetimes:

| Battery             | Operating period | Capacity fade |
| ------------------- | ---------------- | ------------- |
| Original battery    | 168 months       | 1.231790 kWh  |
| Replacement battery | 71 months        | 0.563325 kWh  |
| Total               |                  | 1.795115 kWh  |

This matches the theoretical degradation calculation:

5(1-0.02)^{14}=3.768210\\text{ kWh}

for the original battery, and:

5(1-0.02)^{71/12}=4.436675\\text{ kWh}

for the replacement battery.

Matches expected degradation

Your stored-energy degradation of 0.381859 kWh is a different quantity. It measures the reduction in energy actually stored inside the battery, not the reduction in its capacity.

### 2\. Replacement accounting

At month 169, the original battery has approximately:

* Capacity: 3.768210 kWh.

* Stored energy: 0.753642 kWh.

* Minimum permitted SOC: 20%.

Therefore, all remaining stored energy is at the minimum SOC.

The transfer calculation correctly produces:

* Transfer to replacement: 0 kWh.

* Residual energy in retired battery: 0.753642 kWh.

* Grid top-up input: 1.052632 kWh.

* Grid top-up charging loss: 0.052632 kWh.

* Energy stored in replacement: 1.0 kWh.

This is physically consistent with your replacement policy.

### 3\. Complete energy balance

We can now reconcile the entire 20-year system.

The external energy entering the system is:

E_{\\text{in}}=E_{\\text{PV}}+E_{\\text{grid}}+E_{\\text{initial battery}}E_{\\text{in}}=59295.933437\\text{ kWh}

Energy leaving the system consists of:

| Energy destination              | kWh           |
| ------------------------------- | ------------- |
| Household demand                | 58,440.000000 |
| Grid exports                    | 12.588667     |
| Final battery storage           | 1.434762      |
| Charging losses                 | 431.115584    |
| Discharging losses              | 409.606292    |
| Stored-energy degradation       | 0.381859      |
| Retired battery residual energy | 0.753642      |
| Replacement grid top-up losses  | 0.052632      |
| Total                           | 59,295.933437 |

Energy balance reconciled

This is an important milestone. We have accounted for the energy that remains in the retired battery rather than incorrectly treating it as transferred or consumed by the household.

### 4\. What we should do next

Before moving into economics, I recommend one final software-engineering milestone: add automated tests for the full lifetime orchestration.

The tests should cover:

* Correct number of hourly and monthly observations.

* PV degradation across the simulation.

* Battery capacity degradation before and after replacement.

* Battery state carryover between months.

* Replacement occurring exactly once in month 169.

* Replacement transfer and grid top-up accounting.

* Overall energy balance.

We should also preserve the three-month integration test as a regression test.

My recommendation is to implement these tests before starting the NPV model. That way, the economic analysis will be built on a verified simulation engine rather than simply on a successful run.
