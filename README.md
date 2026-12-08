# Blackjack Strategy Simulator

A Python-based blackjack simulator exploring playing strategies, expected value and bankroll outcomes through Monte Carlo simulation.

The project implements a blackjack game engine and uses large-scale simulations to investigate how playing decisions and casino rules affect player performance. It compares basic strategy with restricted and simplified strategies, and examines how bankrolls evolve over repeated games.

## Features

- Blackjack game engine with configurable rules and player decisions.
- Basic strategy tables for different deck configurations and dealer rules.
- Support for hitting, standing, doubling and splitting.
- Monte Carlo comparison of nine playing strategies.
- Expected value estimates and confidence intervals.
- Bankroll simulations, including probability of ruin and final balance distributions.
- Visualisations of bankroll trajectories and final balance distributions.
- Results exported to CSV for further analysis.

## Game rules and assumptions

The simulator supports the following configurations:

| Rule | Implementation |
|---|---|
| Decks | 1 or 6 standard 52-card decks |
| Dealer soft 17 | Configurable: hit (H17) or stand (S17) |
| Blackjack payout | 3:2 |
| Doubling | Allowed on any initial two-card hand |
| Double after split | Allowed |
| Splitting | Resplitting permitted, up to four hands |
| Split Aces | Receive one additional card and cannot be resplit |
| Dealer blackjack | Checked before the player acts |
| Insurance and surrender | Not implemented |

A new deck is created and shuffled for each hand. Cards are therefore sampled without replacement within a hand, but the deck is reshuffled between hands. The simulations do not model card counting or the depletion of a shoe across multiple rounds.

## Strategies

Nine strategies are compared:

| Strategy | Description |
|---|---|
| Basic strategy | Uses strategy tables based on the player's hand, dealer's upcard and available actions |
| No splits | Basic strategy without the option to split |
| No double | Basic strategy without the option to double |
| No splits, no double | Basic strategy with both actions disabled |
| Always stand | Stands on every hand |
| Random | Selects actions randomly |
| Hit until 16 | Hits below 16 and stands on 16 or above |
| Hit until 17 | Hits below 17 and stands on 17 or above |
| Hit until 18 | Hits below 18 and stands on 18 or above |

The restricted strategies help investigate the contribution of doubling and splitting, while the simpler strategies provide useful benchmarks.

## Strategy comparison: expected value

Each strategy was simulated over **5,000,000 repetitions** for each of four rule configurations:

- 1 deck, dealer hits soft 17 (H17)
- 1 deck, dealer stands on soft 17 (S17)
- 6 decks, dealer hits soft 17 (H17)
- 6 decks, dealer stands on soft 17 (S17)

Expected value (EV) is measured as the average net profit or loss per initial $1 bet. Negative values indicate an expected loss for the player.

The following table compares the four versions of the basic strategy:

| Decks | Dealer rule | Expected value | 95% confidence interval |
|---:|---|---:|---:|
| 1 | H17 | −0.1275% | [−0.2294%, −0.0256%] |
| 1 | S17 | +0.1439% | [+0.0421%, +0.2458%] |
| 6 | H17 | −0.5535% | [−0.6552%, −0.4517%] |
| 6 | S17 | −0.4748% | [−0.5760%, −0.3737%] |

The simulations suggest that the dealer standing on soft 17 improves the player's expected outcome in both deck configurations. The one-deck configuration also produces a more favourable expected value than the six-deck configuration.

The positive estimate for one-deck S17 is a simulation result under the implemented rules and strategy tables; it should not be interpreted as evidence of a reliable real-world betting advantage.

### Comparing restricted and simplified strategies

The following table compares the expected values of the remaining strategies across the four rule configurations.

| Strategy | 1D H17 | 1D S17 | 6D H17 | 6D S17 |
|---|---:|---:|---:|---:|
| No splits, no double | −2.2467% | −1.9875% | −2.5565% | −2.3874% |
| No splits | −0.5307% | −0.3533% | −1.1659% | −1.0920% |
| No double | −1.8408% | −1.5886% | −2.1652% | −1.9463% |
| Always stand | −15.2926% | −15.6687% | −15.7717% | −15.9788% |
| Random | −40.7001% | −40.7031% | −41.8350% | −41.8343% |
| Hit until 16 | −5.4655% | −5.1605% | −5.5504% | −5.1969% |
| Hit until 17 | −6.1596% | −5.6628% | −6.1555% | −5.7276% |
| Hit until 18 | −9.5608% | −9.2011% | −9.5374% | −9.0324% |

Basic strategy consistently outperforms the simpler playing approaches. Random play performs particularly poorly, while always standing also produces substantial expected losses.

### The contribution of doubling and splitting

The restricted strategy simulations also allow the contribution of doubling and splitting to be investigated.

The table below shows the reduction in expected value when each action is disabled, relative to full basic strategy. These differences are expressed in percentage points of expected value per initial dollar bet.

| Decks | Dealer rule | Contribution from splitting | Contribution from doubling |
|---:|---|---:|---:|
| 1 | H17 | 0.4032 pp | 1.7133 pp |
| 1 | S17 | 0.4972 pp | 1.7326 pp |
| 6 | H17 | 0.6125 pp | 1.6118 pp |
| 6 | S17 | 0.6172 pp | 1.4714 pp |

Both actions improve expected performance under the simulated rules. Doubling has a particularly substantial contribution, while splitting also provides a consistent improvement.

These estimates compare the full basic strategy with versions in which one action is unavailable. They therefore measure the contribution of retaining that action within the implemented strategy, rather than the value of an isolated individual decision.

### External validation: Wizard of Odds

To assess the accuracy of the simulator, the estimated expected values for basic strategy were compared against reference values from the [Wizard of Odds Blackjack Calculator](https://wizardofodds.com/games/blackjack/calculator/).

| Decks | Dealer rule | Simulated EV | Wizard of Odds EV | 95% confidence interval |
|---:|---|---:|---:|---:|
| 1 | H17 | −0.1275% | −0.0465% | [−0.2294%, −0.0256%] |
| 1 | S17 | +0.1439% | +0.1442% | [+0.0421%, +0.2458%] |
| 6 | H17 | −0.5535% | −0.6187% | [−0.6552%, −0.4517%] |
| 6 | S17 | −0.4748% | −0.4062% | [−0.5760%, −0.3737%] |

**All four external reference values fall within the corresponding 95% confidence intervals** produced by the Monte Carlo simulations.

This provides encouraging evidence that the simulator produces expected-value estimates consistent with an independent blackjack calculator. The agreement is particularly close for the one-deck S17 configuration.

The comparison should nevertheless be interpreted in light of possible differences in modelling assumptions, including deck handling and the precise basic strategy rules used. Agreement within the confidence intervals does not establish that every aspect of the game engine or strategy implementation is correct, but it provides a useful external validation check.

## Bankroll simulations

Expected value describes average performance over many hands, but it does not fully describe the experience of playing with a limited bankroll.

To investigate this, a second experiment simulates players starting with a **$10 bankroll**, placing a **fixed $1 bet**, and playing until they run out of money or reach a maximum of **100 rounds**.

Each strategy and rule configuration is simulated 10,000 times.

The following table shows the results for basic strategy:

| Decks | Dealer rule | Mean final balance | Median final balance | Probability of ruin |
|---:|---|---:|---:|---:|
| 1 | H17 | $10.09 | $8.50 | 38.49% |
| 1 | S17 | $10.16 | $8.50 | 38.88% |
| 6 | H17 | $9.54 | $7.50 | 40.10% |
| 6 | S17 | $9.65 | $7.50 | 40.15% |

The mean and median final balances differ because bankroll outcomes are highly variable and can be right-skewed. The probability of ruin measures the proportion of simulations in which the player loses their entire bankroll.

A mean final balance above the initial $10 does not necessarily imply a positive long-run expected return. These simulations are finite-horizon experiments, and their outcomes are affected by the starting bankroll, fixed bet size and stopping conditions.

### Bankroll visualisations

The following plots illustrate the distribution of outcomes for three strategies under the one-deck S17 configuration.

**Bankroll trajectories**

Each line represents one simulated bankroll over successive rounds.

#### Basic strategy

![Basic strategy bankroll trajectories](results/bankroll_trajectories_optimal-strategy_1deck_S17.png)

#### Always stand

![Always stand bankroll trajectories](results/bankroll_trajectories_always-stand-strategy_1deck_S17.png)

#### Hit until 17

![Hit until 17 bankroll trajectories](results/bankroll_trajectories_hit-until-17-strategy_1deck_S17.png)

**Final bankroll distributions**

The histograms show the distribution of ending balances across the simulated repetitions.

#### Basic strategy

![Basic strategy final bankroll histogram](results/bankroll_histogram_optimal-strategy_1deck_S17.png)

#### Always stand

![Always stand final bankroll histogram](results/bankroll_histogram_always-stand-strategy_1deck_S17.png)

#### Hit until 17

![Hit until 17 final bankroll histogram](results/bankroll_histogram_hit-until-17-strategy_1deck_S17.png)

## Installation and usage

### Requirements

- Python
- NumPy
- Matplotlib

Install the external dependencies:

```bash
python -m pip install numpy matplotlib
```

### Running the simulations

Clone the repository:

```bash
git clone https://github.com/yaronfaustin/Blackjack.git
cd Blackjack
```

Run the main program:

```bash
python main.py
```

The experiment controls in `main.py` determine which simulations are executed:

```python
RUN_STRATEGY_COMPARISON = True
RUN_BANKROLL_COMPARISON = True
RUN_BANKROLL_PLOTS = True
```

With all three enabled, the program runs the expected-value comparisons, bankroll comparisons and bankroll visualisations. The five-million-repetition experiments can take some time to complete.

Results are saved in the `results/` directory. Simulation summaries are exported as timestamped CSV files, while the bankroll visualisations are saved as PNG images.

## Project structure

```text
Blackjack/
│
├── cards.py
│   └── Card representation, deck creation and hand calculations
│
├── game.py
│   └── Blackjack game logic and player/dealer interactions
│
├── strategies.py
│   └── Playing strategies and basic strategy tables
│
├── simulation.py
│   └── Monte Carlo simulations, statistical summaries,
│       CSV exports and visualisations
│
├── main.py
│   └── Experiment configuration and execution
│
├── test_blackjack.py
│   └── Diagnostic tests for game mechanics
│
├── results/
│   ├── Strategy comparison CSV files
│   ├── Bankroll comparison CSV files
│   └── Bankroll trajectory and histogram plots
│
├── LICENSE
└── README.md
```

## Future improvements

Potential extensions include:

- Modelling a continuous multi-hand shoe with card depletion.
- Implementing card counting and investigating its effect on expected value.
- Expanding the game rules and strategy tables.
- Implementing card-counting or balance-dependent strategies.
- Derive the optimal strategies for each rule set using simulations.
- Exploring alternative betting strategies and bankroll management approaches.
- Using pandas to analyse and visualise the simulation results in greater detail.

## Licence

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
