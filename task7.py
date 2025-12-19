import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_rolls=100000):
    """
    Simulates rolling two dice and calculates the probability of each possible sum.
    """
    # Dictionary to store frequencies of sums from 2 to 12
    sum_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        sum_counts[die1 + die2] += 1

    # Calculate probabilities in percentages
    probabilities = {s: (count / num_rolls) * 100 for s, count in sum_counts.items()}
    return probabilities

def main():
    # Number of trials for the simulation
    num_rolls = 100000
    mc_probs = simulate_dice_rolls(num_rolls)

    # Theoretical probabilities based on analytical calculations
    theoretical_probs = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89,
        7: 16.67, 8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }

    # Print Comparison Table
    print(f"{'Sum':<5} | {'Monte Carlo (%)':<15} | {'Theoretical (%)':<15} | {'Diff (%)'}")
    print("-" * 55)
    for s in range(2, 13):
        mc = mc_probs[s]
        theo = theoretical_probs[s]
        diff = abs(mc - theo)
        print(f"{s:<5} | {mc:<15.2f} | {theo:<15.2f} | {diff:.2f}")

    # Plotting the results
    sums = list(mc_probs.keys())
    mc_values = list(mc_probs.values())
    theo_values = [theoretical_probs[s] for s in sums]

    plt.figure(figsize=(10, 6))
    plt.bar(sums, mc_values, alpha=0.6, label='Monte Carlo Simulation', color='skyblue')
    plt.plot(sums, theo_values, color='red', marker='o', linestyle='dashed', linewidth=2, label='Theoretical Probability')
    
    plt.xlabel('Sum of Two Dice')
    plt.ylabel('Probability (%)')
    plt.title(f'Comparison of Probabilities (Trials: {num_rolls})')
    plt.xticks(range(2, 13))
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

if __name__ == "__main__":
    main()