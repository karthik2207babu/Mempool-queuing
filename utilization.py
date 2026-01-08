import pandas as pd
import numpy as np
import sys

# --- 1. System-Wide Theoretical Parameters ---
# Based on your report (CC (1).pdf) and scripts
LAMBDA_RATE = 4.07      # (λ) Avg arrivals per sec
BATCH_SIZE = 3000       # (C) Transactions per block
BLOCK_RATE = 1 / 600    # (β) Blocks per sec

# --- 2. Derived Theoretical Parameters ---
# Effective per-transaction service rate (μ)
MU_RATE_EFFECTIVE = BLOCK_RATE * BATCH_SIZE  # 5.0 tx/sec
MEAN_SERVICE_TIME = 1 / MU_RATE_EFFECTIVE  # (E[S]) = 0.2 sec
RHO = LAMBDA_RATE * MEAN_SERVICE_TIME      # (ρ) Traffic Intensity
P_0 = 1 - RHO                          # (p_0) Probability of idle system

# --- 3. CSV Filenames ---
MMK_WAIT_CSV = 'log_wait_times_mmk.csv'
MMK_QUEUE_CSV = 'log_queue_length_mmk.csv'
MGK_WAIT_CSV = 'log_wait_times_mgk.csv'
MGK_QUEUE_CSV = 'log_queue_length_mgk.csv'

def print_results(title, theoretical, empirical):
    """Helper function to print a clean comparison table."""
    print(f"\n--- {title} ---")
    print(f"Metric | {'Theoretical':>15} | {'Empirical (from CSV)':>22}")
    print(f"--- | {'-'*15} | {'-'*22}")
    print(f"L (avg in system)   | {theoretical['L']:15.4f} | {empirical.get('L', 'N/A'):>22.4f}")
    print(f"L_q (avg in queue)  | {theoretical['L_q']:15.4f} | {empirical.get('L_q', 'N/A'):>22.4f}")
    print(f"W (avg time in system) | {theoretical['W']:15.4f} | {empirical.get('W', 'N/A'):>22.4f}")
    print(f"W_q (avg wait in queue) | {theoretical['W_q']:15.4f} | {empirical.get('W_q', 'N/A'):>22.4f}")

def calculate_theoretical_mm1():
    """
    Calculates theoretical M/M/1 (approximation) metrics.
    """
    print("\n" + "="*40)
    print("   THEORETICAL M/M/1 (Approximation)")
    print("="*40)
    
    # Use standard M/M/1 formulas with effective rate μ
    mu = MU_RATE_EFFECTIVE
    lam = LAMBDA_RATE
    rho = RHO
    
    W = 1 / (mu - lam)
    L = lam * W
    W_q = W - (1 / mu)
    L_q = lam * W_q
    
    return {'L': L, 'L_q': L_q, 'W': W, 'W_q': W_q}

def calculate_theoretical_mg1():
    """
    Calculates theoretical M/G/1 (P-K approximation) metrics.
    """
    print("\n" + "="*40)
    print("   THEORETICAL M/G/1 (P-K Approximation)")
    print("="*40)
    
    lam = LAMBDA_RATE
    E_S = MEAN_SERVICE_TIME
    rho = RHO
    
    # Per your report (CC (1).pdf), the M/M/1 model implies
    # Var(S_tx) = E[S]^2 = 0.2^2 = 0.04
    Var_S_mm1 = E_S**2
    
    # Per your report's discussion, the M/G/1 model's variance
    # is 10x smaller (k=10)
    Var_S_mg1 = Var_S_mm1 / 10.0  # 0.004
    
    # E[S^2] = Var(S) + E[S]^2
    E_S_squared = Var_S_mg1 + E_S**2
    
    # Pollaczek-Khinchine formula for L_q
    L_q = (lam**2 * E_S_squared) / (2 * (1 - rho))
    
    # Derive other metrics
    W_q = L_q / lam
    W = W_q + E_S
    L = W * lam
    
    print(f"Using E[S] = {E_S:.4f}, Var(S) = {Var_S_mg1:.4f}, E[S^2] = {E_S_squared:.4f}")
    
    return {'L': L, 'L_q': L_q, 'W': W, 'W_q': W_q}

def calculate_empirical(wait_csv, queue_csv):
    """
    Calculates empirical Lq and Wq from simulation CSVs.
    """
    try:
        df_queue = pd.read_csv(queue_csv)
        df_wait = pd.read_csv(wait_csv)

        if df_queue.empty or df_wait.empty:
            print(f"  Error: CSV files are empty. Run simulations first.")
            return {}

        # L_q (Average number of transactions in queue)
        L_q = df_queue['queue_length'].mean()
        
        # W_q (Average time spent waiting in queue)
        W_q = df_wait['wait_time_seconds'].mean()
        
        # Derive W and L from the empirical values
        W = W_q + MEAN_SERVICE_TIME
        L = L_q + RHO
        
        return {'L': L, 'L_q': L_q, 'W': W, 'W_q': W_q}
    
    except FileNotFoundError:
        print(f"  Error: File not found. Run simulations to generate:")
        print(f"  {wait_csv} and {queue_csv}")
        return {}
    except Exception as e:
        print(f"  An error occurred reading CSVs: {e}")
        return {}

def main():
    print("="*50)
    print("      QUEUEING MODEL ANALYSIS (Theoretical vs. Empirical)")
    print("="*50)
    
    # --- System-Wide Parameters ---
    print("\n--- System-Wide Parameters ---")
    print(f"Arrival Rate (λ):         {LAMBDA_RATE:10.4f} tx/sec")
    print(f"Mean Service Time (E[S]): {MEAN_SERVICE_TIME:10.4f} sec/tx")
    print(f"Traffic Intensity (ρ):    {RHO:10.4f} (System Utilization)")
    print(f"Idle System Prob (p_0):   {P_0:10.4f} (p_0 = 1 - ρ)")
    
    # --- M/M/1 (Exponential) ---
    theo_mm1 = calculate_theoretical_mm1()
    print("Calculating empirical results for M/M/1...")
    emp_mm1 = calculate_empirical(MMK_WAIT_CSV, MMK_QUEUE_CSV)
    print_results("M/M/1 (Exponential)", theo_mm1, emp_mm1)
    
    # --- M/G/1 (Gamma/Renewal) ---
    theo_mg1 = calculate_theoretical_mg1()
    print("\nCalculating empirical results for M/G/1...")
    emp_mg1 = calculate_empirical(MGK_WAIT_CSV, MGK_QUEUE_CSV)
    print_results("M/G/1 (Gamma, k=10)", theo_mg1, emp_mg1)

if __name__ == "__main__":
    main()