scores = {}
teams = {}

try:
    with open("players.txt") as file:
        for line in file:
            l = line.replace("\n", "").split(" ")
            name, score, team = l
            if team in teams: teams[team].append(name)
            else: teams[team] = [name]
            scores[name] = score
except FileNotFoundError:
    print("File not found")
def points_byteam(scores,teams):
    tscores = {}
    for team in teams:
        tscores[team] = 0
    for team in teams:
        for player in teams[team]:
            tscores[team] += int(scores[player])
    return tscores

tscores = points_byteam(scores, teams)
print(f"Scores: {scores}")
print(f"Teams: {teams}")
print(f"Points by team: {tscores}")
    
