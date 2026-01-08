Modeling the Bitcoin Mempool Using Queueing Theory

This repository contains a simulation-based study of the Bitcoin mempool using stochastic queueing models. The project evaluates how well classical queueing assumptions apply to blockchain transaction processing and demonstrates why memoryless service models fail for Bitcoin.

Two models are implemented and compared:

M/M/1 (baseline, incorrect assumption)

M/G/1 (renewal-based, realistic model)

The results show that Bitcoin transaction confirmation times cannot be accurately modeled using exponential (memoryless) service and instead require a general service-time distribution with controlled variance.

Motivation

The Bitcoin mempool acts as a global waiting queue for unconfirmed transactions. Transactions arrive randomly, blocks are mined at random intervals, and miners select transactions based on fee priority and batch constraints.

During high network usage, this system becomes congested, leading to long confirmation delays and extreme fee competition (e.g., the 2017 fee crisis). Classical queueing models do not fully capture this behavior.

This project answers the following question:

How accurately can Bitcoin’s mempool be modeled using M/M/1 and M/G/1 queueing models, and what assumptions break down in practice?

Models Implemented
1. M/M/1 Model (Baseline)

Assumptions:

Poisson transaction arrivals

Exponential (memoryless) block mining times

Fixed batch size per block

Fee-based priority queue

Purpose:

Demonstrates why the M/M/1 assumption is mathematically invalid for Bitcoin

Produces unstable queues and unrealistically high waiting times

2. M/G/1 Model (Renewal-Based)

Assumptions:

Poisson transaction arrivals

Block times follow a Gamma distribution

Fixed batch size per block

Fee-based priority queue

Purpose:

Models non-memoryless service

Produces stable queue behavior

Matches real Bitcoin confirmation time characteristics

The Gamma distribution preserves the 10-minute mean block time while significantly reducing variance, reflecting Bitcoin’s difficulty-adjustment mechanism.

Key Concepts Used

Poisson processes

Batch service queues

Priority queues (fee-based selection)

Birth–death processes

Renewal processes

Pollaczek–Khinchine formula

Queue stability and traffic intensity (ρ)

Simulation Details

Arrival rate derived from real Bitcoin transaction statistics

Transactions assigned random fees

Priority queue implemented using a max-heap

Blocks clear transactions in fixed-size batches

Continuous logging of:

Queue length vs time

Waiting time vs transaction fee

Results Summary
Model	Queue Behavior	Waiting Time Range	Fee Priority Effect
M/M/1	Unstable	200–450 minutes	Weak
M/G/1	Stable	20–90 minutes	Strong

Key observation:

Exponential service times introduce excessive variance, causing queue explosion.

Reduced variance in service times stabilizes the mempool and produces realistic delays.

Repository Structure
.
├── model_mm1.py              # M/M/1 simulation (exponential block times)
├── model_mg1.py              # M/G/1 simulation (gamma-distributed block times)
├── plots/
│   ├── mm1_queue_length.png
│   ├── mm1_wait_vs_fee.png
│   ├── mg1_queue_length.png
│   └── mg1_wait_vs_fee.png
├── logs/
│   ├── log_queue_length_mmk.csv
│   ├── log_wait_times_mmk.csv
│   ├── log_queue_length_mgk.csv
│   └── log_wait_times_mgk.csv
├── report.pdf                # Full mathematical analysis and discussion
└── README.md

How to Run
Requirements

Python 3.x

NumPy

Matplotlib

Install dependencies:

pip install numpy matplotlib


Run simulations:

python model_mm1.py
python model_mg1.py


Plots and CSV logs will be generated automatically.

Report

A detailed mathematical explanation, derivations, experimental setup, and result analysis are provided in:

report.pdf

This includes:

Formal queueing theory background

Justification for model selection

Stability analysis

Interpretation of simulation results

Discussion of the 2017 Bitcoin fee crisis

Authors

CH. Karthik Babu

T.D.D.S. Charan

License

This project is intended for academic and educational use.
You may study, modify, and extend the code with appropriate attribution.