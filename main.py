from simulation import Simulation

def main():
    borrowers = Simulation.create_random_group(size=6)
    sim = Simulation(borrowers, months=12)
    df = sim.run()
    print(df)

if __name__ == "__main__":
    main()
