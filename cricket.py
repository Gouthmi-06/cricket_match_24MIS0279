class Player:
    def __init__(self, name, runs, balls, wickets):
        self.name = name
        self.runs = runs
        self.balls = balls
        self.wickets = wickets

    def strike_rate(self):
        if self.balls == 0:
            return 0
        return (self.runs / self.balls) * 100


# Input
n = int(input("Enter number of players: "))

players = []

for i in range(n):
    print("\nEnter details of Player", i + 1)
    name = input("Name: ")
    runs = int(input("Runs: "))
    balls = int(input("Balls Faced: "))
    wickets = int(input("Wickets: "))

    players.append(Player(name, runs, balls, wickets))

# Display Strike Rate
print("\nPlayer Statistics")
for p in players:
    print(p.name, "- Strike Rate =", round(p.strike_rate(), 2))

# Orange Cap Winner
orange = max(players, key=lambda x: x.runs)
print("\nOrange Cap Winner:")
print(orange.name, "with", orange.runs, "runs")

# Purple Cap Winner
purple = max(players, key=lambda x: x.wickets)
print("\nPurple Cap Winner:")
print(purple.name, "with", purple.wickets, "wickets")

# Players with Strike Rate above 150
print("\nPlayers with Strike Rate above 150:")
found = False
for p in players:
    if p.strike_rate() > 150:
        print(p.name, "-", round(p.strike_rate(), 2))
        found = True

if not found:
    print("No player has Strike Rate above 150.")

# Rank Players by Runs
players.sort(key=lambda x: x.runs, reverse=True)

print("\nPlayer Ranking by Runs:")
rank = 1
for p in players:
    print(rank, ".", p.name, "-", p.runs, "runs")
    rank += 1
